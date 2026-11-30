# 如何避免原有 Other 类别混入低频余项？

问卷原有一个名为 Other 的有效选项。保留两个最常见选项，并为合并产生的余项指定不同标签。

```r
choice <- rep(c("Other", "线上", "电话", "邮寄"), times = c(5, 4, 2, 1))
display <- forcats::fct_lump_n(choice, n = 2, other_level = "低频余项")
print(table(display))
```

原有 Other 保留 5 条，线上保留 4 条，电话与邮寄合入低频余项 3 条。显示三个类别。
