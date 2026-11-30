# 哪些站点编码在站点名录里找不到？

观测表有重复的站点编码，名录中也有名称缺失的站点。按编码检查名录的覆盖范围。

```r
library(dplyr)

readings <- tibble(station = c("S1", "S2", "S3", "S2"))
registry <- tibble(code = c("S1", "S3"), label = c("北站", NA_character_))
readings |>
  anti_join(registry, join_by(station == code)) |>
  distinct(station)
```

预期只有 S2。它涉及两条观测，去重后列为一个待补编码；S3 的编码已经存在，名称缺失不影响匹配。
