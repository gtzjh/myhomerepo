# 如何使站点指标各占一列？

输入含站点、指标代码、指标说明和读数。站点 Q 未记录湿度。

```r
readings <- tibble::tribble(
  ~station, ~metric, ~description, ~value,
  "P", "temp", "temperature", 21,
  "P", "rh", "humidity", 60,
  "Q", "temp", "temperature", 17
)
readings |>
  tidyr::pivot_wider(
    id_cols = station,
    names_from = metric,
    values_from = value
  )
```

输出 P、Q 两行，temp 为 21、17，rh 为 60、NA。说明列未参与标识站点。
