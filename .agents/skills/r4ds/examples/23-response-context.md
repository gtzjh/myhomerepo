# 保留响应元数据

输入为一个对象，既有批次号，也有两条观测。输出中每条观测要能追溯批次。

```r
library(tidyr)

payload <- '{"batch":"B7","observations":[{"value":4},{"value":6}]}'
tibble(response = list(jsonlite::parse_json(payload))) |>
  unnest_wider(response) |>
  unnest_longer(observations) |>
  unnest_wider(observations)
```

预期两行的 batch 均为 B7，value 为 4、6。若从 observations 开始建表，则需另行保留批次号。
