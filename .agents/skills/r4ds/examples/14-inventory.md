# 怎样按样地列出已记录的物种？

输入每行是一项观测；名录要求每个样地一行，重复记录同一物种时只列一次，沿用首次观测的顺序。

```r
library(dplyr)
library(stringr)

tibble(
  plot = c("A", "B", "A", "A"),
  species = c("柳", "松", "榆", "柳")
) |>
  distinct(plot, species) |>
  group_by(plot) |>
  summarise(inventory = str_flatten(species, "、"))
```

输出两行，A 对应“柳、榆”，B 对应“松”。
