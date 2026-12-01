# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。

## 拉取后分发技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令，自动检测本机的 agent 并分发全部技能。

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```

## 删除技能

先删除项目内的技能：

```shell
npx skills remove <skill name>
```

再删除已分发的安装：

```shell
npx skills remove <skill name> -g
```
