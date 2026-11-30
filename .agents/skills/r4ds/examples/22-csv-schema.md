# 从 CSV 读取带前导零的 ISBN

输入有三行，首行缺少 ISBN。为该列指定字符串类型，并按记录号查看非空的两个标识符。

```r
library(arrow)
library(dplyr)

csv_file <- tempfile(fileext = ".csv")
writeLines(c("record,isbn", "1,", "2,00073", "3,00126"), csv_file)
items <- open_dataset(csv_file, format = "csv", col_types = schema(isbn = string()))
result <- items |> filter(record > 1) |> arrange(record) |> select(isbn) |> collect()
print(result)
stopifnot(identical(result$isbn, c("00073", "00126")))
```

结果列为字符型，两行依次为 00073 和 00126。
