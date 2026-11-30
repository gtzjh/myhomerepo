# 哪辆车在指定路线上的平均速度最高？

三次行程含路线、车辆、公里数和分钟数，只比较北线。

```r
library(dplyr)
trips <- tibble(route = c("北", "南", "北"), vehicle = c("A", "B", "C"),
               km = c(12, 30, 9), minutes = c(20, 15, 10))
ranking <- trips |>
  filter(route == "北") |>
  mutate(kmh = km / (minutes / 60)) |>
  select(vehicle, kmh) |>
  arrange(desc(kmh))
print(ranking)
stopifnot(identical(ranking$vehicle, c("C", "A")), identical(ranking$kmh, c(54, 36)))
```

预计 C、A 分列前两位，速度为 54 和 36 公里/小时。
