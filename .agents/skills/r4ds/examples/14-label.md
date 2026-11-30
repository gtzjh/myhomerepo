# 如何让缺少编号的样品标签仍可读？

同一批次两件样品，第二件缺少编号。比较替换编号、替换整个标签以及模板默认处理缺失时的结果。

```r
library(stringr)
library(dplyr)

samples <- tibble(id = c("07", NA_character_))
samples |>
  mutate(
    field_default = str_c("样品-", coalesce(id, "待编")),
    label_default = coalesce(str_c("样品-", id), "待登记"),
    template_default = str_glue("样品-{id}")
  )
```

编号完整的三列均显示“样品-07”。缺编号的三列依次显示“样品-待编”“待登记”“样品-NA”；最后一个值是可打印文本。
