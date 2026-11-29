# AGENTS

这是个人 Home Repo，用于从 `~/myhomerepo` 启动 agent 会话。共享技能位于 [skills/](skills/)，按任务读取对应的 `SKILL.md`。共享提示词位于 [prompts/](prompts/)。共享格式化和静态检查配置位于本仓库根目录。进入项目工作前，先核对目标仓库与工作区，再阅读该项目适用的 `AGENTS.md`。


## 通用规则

- 不允许修改全局、工作项目仓库、本`myhomerepo`的 AGENTS 文档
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
- 开新的branch，要为它创建独立worktree，新 worktree 放在主工作区根目录的 `.worktrees/`
- 确保主工作区根目录的 `.gitignore` 中有独立一行 `/.worktrees/`

## 临时目录

- 项目工作需要创建临时文件的，统一在项目根目录下设 `.tmp/` 目录，并创建以日期、时间和任务内容明明的子目录，统一按照 `<日期>-<时分秒>-<任务名称缩写>` 对子目录命名，如 `20261109-180907-DoSomeThing`
- 若没有指定项目工作目录或创建失败，则统一以本 `myhomerepo` 项目下的 `.tmp/` 目录作为临时目录
- `.tmp/` 目录下，根据每次任务的内容、时间来明明临时工作


## 版本控制

- 使用 git 进行版本控制
- Git commit 使用中文摘要和分点正文；每一点至少写明修改对象（文件、模块或函数）和具体变更。路径、标识符和库名保留原文。


## 开发与实验

- 用户填写的运行配置和参数，通过注释说明输入要求，不新增主动校验；保留类型转换、解析和底层调用自然产生的错误。
- 输入路径对应的文件内容，以及直接传入的待处理数据，必须检查后续处理所需的列、完整性和一致性；底层库已保证的检查无需重复。
- 只检查本次修改涉及的已有校验：配置和参数校验先询问用户是否删除，同意后可删除对应的专用测试；必要的数据校验及测试应保留或补充。
- 任何时候都优先使用 `utf-8` 编码而不是其他编码方式
- 任何时候都优先使用相对路径而不是绝对路径


## 代码开发

涉及 Python 或 R 代码开发时，按任务加载以下技能。

- [Python 规则](rules/python.md)
- [R 规则](rules/R.md)


每次新增或修改 Python 或 R 文件后，负责修改的 Agent 应立即从仓库根目录主动检查本次改动的所有 Python 和 R 文件，无需等待暂存或提交。运行前，确保当前环境可调用 pre-commit 及对应钩子所需的工具，并已按项目配置准备好相关依赖。

```sh
pre-commit run --files path/to/file.py path/to/file.R
```

检查失败或工具自动改写文件后，核对并修正改动，从头重跑检查，全部通过后再运行动态测试。禁止跳过或抑制检查。提交时，已安装的钩子会自动复查暂存内容。


## 学术写作

涉及学术文章 正文、补充材料和审稿人回复写作时，必须加载以下规则：

- rules/academic-writing.md

按需加载以下技能：

- skills/nature-shared
- skills/nature-writing
- skills/nature-polishing

需要查询文献时，加载以下技能：

- skills/journal-filter
- skills/nature-shared
- skills/nature-ref-verifier


## 论文格式处理

加载 `skills/tex2docx` 可用于执行从 latex 到 docx 的格式转换

- 没有用户明确要求，默认不编译。
- 所有转换：调用 @tex2docx；letter 纸张；左右页边距 3.18cm，上下 2.54cm；`pnas.csl` 引文样式；各级标题不加 x.x.x 序号。
- `main.tex`、`si.tex`：`pnas.docx` 模板，Arial，10pt；`si.tex` 不加行号。
- `response_reviewer1/2/3.tex`：`response.docx` 模板。


## 文献阅读

加载 `prompts/literature-interpretation.md`