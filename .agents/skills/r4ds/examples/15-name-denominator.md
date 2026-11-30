# 含 x 的姓名记录和婴儿各占多少？

三行各是一条姓名记录，人数由 n 给出。

```r
library(dplyr)
library(stringr)

tibble(name = c("Alex", "Max", "Bo"), n = c(4, 1, 15)) |>
  summarise(
    records = mean(str_detect(name, "x")),
    babies = weighted.mean(str_detect(name, "x"), n)
  )
```

三条记录有两条命中，records 为 2/3；20 个婴儿中有 5 个符合，babies 为 0.25。
