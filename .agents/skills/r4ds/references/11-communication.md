# 第 11 章　用图表传达分析结果

## 11.1 从探索图到面向读者的图

探索图可以依赖分析者对变量和上下文的记忆。交给读者时，先确定他们应该看出什么，再补足理解这个发现所需的单位、参照、来源和说明。原章用 ggplot2 作图、dplyr 准备注释数据、scales 格式化刻度、ggrepel 避让标签、patchwork 组合多图。[11.1 引言](https://r4ds.hadley.nz/communication.html#introduction) · [11.1.1 所需包](https://r4ds.hadley.nz/communication.html#prerequisites)

## 11.2 图题、轴和图例

用 `labs()` 的 `title` 写出有数据支持的发现，`subtitle` 交代比较条件或例外，`caption` 给出来源。把列名换成读者认识的名称，在轴标题中注明单位。图例标题按映射名指定；同一分类同时映射到颜色和形状时，让两个标题一致。公式标签可用 `quote(x[i])` 等 plotmath 表达式显示下标或求和符号。[例：给温度图补足读图信息](../examples/11-label-units.md) · [11.2 原文](https://r4ds.hadley.nz/communication.html#labels)

## 11.3 注释观测、分组和趋势

先决定注释属于哪些行。用单独的标签表保存位置和文字，将其传给 `geom_text(data = ..., aes(label = ...))`；原始观测仍由点层完整展示。每组只标一个代表点时明确选择标准及并列取舍。若直接标出全部组名，便可省去相应图例。用 `hjust`、`vjust` 调对齐，标签拥挤时用 `ggrepel::geom_text_repel()` 或带底框的 `geom_label_repel()` 避让，再用空心点圈出关注的观测。分面标签表含分面列时可指定目标面板；缺少该列时标签会在相关面板重复。[例：只在对应面板标峰值](../examples/11-label-panel.md) · [11.3 原文](https://r4ds.hadley.nz/communication.html#annotations)

一条阈值用 `geom_hline()` 或 `geom_vline()`，放在数据层后方可以保留点的可见性。用 `geom_rect()` 的四个边界或 `ggforce::geom_mark_hull()` 标出区域。与观测行无关的少量文字、框或箭头用 `annotate()`；长句可先用 `stringr::str_wrap()` 换行。线段起点由 x、y 给出，终点由 xend、yend 给出，`arrow` 控制箭头。把标签锚在图角可用正负无穷位置配合文字对齐。[11.3.1 应用](https://r4ds.hadley.nz/communication.html#exercises-1)

## 11.4 标度

### 11.4.1 默认标度

ggplot2 按映射和数据类型选择标度，例如数值位置使用连续轴，类别颜色使用离散调色板，日期有专用标度。先确定要调整的映射。轴刻度和图例文字可以通过已有类型的参数修改；当数值间距或颜色分配需要换一种解释时，再替换标度类型。[11.4.1 原文](https://r4ds.hadley.nz/communication.html#default-scales)

### 11.4.2 刻度位置和显示文字

`breaks` 是显示刻度或图例项的位置/取值，`labels` 是对应的显示文字。手写文字应与断点一一对应，类别可用以原取值命名的字符向量。设置 `labels = NULL` 只隐藏文字。用 `scales::label_dollar()` 或 `label_percent()` 格式化数值；把千元显示为 K 时，断点仍以原始货币单位输入。比例轴若已归一化为 0 到 1，可以直接显示百分数。日期轴用 `date_breaks = "1 month"` 指定间隔，或把实际事件日期向量传给 `breaks`，用 `date_labels` 指定日期格式。[例：按千元显示收入](../examples/11-currency-breaks.md) · [11.4.2 原文](https://r4ds.hadley.nz/communication.html#axis-ticks-and-legend-keys)

### 11.4.3 图例布局

用 `theme(legend.position = ...)` 放置整组图例。书中建议宽矮图可将图例放在上下方，窄高图可放在侧面。每个映射的图例用 `guides()` 指定，离散键用 `guide_legend(nrow = ...)`，连续色带用 `guide_colorbar()`。密集散点使用较小的 `alpha`、点色很淡时，通过 `override.aes = list(alpha = 1, size = 3)` 单独提高图例键的辨识度。[11.4.3 原文](https://r4ds.hadley.nz/communication.html#legend-layout)

### 11.4.4 替换标度

比较正数跨数量级的相对变化时，用 `scale_x_log10()`、`scale_y_log10()` 让等距离代表相等倍数，并用原始单位标轴。直接映射 `log10(x)` 会默认显示变换后的数值。颜色标度要与图层的实际映射配对，例如六边形计数使用 fill；只改 color 无法替换其填色。[11.4.4 原文](https://r4ds.hadley.nz/communication.html#replacing-a-scale)

无序类别用可分辨的定性颜色，少数组可叠加形状以便黑白阅读。ColorBrewer 另有适合有序等级的顺序色板和突出中间参照的发散色板。已有固定的类别配色时向 `scale_color_manual(values = ...)` 传入按类别命名的颜色；连续数值映射到点或线的颜色时用 `scale_color_gradient()`；若要突出某个参照值两侧的差异，用 `scale_color_gradient2(midpoint = ...)`。映射到填色时，对应函数为 `scale_fill_gradient()` 和 `scale_fill_gradient2()`。viridis 的 `_c`、`_d`、`_b` 分别用于连续、离散和分箱映射，设计兼顾色觉差异和灰度下的可读性。[原章配色示意](https://r4ds.hadley.nz/communication.html#fig-brewer)

### 11.4.5 放大局部与比较多图

放大已有趋势线的一段用 `coord_cartesian(xlim = ..., ylim = ...)`，统计层仍使用全体输入。先筛行会改变趋势拟合所用的样本；连续标度收窄 `limits` 时，默认也会把越界位置变成缺失，统计层可能丢行。若目的是跨图比较，反过来可用全表范围指定每张子图共同的 x、y 标度，并用全表类别固定颜色标度，防止同色代表不同组。相同页面也可考虑共享标度的分面。[例：局部窗口中的拟合线](../examples/11-zoom-fit.md) · [11.4.5 原文](https://r4ds.hadley.nz/communication.html#zooming)

## 11.5 主题

完整主题决定网格、背景、字体等非数据元素。默认灰底上的浅网格提供位置参照，`theme_bw()` 保留网格并换白底，`theme_classic()` 更突出轴线。先应用完整主题，再用 `theme()` 微调；`element_text()` 控制标题、轴文字等，`element_rect()` 控制图例框等矩形元素。用 `legend.direction` 控制图例方向，`plot.title.position`、`plot.caption.position` 设为 `"plot"` 可相对整图排版，再用 `hjust` 对齐文字。机构或期刊有统一样式时可复用主题对象。[11.5 原文](https://r4ds.hadley.nz/communication.html#sec-themes)

## 11.6 多图布局

载入 patchwork，先保存各个 ggplot 对象。两图用 `+` 可并排；明确层级时用 `|` 横排、`/` 纵排，以括号圈出应先组合的一行或一列。用 `plot_annotation()` 添整图的标题、来源或子图编号；`plot_layout(heights = ...)` 中的数值表示各行相对高度。对相同含义且样式一致的图例用 `guides = "collect"` 收集，需要预留图例区域时加 `guide_area()`；`& theme(...)` 将设置应用到整组子图。[例：让两幅图共用图例](../examples/11-collect-guide.md) · [11.6 原文](https://r4ds.hadley.nz/communication.html#layout)

## 11.7 交付时读图

按初次接触数据的读者视角检查：从标题能否读出发现，从轴和图例能否还原单位与分组，局部窗口和多图布局是否保持预期的比较口径。原章末尾还列有 ggplot2 专著和图形设计延伸阅读。[11.7 原文](https://r4ds.hadley.nz/communication.html#summary)
