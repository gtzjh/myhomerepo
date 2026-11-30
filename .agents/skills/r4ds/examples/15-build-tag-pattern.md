# 如何从带点的标签词表中找出完整标签？

词条均以字母开头和结束，可在候选组两端使用词边界。先转义词条，防止点号匹配任意字符。

```r
library(stringr)

tags <- c("env.temp", "wind")
branches <- str_flatten(str_escape(tags), "|")
pattern <- str_c("\\b(?:", branches, ")\\b")
str_extract_all("env.temp envXtemp wind window", pattern)[[1]]
```

只返回 env.temp 和 wind；envXtemp 的分隔字符不符，window 内的 wind 缺少右词边界。
