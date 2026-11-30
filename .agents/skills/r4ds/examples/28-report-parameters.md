# 怎样用同一份报告分别汇总两个站点？

在空目录使用 Quarto CLI、R、knitr、rmarkdown 和 tibble。数据内置于示例。将参数同时用于选择观测和生成正文，使正文中的站点名与该站点的汇总值一致。本章讲解了参数的声明和读取；以下命令行覆盖方法来自 [Quarto 参数文档](https://quarto.org/docs/computations/parameters.html#rendering)。

````sh
cat > station.qmd <<'QMD'
---
title: "Station counts"
format:
  html:
    embed-resources: true
params:
  site: north
---

```{r}
#| label: site-count
#| include: false
observations <- tibble::tibble(
  site = c("north", "south", "north"),
  count = c(3L, 7L, 2L)
)
site_total <- sum(observations$count[observations$site == params$site])
```

Site `r params$site` counted `r site_total`.
QMD
quarto render station.qmd --output north.html
quarto render station.qmd -P site:south --output south.html
grep -o 'Site [a-z]* counted [0-9]*\.' north.html south.html
````

两份 HTML 应分别包含 `Site north counted 5.` 和 `Site south counted 7.`。示例将静态资源嵌入各自的 HTML，核对正文后可将对应站点的单个文件独立发放。默认 HTML 使用外部资源时，两份输出均引用源文件对应的 `station_files/`，分发时须一并提供。
