# R 规则

- 新建或修改 R 代码，使用 `r-for-data-science` 技能，审阅R代码则不用
- 任何时候都优先使用 `renv` 创建和管理项目的 R 环境而不是用全局环境
- 任何时候都不用 `conda` 或任何第三方包管理器来管理并运行R
- 任何时候都优先使用 `glue` 来拼接字符串而不是 `paste0`
- 任何时候都优先使用 `logger` 来打印控制台信息而不是 `cat` 或 `message`
- 任何时候都优先使用 `tidyverse` 的写法而不是 `base-R`
- 任何时候都优先使用 `testthat` 来执行单元测试而不是自定义单元测试
- 任何时候都优先使用 `ggplot2` 来绘图而不是原生的绘图方式如 `graphics`、`grDevices`、`plot()` 等
