# 学术写作规则

## 学术论文写作

- 数据来源、覆盖范围、研究参数、样本量和结果均须有依据。区分已选定的方案、已实现的方法和已完成的研究操作。尚未执行或核实的事项记在相应小节的写作注释中，保留各项待补事实。
- 自述研究操作时使用第一人称“我们”，已完成的操作按完成事实表述。主语清楚时自然承接。客观事实、方法原理、指标定义和既定协议使用一般陈述，介绍他人工作时保留实际主体。
- 用准确、具体的语言定义概念、说明方法和解释结果。避免用比喻或类比代替说明，也避免为已有方法、结果或常见现象另造名称。
- 核对专有名词和固定表达的规范含义及拼写，同一概念在正文、图表和补充材料中统一命名。正文不用破折号，不自行用连字符拼接词语或修饰语，专有名词和固定术语沿用规范拼写。
- 用自然语言说明方法及其作用。删去没有科学信息的代码表述和工程实现细节，保留影响研究解释的数据来源、参数、阈值、抽样条件及正式的数据集、模型和软件名称。
- 修改前阅读稿件整体及相应位置的写作注释。修改后核对正文、图表和补充材料的交叉引用，确保所指内容确实存在，并检查文献引用能否对应到书目条目。


## 审稿回复规则

1. 保留礼貌性的感谢开头（如“Thank you for your comment/suggestion”）。
2. 不复述审稿人评论，直接进入实质性回应；删除“我们同意……（复述审稿人观点）”及“Following the editor's and reviewers' comments, we...”等过渡性复述句。
3. 以第二人称回复，如“感谢您的意见……”，不用“感谢审稿人/编辑的意见……”。
4. 引用正文或补充材料的具体内容时，用 `\textbf{...}` 加粗内容标识及位置，如 `\textbf{SI Text S4}`、`\textbf{Figure 1}`、`\textbf{p. X, lines xxx-xxx}`。


## 防御性表达识别与修改

审阅或修改英文正文、补充材料、图注和表注时适用。

需要修改的特征：

1. 否定上下文没有提及的对象或观点，或与之划清界限。例：`X was outside the criteria.`、`X is not intended to represent Y.`、`X are not intrinsic types of Y.`
2. 先提出上下文没有设定的目标，再说做不到或没做。例：`This study does not examine X.`、`Comparison with X requires further data.`
3. 用途或范围声明，提前限定读者如何理解结果。例：`X is intended to inform Y.`、`X serves as guidance.`
4. 预先否认可控性或可操作性。例：`X is beyond the direct control of managers.`、`X is not a directly adjustable input.`
5. 用“X 做不到”代替“Y 能做到”，如 `X alone does not identify Z.` 应改为 `Y identifies Z.`；或在正面句后附加论证尾句说明某事物不够用，如 `..., illustrating why X alone may not reveal Z.`
6. 同一个否定句式在全文反复出现。
7. 局限声明出现在局限章节以外，或与局限章节内容重复。
8. 用否定形式重复已正面说过的规则。例：前文已写 `using only measured records`，后文又写 `Imputed values were never reused as measured records.`

需要人工判断：同一概念上叠加限定语（如 `model-relative`、`relative potential`、`model-defined`），只列出位置提示用户判断，不自动修改。

识别线索：

- 没有上下文铺垫、却能在审稿意见中找到对应问题的否定或划界句，多半是为回应审稿人加入的，应优先检查。
- 检索词（只用于定位候选句，出现不等于防御性表达）：`rather than`、`instead`、`whereas`、`but not`、`by themselves`、`alone`、`not intended to`、`does not examine`、`beyond the control`、`was outside`、`never`。

修改原则：

- 最小化修改：优先删去整句或半句；只有删除会破坏语法或指代时，才改写为正面陈述。
- 删句后检查相邻句的指代（如 `these`、`this`）是否仍然成立。
- 修改英文时同步修改对应的中文注释；改写遵守 PNAS 写作规则（不引入新的连字符）。
