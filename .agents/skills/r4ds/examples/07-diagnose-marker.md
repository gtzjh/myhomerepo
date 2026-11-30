# 查出把数值列变为字符的标记

读数文件的第三行写有问号。先看推断类型，再按测量列应有的类型重读，定位无法解析的具体记录。查核该仪器说明后，确认问号表示未测。

```r
library(readr)

raw <- I("reading\n12\n?\n19")
guessed <- read_csv(raw, show_col_types = FALSE)
print(typeof(guessed$reading))
checked <- read_csv(raw, col_types = cols(reading = col_double()))
print(problems(checked)[c("row", "col", "expected", "actual")])
repaired <- read_csv(raw, na = c("", "NA", "?"), show_col_types = FALSE)
print(repaired)
print(nrow(problems(repaired)))
```

预期首次得到 character。强制双精度时出现解析警告，问题在源文件第 3 行、第 1 列，实际内容是问号。声明缺失标记后读数依次为 12、NA、19，类型为双精度，问题记录数为 0。
