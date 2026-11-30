# 哪个物种体重较大，三组分布重叠多少？

使用 R 4.5 及以上的企鹅数据。先去掉两条缺少体重的记录，画并排箱线图以定位中位数，再叠加半透明密度曲线以看组间重叠。

```r
library(ggplot2)
birds <- subset(datasets::penguins, !is.na(body_mass))
boxes <- ggplot(birds, aes(x = species, y = body_mass)) + geom_boxplot()
curves <- ggplot(birds, aes(x = body_mass, colour = species, fill = species)) +
  geom_density(alpha = 0.3)
print(boxes)
print(curves)
print(tapply(birds$body_mass, birds$species, median))
```

Adelie、Chinstrap 的中位数均为 3700 g，体重分布大面积重叠，Gentoo 中位数为 5000 g，曲线整体更靠右。每组密度面积各为 1，峰高不能直接当作该物种的个体数。
