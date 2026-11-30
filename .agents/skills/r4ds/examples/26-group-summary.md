# 各站测量值的中位数用了多少数据？

三次记录分属两个站点，两个测量列分别统计中位数和缺失数。

```r
library(dplyr)
obs <- tibble(site = c("A", "A", "B"), air = c(1, NA, 9), soil = c(2, 4, 8))
result <- obs |>
  group_by(site) |>
  summarize(
    across(where(is.numeric), list(
      med = \(x) median(x, na.rm = TRUE),
      missing = \(x) sum(is.na(x))
    ), .names = "{.fn}_{.col}"),
    records = n()
  )
print(result)
stopifnot(result$med_soil[1] == 3, result$missing_air[1] == 1, result$records[1] == 2)
```

预期结果：A 站两条记录，air 中位数 1、缺失 1 条，soil 中位数 3、缺失 0 条。B 站两列均有观测。
