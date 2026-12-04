# myhomerepo

共享技能位于 [.agents/skills/](.agents/skills/)。

## 技能管理

### 拉取后更新技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令更新所有分发

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```

将自动更新所有同名技能，如已分发的技能包含本项目中已被删除或改名的技能，则会被跳过并保留

### 删除技能

```shell
npx skills remove <skill name>     # 删除本项目中的技能
npx skills remove <skill name> -g  # 全局删除已分发的技能（如`~/.agents/skills`、`.claude/skills`等）
```

## 使用建议

*需要手动触发的技能*

- 想要对一个领域开展文献调研：`/deep-research`

- 不知道自己想要什么，或者执行之前担心有考虑不周的地方：`/grilling`

- 像专家一样提问：`/i-am-not-sure`（`/grilling`的增强版）

- 初始化或者更新一个项目：`/project-manager`

- 怕把主工作区弄脏：`/worktree`

- 去除 AI 废话：`/unslop`
