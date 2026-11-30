# 如何检验分组边界和越界记录？

把 0 至 30 的记录按断点 10 分两组。

```r
value <- c(-1, 0, 10, 11, 30, 31, NA)
band <- cut(value, breaks = c(0, 10, 30), include.lowest = TRUE)
print(band)
```

依次为 NA、[0,10]、[0,10]、(10,30]、(10,30]、NA、NA。
