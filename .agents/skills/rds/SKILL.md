---
name: rds
description: 编写或修改 R 脚本或 R 包中的 R 代码时使用
---

## 通用强制规则

- 在项目内优先用 `renv` 管理 R 依赖，以 R 或 Rscript 运行代码。排除 conda 及其他第三方环境管理器运行 R 的方式。
- 字符串插值用 `glue` 而不使用 `paste0`
- 控制台日志用 `logger` 而不适用 `message`、`cat` 和 `print`
- 数据处理优先用 `tidyverse` 而不是 `base-R`
- 绘图优先用 `ggplot2` 而不是 `base-R`
- 沿用项目的依赖声明、目录和调用方式。按需用 `pkg::fun()`，禁用 `require()` 加载包。可配置值放在现有配置、形参或模块常量中，仅在用户要求时加入命令行接口及 `commandArgs()`。仅在仓库或用户要求时用 `setwd()`，可复用分析脚本将装包留给项目环境。
- 管道遵循项目惯例；未指定且最低 R 版本支持时优先用原生 `|>`（R 4.1 起）。改写 magrittr 管道前核对占位符与求值方式。
- 修改条件表达式时，核对向量长度、短路和缺失传播。数值数据中的 `NaN %in% NA` 为假，而 `is.na(NaN)` 为真，调整前确认数据所需的缺失定义。

## 测试

- 使用 `testthat` 编写单元测试，测试文件放在 `tests/testthat/` 下，文件名以 `test-` 开头。测试函数以 `test_that()` 包裹，描述测试内容，使用 `expect_*()` 系列函数进行断言。

## 验收

对本次新增或修改的 R 文件，在配置了仓库钩子的项目根目录运行 `pre-commit run --files path/to/changed.R`，实际传入本次改动的全部 R 文件，核对 Air、Jarl、lintr 的结果，修正后对全部改动文件重查。静态检查通过后，从实际入口运行相关脚本、现有测试或包检查。汇报参考资料支持的选择、验证命令、结果和仍待核实的条件。


## 调用对应的R包，按照以下规则触发对应的skill

- `$r-stats`：`stats` 的建模、检验、时序分析，以及 `sandwich`、`lmtest`、`car`、`broom`。
- `$plm`：使用 `plm`、`lme4`、`estimatr` 进行面板建模、混合效应建模或稳健估计。
- `$ggplot2`：使用 `ggplot2`、`patchwork`、`ggrepel`、`ggdist` 绘图。
- `$sf-terra`：使用 `sf`、`terra` 处理空间数据。

可同时启用多项技能。包仅被默认加载或作为间接依赖时不触发。项目规则优先，不直接照搬 DAAF 的环境、目录和流程配置。

涉及数据处理代码测试时，调用 `$synthetic-data-workflow` skill，以构建或检查开发、测试用合成数据

