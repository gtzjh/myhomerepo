# 判断结束钟点更早的值班是否跨夜

纽约值班日志保留了服务器的 UTC 时刻。秋季时钟回拨当天，先用服务器时间计算经过的分钟，再看当天的当地钟面。

```r
library(lubridate)

instants <- ymd_hm(c("2024-11-03 05:45", "2024-11-03 06:15"), tz = "UTC")
local <- with_tz(instants, "America/New_York")
print(format(local, "%F %R %z"))
print(as.numeric(difftime(instants[2], instants[1], units = "mins")))
```

当地开始和结束都在 11 月 3 日，分别显示 01:45 -0400 和 01:15 -0500。结束时钟点更早，实际却已过 30 分钟。确认 UTC 时刻后可保留当天的结束日期。
