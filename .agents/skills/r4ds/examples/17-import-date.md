# 把日/月顺序已知的采样日期读成 Date

记录表写作“日/月/年”。3 月 4 日和 4 月 3 日都合法，单靠能否解析无法辨别顺序。

```r
library(readr)

samples <- read_csv(
  I("sample,date\nA,04/03/2024\nB,18/03/2024"),
  col_types = cols(sample = col_character(), date = col_date("%d/%m/%Y"))
)
print(samples$date)
```

结果为 `2024-03-04`、`2024-03-18`，两条记录都落在 3 月。
