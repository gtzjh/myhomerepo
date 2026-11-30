# 怎样区分整月漏报和已经报送的缺测值？

计划每个样点在 1 至 3 月各报一次。输入仅有 A 点的 1 月和 3 月记录，其中 3 月读数未知。在补行之前给已报送的行加标记。

```r
library(dplyr)
library(tidyr)

monthly <- tibble(site = "A", month = c(1L, 3L), reading = c(8, NA))
monthly |>
  mutate(reported = TRUE) |>
  complete(site, month = 1:3, fill = list(reported = FALSE))
```

预期 2 月和 3 月的读数均为缺失，2 月的 reported 为 FALSE，3 月为 TRUE。
