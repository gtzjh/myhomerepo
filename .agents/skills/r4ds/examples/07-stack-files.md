# 按月合并读数并保留来源

两份 CSV 具有同一表头，均未记录月份。示例在 R 会话临时目录内准备两个月份文件，再从文件名恢复记录出处。

```r
library(readr)
library(dplyr)

folder <- tempfile()
dir.create(folder)
write_lines(c("site,n", "A,2", "B,3"), file.path(folder, "01-count.csv"))
write_lines(c("site,n", "A,5"), file.path(folder, "02-count.csv"))
paths <- list.files(folder, pattern = "-count\\.csv$", full.names = TRUE)
counts <- read_csv(paths, id = "source", show_col_types = FALSE) |>
  mutate(source = basename(source))
print(counts)
```

预期得到三行。前两行分别为 A 的 2 和 B 的 3，来源均为 01-count.csv；最后一行为 A 的 5，来自 02-count.csv。
