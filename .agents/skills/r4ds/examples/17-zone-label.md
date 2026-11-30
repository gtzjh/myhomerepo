# 修复标错时区的仪器时间并与服务器对时

仪器导出本地钟面 08:15，导入时误标 UTC。站点在上海，服务器用 UTC。同一条记录需要先恢复其真实时刻，再按服务器时区显示。

```r
library(lubridate)

mislabelled <- ymd_hm("2024-06-10 08:15", tz = "UTC")
at_station <- force_tz(mislabelled, tzone = "Asia/Shanghai")
on_server <- with_tz(at_station, tzone = "UTC")
print(format(at_station, "%F %R %z"))
print(format(on_server, "%F %R %z"))
print(as.numeric(difftime(on_server, at_station, units = "secs")))
```

修复后当地为 08:15 +0800，服务器为 00:15 +0000。两个正确表示相减为 0 秒。
