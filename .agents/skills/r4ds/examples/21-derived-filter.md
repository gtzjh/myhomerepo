# 筛选超阈值的换算结果

输入 0.2、0.5 和 1.1 米，只返回严格高于 50 厘米的换算值。

```r
library(dplyr)
con <- DBI::dbConnect(duckdb::duckdb())
query <- copy_to(con, tibble(metres = c(0.2, 0.5, 1.1)), "levels") |>
  mutate(cm = metres * 100) |>
  filter(cm > 50) |>
  select(cm)
show_query(query)
result <- collect(query)
print(result)
stopifnot(isTRUE(all.equal(result$cm, 110)))
DBI::dbDisconnect(con)
```

预期结果：仅返回 110。检查 WHERE 使用的 cm 是内层查询产生的列。
