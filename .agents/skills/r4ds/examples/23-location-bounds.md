# 从每个候选地址提取边界

一次成功查询返回两个候选。保留地址并提取东北角纬度和西南角纬度，以便比较候选覆盖范围。

```r
library(tidyr)

reply <- '{"status":"OK","results":[
  {"address":"A","geometry":{"bounds":{"ne":{"lat":20},"sw":{"lat":18}}}},
  {"address":"B","geometry":{"bounds":{"ne":{"lat":12},"sw":{"lat":10}}}}
]}'
matches <- tibble(response = list(jsonlite::parse_json(reply))) |>
  unnest_wider(response)
print(matches$status)
matches |>
  unnest_longer(results) |>
  unnest_wider(results) |>
  hoist(geometry, north = c("bounds", "ne", "lat"), south = c("bounds", "sw", "lat")) |>
  dplyr::select(address, north, south)
```

预期状态 OK；两行分别为 A、20、18 和 B、12、10。每行是一条候选地址。
