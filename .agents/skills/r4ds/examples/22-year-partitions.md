# 按年分区后检查目录以及恢复的年份

输入三条记录，分属两年。将不同年份写到各自的目录，再从根目录读取。

```r
library(arrow)
library(dplyr)

path <- tempfile()
items <- tibble(year = c(2021L, 2022L, 2022L), loans = c(2L, 3L, 5L))
items |> group_by(year) |> write_dataset(path, format = "parquet")
files <- list.files(path, recursive = TRUE)
print(data.frame(file = files, bytes = file.size(file.path(path, files))))
print(open_dataset(path) |> filter(year == 2022L) |> arrange(loans) |> collect())
```

应各有一个文件位于 year=2021 和 year=2022 目录。查询返回年份均为 2022 的两行，loans 为 3、5。字节数随写入器版本而异。
