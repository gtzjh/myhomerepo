---
name: i-am-not-sure
description: "明确用户目的，引导用户用更加精确、专业的方式重新表述问题或需求"
disable-model-invocation: true
---

## 工作流程

以下的步骤需要按照顺序执行：

1. 主agent调用 `$grilling` skill 反复打磨明确用户的核心目标

2. 将步骤 1 中的结果交给一个清空了上下文的新的 subagent，让它用 `$reframe` skill 进行打磨，用更加精确、专业的方式对用户的需求重新表述，并输出调整过后的表述

3. 将步骤 2 中的结果交给一个清空了上下文的新的 subagent，让它调用 `$sharpen` skill 输出一个更加精确、专业的提示词

4. 将步骤 3 中的结果交给一个清空了上下文的新的 subagent，让它调用 `$unslop` skill 对提示词重新整理，给用户输出最终的提示词，输出一个**可复制的markdown版本**

**然后就暂停不要执行**
