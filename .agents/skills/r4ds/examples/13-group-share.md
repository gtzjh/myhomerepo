# 怎样保留明细并计算每项在本组的占比？

两组各有两项贡献，组总量均为正。

```r
library(dplyr)
items <- tibble(site = c("A", "A", "B", "B"), units = c(2, 6, 3, 2))
items |> mutate(share = units / sum(units), .by = site)
```

仍有四行，占比分别为 0.25、0.75、0.6、0.4。
