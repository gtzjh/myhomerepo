# 怎样让每个站点对应一个 CSV？

三条观测按站点拆成两个文件，写入本次 R 会话的临时目录。

```r
library(dplyr)
obs <- tibble(site = c("A", "A", "B"), value = c(4, 6, 8))
groups <- obs |>
  group_nest(site) |>
  mutate(path = file.path(tempdir(), glue::glue("station-{site}.csv")))
purrr::walk2(groups$data, groups$path, readr::write_csv)
sizes <- purrr::map_int(groups$path, function(p) nrow(readr::read_csv(p, col_types = "d")))
print(tibble(file = basename(groups$path), rows = sizes))
stopifnot(identical(sizes, c(2L, 1L)))
```

预期结果：station-A.csv 有两条测量，station-B.csv 有一条。分组键体现在文件名中。
