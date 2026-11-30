# 两组航班规模相差很大，如何比较计划起飞时段？

输入为手构的 9 条示意航班。这个例子约定实际时间缺失表示取消，计划时间按 HHMM 编码。

```r
library(dplyr)
library(ggplot2)

schedule <- tibble(
  planned = c(815, 815, 815, 815, 815, 1645, 1645, 1645, 1645),
  actual = c(820, 825, 818, 822, NA, 1650, 1655, NA, NA)
) |>
  mutate(cancelled = is.na(actual), hour = planned %/% 100 + (planned %% 100) / 60)

print(count(schedule, cancelled, hour))
p <- ggplot(schedule, aes(hour, after_stat(density), colour = cancelled)) +
  geom_freqpoly(binwidth = 0.25)
print(p)
```

预期 8.25 和 16.75 两个时点分别有 4、2 班正常起飞，1、2 班取消。两组密度各自归一，正常起飞的峰在早上，取消的峰在下午。该图回答各组的时间构成；求某个时段的取消率时，分母换成该时段的全部班次。
