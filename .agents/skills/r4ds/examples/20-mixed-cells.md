# 如何保留同一列里各格的原始类型？

readxl 自带的 clippy 工作簿逐行存放属性。第二列依属性而变，有文本、日期时间和重量。

```r
path <- readxl::readxl_example("clippy.xlsx")
x <- readxl::read_excel(path, col_types = c("text", "list"))
kinds <- vapply(x$value, function(value) class(value)[1], character(1))
print(kinds)
stopifnot(identical(kinds, c("character", "character", "POSIXct", "numeric")))
```

输出的四格类型依次为字符、字符、日期时间、数值，后续可按属性分别处理。
