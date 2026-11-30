# 哪些岛上的样本包含 Gentoo？这些 Gentoo 来自哪里？

以下使用 R 4.5 及以上的企鹅数据。以岛作横轴时，先看各岛样本数，再把每根柱子标准化为 1；交换横轴与填充后，改为对每个物种分别求比例。

```r
library(ggplot2)
birds <- datasets::penguins
counts <- with(birds, table(island, species))
print(counts)
print(round(proportions(counts, margin = 1), 3))
print(round(proportions(counts, margin = 2), 3))
by_island <- ggplot(birds, aes(x = island, fill = species))
print(by_island + geom_bar())
print(by_island + geom_bar(position = "fill") + labs(y = "Share within island"))
print(ggplot(birds, aes(x = species, fill = island)) +
        geom_bar(position = "fill") + labs(y = "Share within species"))
```

Biscoe 有 168 只，其中 Gentoo 为 124 只，占 73.8%。反过来，样本中的 124 只 Gentoo 全部来自 Biscoe。Dream 的 124 只中有 68 只 Chinstrap，Torgersen 的 52 只全是 Adelie。相对频数柱本身看不出三个岛的总样本数。
