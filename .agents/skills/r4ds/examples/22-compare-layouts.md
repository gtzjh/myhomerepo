# 比较单文件 CSV 与年度 Parquet 的同一月度查询

输入含两个年份和两类材料，只统计 2022 年纸书月度借阅。先写出两种布局，然后比较查询结果与包含执行在内的耗时。

```r
library(arrow)
library(dplyr)

csv_file <- tempfile(fileext = ".csv")
writeLines(c("year,month,kind,loans", "2021,1,book,9", "2022,1,book,3",
             "2022,1,book,4", "2022,1,ebook,8", "2022,2,book,5"), csv_file)
csv <- open_dataset(csv_file, format = "csv")
path <- tempfile()
csv |> group_by(year) |> write_dataset(path, format = "parquet")
parquet <- open_dataset(path)

monthly <- function(source) {
  source |>
    filter(year == 2022, kind == "book") |>
    group_by(month) |>
    summarise(total = sum(loans)) |>
    arrange(month)
}
print(monthly(parquet))
print(system.time(csv_result <- collect(monthly(csv))))
print(system.time(parquet_result <- collect(monthly(parquet))))
stopifnot(isTRUE(all.equal(csv_result, parquet_result)))
print(parquet_result)
```

应看到惰性查询说明和两次计时，两种布局都得到一月 7、二月 5。此小样本适合核对口径，运行时间不足以推断大数据的加速比。
