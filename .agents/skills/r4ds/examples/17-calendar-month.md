# 两段各一个日历月的值班期分别有多少天

起点均为 2023 年月初，终点为次月月初。用实际起止日期构造区间。

```r
library(lubridate)

start <- ymd(c("2023-02-01", "2023-03-01"))
span <- start %--% (start + months(1))
print(span / days(1))
```

2 月的区间为 28 天，3 月的区间为 31 天。
