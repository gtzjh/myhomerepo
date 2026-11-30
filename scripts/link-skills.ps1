# Link each shared skill into Claude Code and Codex on Windows.
$ErrorActionPreference = 'Stop'
$skillsDir = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../.agents/skills'))
$userDir = $HOME
if ($env:AGENT_SKILLS_USER_DIR) { $userDir = $env:AGENT_SKILLS_USER_DIR }

function Get-DirectoryTarget([string]$Path) {
    $seen = @{}
    while ([IO.Directory]::Exists($Path) -and -not $seen.ContainsKey($Path)) {
        $item = Get-Item -LiteralPath $Path -Force
        if ($item.LinkType -notin 'SymbolicLink', 'Junction') { return $item.FullName }
        $seen[$Path] = $true
        $Path = [IO.Path]::GetFullPath([IO.Path]::Combine($item.Parent.FullName, @($item.Target)[0]))
    }
}

function New-SkillLink([string]$Link, [string]$Source) {
    if ([IO.Directory].GetMethod('CreateSymbolicLink')) {
        $null = [IO.Directory]::CreateSymbolicLink($Link, $Source)
        return
    }

    # Windows PowerShell 5.1 lacks this .NET API. Pass paths literally to mklink,
    # including brackets, percent signs and spaces, using child-only variables.
    $start = [Diagnostics.ProcessStartInfo]::new()
    $start.FileName = Join-Path $env:SystemRoot 'System32/cmd.exe'
    $start.Arguments = '/d /v:off /c mklink /d "%SKILL_LINK%" "%SKILL_SOURCE%"'
    $start.UseShellExecute = $false
    $start.EnvironmentVariables['SKILL_LINK'] = $Link
    $start.EnvironmentVariables['SKILL_SOURCE'] = $Source
    $process = [Diagnostics.Process]::Start($start)
    try {
        $process.WaitForExit()
        if ($process.ExitCode -ne 0) { throw "mklink failed for $Link" }
    } finally {
        $process.Dispose()
    }
}

$status = 0
$skills = Get-ChildItem -LiteralPath $skillsDir -Directory |
    Where-Object { -not $_.Name.StartsWith('.') }
foreach ($agent in '.claude', '.agents') {
    $destination = Join-Path $userDir "$agent/skills"
    if ((Get-DirectoryTarget $destination) -eq $skillsDir) {
        [Console]::Error.WriteLine("The entire shared skills directory is already linked at $destination")
        $status = 1
        continue
    }
    $null = [IO.Directory]::CreateDirectory($destination)

    foreach ($skill in $skills) {
        $source = Get-DirectoryTarget $skill.FullName
        if (-not $source) { continue }
        $target = Join-Path $destination $skill.Name
        if ((Get-DirectoryTarget $target) -eq $source) { continue }
        if ($null -ne (Get-Item -LiteralPath $target -Force -ErrorAction SilentlyContinue)) {
            [Console]::Error.WriteLine("Keeping existing entry: $target")
            $status = 1
            continue
        }
        try {
            New-SkillLink $target $source
            Write-Output "Linked $target -> $source"
        } catch {
            # Another hook may have created the same link in the meantime.
            if ((Get-DirectoryTarget $target) -ne $source) {
                [Console]::Error.WriteLine($_.Exception.Message)
                $status = 1
            }
        }
    }
}
exit $status
