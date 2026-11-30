# 百分比文本怎样变成可计算的比例？

原始字符包括百分号与缺失值。

```r
share <- readr::parse_number(c("2.5%", "80%", NA)) / 100
print(share)
```

得到 0.025、0.8 和 NA。
