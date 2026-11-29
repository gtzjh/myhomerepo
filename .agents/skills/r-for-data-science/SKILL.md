---
name: r-for-data-science
description: 编写或修改 R 脚本、R Markdown、Quarto 或 R 包代码时使用。单独做审阅、规划、解释或执行时不启用。
---

# R 数据科学

- 新建或修改 R 代码，使用 `r-for-data-science` 技能，审阅R代码则不用
- 任何时候都优先使用 `renv` 创建和管理项目的 R 环境而不是用全局环境
- 任何时候都不用 `conda` 或任何第三方包管理器来管理并运行R
- 任何时候都优先使用 `glue` 来拼接字符串而不是 `paste0`
- 任何时候都优先使用 `logger` 来打印控制台信息而不是 `cat` 或 `message`
- 任何时候都优先使用 `tidyverse` 的写法而不是 `base-R`
- 任何时候都优先使用 `testthat` 来执行单元测试而不是自定义单元测试
- 任何时候都优先使用 `ggplot2` 来绘图而不是原生的绘图方式如 `graphics`、`grDevices`、`plot()` 等

开始实现 R 代码时启用本技能，并将其中的要求用于实现和验收。先遵守用户要求及仓库的 `AGENTS.md`、惯例和工具设置。改脚本、Rmd、Quarto、R 包或排查问题时，先查看相关源码和现有测试，再按主题选读《R for Data Science（第 2 版）》笔记。尽量保留现有行为，做够用的最小修改。

## 实现规则

- 使用简洁、能说明用途的名称和职责明确的函数。适合时用 tidyverse 处理数据。
- 将可配置值放在参数、模块常量或现有配置中。仅在用户要求时新增或依赖 CLI。
- 仓库惯例或任务确有需要时，使用项目已有工具、文档、示例、测试和 `NEWS.md`。
- 源码、测试和公开文档仍无法解释行为或版本差异时，再查看第三方源码，并说明所查版本及原因。

## 格式化与静态检查

