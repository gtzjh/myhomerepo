# 各班次的超限情况怎样汇报？

每次巡检占一行，读数大于 8 即超限。保留每个班次的全部巡检次数，同时计算有读数的巡检中超限的比例及超限时的平均读数。

```r
library(dplyr)

tibble(
  shift = c("A", "A", "A", "B", "B", "C"),
  reading = c(9, 7, NA, 6, 8, NA)
) |>
  mutate(exceeded = reading > 8) |>
  summarise(
    inspections = n(),
    observed = sum(!is.na(reading)),
    fraction = mean(exceeded, na.rm = TRUE),
    mean_exceeded = mean(reading[exceeded], na.rm = TRUE),
    .by = shift
  )
```

预期 A 班巡检 3 次，有 2 个读数，超限比例为 0.5，超限均值为 9。B 班 2 次均有读数，超限比例为 0，超限均值为 NaN。C 班仅有的一次巡检缺读数，两项统计量均为 NaN。
