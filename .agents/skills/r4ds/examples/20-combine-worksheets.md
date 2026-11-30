# 如何合并记录同类观测的工作表？

输入工作簿按站点分表，每行是一项读数。将表名保留为站点列，以便追溯来源。

```r
path <- tempfile(fileext = ".xlsx")
writexl::write_xlsx(list(east = data.frame(value = c(2, 4)),
                        west = data.frame(value = 8)), path)
tabs <- readxl::excel_sheets(path)
parts <- lapply(stats::setNames(tabs, tabs), function(tab) {
  readxl::read_excel(path, sheet = tab, col_types = "numeric")
})
combined <- dplyr::bind_rows(parts, .id = "station")
print(combined)
stopifnot(identical(combined$station, c("east", "east", "west")),
          identical(combined$value, c(2, 4, 8)))
```

结果有三条记录，按来源分别为 east 两条、west 一条。
