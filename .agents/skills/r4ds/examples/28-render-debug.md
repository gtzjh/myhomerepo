# 控制台中运行过，报告为何仍然缺少对象？

在空目录使用 Quarto CLI、R、knitr、rmarkdown。以下本地示范先制造依赖当前会话对象的错误，然后把对象的来源写回报告。

````sh
cat > report.qmd <<'QMD'
---
title: "Station report"
format: html
---

```{r}
#| label: station-total
sum(station_count)
```
QMD
Rscript --vanilla -e 'station_count <- c(4L, 6L); print(sum(station_count))'
if quarto render report.qmd > failed.log 2>&1; then
  echo "预期本次渲染失败" >&2
  exit 1
fi
grep 'station_count' failed.log
sed '/^sum(station_count)/i\
station_count <- c(4L, 6L)
' report.qmd > fixed.qmd
quarto render fixed.qmd
grep -F '[1] 10' fixed.html
````

单独的 R 会话会输出 10，首次渲染应报告找不到 `station_count`，修复后的 HTML 应包含 10。实际项目可将创建对象的代码置于更早的准备块，或从报告可定位的文件读入。复查时关闭临时的 `error: true`，让遗留错误使渲染失败。
