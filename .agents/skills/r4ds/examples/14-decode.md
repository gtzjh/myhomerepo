# 如何读入已知为 Latin1 的历史站名？

输入是单列 CSV 的原始字节。来源文档说明按 Latin1 写入，站名末尾应为带重音的 é。

```r
library(readr)

csv_bytes <- as.raw(c(0x73, 0x69, 0x74, 0x65, 0x0a, 0x43, 0x61, 0x66, 0xe9, 0x0a))
sites <- read_csv(
  csv_bytes,
  locale = locale(encoding = "Latin1"),
  show_col_types = FALSE
)
sites$site
```

唯一的 site 值是 Café，末字母的重音保留。
