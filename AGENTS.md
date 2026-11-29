# AGENTS

这是个人 Home Repo，用于从 `~/myhomerepo` 启动 agent 会话。共享规则位于 [.agents/rules/](.agents/rules/)，共享技能位于 [.agents/skills/](.agents/skills/)。下列链接均相对于本文件。共享格式化和静态检查配置位于本仓库根目录。进入项目工作前，先核对目标仓库与工作区，再阅读该项目适用的 `AGENTS.md`。

按当前步骤要执行的动作选择下方入口。混合任务进入下一步时再补读对应文件。同一 Agent 复用当前上下文中已有的规则，给子 Agent 传入其当前任务所需的入口。仓库中存在某种文件、用户提到某种语言或工具使用该语言实现，均不单独触发开发规则。


## 通用规则

- `.agents/rules/` 中适用于当前任务的规则优先于任何技能的指引。学术写作时，若 Nature Skills 或 Academic Research Skills 的写作要求与适用的 `.agents/rules/writing-*.md` 冲突，以后者为准。
- 不允许修改全局、工作项目仓库、本`myhomerepo`的 AGENTS 文档
- 对话文字默认使用简体中文
- 编写任务计划，需明确：
    - 新增、修改和删除的文件
    - 具体的验收项目和验收方式
- 用户向你提问而没有给出明确执行指令的时候，默认只分析并回答用户，不执行


## 工作区隔离

- Git 主工作区以 `git worktree list --porcelain` 的第一个 worktree 为准，当前 worktree 根目录以 `git rev-parse --show-toplevel` 为准
- 开新的branch，要为它创建独立worktree，新 worktree 放在主工作区根目录的 `.worktrees/`
- 确保主工作区根目录的 `.gitignore` 中有独立一行 `/.worktrees/`


## 版本控制

- 使用 git 进行版本控制
- Git commit 使用中文摘要和分点正文；每一点至少写明修改对象（文件、模块或函数）和具体变更。路径、标识符和库名保留原文。


## 临时目录

- 项目工作需要创建临时文件的，统一在项目根目录下设 `.tmp/` 目录，并创建以日期、时间和任务内容明明的子目录，统一按照 `<日期>-<时分秒>-<任务名称缩写>` 对子目录命名，如 `20261109-180907-DoSomeThing`
- 若没有指定项目工作目录或创建失败，则统一以本 `myhomerepo` 项目下的 `.tmp/` 目录作为临时目录
- `.tmp/` 目录下，根据每次任务的内容、时间来明明临时工作


## 开发与实验

- 用户填写的运行配置和参数，通过注释说明输入要求，不新增主动校验；保留类型转换、解析和底层调用自然产生的错误。
- 输入路径对应的文件内容，以及直接传入的待处理数据，必须检查后续处理所需的列、完整性和一致性；底层库已保证的检查无需重复。
- 只检查本次修改涉及的已有校验：配置和参数校验先询问用户是否删除，同意后可删除对应的专用测试；必要的数据校验及测试应保留或补充。
- 任何时候都优先使用 `utf-8` 编码而不是其他编码方式
- 任何时候都优先使用相对路径而不是绝对路径


## 代码开发

- 编写或修改 Python 代码时，读取 [Python 规则](.agents/rules/python.md)。
- 仅在编写或修改 R 代码时启用 [R 数据科学技能](.agents/skills/r-for-data-science/SKILL.md)，包括 R Markdown、Quarto 和 R 包中的 R 代码。

每次新增或修改 Python 或 R 文件后，负责修改的 Agent 应立即从仓库根目录主动检查本次改动的所有 Python 和 R 文件，无需等待暂存或提交。运行前，确保当前环境可调用 pre-commit 及对应钩子所需的工具，并已按项目配置准备好相关依赖。

```sh
pre-commit run --files path/to/file.py path/to/file.R
```

检查失败或工具自动改写文件后，核对并修正改动，从头重跑检查，全部通过后再运行动态测试。禁止跳过或抑制检查。提交时，已安装的钩子会自动复查暂存内容。


## 工程设计与 Agent 文档

- 设计模块接口、划分模块边界或改善可测试性时，使用 [codebase-design](.agents/skills/codebase-design/SKILL.md)。梳理领域术语、维护术语表或记录架构决策（ADR）时，使用 [domain-modeling](.agents/skills/domain-modeling/SKILL.md)。
- 用户要求通过追问检验方案或决策时，使用 [grilling](.agents/skills/grilling/SKILL.md)。
- 编写或修改技能、获准维护 `AGENTS.md` 或 `CLAUDE.md` 时，使用 [writing-for-agents](.agents/skills/writing-for-agents/SKILL.md)。
- [grill-me](.agents/skills/grill-me/SKILL.md) 用于方案访谈。[grill-with-docs](.agents/skills/grill-with-docs/SKILL.md) 在访谈中同步维护项目术语表和架构决策记录。
- [improve-codebase-architecture](.agents/skills/improve-codebase-architecture/SKILL.md) 用于扫描代码库并生成架构改进报告。[retro](.agents/skills/retro/SKILL.md) 用于复盘编码会话。


## 学术写作与同行评议

撰写或修改论文正文、补充材料和审稿回复时，先读取 [通用写作规则](.agents/rules/writing-general.md)。

- 规划整篇论文、拟定提纲或根据审稿意见制定修订方案时，使用 [academic-paper](.agents/skills/academic-paper/SKILL.md)。
- 根据材料起草正文或补充材料、重建论证时，使用 [nature-writing](.agents/skills/nature-writing/SKILL.md)。润色、翻译或精简已有段落时，使用 [nature-polishing](.agents/skills/nature-polishing/SKILL.md)。替换指定词语、统一术语等局部修改可直接按适用的写作规则处理。
- 撰写或修改给审稿人的回复时，以 [审稿回复规则](.agents/rules/writing-response.md)优先。涉及同步修改稿件时，再按具体修改进入相应写作入口。可使用 [academic-paper-reviewer](.agents/skills/academic-paper-reviewer/SKILL.md)。
- 编辑 LaTeX 稿件或 BibTeX 书目时，读取 [LaTeX 写作规范](.agents/rules/writing-latex.md)。将 LaTeX 导出为 Word 时，按该规范的导出要求使用 [tex2docx](.agents/skills/tex2docx/SKILL.md)。


## 文献检索、筛选与核验

- 围绕研究问题检索和综合文献、开展综述时，使用 [deep-research](.agents/skills/deep-research/SKILL.md)。只有用户给出独立触发词 `journal-filter` 或显式调用 `$journal-filter` 时，才在相应检索环节加载[期刊白名单](.agents/skills/journal-filter/SKILL.md)。
- 按综述方案确定纳排标准、筛选题录或全文、裁决筛选分歧或汇总 PRISMA 筛选计数时，使用 [sr-screener](.agents/skills/sr-screener/SKILL.md)。
- 核对已有文献条目的作者、DOI、卷页等字段时，使用 [nature-ref-verifier](.agents/skills/nature-ref-verifier/SKILL.md)。核对一篇文献能否支持某项论断时，查阅原文中对应的证据。
