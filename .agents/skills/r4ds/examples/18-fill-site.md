# 如何恢复手工省写的样点名？

输入按原表顺序排列。每批独立登记，样点栏留空表示沿用上一行；读数栏留空表示没有读数。

```r
library(dplyr)
library(tidyr)

visits <- tibble(
  batch = c(1, 1, 2, 2),
  site = c("A", NA, NA, "B"),
  reading = c(5, NA, 4, 6)
)

visits |>
  group_by(batch) |>
  fill(site) |>
  ungroup()
```

预期样点依次为 A、A、缺失、B。第二批开头没有可沿用的样点，第二行读数仍为缺失。