项目决定启用哪些工具规则。对同一批文件选择一种格式化工具统一缩进、空格和换行。Air CLI 可直接检查 `.R` 文件，styler 也支持 R Markdown 和 Quarto。普通 Markdown 里的代码片段先提取再检查。[Air 配置](https://posit-dev.github.io/air/configuration.html) · [styler 文件支持](https://styler.r-lib.org/reference/style_file.html)

- **普通赋值**。采用 `<-` 的项目可用 Air 的 `assignment-style` 或 styler 处理常见的 `=` 赋值。Jarl `assignment` 或 lintr `assignment_linter` 可检查赋值方向，如 `1 -> x`。调用实参和形参默认值中的 `=` 各有语法用途。
- **命名**。采用 `snake_case` 的项目可用 lintr `object_name_linter` 检查本地对象和函数名的语法形式。数据列、文件和名称是否清楚需按项目约定另行判断。[lintr 命名规则](https://lintr.r-lib.org/reference/object_name_linter.html)
- **管道**。按项目惯例和最低 R 版本选择，项目未定时优先使用原生管道。原生管道从 R 4.1 起可用，Jarl 的一致性规则从 R 4.2 起适用。项目支持 R 4.1 以前版本时，标明管道改动的兼容性影响。换用管道前，核对 magrittr 占位符及求值语义。Jarl `pipe_consistency` 与 lintr `pipe_consistency_linter` 可查一致性，`undesirable_operator` 或 `undesirable_operator_linter` 可标记项目禁用的符号。[Jarl 管道规则](https://jarl.etiennebacher.com/rules/pipe_consistency) · [lintr 管道规则](https://lintr.r-lib.org/reference/pipe_consistency_linter.html)
- **包加载**。遵循项目的依赖声明方式。已声明的依赖在模块顶层用一次 `library(pkg)`，其他包用 `pkg::fun()`。按需保留项目允许的前置初始化，包加载留在函数外。Jarl `library_call` 或 lintr `library_call_linter` 可检查普通脚本中 `library()` 的位置。[lintr 包加载检查](https://lintr.r-lib.org/reference/library_call_linter.html)
- **禁用调用**。禁用 `require()` 加载包。按项目约定，用 Jarl `undesirable_function` 或 lintr `undesirable_function_linter` 标记它的直接调用，以及未经用户要求的 `commandArgs()`、仓库和用户均未要求更改工作目录时的 `setwd()`、可复用分析脚本中的 `install.packages()`。[lintr 禁用调用检查](https://lintr.r-lib.org/reference/undesirable_function_linter.html)
- **绝对路径**。lintr `absolute_path_linter` 可标记源码中部分机器专用路径字面量，例如盘符或用户目录。运行时拼接的路径和项目根目录要实际核对。[lintr 绝对路径检查](https://lintr.r-lib.org/reference/absolute_path_linter.html)
- **缺失值**。Jarl `equals_na` 或 lintr `equals_na_linter` 可提示 `x == NA`、`x != NA`、`x %in% NA` 等比较。数值向量中，`NaN %in% NA` 得到 `FALSE`，`is.na(NaN)` 得到 `TRUE`。改写前先确认是否把 `NaN` 计为缺失。[Jarl NA 比较检查](https://jarl.etiennebacher.com/rules/equals_na) · [lintr NA 比较检查](https://lintr.r-lib.org/reference/equals_na_linter.html)
- **逻辑运算**。Jarl `vector_logic` 与 lintr `vector_logic_linter` 可定位 `if (a & b)` 等模式。lintr 还能检查部分数据动词里误用的 `&&` 或 `||`。改写前核对向量长度、短路行为和缺失值语义。[Jarl 规则目录](https://jarl.etiennebacher.com/rules) · [lintr 逻辑运算检查](https://lintr.r-lib.org/reference/vector_logic_linter.html)

工具规则整理所用版本为 Air 0.13.0、Jarl 0.7.1、lintr 3.2.0 和 styler 1.10.3。实际覆盖范围以当前项目配置和工具版本为准。

## 按主题查阅

每个具体主题先选一份主要参考，跨主题时补充。优先读相关的 **Decision Rules**（决策规则）和 **Pitfalls**（常见陷阱），再看示例和检查项。按标题定位，多个小节适用时可通读短文件。

- 图表与地图见 [数据可视化](references/01-data-visualization.md)。图层、分组、统计和分面见 [图层](references/09-layers.md)。标签、主题、布局和导出见 [图表表达](references/11-communication.md)。
- 分布、共变与异常值见 [探索性数据分析](references/10-exploratory-data-analysis.md)。涉及缺失再读 [缺失值](references/18-missing-values.md)。
- dplyr、分组和汇总见 [数据转换](references/03-data-transformation.md)。整洁数据、宽长转换与列表列见 [数据整理](references/05-data-tidying.md)。嵌套与层级数据见 [层级数据](references/23-hierarchical-data.md)。
- 导入见 [文本数据](references/07-data-import.md)、[电子表格](references/20-spreadsheets.md)、[数据库](references/21-databases.md) 或 [Arrow](references/22-arrow.md)。
- 按数据类型查阅 [逻辑向量](references/12-logical-vectors.md)、[数值](references/13-numbers.md)、[字符串](references/14-strings.md)、[正则表达式](references/15-regular-expressions.md)、[因子](references/16-factors.md)、[日期时间](references/17-dates-and-times.md)、[缺失值](references/18-missing-values.md) 或 [连接](references/19-joins.md)。
- 程序组织见 [函数](references/25-functions.md)、[迭代与 map](references/26-iteration.md)、[Base R](references/27-a-field-guide-to-base-r.md) 或 [脚本、项目与可复现性](references/06-workflow-scripts-and-projects.md)。

## 验收与汇报

新增或修改 `.R` 文件后，先对本次改动的全部 `.R` 文件运行 Air 格式检查和 Jarl、lintr 静态检查，再做其他验收。即使一项失败，也跑完三项。修正后对更新的文件重跑三项，直至同一轮全部通过。

优先运行关联的现有脚本、针对性测试或包检查。项目惯例或任务需要时运行 `R CMD check`。跳过无关示例，无法验收时说明原因。

使用参考资料后，说明它支持了哪些决定、运行了哪些验收命令及其结果，并指出尚未核实的假设。
