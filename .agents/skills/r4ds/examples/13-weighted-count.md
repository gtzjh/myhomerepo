# 各站点一共接收了多少件货物？

每行是一批货，各批件数不同。

```r
library(dplyr)
loads <- tibble(site = c("A", "B", "A"), units = c(4, 8, 6))
loads |> count(site, wt = units, sort = TRUE, name = "units_total")
```

A 为 10 件，B 为 8 件。A 只有两批货，按行计数得到的 2 无法回答件数。
