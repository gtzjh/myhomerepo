# 为什么外观一致的站名缩写比较不等？

两批数据都把站名缩写写成带重音的 É，一批用了预组字符，一批用了字母和组合记号。检查长度、截取和两种比较的结果。

```r
library(stringr)

codes <- c("\u00c9", "E\u0301")
str_length(codes)
str_sub(codes, 1, 1)
codes[1] == codes[2]
str_equal(codes[1], codes[2])
```

长度分别为 1 和 2，取第一个码点分别得到 É 和 E，直接比较为 FALSE，`str_equal()` 为 TRUE。
