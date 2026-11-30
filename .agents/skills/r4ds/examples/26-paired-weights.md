# 如何用每个指标自己的权重求均值？

数值与权重分别在以 val、wt 结尾的列。下划线前面的名称标识指标。

```r
library(dplyr)
library(tidyr)
samples <- tibble(air_val = c(2, 8), air_wt = c(1, 3), soil_val = c(4, 8), soil_wt = c(3, 1))
result <- samples |>
  pivot_longer(everything(), names_to = c("metric", ".value"), names_sep = "_") |>
  summarize(estimate = weighted.mean(val, wt), .by = metric)
print(result)
stopifnot(result$estimate[result$metric == "air"] == 6.5, result$estimate[result$metric == "soil"] == 5)
```

预期结果：两组各用自己的两项权重。air 为 6.5，soil 为 5。
