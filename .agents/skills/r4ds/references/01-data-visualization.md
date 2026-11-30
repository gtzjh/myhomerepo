# 第 1 章　数据可视化

## [1.1 从问题到图形](https://r4ds.hadley.nz/data-visualize.html#introduction)

想知道两项测量是否一起变化，先看每个个体的位置；想知道哪些值常见，先看分布。ggplot2 的图形语法把数据、变量到视觉属性的映射、呈现观测或汇总值的几何对象分开指定，因此同一数据可以从不同角度查看。

### [1.1.1 准备数据和包](https://r4ds.hadley.nz/data-visualize.html#prerequisites)

书中用 `library(tidyverse)` 加载含 ggplot2 在内的核心包，用 palmerpenguins 提供观测，用 ggthemes 提供适合色觉差异的调色板。缺包时先安装一次，新会话重新加载；启动消息会列出同名函数的遮蔽关系。下列自编企鹅示例使用 R 4.5 起内置的 `datasets::penguins`，示例代码采用该表的短列名。

## [1.2 从企鹅测量开始](https://r4ds.hadley.nz/data-visualize.html#first-steps)

把“鳍长的企鹅重吗”细化为方向、形状、离散程度和分组差异。先看总体点云，再问各物种或各岛内是否呈现相同趋势。

### [1.2.1 确认一行代表什么](https://r4ds.hadley.nz/data-visualize.html#the-penguins-data-frame)

书中的 `palmerpenguins::penguins` 有 344 行、8 列，来自南极帕尔默群岛三个岛。每行记录一只企鹅，各列为物种、岛、喙长、喙深、鳍长、体重、性别和年份。变量是可测属性，值是一次测量或分类的结果；整洁表中，一个观测占一行，一个变量占一列，一个值占一个单元格。打印 tibble 可预览行，`glimpse()` 可查看全部字段和类型，`?penguins` 核实含义和单位，例如鳍长用毫米、体重用克。

### [1.2.2 确定目标图](https://r4ds.hadley.nz/data-visualize.html#sec-ultimate-goal)

横轴鳍长，纵轴体重，一个点代表一只企鹅。用颜色和点形标记三个物种，再叠加一条全体样本的线性拟合。Gentoo 多集中在右上方；总体趋势和组内趋势回答两个尺度的问题。

### [1.2.3 逐步建立散点图](https://r4ds.hadley.nz/data-visualize.html#creating-a-ggplot)

`ggplot(data = penguins)` 选数据，`aes(x = flipper_length_mm, y = body_mass_g)` 决定坐标，加入 `geom_point()` 才画出个体。书中点云向右上方延伸，关系近似线性，有一定离散。两行缺少必要测量，图层报告移除记录。核对坐标列共同完整的行数后再解释图中的样本。[示例：清点有效坐标并拟合](../examples/01-trend.md)

### [1.2.4 添加视觉属性与图层](https://r4ds.hadley.nz/data-visualize.html#sec-adding-aesthetics-layers)

离散变量映射到 `colour` 时，标度把每个水平对应到一种颜色，并生成图例。全局物种映射会传给点层和 `geom_smooth(method = "lm")`，从而得到三条线。只想对全部企鹅拟合时，把物种映射移入点层，将 x、y 留在全局。为同一物种同时映射点形和颜色，在仅凭颜色难以分辨时仍能读图。书中用 `ggthemes::scale_color_colorblind()` 调整颜色，并用 `labs()` 指明标题、副标题、坐标单位以及一致的颜色与点形图例名称。[示例：比较一条线和三条线](../examples/01-trend.md)

### [1.2.5 练习：预测图层行为](https://r4ds.hadley.nz/data-visualize.html#exercises)

