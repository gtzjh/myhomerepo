# 修正年月时识别越界的月日

现场表把一条 2 月记录写成了 3 月 31 日。保留原值，查看仅替换月份会产生什么日期。

```r
library(lubridate)

recorded <- ymd("2025-03-31")
assigned <- recorded
month(assigned) <- 2
candidate <- update(recorded, month = 2)
print(c(recorded = recorded, assigned = assigned, candidate = candidate))
```

原日期为 3 月 31 日。单独给月份赋值后得到 NA，用 update() 替换月份则得到 3 月 3 日。两种结果都提示应向现场人员核对真实采样日。
