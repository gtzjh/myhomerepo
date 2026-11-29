# AGENTS

这是个人 Home Repo，用于从 `~/myhomerepo` 启动 agent 会话。共享技能位于 `.agents/skills/`。共享格式化和静态检查配置位于本仓库根目录。进入项目工作前，先核对目标仓库与工作区，再阅读该项目适用的 `AGENTS.md`。

## 通用规则

- 不允许修改项目仓库的 AGENTS 文档
- 对话文字默认使用简体中文
- 主动向用户提问未明确说明的事项，已知且相互独立的问题一次提出，有依赖的问题按顺序提问。
- 编写任务计划，需明确：
    - 新增、修改和删除的文件
    - 具体的验收项目和验收方式
- 用户向你提问而没有给出明确执行指令的时候，默认只分析并回答用户，不执行
- 用户明确要求执行和独立验收时，分别交给不同 subagent；主 agent 负责分工、整合和汇报
- 执行任务前必须核实规则、记忆和既往约定适用的工作区；不得将其他项目的目录结构、流程或产物要求套用到当前项目。


## 工作区隔离

- Git 主工作区以 `git worktree list --porcelain` 的第一个 worktree 为准，当前 worktree 根目录以 `git rev-parse --show-toplevel` 为准
- 开新的branch，要为它创建独立worktree，新 worktree 放在主工作区根目录的 `.worktree/`
- 确保主工作区根目录的 `.gitignore` 中有独立一行 `/.worktree/`


## 提交

- Git commit 使用中文摘要和分点正文；每一点至少写明修改对象（文件、模块或函数）和具体变更。路径、标识符和库名保留原文。


## 开发与实验

- 用户填写的运行配置和参数，通过注释说明输入要求，不新增主动校验；保留类型转换、解析和底层调用自然产生的错误。
- 输入路径对应的文件内容，以及直接传入的待处理数据，必须检查后续处理所需的列、完整性和一致性；底层库已保证的检查无需重复。
- 只检查本次修改涉及的已有校验：配置和参数校验先询问用户是否删除，同意后可删除对应的专用测试；必要的数据校验及测试应保留或补充。
- 任何时候都优先使用 `utf-8` 编码而不是其他编码方式
- 任何时候都优先使用相对路径而不是绝对路径

## 语言规则

涉及 Python 或 R 时，按任务读取对应文档。

- [Python 规则](docs/python-rules.md)
- [R 规则](docs/r-rules.md)

## Other Repos

以下本地路径相对于本仓库根目录。

- AR2（城市绿地风险与管理论文）: `../workspace/AR2`。缺失时从 `git@github.com:gtzjh/AR2.git` 克隆。
- mapping（花粉空间建模与制图）: `../workspace/mapping`。缺失时从 `git@github.com:gtzjh/mapping.git` 克隆。处理论文时另读 `article/AGENTS.md`。
- lutest（农户调查与损失回归）: `../workspace/lutest`。仅本地，运行实验前先读项目规则。
- 湿地生物多样性分析（监测数据处理与报告）: `../Nutstore Files/我的坚果云/项目/2026-2027湿地监测/生物多样性分析`。仅本地。
- 城市生态 AI 观点论文（观点稿与投稿材料）: `../Nutstore Files/我的坚果云/城市生态AI观点论文`。仅本地。
- UV（公园昼夜活力研究）: `../workspace/UV`。缺失时从 `git@github.com:gtzjh/UV.git` 克隆。
- DIDClimate（城市气候适应与绿色用地课程研究）: `../workspace/DIDClimate`。缺失时从 `git@github.com:gtzjh/DIDClimate.git` 克隆。
- New project 2（空 Git 仓库）: `../Documents/ChatGPT/New project 2`。仅本地。
