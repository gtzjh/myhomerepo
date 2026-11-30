# 两台传感器中每时刻较高的读数是多少？

列是传感器，行是同步观测。

```r
left <- c(5, NA, 4, NA)
right <- c(2, 7, NA, NA)
print(pmax(left, right, na.rm = TRUE))
```

得到 5、7、4、NA。两台均缺测的时刻仍无可用读数。
