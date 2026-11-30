# 每次购买时最近生效的价格是多少？

同一商品在第 2 天和第 5 天调价。分别查询首次调价前、调价当天和两次调价之间的购买记录。

```r
library(dplyr)

purchases <- tibble(day = c(1, 2, 4, 5))
prices <- tibble(since = c(2, 5), price = c(12, 15))
purchases |>
  left_join(prices, join_by(closest(day >= since)))
```

依购买日顺序，预期价格为 NA、12、12、15。第 1 天之前尚无有效价格，第 4 天沿用第 2 天生效的记录。
