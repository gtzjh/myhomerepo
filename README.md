# myhomerepo

共享技能位于仓库的 [.agents/skills/](.agents/skills/) 目录。同步脚本在用户主目录下为每个技能创建软链接，Claude Code 使用 `~/.claude/skills/`，Codex 使用 `~/.agents/skills/`。

## 首次拉取后启用同步

需要 Git 2.54 或更高版本。首次克隆仓库或首次拉取到这些脚本后，在仓库根目录按当前系统执行下面两条命令。第一条为这份克隆启用钩子，只需执行一次。第二条立即同步技能。

### macOS

```sh
git config --local --add include.path ../scripts/skills-hooks.gitconfig
git hook run post-commit
```

### Windows（PowerShell）

使用普通用户账户时，可开启 Windows 开发者模式以允许创建软链接。

```powershell
git config --local --add include.path ../scripts/skills-hooks.windows.gitconfig
git hook run post-commit
```

## 日常使用

Git 会在提交成功后、推送前自动同步。拉取时，快进、合并或通过变基重写提交也会触发同步。macOS 运行 [Shell 脚本](scripts/link-skills.sh)，Windows 运行 [PowerShell 脚本](scripts/link-skills.ps1)。

如果 `git pull` 提示 `Already up to date`，本次拉取不会触发钩子。需要时可再次运行 `git hook run post-commit`，脚本会跳过已正确链接的技能。
