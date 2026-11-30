# 如何让调用者指定要汇总的测量列？

默认汇总数值列，调用者可以传入一组列的选择表达式。

```r
library(dplyr)
station_means <- function(data, measures = where(is.numeric)) {
  data |>
    summarize(across({{ measures }}, \(x) mean(x, na.rm = TRUE)), .groups = "drop")
}
obs <- tibble(site = c("A", "A"), east = c(2, 8), west = c(3, 9)) |>
  group_by(site)
result <- station_means(obs, starts_with("e"))
print(result)
stopifnot(result$east == 5, identical(names(result), c("site", "east")))
```

预期结果：得到一行，site 为 A，east 为 5。
