# 哪些计算值能认作标称值 0.3？

三台仪器的结果均以伏为单位。这里把与 0.3 伏的差小于 0.0001 伏定义为匹配，同时列出精确比较结果以便检查。

```r
reading <- c(0.1 + 0.2, 0.30005, 0.301)
data.frame(
  value = format(reading, digits = 17),
  exact = reading == 0.3,
  within_tolerance = dplyr::near(reading, 0.3, tol = 0.0001)
)
```

预期三个值精确比较均为假；按给定容差，前两台匹配，第三台不匹配。第一项即使默认打印成 0.3，也有极小的表示误差。
