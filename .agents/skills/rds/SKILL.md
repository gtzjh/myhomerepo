---
name: rds
description: 编写或修改 R 脚本或 R 包中的 R 代码时使用
disable-model-invocation: false
---

## 通用强制规则

- 在项目内优先用 `renv` 管理 R 依赖，以 R 或 Rscript 运行代码。排除 conda 及其他第三方环境管理器运行 R 的方式。
- 字符串插值只能用 `glue` 而不得使用 `paste0`
- 控制台的输入只用 `logger` 或者 `message`，不使用`cat` 和 `print`
- 按需用 `pkg::fun()`
- 禁用 `require()` 加载包
- 可配置值放在现有配置、形参或模块常量中，仅在用户要求时加入命令行接口及 `commandArgs()`
- 仅在仓库或用户要求时用 `setwd()`，可复用分析脚本将装包留给项目环境。
- 管道遵循项目惯例；未指定且最低 R 版本支持时优先用原生 `|>`（R 4.1 起）。改写 magrittr 管道前核对占位符与求值方式。
- 修改条件表达式时，核对向量长度、短路和缺失传播。数值数据中的 `NaN %in% NA` 为假，而 `is.na(NaN)` 为真，调整前确认数据所需的缺失定义。
- 数据处理优先用 `tidyverse` 的内置数据格式、内置数据结构、内置函数、默认写法等，而不是 `base-R` 的风格
- 引用其他 r 模块或文件时，使用 `source(file.path("xxx"))` 这样的写法
- 绘图优先用 `ggplot2` 而不是 `base-R`
- 数据框只能使用 `tibble` 而不能使用 `data.frame` 格式

- 使用 `source()` 调用外部 R 模块
- 确保所有的 `source()` 命令都在 R 模块的顶部，不能放在函数内部
- 允许被调用的函数的所有函数都被注入到全局环境中，不允许使用 `environment()` 或 `local` 命令
- 使用 `.function_name()` 来对私有函数命名

## 测试

- 使用 `testthat` 编写单元测试，测试文件放在 `tests/testthat/` 下，文件名以 `test-` 开头。测试函数以 `test_that()` 包裹，描述测试内容，使用 `expect_*()` 系列函数进行断言。

## 验收

对本次新增或修改的 R 文件，在配置了仓库钩子的项目根目录运行 `pre-commit run --files path/to/changed.R`，实际传入本次改动的全部 R 文件，核对 Air、Jarl、lintr 的结果，修正后对全部改动文件重查。静态检查通过后，从实际入口运行相关脚本、现有测试或包检查。汇报参考资料支持的选择、验证命令、结果和仍待核实的条件。
