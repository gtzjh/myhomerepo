# 从交接班记录的 HHMM 整数恢复时刻

两次交接都发生在上海。原表存的是年月日和 HHMM，早上 7 点 05 分写作 705。

```r
library(lubridate)

clock_code <- c(705L, 1630L)
handover <- make_datetime(
  2024, 5, 9, hour = clock_code %/% 100L, min = clock_code %% 100L,
  tz = "Asia/Shanghai"
)
print(format(handover, "%F %R"))
```

结果为 `2024-05-09 07:05` 和 `2024-05-09 16:30`。
