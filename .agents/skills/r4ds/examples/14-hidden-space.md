# 为什么看似空格的字段没有被拆开？

两个站名在屏幕上都像由空格分开的两个词。先显示不可见字符，再用字面空格试拆。

```r
library(stringr)

station <- c("East Gate", "East\u00a0Gate")
str_view(station)
str_split(station, fixed(" "))
```

第一条拆成 East、Gate 两项；第二条仍是一项。第二条中间是 U+00A0 不换行空格，`str_view()` 将它标出。
