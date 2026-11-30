# 如何只读取说明文字之间的数据？

readxl 自带的 deaths 工作簿在数据上下都有说明。第 5 行是表头，紧随其后有十条记录。

```r
path <- readxl::readxl_example("deaths.xlsx")
people <- readxl::read_excel(path, range = "A5:F15")
print(dim(people))
print(names(people))
stopifnot(identical(dim(people), c(10L, 6L)), is.numeric(people$Age),
          inherits(people[["Date of birth"]], "POSIXct"))
```

结果为十行六列，Age 为数值，出生日期读为日期时间。
