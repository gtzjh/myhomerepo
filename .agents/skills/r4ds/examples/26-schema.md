# 哪张表中的测量列类型与其他表不同？

两张已读入的表都有 value，一张为数值，另一张混入文字。

```r
library(purrr)
library(tibble)
tables <- list(north = tibble(value = c(1, NA)), south = tibble(value = c("2", "?")))
describe <- function(tbl) {
  tibble(field = names(tbl), type = map_chr(tbl, vctrs::vec_ptype_full),
         missing = map_int(tbl, \(x) sum(is.na(x))))
}
report <- tables |> map(describe) |> list_rbind(names_to = "station")
print(report)
stopifnot(identical(unname(report$type), c("double", "character")), identical(unname(report$missing), c(1L, 0L)))
```

预期结果：north 的 value 为 double，有一个 NA。south 为 character，问号仍是普通字符，缺失计数为零。
