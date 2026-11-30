# 哪个样品编号缺少可解析的年份？

输入要求两个大写站点字母，随后是短横线和四位年份。保留不合格行以便排查。

```r
library(tidyr)

tibble::tibble(id = c("QH-2024", "QH-xx")) |>
  separate_wider_regex(
    id,
    patterns = c(site = "[A-Z]{2}", "-", year = "[0-9]{4}$"),
    too_few = "debug"
  )
```

第一行 site 为 QH，year 为字符 2024，id_ok 为 TRUE；第二行前两段已消费，year 为 NA，id_ok 为 FALSE，id_remainder 为 xx。调试模式会提示生成诊断列。