喙深是喙的深度，单位毫米。以喙长和喙深作坐标可看两个测量的关系；以类别作一轴时，很多点叠在同一位置，可改用并排箱线图。点层缺少 x、y 会报错；默认 `na.rm = FALSE` 提醒丢行，设为 TRUE 会安静地略去缺测，记录仍未入图。来源写入 `labs(caption = ...)`。要以喙深给点着色又保留一条公共曲线，应在点层映射喙深。若全局按岛着色，平滑层将按岛分组，`se = FALSE` 隐去置信带。当点层与拟合层使用完全相同的数据和坐标时，分别传入的效果与全局继承相同。[示例：检查喙长和喙深的关系](../examples/01-bill-facets.md)

## [1.3 简写 ggplot2 调用](https://r4ds.hadley.nz/data-visualize.html#sec-ggplot2-calls)

`ggplot()` 的前两项依次是数据、映射，所以 `ggplot(penguins, aes(...))` 与显式写出参数名等价。数据也可通过 `|>` 进入 `ggplot()` 的第一项；图层用 `+` 连接。

## [1.4 查看一个变量的分布](https://r4ds.hadley.nz/data-visualize.html#visualizing-distributions)

先问取值的差或均值是否有可解释的数量意义。若数字只是类别标签，应按各类别计数；连续量可分箱计数，或用密度曲线观察集中位置、峰与偏斜。

### [1.4.1 类别变量](https://r4ds.hadley.nz/data-visualize.html#a-categorical-variable)

`geom_bar()` 对每个类别的观测计数。物种这样的无序水平可用 `forcats::fct_infreq()` 按频数排列，容易找出最多和最少的类别；有自然顺序的类别应保留其含义。[示例：物种频数排序](../examples/01-frequency.md)

### [1.4.2 数值变量](https://r4ds.hadley.nz/data-visualize.html#a-numerical-variable)

数值变量包括离散计数和连续测量，例如一只企鹅有几枚卵可逐个计数，体重则可在一定范围内连续变化。连续量的直方图将取值范围切成等宽区间，柱高表示落在区间内的记录数。`binwidth` 采用横轴的单位。比较多种宽度以区分局部波动和整体形态：按 20 g 分箱很零碎，2000 g 只剩三箱，200 g 可看出主峰，3500 到 3700 g 一箱有 39 只。密度图适合观察近似平滑的连续分布，纵轴是密度，可看峰和尾部；本例总体有一个主要峰，右尾较长。[示例：比较三种箱宽和密度曲线](../examples/01-mass-bins.md)

### [1.4.3 练习：读懂柱与箱](https://r4ds.hadley.nz/data-visualize.html#exercises-1)

类别映射到 y 得横条。`colour` 改轮廓，`fill` 改内部。`bins` 指定分箱数量，`binwidth` 指定每箱宽度；若分析钻石克拉数，比较多种宽度，检查尖峰是否随宽度变化。[示例：横向计数条的轮廓与填充](../examples/01-frequency.md)

## [1.5 查看变量之间的关系](https://r4ds.hadley.nz/data-visualize.html#visualizing-relationships)

先明确比较的是同一个体的成对测量、各组内数值分布，还是不同组的样本构成，再分配坐标、颜色和分面。

### [1.5.1 一个数值变量和一个类别变量](https://r4ds.hadley.nz/data-visualize.html#a-numerical-and-a-categorical-variable)

按物种并排画体重箱线图。箱上下边为第 75、25 百分位，箱长为四分位距 IQR，中线为中位数。两侧须延伸至距相应箱边 1.5 IQR 范围内最远的实际观测，超界点单独显示，需结合测量背景判断。Gentoo 中位体重较高，另外两组中位数接近。要比较重叠与轮廓，可按物种映射密度曲线颜色和填充，在 `aes()` 外设定统一的 `alpha`（0 全透明、1 不透明）或 `linewidth`。[示例：体重的箱线图和密度图](../examples/01-species-mass.md)

### [1.5.2 两个类别变量](https://r4ds.hadley.nz/data-visualize.html#two-categorical-variables)

