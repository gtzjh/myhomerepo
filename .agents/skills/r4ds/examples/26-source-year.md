# 如何从多个工作簿的文件名补回年份？

为构造可复现输入，将 readxl 自带工作簿的两个副本命名为两个年份。年份只用于演示路径携带的元数据。

```r
library(purrr)
folder <- tempfile()
dir.create(folder)
original <- readxl::readxl_example("datasets.xlsx")
file.copy(original, file.path(folder, "2023.xlsx"))
file.copy(original, file.path(folder, "2024.xlsx"))
paths <- list.files(folder, pattern = "[.]xlsx$", full.names = TRUE)
sheets <- paths |>
  set_names(basename) |>
  map(\(p) readxl::read_excel(p, sheet = "mtcars", n_max = 1))
rows <- sheets |>
  list_rbind(names_to = "source") |>
  dplyr::mutate(year = readr::parse_number(source))
print(rows[c("source", "year")])
stopifnot(identical(rows$year, c(2023, 2024)), nrow(sheets[["2023.xlsx"]]) == 1)
```

预期结果：两条预览记录分别带有 2023.xlsx、2024.xlsx 及其数值年份。处理全表时去掉 n_max。
