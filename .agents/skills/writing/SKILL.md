---
name: writing
description: 按用户个人规则起草、重写、润色和翻译学术论文，撰写审稿回复，并编辑论文 LaTeX。仅在用户显式调用 writing 时使用。
disable-model-invocation: true
---

# 流程

加载 [通用写作规则](references/writing-general.md) 和 `references/writing-no-denfense.md`，明确用户写作目标和写作规范

分配写作subagent，向其明确写作任务，为其加载 `$nature-writing` 技能以及 `references/writing-no-denfense.md`，让它返回初稿

如果写作任务是属于审稿人回复，则还需要其加载 `references/writing-response.md`

分配一个新的润色subagent，让它调用 `$nature-polishing` 技能以及 `references/writing-no-denfense.md`，对写作subagent输出的初稿内容进行润色，让它返回润色结果

分派一个新的审核subagent，为其加载 `references/writing-no-denfense.md`，让他对写作结果进行审查，返回审查意见，交由原写作agent修改，然后再回到原润色subagent，最后再重新由审核subagent进行审查，直到内容符合要求

分配一个新的审核subagent，对写作结果进行审查，返回审查意见。如果通过则结束或进行下一步，如不通过则返回原写作subagent进行修改，并重新再走一遍润色、防御性写作审核的流程，再回来重新审查

如需写入 `latex` 文件，则新分配一个 latex subagent，加载 `references/writing-latex.md`，让它对结果进行写入
