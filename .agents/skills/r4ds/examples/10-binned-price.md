# 钻石重量增加时，每个重量区间内的价格如何变化？

使用 ggplot2 自带的小于 3 克拉的钻石，按 0.25 克拉等宽分箱。

```r
library(ggplot2)
library(dplyr)

prices <- diamonds |>
  filter(carat < 3) |>
  mutate(weight_band = cut_width(carat, width = 0.25))
summary_by_weight <- prices |>
  summarise(n = n(), middle = median(price), .by = weight_band) |>
  arrange(weight_band)
print(head(summary_by_weight, 4))
print(ggplot(prices, aes(weight_band, price)) + geom_boxplot(varwidth = TRUE))
```

预期各箱样本量不同，箱宽随样本量平方根变化。比较中位线可见前几个重量区间中位价格持续上升。
