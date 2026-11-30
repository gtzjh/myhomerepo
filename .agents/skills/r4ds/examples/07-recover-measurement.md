# 恢复混有文字的测量值

输入的深度列有阿拉伯数字、文字数字和缺测编码。登记说明确认 two 表示 2，N/A 表示未测。保留样方编码的前导零。

```r
library(readr)
library(dplyr)

raw <- I("Plot ID,depth\n001,8\n002,two\n003,N/A")
measurements <- read_csv(
  raw,
  na = c("", "NA", "N/A"),
  col_types = cols(.default = col_character())
) |>
  rename(plot_id = `Plot ID`) |>
  mutate(depth = parse_number(if_else(depth == "two", "2", depth)))
print(measurements)
```

预期得到三行，plot_id 依次为字符串 001、002、003，depth 为双精度数值 8、2 和缺失值。
