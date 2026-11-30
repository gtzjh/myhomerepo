# 如何保留读成功的表并找回失败路径？

使用一个可读工作簿和一个不存在的文件，演示显式追踪失败。

```r
library(purrr)
paths <- c(readxl::readxl_example("datasets.xlsx"), tempfile(fileext = ".xlsx"))
reader <- function(path) {
  readxl::read_excel(path, sheet = "mtcars", n_max = 1)
}
tables <- map(paths, possibly(reader, NULL))
combined <- list_rbind(tables)
failed <- paths[map_lgl(tables, is.null)]
diagnosis <- tryCatch(reader(failed[[1]]), error = conditionMessage)
print(list(rows = nrow(combined), failed = basename(failed), reason = diagnosis))
stopifnot(nrow(combined) == 1, identical(failed, paths[2]), is.character(diagnosis))
```

预期结果：合并表一行；失败清单只有第二个路径，单独重读报告路径不存在。