横轴用岛，填充用物种，默认堆叠柱保留人数。要比较样本量不同的岛上物种组成，用 `position = "fill"` 使各柱合计为 1，并将纵轴标为比例。书中称三个岛 Adelie 数相等；从数据逐岛核对实际为 44、56、52，宜读成数量相近。样本中 Gentoo 仅见于 Biscoe，Chinstrap 仅见于 Dream，Torgersen 只有 Adelie。[示例：核对计数与条件比例](../examples/01-island-denominator.md)

### [1.5.3 两个数值变量](https://r4ds.hadley.nz/data-visualize.html#two-numerical-variables)

散点图保留每对观测的位置，可判断关系的方向、弯曲程度和散布。将拟合层叠在点上可概括趋势，同时保留个体偏离趋势的程度。[示例：鳍长与体重](../examples/01-trend.md)

### [1.5.4 三个以上变量](https://r4ds.hadley.nz/data-visualize.html#three-or-more-variables)

物种用颜色、岛用点形时，点重叠会妨碍辨认。可用 `facet_wrap(~island)` 按岛分成小图，让颜色和形状都指示物种。每面只显示该岛的记录；在一致的坐标尺度上，比较同一趋势是否在不同岛重复出现。[示例：用同尺度分面检查组内趋势](../examples/01-bill-facets.md)

### [1.5.5 练习：读出分组与分母](https://r4ds.hadley.nz/data-visualize.html#exercises-2)

`mpg` 有 234 条记录、38 个车型。其中 `cyl` 是气缸数，6 缸比 4 缸多两个，属于离散数值变量。`drv` 中的 `"4"` 表示四轮驱动，应与前驱、后驱一起作为类别。根据字段的测量含义选择映射；连续量可以用颜色渐变或点大小表示，默认形状标度用于离散水平，`linewidth` 控制线宽，点的大小用 `size`。同一离散变量映射到点形和颜色可辅助辨认，若两图例标题不同会分开，可用 `labs()` 给两项相同的名称。企鹅喙的分组散点说明混合样本可能掩盖组内趋势。对堆叠比例柱，交换 x 与 fill 会改变分母，应明确图中是“每岛的物种构成”还是“每个物种的岛屿构成”。[示例：喙的总体与组内关系](../examples/01-bill-facets.md)；[示例：交换分母](../examples/01-island-denominator.md)

## [1.6 保存图形](https://r4ds.hadley.nz/data-visualize.html#sec-ggsave)

`ggsave()` 默认保存最近的图，相对文件名落在当前工作目录。为使输出可重复，传入图对象、宽高和单位；否则尺寸受设备影响。若图随文字和代码一同更新，可在 Quarto 报告中生成。[示例：把指定图保存为 PDF](../examples/01-export.md)

### [1.6.1 练习：确认导出哪一幅图](https://r4ds.hadley.nz/data-visualize.html#exercises-3)

先显示车辆类别图，再显示市区与高速燃油经济性散点图，两轴均表示每加仑燃油行驶的英里数，此时省略 `plot` 会保存散点图。文件扩展名通常决定导出设备，`.pdf` 与 `.png` 分别生成对应格式；其他格式查 `?ggsave`。[示例：检查最近图与显式导出](../examples/01-export.md)

## [1.7 常见问题](https://r4ds.hadley.nz/data-visualize.html#common-problems)

控制台行首为续行提示符 `+`，说明表达式尚未结束，检查括号、引号，必要时在 RStudio 按 Esc 取消。跨行添加图层时，将连接用的 `+` 放在上一行末尾。错误涉及某个 geom 时，检查它所需的映射，再从 `?函数名` 或 RStudio 的 F1 打开帮助并查看 Examples；仍有疑问时用完整错误消息检索。

## [1.8 小结](https://r4ds.hadley.nz/data-visualize.html#summary)

先让一个点、条或箱对应清楚的观测或统计量，再用图层、映射和分面比较分布与关系。本章用企鹅图搭起基本语法，第 9–11 章进一步讨论图层、探索性分析和图形沟通。
