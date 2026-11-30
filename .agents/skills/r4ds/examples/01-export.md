# 已经画了两幅图，怎样保存指定的一幅？

用 ggplot2 自带的汽车数据建立类别计数图和市区与高速燃油经济性散点图（英里/加仑，数值越高表示相同燃油量能行驶得越远），依次显示；随后显式指定要导出的图、尺寸和单位。例中使用会话临时目录，实际分析可改为项目相对路径。

```r
library(ggplot2)
classes <- ggplot(mpg, aes(x = class)) + geom_bar()
economy <- ggplot(mpg, aes(x = cty, y = hwy)) + geom_point()
print(classes)
print(economy)
print(identical(last_plot(), economy))
out <- file.path(tempdir(), "vehicle-classes.pdf")
ggsave(out, plot = classes, width = 6, height = 4, units = "in")
print(file.info(out)$size > 0)
```

两项检查均返回 TRUE。默认的最近图是散点图；指定 `plot = classes` 导出的 PDF 为类别计数图。保留对象和尺寸，文件名改用 .png 可生成同版面大小的 PNG。
