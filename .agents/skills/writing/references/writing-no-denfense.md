# 防御性表达识别与修改

## 典型特征

1. 否定上下文没有提及的对象或观点，或与之划清界限。例：`X was outside the criteria.`、`X is not intended to represent Y.`、`X are not intrinsic types of Y.`

2. 先提出上下文没有设定的目标，再说做不到或没做。例：`This study does not examine X.`、`Comparison with X requires further data.`

3. 用途或范围声明，提前限定读者如何理解结果。例：`X is intended to inform Y.`、`X serves as guidance.`

4. 预先否认可控性或可操作性。例：`X is beyond the direct control of managers.`、`X is not a directly adjustable input.`

5. 用“X 做不到”代替“Y 能做到”，如 `X alone does not identify Z.` 应改为 `Y identifies Z.`；或在正面句后附加论证尾句说明某事物不够用，如 `..., illustrating why X alone may not reveal Z.`

6. 同一个否定句式在全文反复出现。

7. 局限声明出现在局限章节以外，或与局限章节内容重复。

8. 用否定形式重复已正面说过的规则。例：前文已写 `using only measured records`，后文又写 `Imputed values were never reused as measured records.`

9. 特征词（只用于定位候选句，出现不等于防御性表达）：`rather than`、`instead`、`whereas`、`but not`、`by themselves`、`alone`、`not intended to`、`does not examine`、`beyond the control`、`was outside`、`never`。

需要人工判断：同一概念上叠加限定语（如 `model-relative`、`relative potential`、`model-defined`），只列出位置提示用户判断，不自动修改。


## 防御性写作修改原则

- 最小化修改：优先删去整句或半句；只有删除会破坏语法或指代时，才改写为正面陈述。
- 删句后检查相邻句的指代（如 `these`、`this`）是否仍然成立。
- 修改英文时同步修改对应的中文注释；改写遵守 PNAS 写作规则（不引入新的连字符）。
