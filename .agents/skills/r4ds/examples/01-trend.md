# 点按物种区分后，拟合线代表哪些企鹅？

本例使用 R 4.5 起自带的 `datasets::penguins`。这里的 `flipper_len` 和 `body_mass` 分别对应书中 `flipper_length_mm` 和 `body_mass_g`。先数出两项均有测量的个体，再比较点层和全局映射的结果。

```r
library(ggplot2)
birds <- datasets::penguins
paired <- complete.cases(birds[c("flipper_len", "body_mass")])
print(table(paired))
base <- ggplot(birds[paired, ], aes(x = flipper_len, y = body_mass))
pooled <- base +
  geom_point(aes(shape = species, colour = species)) +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "Flipper length (mm)", y = "Body mass (g)",
       colour = "Species", shape = "Species")
by_species <- base + aes(colour = species) +
  geom_point() +
  geom_smooth(method = "lm", formula = y ~ x)
print(pooled)
print(by_species)
print(vapply(list(pooled, by_species), function(p) {
  length(unique(layer_data(p, 2)$group))
}, integer(1)))
```

344 行中有 342 行可定位。第一幅图的点区分三个物种，所有点共同决定一条趋势线；第二幅图的拟合层继承物种映射，各物种单独拟合，共三条线。两图中的 Gentoo 多位于右上方。判断种内关系时读第二幅，同一物种结论不能只依据总体线。
