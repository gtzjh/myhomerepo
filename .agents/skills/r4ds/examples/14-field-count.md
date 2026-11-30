# 怎样拆开样地编号并保留说明中的连字符？

来源规定第一段为地区，第二段为站号，剩余内容全属说明。先找出字段数异常的原始记录，再选择保留尾部的规则。

```r
library(dplyr)
library(tidyr)

plots <- tibble(code = c("NW-01-wet", "NW-02-wet-edge", "SE-03"))
fields <- c("region", "site", "note")
diagnosis <- plots |>
  separate_wider_delim(
    code, delim = "-", names = fields,
    too_many = "debug", too_few = "debug"
  )
diagnosis |>
  filter(!code_ok) |>
  select(code, code_pieces, code_remainder)
plots |>
  separate_wider_delim(
    code, delim = "-", names = fields,
    too_many = "merge", too_few = "align_start"
  )
```

诊断表有两行，四段记录的余串为 `-edge`，两段记录的余串为空。正式结果中三条说明分别为 wet、wet-edge、缺失，站号保留前导零。
