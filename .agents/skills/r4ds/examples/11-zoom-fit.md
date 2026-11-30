# 如何放大一段区间并保留全样本拟合线？

五个观测中只有最后一个响应较大。对比坐标裁剪与先筛选数据，检查两条线在 x = 3 处的拟合值。

```r
library(ggplot2)

samples <- data.frame(x = 1:5, y = c(0, 0, 0, 0, 10))
fit_plot <- function(data) {
  ggplot(data, aes(x, y)) +
    geom_point() +
    geom_smooth(method = "lm", formula = y ~ x, se = FALSE, n = 5)
}
zoomed <- fit_plot(samples) + coord_cartesian(xlim = c(2, 4))
subsetted <- fit_plot(dplyr::filter(samples, dplyr::between(x, 2, 4)))
fitted_at_three <- function(p) {
  line <- ggplot_build(p)$data[[2]]
  line$y[line$x == 3]
}
print(zoomed)
print(subsetted)
print(c(full = fitted_at_three(zoomed), subset = fitted_at_three(subsetted)))
```

预期 x = 3 处全样本拟合值为 2，筛选后为 0。全样本趋势受第五个观测影响，即使它位于放大窗口以外。
