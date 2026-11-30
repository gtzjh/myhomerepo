# 按周一起算的监测周计数

四次采样中有一次在星期日。要汇总各个实际周，保留每周开始的完整日期。

```r
library(dplyr)
library(lubridate)

samples <- tibble(day = ymd(c("20240804", "20240805", "20240806", "20240812")))
samples |>
  count(week = floor_date(day, "week", week_start = 1))
```

三个周的起点依次为 7 月 29 日、8 月 5 日和 8 月 12 日，样本数为 1、2、1。
