# 怎样一眼找出样本最多的物种？

使用 R 4.5 及以上的企鹅数据和 forcats。先按类别计数，再把无自然顺序的物种水平按频数排序并画成横条。

```r
library(ggplot2)
birds <- datasets::penguins
ranked <- forcats::fct_infreq(birds$species)
print(table(ranked))
print(ggplot(birds, aes(y = forcats::fct_infreq(species))) +
        geom_bar(fill = "steelblue", colour = "black"))
```

Adelie、Gentoo、Chinstrap 分别为 152、124、68 只，条长代表计数。横向分类轴的第一个水平在底部，所以本图最长的条在最下方。填充色覆盖条的内部，轮廓线为黑色。
