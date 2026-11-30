# 如何把预排的监测轮次转成实际到访记录？

河段 A 按计划到访两次，B 只安排一次；宽表为所有河段统一预留两列。

```r
visits <- tibble::tibble(
  reach = c("A", "B"),
  round1 = c(8, 5),
  round10 = c(7, NA_real_)
)
visits |>
  tidyr::pivot_longer(
    cols = starts_with("round"),
    names_to = "round",
    values_to = "depth",
    values_drop_na = TRUE
  ) |>
  dplyr::mutate(round = readr::parse_number(round))
```

输出 3 行。A 的轮次为数值 1 和 10，水深为 8 和 7；B 只有第 1 轮，水深为 5。
