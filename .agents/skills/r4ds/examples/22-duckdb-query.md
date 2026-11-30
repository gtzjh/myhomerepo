# 从 DuckDB 查询磁盘上的 Arrow 数据集

输入含纸书与电子书，2022 年纸书有一条借阅数缺失，2020 年纸书的借阅数全部缺失。按年统计纸书借阅总数，观察 SUM 对这两种情况的处理。

```r
library(arrow)
library(dplyr)
library(dbplyr, warn.conflicts = FALSE)
library(duckdb)

path <- tempfile()
tibble(year = c(2021L, 2022L, 2022L, 2022L, 2020L),
       kind = c("book", "book", "book", "ebook", "book"),
       loans = c(3L, 5L, NA_integer_, 8L, NA_integer_)) |>
  write_dataset(path, format = "parquet")
query <- open_dataset(path) |>
  to_duckdb() |>
  filter(kind == "book") |>
  group_by(year) |>
  summarise(total = sum(loans, na.rm = TRUE)) |>
  arrange(desc(year))
show_query(query)
print(collect(query))
```

应看到含筛选、分组和降序排序的 SQL，返回 2022 年 5 次、2021 年 3 次，2020 年为 NA。
