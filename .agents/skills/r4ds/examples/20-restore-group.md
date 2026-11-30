# 如何把夹在明细之间的分组标题还原为一列？

导入的两列都是字符。标题行在第二列标为“数量”，第一列是站点名。明细行的第一列是样品编号，第二列是计数，允许缺失。

```r
raw <- tibble::tibble(id = c("甲站", "01", "02", "乙站", "03"),
                      count = c("数量", NA_character_, "4", "数量", "1"))
observations <- raw |>
  dplyr::mutate(header = count %in% "数量",
                station = dplyr::if_else(header, id, NA_character_)) |>
  tidyr::fill(station) |>
  dplyr::filter(!header) |>
  dplyr::transmute(station, id, count = as.integer(count))
print(observations)
stopifnot(identical(observations$id, c("01", "02", "03")),
          identical(observations$station, c("甲站", "甲站", "乙站")),
          identical(observations$count, c(NA_integer_, 4L, 1L)))
```

先将标题行的站点名向下填充，再删除标题行。`%in%` 对缺失计数返回 FALSE，因此甲站样品 01 仍占一行，保留缺失值。三个编号均保留前导零。
