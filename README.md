# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。

创建 Git worktree 时，使用 [git-worktree](.agents/skills/git-worktree/SKILL.md) 技能。

## 拉取后分发技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令，自动检测本机的 agent 并分发全部技能。

```sh
npx skills add ./.agents/skills -g --skill '*' -y
```
