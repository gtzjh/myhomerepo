# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。

## 拉取后分发技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令，自动检测本机的 agent 并分发全部技能。

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```

从仓库删除整个技能后，再次分发仍会保留已安装的版本。运行 `npx skills remove 技能名 -g`，将“技能名”换成实际名称，确认后即可移除已分发的副本和链接。
