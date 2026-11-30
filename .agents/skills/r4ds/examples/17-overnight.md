# 恢复只记录起始日期的跨夜班次

同一时区的两个班次都在 24 小时内结束，输入表只有开始日期及起止钟点。将结束钟点回落到开始钟点之前的班次移到次日，再算工时。

```r
library(lubridate)

start <- ymd_hm(c("2024-06-04 22:00", "2024-06-04 09:00"), tz = "Asia/Shanghai")
end_same_day <- ymd_hm(c("2024-06-04 06:30", "2024-06-04 17:00"), tz = "Asia/Shanghai")
end <- end_same_day + days(end_same_day < start)
print(format(end, "%F %R"))
print(as.numeric(difftime(end, start, units = "hours")))
```

两人分别在 6 月 5 日 06:30 和 6 月 4 日 17:00 下班，工时分别为 8.5 和 8 小时。
