# 怎样给点分组着色，并保留一条总体回归线？

输入为六次测量。两台仪器各测了三个时点，问题是描述合并样本的线性趋势。把仪器仅映射给点层，回归层便会使用完整数据拟合一次。

```r
library(ggplot2)
measurements <- data.frame(
  day = rep(1:3, 2),
  reading = c(1, 2, 3, 3, 4, 5),
  device = rep(c("A", "B"), each = 3)
)
p <- ggplot(measurements, aes(day, reading)) +
  geom_point(aes(colour = device)) +
  geom_smooth(method = "lm", formula = y ~ x, se = FALSE)
points <- layer_data(p, 1)
trend <- layer_data(p, 2)
print(c(colours = length(unique(points$colour)), fits = length(unique(trend$group))))
print(round(range(trend$y), 3))
```

预期点有两种颜色，拟合线只有一条。第 1 天和第 3 天的拟合读数分别为 2 和 4。交互会话中输入 `p` 可查看图形。
