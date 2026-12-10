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
- 绘图优先用 `ggplot2` 而不是 `base-R`
- 数据框只能使用 `tibble` 而不能使用 `data.frame` 格式
- 拼接原子向量使用 `vctrs::vec_c(..., .ptype = ...)` 显式指定类型，不使用 `c()`；空向量、预分配和索引序列可使用 `integer()`、`double()`、`character()`、`logical()`、`seq_len()`、`seq_along()` 等基础函数。
- 普通列表使用 `list()`；需要动态收集参数、展开列表或动态命名时使用 `rlang::list2()`；需要约束列表元素类型时使用 `vctrs::list_of(..., .ptype = ...)`。
- `rlang` 按需用于 tidy evaluation、表达式操作和结构化错误处理，不作为常规原子向量构造工具。
- 对 `data.frame`、`tibble` 和普通列表按名称读写时，使用完整名称精确匹配，禁止用 `x$name` 直接取值或用 `x$name <- value` 赋值。
  - 提取单列用 `dplyr::pull(tbl, "column")`，列名存于字符串变量时用 `dplyr::pull(tbl, !!col_name)`。按字符向量选列用 `dplyr::select(tbl, tidyselect::all_of(cols))`，新增或修改列用 `dplyr::mutate()`。
  - 在 `filter()`、`mutate()` 等函数的数据掩码中，固定列名可用 `.data$column`，列名存于字符串变量时用 `.data[[col_name]]`。
  - 读取列表元素时，缺项应报错就用 `purrr::chuck(x, "field")`，缺项或值为 `NULL` 时需要默认值就用 `purrr::pluck(x, "field", .default = fallback)`。新增或替换顶层元素用 `x <- purrr::list_assign(x, field = value)`，删除元素用 `x <- purrr::list_assign(x, field = rlang::zap())`。

- 引用其他 R 模块或文件时，使用 `source(file.path("xxx"))` 这样的写法
- 确保所有的 `source()` 命令都在 R 模块的顶部，不能放在函数内部
- 允许被调用的函数的所有函数都被注入到全局环境中，不允许使用 `environment()` 或 `local` 命令
- 使用 `.function_name()` 来对私有函数命名

## 测试

- 使用 `testthat` 编写单元测试，测试文件放在 `tests/testthat/` 下，文件名以 `test-` 开头。测试函数以 `test_that()` 包裹，描述测试内容，使用 `expect_*()` 系列函数进行断言。

## 验收

对本次新增或修改的 R 文件，在配置了仓库钩子的项目根目录运行 `pre-commit run --files path/to/changed.R`，实际传入本次改动的全部 R 文件，核对 Air、Jarl、lintr 的结果，修正后对全部改动文件重查。静态检查通过后，从实际入口运行相关脚本、现有测试或包检查。汇报参考资料支持的选择、验证命令、结果和仍待核实的条件。
