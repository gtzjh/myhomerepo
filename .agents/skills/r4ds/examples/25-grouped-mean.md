# 如何封装按站点计算温差均值的步骤？

表中每行是一个采样日。调用者在汇总时直接提供日温差的计算式；每站汇总后保留有效天数以解释均值。

```r
library(dplyr)

mean_observed <- function(data, measure) {
  data |>
    summarize(
      valid_days = sum(!is.na({{ measure }})),
      mean_value = mean({{ measure }}, na.rm = TRUE),
      .groups = "drop"
    )
}

weather <- tibble(
  site = c("A", "A", "B"),
  high = c(22, NA, 18),
  low = c(15, 16, 13)
)
weather |> group_by(site) |> mean_observed(high - low)
```

预期 A 和 B 各有 1 个有效日，平均日温差依次为 7 和 5，输出表已解除分组。
