# 外部观测更新后，怎样保证报告汇总随之更新？

在空目录中依次运行以下 shell 命令。环境需要 Quarto CLI、R、knitr、rmarkdown、readr。两个块分别缓存输入和汇总，末尾的行内表达式读取汇总。示例数据和核对手段为本地设计。

````sh
printf 'count\n2\n4\n' > counts.csv
cat > counts.qmd <<'QMD'
---
title: "Observation totals"
format: html
---

```{r}
#| label: raw-counts
#| cache: true
#| cache.extra: !expr file.mtime("counts.csv")
#| include: false
raw_counts <- readr::read_csv("counts.csv", show_col_types = FALSE)
```

```{r}
#| label: total-count
#| cache: true
#| dependson: "raw-counts"
#| include: false
total_count <- sum(raw_counts$count)
```

Total = `r total_count`
QMD
quarto render counts.qmd
grep -o 'Total = [0-9]*' counts.html
quarto render counts.qmd
grep -o 'Total = [0-9]*' counts.html
sleep 2
printf 'count\n2\n4\n8\n' > counts.csv
quarto render counts.qmd
grep -o 'Total = [0-9]*' counts.html
quarto render counts.qmd --cache-refresh
grep -o 'Total = [0-9]*' counts.html
````

前两次均应为 6，第三次应为 14。最后一次强制重算后仍应为 14。短暂停顿使两次写入的修改时间可区分。`cache.extra` 将文件修改时间纳入读取块的缓存键；`dependson` 将读取块的变动传给汇总块。只给汇总块加缓存可能锁住旧总数。复制报告时应一并提供输入数据；实际工作中，文件修改时间能否代表输入版本取决于数据的更新方式。
