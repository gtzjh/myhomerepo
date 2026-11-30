# 仅换算数值列并保持原表结构

输入有站点文本和以厘米记录的两列高度。所有数值列单位一致，换算为米。

```r
plots <- data.frame(site = c("A", "B"), low = c(25, 50), high = c(80, 90))
height_cols <- vapply(plots, is.numeric, logical(1))
plots[, height_cols] <- lapply(plots[, height_cols, drop = FALSE], \(x) x / 100)
print(plots)
```

保留站点和行顺序，两列依次变为 0.25、0.50 和 0.80、0.90。
