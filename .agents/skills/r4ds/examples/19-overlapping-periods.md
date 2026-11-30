# 哪两个有效期覆盖了同一天？

三个区间采用首尾都包含的日序。用唯一编号排除同一区间和反向重复，列出共享日期的区间对。

```r
library(dplyr)

periods <- tibble(id = 1:3, start = c(1, 5, 9), end = c(5, 8, 12))
periods |>
  inner_join(periods, join_by(id < id, overlaps(start, end, start, end))) |>
  select(id.x, id.y, start.x, end.x, start.y, end.y)
```

预期只有区间 1 和 2 相交，共享第 5 天；第 3 个区间从第 9 天开始，与第 2 个区间无交集。
