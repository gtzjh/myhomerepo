# 每个站点保留哪次读数？

同一站点有多次读数，期次越大表示越新。输入中每个站点每期只有一条记录。

```r
library(dplyr)
readings <- tibble(site = c("A", "B", "A"), period = c(1, 1, 2), value = c(4, 9, 6))
latest <- readings |>
  arrange(desc(period)) |>
  distinct(site, .keep_all = TRUE)
print(latest)
stopifnot(identical(latest$value, c(6, 9)))
```

预计 A 保留第 2 期的 6，B 保留第 1 期的 9。先排序使每个站点的首行成为其最新记录。
