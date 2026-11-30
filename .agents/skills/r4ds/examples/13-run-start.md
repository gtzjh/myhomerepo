# 同类状态再次出现时怎样保留每段起点？

状态依次为开、开、停、开。

```r
library(dplyr)
steps <- tibble(step = 1:4, state = c("on", "on", "off", "on"))
steps |> group_by(run = consecutive_id(state)) |> slice_head(n = 1) |> ungroup()
```

保留第 1、3、4 步。第 4 步开启另一段 on。
