# 怎样让柱高表示占所有观测的比例？

输入五个样品，两个标为 A，三个标为 B。要让所有类别共同构成 100%，把它们归入同一统计组，再从计数统计中取比例。

```r
library(ggplot2)
samples <- data.frame(type = c("A", "B", "B", "A", "B"))
p <- ggplot(samples, aes(x = type, y = after_stat(prop), group = 1)) +
  geom_bar()
print(layer_data(p)[c("count", "prop", "y")])
```

按 A、B 排序，两行的计数为 2、3，比例和柱高分别为 0.4、0.6。分母都是 5。
