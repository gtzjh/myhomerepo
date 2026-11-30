# 同一批企鹅的喙长与喙深，分物种后关系如何变化？

本例使用 R 4.5 及以上的企鹅数据，喙长和喙深均以毫米计。先画混合样本，再按物种分面，保持各面的坐标范围相同；用线性相关系数核对点云方向。

```r
library(ggplot2)
birds <- datasets::penguins
birds <- birds[complete.cases(birds[c("bill_len", "bill_dep")]), ]
p <- ggplot(birds, aes(x = bill_len, y = bill_dep))
print(p + geom_point())
print(p + geom_point(aes(colour = species)) + facet_wrap(~species))
association <- function(data) cor(data$bill_len, data$bill_dep)
print(round(association(birds), 2))
print(round(vapply(split(birds, birds$species), association, numeric(1)), 2))
```

合并样本的相关系数约为 −0.24，分物种后 Adelie、Chinstrap 和 Gentoo 分别约为 0.39、0.65 和 0.64。总体方向与各物种内部方向相反；分面揭示了组间位置差异。相关系数是本例对练习图形的数值核对。
