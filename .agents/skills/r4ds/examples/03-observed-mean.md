# 各站均值用了几条有效观测？

站点 A 三次读数中有一次缺失；站点 B 有一次有效读数。将总记录与均值的实际分母一并报告。

```r
library(dplyr)
measurements <- tibble(site = c("A", "A", "A", "B"), value = c(4, NA, 8, 9))
by_site <- measurements |>
  summarize(rows = n(), observed = sum(!is.na(value)),
            average = mean(value, na.rm = TRUE), .by = site)
print(by_site)
stopifnot(identical(by_site$rows, c(3L, 1L)), identical(by_site$observed, c(2L, 1L)),
          identical(by_site$average, c(6, 9)), !is_grouped_df(by_site))
```

预计 A 用两条有效记录得到 6，B 用一条得到 9，输出两行，后续动词按全表操作。运行需 dplyr 1.1 或更高版本。
