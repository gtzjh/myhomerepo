# 少数长延误会怎样影响典型延误？

五个延误观测（分钟），另有一条缺测。

```r
delay <- c(-3, 0, 1, 2, 100, NA)
print(c(n_obs = sum(!is.na(delay)), mean = mean(delay, na.rm = TRUE),
        median = median(delay, na.rm = TRUE),
        q95 = unname(quantile(delay, 0.95, na.rm = TRUE)),
        iqr = IQR(delay, na.rm = TRUE)))
```

有效观测 5 个，均值 20，中位数 1，第 95 百分位数 80.4，四分位距 2。
