# 总数据放不进内存时，如何分批入库？

两个年度 CSV 模拟独立批次，显式用逐文件追加演示也能用于 Excel 等来源的流程。需要 DBI、duckdb、purrr 与 readr。

```r
library(DBI)
library(purrr)
folder <- tempfile()
dir.create(folder)
paths <- file.path(folder, c("2023.csv", "2024.csv"))
writeLines(c("value", "3", "4"), paths[1])
writeLines(c("value", "7"), paths[2])
read_batch <- function(path) {
  rows <- readr::read_csv(path, col_types = "d")
  rows$year <- readr::parse_number(basename(path))
  rows
}
con <- dbConnect(duckdb::duckdb())
dbCreateTable(con, "measure", read_batch(paths[1]))
walk(paths, \(p) dbAppendTable(con, "measure", read_batch(p)))
counts <- dbGetQuery(con, "SELECT year, count(*) AS n FROM measure GROUP BY year ORDER BY year")
dbDisconnect(con, shutdown = TRUE)
print(counts)
stopifnot(all(counts$n == c(2, 1)), all(counts$year == c(2023, 2024)))
```

预期结果：空表按模板推断字段，每批只追加一次，2023 年两行、2024 年一行。
