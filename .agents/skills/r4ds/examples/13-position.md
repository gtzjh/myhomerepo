# 如何按采样次序取第二个有效测量值？

原始行顺序与采样次序不一致。

```r
library(dplyr)
observed <- tibble(time = c(3, 1, 2, 4), value = c(8, NA, 3, 9))
observed |> summarise(second = nth(value, 2, order_by = time, na_rm = TRUE))
```

按时间排列的有效值为 3、8、9，返回 8。
