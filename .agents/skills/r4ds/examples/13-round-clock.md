# 怎样把 HHMM 时刻就近归到五分钟？

输入是同一天的 09:58 和 12:04。

```r
clock <- c(958, 1204)
minutes <- (clock %/% 100) * 60 + clock %% 100
rounded <- round(minutes / 5) * 5
print(sprintf("%02d:%02d", rounded %/% 60, rounded %% 60))
```

得到 10:00 和 12:05，前一个时刻正确跨过整点。
