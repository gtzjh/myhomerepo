# 保留没有读数的站点

输入含 A 站两次读数和 B 站一个空向量。需要报告所有站点的覆盖情况。

```r
library(tidyr)

stations <- tibble(station = c("A", "B"), reading = list(c(8, 9), numeric()))
unnest_longer(stations, reading, keep_empty = TRUE)
```

预期三行，A 对应 8 和 9，B 对应 NA。统计有效测量次数时仅计非缺失值。
