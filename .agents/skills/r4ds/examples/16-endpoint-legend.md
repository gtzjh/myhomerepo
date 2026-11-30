# 如何让颜色图例按线路末端高度排列？

两条线路的测量按乱序时间录入，末次测量时间也不同。以每条线自身的末端值决定图例顺序。

```r
library(ggplot2)

measurements <- tibble::tibble(
  route = c("A", "B", "A", "B"),
  day = c(3, 1, 1, 2),
  value = c(4, 1, 9, 7),
  legend_route = forcats::fct_reorder2(route, day, value)
)
print(levels(measurements$legend_route))
route_plot <- ggplot(measurements, aes(day, value, colour = legend_route)) +
  geom_line() +
  labs(x = "Day", y = "Value", colour = "Route")
print(route_plot)
```

线路 A 在第 3 天结束于 4，B 在第 2 天结束于 7。因子水平应为 B、A，折线图右侧的 Route 图例从上到下也应为 B、A。
