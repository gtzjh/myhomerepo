# 保留没有站点说明的观测

观测中有 A、B 两站，登记表只含 A。为观测附上登记地区。

```r
library(dplyr)
con <- DBI::dbConnect(duckdb::duckdb())
obs <- copy_to(con, tibble(id = 1:2, station = c("A", "B")), "obs")
sites <- copy_to(con, tibble(station = "A", region = "west"), "sites")
query <- obs |> left_join(sites, join_by(station)) |> arrange(id)
show_query(query)
result <- collect(query)
print(result)
stopifnot(identical(result$region, c("west", NA_character_)))
DBI::dbDisconnect(con)
```

预期结果：LEFT JOIN 按 station 匹配，两个观测均保留。A 的地区是 west，B 的地区为缺失。
