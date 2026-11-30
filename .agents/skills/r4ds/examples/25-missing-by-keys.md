# 如何分别统计每个站点每个班次的缺测数？

同一站点同一班次可能重复测量，将两个字段共同用于分组，每个实际出现的组合得到一行。

```r
library(dplyr)

count_absent <- function(data, keys, reading) {
  data |>
    group_by(pick({{ keys }})) |>
    summarize(absent = sum(is.na({{ reading }})), .groups = "drop")
}

samples <- tibble(
  site = c("A", "A", "A", "B"),
  shift = c(1, 1, 2, 1),
  value = c(NA, NA, 8, 3)
)
count_absent(samples, c(site, shift), value)
```

预期 A 的 1 班缺 2 次、2 班缺 0 次，B 的 1 班缺 0 次。B 的 2 班在输入中没有记录，结果也没有这一行。
