# 如何从表头恢复样方计数的两个分类条件？

每个表头由生境与生长阶段组成，计数属于这两个条件的组合。

```r
counts <- tibble::tibble(plot = "P3", shaded_young = 8, open_adult = 2)
counts |>
  tidyr::pivot_longer(
    cols = -plot,
    names_to = c("habitat", "stage"),
    names_sep = "_",
    values_to = "count"
  )
```

输出两行，均属 P3。shaded、young 对应 8，open、adult 对应 2。
