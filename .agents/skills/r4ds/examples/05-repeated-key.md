# 如何找到展宽时对应同一单元格的多条记录？

计划每个棚室每班次占一格，需要列出实际有多个读数的格子供核查。

```r
logs <- tibble::tibble(
  shed = c("east", "east", "west"),
  shift = c("am", "am", "pm"),
  reading = c(20, 23, 16)
)
logs |>
  dplyr::count(shed, shift) |>
  dplyr::filter(n > 1)
```

仅返回 east、am、2，表明该目标格有两条记录。数据本身尚不足以判断应该保留哪条。
