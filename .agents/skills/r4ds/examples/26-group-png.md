# 怎样确保每个站点保存的是自己的图？

按站点分组并生成图对象，把每个对象显式交给对应输出路径。

```r
library(dplyr)
library(ggplot2)
obs <- tibble(site = rep(c("A", "B"), each = 2), day = rep(1:2, 2), value = c(4, 6, 9, 3))
plots <- obs |>
  group_nest(site) |>
  mutate(plot = purrr::map(data, \(d) ggplot(d, aes(day, value)) + geom_line()),
         path = file.path(tempdir(), glue::glue("trend-{site}.png")))
purrr::walk2(plots$path, plots$plot, \(path, plot) {
  ggsave(path, plot = plot, width = 3, height = 2, units = "in", dpi = 100)
})
print(basename(plots$path))
stopifnot(all(file.size(plots$path) > 0), identical(plots$plot[[2]]$data$value, c(9, 3)))
```

预期结果：生成 trend-A.png 与 trend-B.png，均为 300 × 200 像素；A 站曲线上升，B 站曲线下降。
