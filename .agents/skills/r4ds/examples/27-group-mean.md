# 取得按区域命名的均值

输入为两条北区读数和一条南区读数，后续按区名查询平均值。

```r
zone <- c("north", "south", "north")
value <- c(2, 7, 4)
means <- tapply(value, zone, mean)
print(means)
print(unname(means["north"]))
```

北区与南区分别为 3 和 7，按 north 取值为 3。
