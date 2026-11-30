# 如何按不活动时长划分访问会话？

两人的访问以分钟记录，原始行未排序。约定相隔至少 5 分钟开启下一次会话。

```r
library(dplyr)
visits <- tibble(person = c("A", "B", "A", "A", "B"), minute = c(9, 2, 1, 4, 8))
visits |>
  arrange(person, minute) |>
  group_by(person) |>
  mutate(gap = minute - lag(minute, default = first(minute)), session = 1L + cumsum(gap >= 5)) |>
  ungroup()
```

A 的分钟 1、4、9 对应会话 1、1、2，B 的分钟 2、8 对应会话 1、2。
