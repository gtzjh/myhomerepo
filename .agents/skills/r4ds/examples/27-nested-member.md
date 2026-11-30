# 从一个批次取出读数向量

上游以命名列表交付批次。先保留一个批次作为清单，再从该批次抽取读数供求均值。

```r
batches <- list(april = list(readings = c(3, 5)), may = list(readings = 7))
month <- "april"
selected <- batches[month]
print(names(selected))
print(mean(selected[[month]][["readings"]]))
```

清单仍含名为 april 的条目，取出内层数值向量后均值为 4。
