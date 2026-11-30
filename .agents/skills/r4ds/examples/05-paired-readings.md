# 如何将同一轮的水温和记录员配到同一行？

每个水池有两个预留轮次，C 只有一轮；D 的第二轮测了水温但未填写姓名。

```r
logbook <- tibble::tibble(
  pool = c("C", "D"),
  temp_first = c(18, 16),
  reader_first = c("Li", "Wu"),
  temp_second = c(NA_real_, 19),
  reader_second = c(NA_character_, NA_character_)
)
logbook |>
  tidyr::pivot_longer(
    cols = -pool,
    names_to = c(".value", "visit"),
    names_sep = "_",
    values_drop_na = TRUE
  )
```

输出 3 行，温度列为数值，记录员列为字符。C 有 first 一行；D 的 first、second 分别为 16、19，second 的记录员保留为缺失。
