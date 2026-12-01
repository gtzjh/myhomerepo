# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。


## 拉取后更新技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令：

```shell
npx skills remove "$(pwd)/.agents/skills" -g -y &&
npx skills add ./.agents/skills -g --skill "*" -y
```

第一条命令按全局安装记录中的来源路径，卸载由本仓库 `.agents/skills/` 分发的技能；第二条命令自动检测本机的 agent，重新分发当前仍存在的技能。这样，仓库中已删除的技能也会从全局分发中清理，其他来源的技能不受影响。

`remove` 的来源路径必须与全局安装记录一致，因此这里使用绝对路径。若仓库曾移动位置，需将第一条命令中的路径改为安装记录中的原来源路径。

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
