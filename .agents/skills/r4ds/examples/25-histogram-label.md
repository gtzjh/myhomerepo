# 如何让直方图标题反映本次调用的变量和组距？

将观测向量映射到横轴，并使标题自动使用调用者提供的表达式和组距。

```r
library(ggplot2)

reading_histogram <- function(data, reading, width) {
  ggplot(data, aes(x = {{ reading }})) +
    geom_histogram(binwidth = width) +
    labs(title = rlang::englue("{{ reading }}（组距 {width}）"))
}

stations <- data.frame(temp = c(11, 11, 14, 17))
chart <- reading_histogram(stations, temp, 2) + labs(y = "观测数")
print(chart$labels$title)
print(sum(ggplot_build(chart)$data[[1]]$count))
```

预期标题为“temp（组距 2）”，各箱计数之和为 4。图保存在 `chart`，交互环境中输入对象名即可显示。
