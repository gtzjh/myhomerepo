# 换一个分箱宽度，体重的峰还在吗？

用 R 4.5 及以上的企鹅数据，比较以克为单位的三种箱宽，再以密度图观察分布轮廓。先报告未测数，保留有效测量绘图。

```r
library(ggplot2)
birds <- datasets::penguins
print(sum(is.na(birds$body_mass)))
base <- ggplot(subset(birds, !is.na(body_mass)), aes(x = body_mass))
for (width_g in c(20, 200, 2000)) {
  p <- base + geom_histogram(binwidth = width_g, boundary = width_g / 2)
  print(p)
  bins <- layer_data(p)
  print(c(width_g = width_g, intervals = nrow(bins), total = sum(bins$count)))
  if (width_g == 200) {
    print(bins[which.max(bins$count), c("xmin", "xmax", "count")])
  }
}
print(base + geom_density())
```

每幅直方图均计入 342 个体，缺 2 个测量。20 g 箱宽可见很多局部起伏，2000 g 箱宽只剩三个箱；200 g 箱宽时最密的一箱为 (3500, 3700] g，共 39 个体。密度图纵轴为密度，曲线右尾较长。
