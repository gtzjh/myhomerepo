# R 代码工具规则清单

这里记录从 `r-for-data-science` 技能迁出的规则，供 R 项目选用。配置和检查范围由项目决定。

## 排版和代码风格

| 规则 | 可用工具 | 适用范围 |
|---|---|---|
| 用 `<-` 做普通赋值 | Air 的 `assignment-style`、styler 的 token 格式化负责常见 `=` 赋值。Jarl `assignment` 或 lintr `assignment_linter` 检查赋值方向。 | `1 -> x` 可交给 linter 检查。函数实参和形参默认值中的 `=` 有各自的语法用途。 |
| 用 `snake_case` 写本地对象和函数标识符 | lintr `object_name_linter` | 检查语法中的命名模式。数据列名、文件名和名称能否说明用途各有自己的约定。 |
| 按项目约定使用管道 | lintr `pipe_consistency_linter` 或 Jarl `pipe_consistency`。项目明确禁用某个符号时可用 Jarl `undesirable_operator` 或 lintr `undesirable_operator_linter`。 | 原技能优先使用 R 原生管道，采用前以项目声明的最低 R 版本和惯例为准。原生管道始于 R 4.1，Jarl 的一致性规则从 R 4.2 起适用。遇到 magrittr 的特殊占位符或管道语义时，检查等价性后再改。 |

同一批 R 文件选 Air 或 styler 作为格式化工具。Air CLI 可直接检查 `.R`，styler 也能处理 R Markdown 和 Quarto。普通 Markdown 里的示例代码需要先提取再送入工具。缩进、空格和换行由项目选定的格式化工具统一。[Air 配置](https://posit-dev.github.io/air/configuration.html) · [styler 的文件支持](https://styler.r-lib.org/reference/style_file.html) · [lintr 的命名规则](https://lintr.r-lib.org/reference/object_name_linter.html) · [lintr 的管道规则](https://lintr.r-lib.org/reference/pipe_consistency_linter.html) · [Jarl 的管道规则](https://jarl.etiennebacher.com/rules/pipe_consistency)

## 静态检查

| 规则 | 可用工具 | 适用范围 |
|---|---|---|
| 在普通 R 脚本顶部集中写 `library()` | Jarl `library_call` 或 lintr `library_call_linter` | 项目可允许必要的初始化语句先行。依赖声明、重复加载、函数内附包和命名空间选择涉及执行行为，仍由技能说明。 |
| 标记项目禁止的指定调用 | Jarl `undesirable_function` 或 lintr `undesirable_function_linter` | 检查直接调用 `require()`。未经用户要求时检查 `commandArgs()`，仓库和用户均无工作目录变更要求时检查 `setwd()`，在可复用分析脚本中检查 `install.packages()`。 |
| 标记源码中硬编码的绝对路径字面量 | lintr `absolute_path_linter` | 识别部分盘符、用户目录和机器专用路径。运行时拼出的路径和项目根目录仍需实际运行确认。 |
| 检查 `x == NA`、`x != NA` 等直接比较 | Jarl `equals_na` 或 lintr `equals_na_linter` | 两个规则也会提示 `x %in% NA`。数值向量中，`%in% NA` 对 `NaN` 得到 `FALSE`，`is.na()` 得到 `TRUE`。应用修复前先确认是否应将 `NaN` 计作缺失。 |
| 检查逻辑运算符容易用错的写法 | Jarl `vector_logic` 或 lintr `vector_logic_linter` | 可定位 `if (a & b)` 等模式。lintr 还可检查部分数据动词中误用 `&&` 或 `\|\|` 的写法。条件长度、短路行为和缺失值的实际含义仍需判断。 |

[Jarl 规则目录](https://jarl.etiennebacher.com/rules) · [lintr 包加载检查](https://lintr.r-lib.org/reference/library_call_linter.html) · [lintr 禁用调用检查](https://lintr.r-lib.org/reference/undesirable_function_linter.html) · [lintr 绝对路径检查](https://lintr.r-lib.org/reference/absolute_path_linter.html) · [lintr NA 比较检查](https://lintr.r-lib.org/reference/equals_na_linter.html) · [lintr 逻辑运算检查](https://lintr.r-lib.org/reference/vector_logic_linter.html)

依据 Air 0.13.0、Jarl 0.7.1、lintr 3.2.0 和 styler 1.10.3 的本地检查或官方资料整理。
