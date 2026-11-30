# 读取基础直方图的各区间计数

给定五次读数和固定分界点，复核旧脚本直方图每根柱包含多少观测。

```r
samples <- data.frame(value = c(1, 2, 2, 4, 8))
bins <- hist(samples$value, breaks = c(0, 2, 4, 8), plot = FALSE)
print(bins$counts)
```

各区间频数为 3、1、1。默认右闭合，读数 2 进入第一组。设置 plot = FALSE 只计算分箱。
