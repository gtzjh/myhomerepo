# 哪些宽度值得回查，如何保留同一颗钻石的其他测量？

输入为 ggplot2 自带的 diamonds，尺寸单位为毫米。本例按书中的探索阈值标记待核查记录。

```r
library(dplyr)
library(ggplot2)

width_plot <- ggplot(diamonds, aes(y)) +
  geom_histogram(binwidth = 0.5) +
  coord_cartesian(ylim = c(0, 50))
print(width_plot)
flagged <- diamonds |> filter(y < 3 | y > 20)
print(count(flagged, y))
revised <- diamonds |> mutate(y = if_else(y < 3 | y > 20, NA_real_, y))
print(c(rows = nrow(revised), missing_width = sum(is.na(revised$y))))
```

预期在低计数区看到远离主体的柱。零宽出现 7 次，31.8 和 58.9 各一次。标记后保留全部 53,940 行，9 个宽度为空。异常阈值只用于这份数据。
