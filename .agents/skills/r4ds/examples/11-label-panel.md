# 如何在各站面板标出各自的最高读数？

两站各测三次。以最早测次打破最高值并列，保留站名，将标签路由到相应的面板。

```r
library(dplyr)
library(ggplot2)

samples <- tibble(
  station = rep(c("East", "West"), each = 3),
  visit = rep(1:3, 2),
  value = c(4, 7, 7, 9, 3, 6)
)
peaks <- samples |>
  arrange(visit) |>
  slice_max(value, n = 1, by = station, with_ties = FALSE)
p <- ggplot(samples, aes(visit, value)) +
  geom_point() +
  geom_text(data = peaks, aes(label = value), vjust = -0.5) +
  facet_wrap(vars(station)) +
  scale_y_continuous(expand = expansion(mult = c(0.05, 0.2)))
print(p)
print(peaks)
```

预期保留六个点。East 的第二次观测标 7，West 的第一次观测标 9，每个面板只有一个标签。
