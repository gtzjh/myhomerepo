# 共享格式化与静态检查

通用配置位于 `config/`。从待检查的项目根目录执行命令，让文件路径和检查范围按项目解释。示例使用 `~/myhomerepo` 作为共享仓库的位置。工具由运行检查的环境提供。

## Python

```sh
ruff check --config "$HOME/myhomerepo/config/ruff.toml" .
ruff format --check --config "$HOME/myhomerepo/config/ruff.toml" .
pylint --rcfile="$HOME/myhomerepo/config/.pylintrc" path/to/module.py
python -m mypy --config-file "$HOME/myhomerepo/config/mypy.ini" path/to/module.py
```

Ruff 的目标版本是 Python 3.10。将 `.` 或占位路径换成项目实际需要检查的范围。

## R

Air 在 macOS 和 Linux 上通过 `XDG_CONFIG_HOME` 查找 `air/air.toml`。项目或上级目录已有 Air 配置时，该配置优先。

```sh
XDG_CONFIG_HOME="$HOME/myhomerepo/config" air format --check .
```

在 Windows PowerShell 中，Air 通过 `APPDATA` 查找同一份配置。

```powershell
$previousAppData = $env:APPDATA
try {
    $env:APPDATA = "$HOME/myhomerepo/config"
    air format --check .
} finally {
    $env:APPDATA = $previousAppData
}
```

Jarl 0.7.1 使用项目根目录中的 `jarl.toml` 读取共享规则。项目选择接入时，可以将这一入口链接到共享文件。

```sh
ln -s "$HOME/myhomerepo/config/jarl.toml" jarl.toml
jarl check .
```

Windows 可在支持符号链接的环境中创建同样的项目入口，也可以将共享 `jarl.toml` 复制到项目根目录。采用复制方式时，更新共享规则后同步副本。有最低 R 版本要求的项目可给 `jarl check` 传入 `--min-r-version`。

## LaTeX

```sh
badness --config "$HOME/myhomerepo/config/badness.toml" lint .
badness --config "$HOME/myhomerepo/config/badness.toml" format --check .
```

执行格式化时，使用同一配置并去掉 `--check`。

## 其他检查与项目模板

Semgrep 可以从项目根目录直接读取共享的 `.semgrep.yml`。

```sh
semgrep scan --config "$HOME/myhomerepo/config/.semgrep.yml" --error --strict
```

项目接入 lintr 时，将 `config/.lintr` 放在项目根目录。`config/templates/.pre-commit-config.yaml` 保留了各钩子所需的本地文件名和运行环境要求，复制到新项目后按需接入上述共享配置。`config/templates/.gitignore` 可作为项目忽略规则的起点。
