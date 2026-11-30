# 比较各站有效读数

三站都有观测。只选至少有两条记录的站，求读数均值并按站排列；最低记录数包含读数缺失的记录。

```r
library(dplyr)
con <- DBI::dbConnect(duckdb::duckdb())
obs <- tibble(station = c("A", "A", "B", "C", "C"), value = c(4, NA, 10, 2, 6))
query <- copy_to(con, obs, "obs") |>
  group_by(station) |>
  summarise(n = n(), avg = mean(value, na.rm = TRUE)) |>
  filter(n >= 2) |>
  arrange(station)
show_query(query)
result <- collect(query)
print(result)
stopifnot(identical(result$station, c("A", "C")), all(result$n == 2), all(result$avg == 4))
DBI::dbDisconnect(con)
```

预期结果：HAVING 按记录数筛组。A 与 C 各有两行，均值均为 4；A 只有一个有效读数。
