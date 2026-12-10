# myhomerepo

## 技能管理

### 拉取后更新技能

拉取最新改动后，在普通终端中从仓库根目录运行以下命令更新所有分发

```shell
npx skills add ./.agents/skills -g --skill "*" -y
```

将自动更新所有同名技能，如已分发的技能包含本项目中已被删除或改名的技能，则会被跳过并保留

### 删除技能

```shell
npx skills remove <skill name>      # 删除本项目中的技能
npx skills remove <skill name> -g   # 全局删除已分发的技能（如`~/.agents/skills`、`.claude/skills`等）
```

## 使用建议

*需要手动触发的技能*

| 使用场景 | 手动触发的技能 |
| --- | --- |
| 开展文献调研、核查来源并综合证据 | `$deep-research` |
| 将 ARS 文献检索限定在预设期刊名单内 | `$journal-filter` |
| 解读单篇论文并获取中文阅读笔记 | `$read-paper` |
| 需求还不清楚，先梳理目标并整理成可复制的提示词 | `$i-am-not-sure` |
| 需求已明确，需要列出文件改动和验收标准，形成实施计划 | `$writing-plan` |
| 初始化或更新项目共享配置 | `$project-manager` |
| 审视代码架构，找出值得重构的模块 | `$improve-codebase-architecture` |
| 复盘一次编程会话，找出可改进的项目规则或开发工具 | `$retro` |
| 按个人规则起草或修改学术论文、撰写审稿回复 | `$writing` |
| 去掉文本中的 AI 套话，保留原意 | `$unslop` |
| 把 LaTeX 文稿转换为可编辑的 Word 文档 | `$tex2docx` |

`$grilling` 和 `$worktree` 可自动触发。前者适合通过追问检验方案，后者适合为任务创建独立工作区。
