# 从两种 JSON 编码还原同一张表

两份输入记录相同的站点与读数，其中第二站缺测。要验证两份输入还原后各字段完全一致。

```r
library(tidyr)
library(jsonlite)

by_row <- '[{"site":"P","value":4},{"site":"Q","value":null},{"site":"R","value":7}]'
by_col <- '{"site":["P","Q","R"],"value":[4,null,7]}'

rows <- tibble(record = parse_json(by_row)) |> unnest_wider(record)
cols <- tibble(record = list(parse_json(by_col))) |>
  unnest_wider(record) |>
  unnest_longer(c(site, value))
print(cols)
identical(rows, cols)
```

预期站点 P、Q、R 对应 4、NA、7，最后输出 TRUE。
