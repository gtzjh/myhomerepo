# 哪些行以完整告警级别开头？

只接受 WARN 或 FAIL 位于行首，且随后有词边界。构造内部出现关键词、首词更长两种反例。

```r
library(stringr)

lines <- c("WARN: disk", "FAIL now", "event FAIL", "WARNING: disk")
str_detect(lines, "^(?:WARN|FAIL)\\b")
```

前两行为 TRUE，后两行为 FALSE。
