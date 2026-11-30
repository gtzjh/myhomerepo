# 同时保留仓库和所有者标识

两组有序记录分别来自两位所有者。要保留仓库键并获得其所有者键。

```r
library(tidyr)

groups <- list(
  list(list(id = 31, owner = list(id = 8)), list(id = 32, owner = list(id = 8))),
  list(list(id = 40, owner = list(id = 9)))
)
tibble(repo = groups) |>
  unnest_longer(repo) |>
  unnest_wider(repo) |>
  unnest_wider(owner, names_sep = "_")
```

预期 id 为 31、32、40，owner_id 分别为 8、8、9。相同所有者键可在多条仓库记录中出现。
