# 如何比较各类样品内部的状态比例？

输入是两类样品的状态计数；B 类的数量远多于 A 类。

```r
library(dplyr)
library(ggplot2)

status <- tibble(
  type = c("A", "A", "B", "B"), state = c("dry", "wet", "dry", "wet"),
  n = c(2, 8, 80, 20)
) |>
  mutate(share = n / sum(n), .by = type)
print(status)
print(ggplot(status, aes(type, state, fill = share)) + geom_tile())
```

预期湿样品在 A 类中占 0.8，在 B 类中占 0.2。按原始数量比较则是 B 类湿样品更多。读颜色前先确认分母。
