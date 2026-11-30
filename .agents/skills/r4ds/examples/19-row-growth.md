# 为什么两条订单明细连接后变成了三行？

两条明细分别引用 A、B；商品表为 A 保存了两个版本。先保留版本信息，再按明细编号清点输出行数。

```r
library(dplyr)

lines <- tibble(line = 1:2, sku = c("A", "B"))
catalog <- tibble(sku = c("A", "A", "B"), version = c(1, 2, 1))
joined <- lines |> left_join(catalog, join_by(sku))
print(joined)
joined |> count(line)
```

预期明细 1 分别配到版本 1 和 2，占两行；明细 2 占一行。直接汇总连接后的明细金额会把明细 1 算两遍。若分析只接受一个版本，应先确定选择版本的依据。
