# 如何比较经过不同次数检验的批次？

输入记录每个批次在各轮检验中的通过件数与受检件数。计算批次整体通过率时，让每个受检件拥有同样的权重。

```r
library(dplyr)
checks <- tibble(batch = c("A", "B", "B"), passed = c(1, 2, 88), tested = c(1, 2, 98))
rates <- checks |>
  summarize(opportunities = sum(tested), rate = sum(passed) / sum(tested), .by = batch) |>
  arrange(desc(rate))
print(rates)
stopifnot(identical(rates$opportunities, c(1, 100)), identical(rates$rate, c(1, 0.9)))
```

预计 A 为 1/1，B 为 90/100。A 虽排第一，其全部依据只有一次检验。B 两轮受检件数不同，直接平均两轮通过率会改变每件的权重。运行需 dplyr 1.1 或更高版本。
