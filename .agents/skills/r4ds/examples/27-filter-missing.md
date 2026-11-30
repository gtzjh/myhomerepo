# 筛选已知超标记录并保留一列表

输入含一条浓度未知的记录。下游需要一张单列数据框，列出已知浓度大于 5 的记录所对应的站点。

```r
samples <- data.frame(station = c("W", "N", "S"), value = c(8, NA, 2))
keep <- !is.na(samples$value) & samples$value > 5
print(samples[keep, "station", drop = FALSE])
```

得到 1 行 1 列的数据框，唯一站点为 W。省略缺失判断会多出一行未知站点。
