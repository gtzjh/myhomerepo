# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。


## 拉取后更新技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令分发技能

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```

将自动检测本机的 agent，更新所有已存在的技能。

仅运行 `skills add` 会新增或覆盖源目录中当前存在的技能，不会自动删除源目录中已移除的技能。


## 本地删除技能

先删除项目内的技能：

```shell
npx skills remove <skill name>
```

再删除本地已分发的安装：

```shell
npx skills remove <skill name> -g
```
