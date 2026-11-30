# 取前两名时并列者是否保留？

四个站点依次取得 10、7、7、4 分。

```r
library(dplyr)
results <- tibble(site = LETTERS[1:4], score = c(10, 7, 7, 4))
results |> filter(min_rank(desc(score)) <= 2)
```

留下 A、B、C，后两站并列第二。
