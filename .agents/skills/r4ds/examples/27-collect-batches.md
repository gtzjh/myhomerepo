# 逐批标准化不同列序的读数并合并

两个输入表行数不同，批次名存于列表名称。为每行加上来源，再按输入顺序合并，每次循环只写入一个预留位置。

```r
batches <- list(
  dawn = data.frame(site = c("A", "B"), value = c(4, 6)),
  dusk = data.frame(value = 3, site = "C")
)
parts <- vector("list", length(batches))
for (i in seq_along(batches)) {
  part <- batches[[i]][, c("site", "value"), drop = FALSE]
  part$batch <- names(batches)[i]
  parts[[i]] <- part
}
print(do.call(rbind, parts))
```

合并后三行依次为 A/4/dawn、B/6/dawn、C/3/dusk。
