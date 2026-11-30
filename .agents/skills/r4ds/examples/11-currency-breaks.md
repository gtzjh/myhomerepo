# 如何让千元刻度与实际收入对应？

输入金额为美元。将断点设在原始金额，生成标签时再将金额乘以 0.001。

```r
library(ggplot2)

sales <- data.frame(day = 1:3, revenue = c(2000, 4000, 6000))
ticks <- c(2000, 4000, 6000)
as_thousands <- scales::label_dollar(scale = 0.001, suffix = "K")
p <- ggplot(sales, aes(day, revenue)) +
  geom_col() +
  scale_y_continuous(breaks = ticks, labels = as_thousands) +
  labs(x = "Day", y = "Revenue (USD)")
print(p)
print(as_thousands(ticks))
```

三个刻度从低到高显示为 $2K、$4K、$6K；柱高仍按原始美元金额绘制。
