# 如何让两张散点图共用上方的图例？

输入为 ggplot2 自带的 mpg 表。两图展示市区与高速路油耗效率，共用驱动方式颜色映射。

```r
library(ggplot2)
library(patchwork)

city <- ggplot(mpg, aes(displ, cty, colour = drv)) +
  geom_point() +
  labs(x = "Displacement (L)", y = "City mileage (mpg)", colour = "Drive")
highway <- ggplot(mpg, aes(displ, hwy, colour = drv)) +
  geom_point() +
  labs(x = "Displacement (L)", y = "Highway mileage (mpg)", colour = "Drive")
combined <- (city | highway) +
  plot_layout(guides = "collect") +
  plot_annotation(tag_levels = "A") &
  theme(legend.position = "top")
print(combined)
print(sum(patchworkGrob(combined)$layout$name == "guide-box"))
```

预期两幅图左右并排，分别标为 A、B，图例位于上方，输出的共用图例框数为 1。
