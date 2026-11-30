# 检验因子缓存是否保留未使用的水平

输入的因子定义 low、high 两个水平，当前只观察到 high。比较同一张表经过 CSV 和 RDS 往返后的类别信息。

```r
library(readr)
library(tibble)

sample <- tibble(band = factor("high", levels = c("low", "high")))
csv_path <- tempfile(fileext = ".csv")
rds_path <- tempfile(fileext = ".rds")
write_csv(sample, csv_path)
write_rds(sample, rds_path)
from_csv <- read_csv(csv_path, show_col_types = FALSE)
from_rds <- read_rds(rds_path)
print(class(from_csv$band))
print(levels(from_rds$band))
print(identical(sample, from_rds))
```

预期 CSV 读回的 band 为字符型；RDS 读回的水平按顺序为 low、high，整表与原对象完全一致。
