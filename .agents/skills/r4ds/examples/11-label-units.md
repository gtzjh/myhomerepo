# 如何让读者从温度图读出单位和主要变化？

输入为一次示范观测的三个整点及温度。用标题写出这段时间的变化幅度。

```r
library(ggplot2)

temps <- data.frame(hour = 8:10, temp = c(12, 14, 17))
p <- ggplot(temps, aes(hour, temp)) +
  geom_line() +
  geom_point() +
  labs(
    title = "Temperature rose by 5 degrees during the morning observation",
    x = "Local time (hour)",
    y = "Air temperature (degrees C)",
    caption = "Source: demonstration data"
  ) +
  theme_bw()
print(p)
print(diff(range(temps$temp)))
```

预期得到从 8 时 12 °C 升至 10 时 17 °C 的折线，温差输出 5。
