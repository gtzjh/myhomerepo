# 排定跨夏令时的下一次读数

纽约站在春季拨快时钟前一天的中午读数。分别计算“经过整整 24 小时”和“次日当地中午”的读数时间。

```r
library(lubridate)

reading <- ymd_hm("2024-03-09 12:00", tz = "America/New_York")
next_readings <- c(reading + dhours(24), reading + days(1))
print(format(next_readings, "%F %R %z"))
print(as.numeric(difftime(next_readings, reading, units = "hours")))
```

两者都在 3 月 10 日，固定时长对应当地 13:00，日历排班对应 12:00，分别经过 24 和 23 小时。
