# 核对分段端点

浓度为 4、5、6 和缺失，分为低、高两档。阈值 5 归入低档。

```r
library(dplyr)
con <- DBI::dbConnect(duckdb::duckdb())
obs <- tibble(id = 1:4, reading = c(4, 5, 6, NA))
query <- copy_to(con, obs, "obs") |>
  mutate(band = cut(reading, breaks = c(-Inf, 5, Inf), labels = c("low", "high"))) |>
  arrange(id)
show_query(query)
result <- collect(query)
print(result)
stopifnot(identical(as.character(result$band), c("low", "low", "high", NA_character_)))
DBI::dbDisconnect(con)
```

预期结果：生成的 CASE 按右闭端点分档，依次为 low、low、high、缺失。
