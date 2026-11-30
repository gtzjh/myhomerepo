# 如何保留计数列里可解释的文字？

工作簿首行为表头，数量中有文字 three 和缺失标记 N/A。先保留文本，再按已确认的含义修正。

```r
path <- tempfile(fileext = ".xlsx")
writexl::write_xlsx(data.frame(Code = c("01", "02", "03"),
                               Count = c("2", "three", "N/A")), path)
samples <- readxl::read_excel(path, col_names = c("id", "count"), skip = 1,
                              na = c("", "N/A"), col_types = c("text", "text"))
samples$count[samples$count %in% "three"] <- "3"
samples$count <- readr::parse_integer(samples$count)
print(samples)
stopifnot(identical(samples$id[1], "01"), identical(samples$count, c(2L, 3L, NA_integer_)))
```

结果有三行，编号保留前导零，数量依次为 2、3、缺失。
