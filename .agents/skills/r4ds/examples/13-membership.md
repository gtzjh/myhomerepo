# 如何保留所有指定月份的记录？

输入的四行归属两个月，顺序有重复。

```r
month <- c(2L, 2L, 1L, 1L)
print(month == c(1L, 2L))
print(month %in% c(1L, 2L))
```

第一行结果为 FALSE、TRUE、TRUE、FALSE。成员匹配的四个结果均为 TRUE。
