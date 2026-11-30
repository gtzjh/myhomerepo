# 计算同站相邻读数差

输入按乱序混排的观测。每站时刻唯一，求本站读数减上一时刻读数，保留每条观测。

```r
library(dplyr)
con <- DBI::dbConnect(duckdb::duckdb())
obs <- tibble(station = c("A", "B", "A", "B"), hour = c(2, 1, 1, 2), value = c(8, 5, 3, 4))
query <- copy_to(con, obs, "obs") |>
  group_by(station) |>
  arrange(hour) |>
  mutate(delta = value - lag(value)) |>
  ungroup() |>
  arrange(station, hour)
show_query(query)
result <- collect(query)
print(result)
stopifnot(identical(result$delta, c(NA_real_, 5, NA_real_, -1)))
DBI::dbDisconnect(con)
```

预期结果：窗口按 station 分区、按 hour 排序。A 的差值为缺失、5，B 为缺失、−1；各站首条缺少前值。
