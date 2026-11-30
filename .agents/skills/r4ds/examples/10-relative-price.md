# 重量差异能否解释各切工组的典型售价排序？

使用 ggplot2 的 diamonds，在自然对数尺度拟合重量和售价。逐颗计算实价与模型预测价的比值，再在组内汇总。

```r
library(ggplot2)
library(dplyr)

fit <- lm(log(price) ~ log(carat), data = diamonds)
relative <- diamonds |> mutate(ratio = exp(residuals(fit)))
print(relative |> summarise(raw = median(price), ratio = median(ratio), .by = cut) |> arrange(cut))
print(ggplot(relative, aes(carat, ratio)) + geom_point(alpha = 0.03))
print(ggplot(relative, aes(cut, ratio)) + geom_boxplot())
```

预期 Fair 组的原价中位数比 Ideal 组高，而模型调整后的比值中位数比 Ideal 组低。比值 1 对应模型预期，1.2 表示高出约 20%。先检查比值与重量是否还有结构，再解释组间差异。
