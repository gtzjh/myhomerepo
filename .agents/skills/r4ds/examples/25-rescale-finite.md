# 如何在无穷值存在时按有限观测的范围缩放？

以下湿度指数有三个有限值、一项缺测和一个超量程标记。只用有限值确定上下界，保留标记以供后续处理。

```r
scale_observed <- function(x) {
  limits <- range(x, finite = TRUE)
  (x - limits[1]) / diff(limits)
}

scale_observed(c(2, 4, 10, NA, Inf))
```

预期依次为 `0, 0.25, 1, NA, Inf`。适用于至少有两个互异有限值的输入。
