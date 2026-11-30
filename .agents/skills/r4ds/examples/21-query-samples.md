# 查指定批次的合格样本

输入有两个批次，每条样本有编号及检测值。要取得 B 批次中数值至少为 7 的样本编号。

```r
con <- DBI::dbConnect(duckdb::duckdb())
samples <- tibble::tibble(id = 1:4, batch = c("B", "A", "B", "B"), reading = c(7, 9, 6, 8))
DBI::dbWriteTable(con, "samples", samples)
print(DBI::dbListTables(con))
result <- DBI::dbGetQuery(con, "SELECT id FROM samples WHERE batch = 'B' AND reading >= 7 ORDER BY id")
print(result)
stopifnot(identical(result$id, c(1L, 4L)))
DBI::dbDisconnect(con)
```

预期结果：可见表为 samples，查询只返回 id 列，依次为 1、4。
