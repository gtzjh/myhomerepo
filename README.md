# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。


## 拉取后更新技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令，命令将自动检测本机的 agent，先删除所有已安装的分发，再重新分发所以技能，因此，被删除的技能也会在分发过程被删除

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```


## 本地删除技能

先删除项目内的技能：

```shell
npx skills remove <skill name>
```

再删除本地已分发的安装：

```shell
npx skills remove <skill name> -g
```
