# 哪些记录部分或全部缺测？

两项测量中，三条记录分别完整、部分缺失和全部缺失。

```r
library(dplyr)
obs <- tibble(id = 1:3, a = c(2, NA, NA), b = c(6, 8, NA))
any_gap <- obs |> filter(if_any(a:b, is.na))
all_gap <- obs |> filter(if_all(a:b, is.na))
print(list(any = any_gap$id, all = all_gap$id))
stopifnot(identical(any_gap$id, 2:3), identical(all_gap$id, 3L))
```

预期结果：任一缺测筛出记录 2、3，全部缺测只筛出记录 3。
