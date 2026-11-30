# 保持时间与读数配对

每次采样的小时与读数在两列中按相同位置记录。

```r
library(tidyr)

visits <- tibble(site = "A", hour = list(c(6, 8)), reading = list(c(9, 4)))
unnest_longer(visits, c(hour, reading))
```

预期两行，6 时对应 9，8 时对应 4；独立地逐列展开会生成四个组合，新增的两个组合并未观测到。
