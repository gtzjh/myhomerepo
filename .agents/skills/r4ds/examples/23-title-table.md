# 生成人物头衔表

输入是人物键与该人物的所有头衔。将没有文本的条目排除，再生成每个有效关联一行的子表。

```r
library(tidyr)
library(dplyr)

people <- tibble(id = 1:3, titles = list(c("记录员", "领队"), "", character()))
people |>
  unnest_longer(titles, values_to = "title") |>
  filter(title != "")
```

预期两行，都属于人物 1，分别对应记录员、领队。人物 2 的空字符串被筛去，人物 3 的空向量展开为零行。
