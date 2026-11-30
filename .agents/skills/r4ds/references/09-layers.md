# 第 9 章　图层

## [9.1 引言](https://r4ds.hadley.nz/layers.html#introduction)

同一张图可以同时回答“观测落在哪里”和“总体趋势如何”。分别决定每层用哪些行、是否汇总、用什么标记显示，再决定各层怎样共用坐标和面板。[9.1.1 准备](https://r4ds.hadley.nz/layers.html#prerequisites)中加载 tidyverse；本章示例只需 ggplot2。

## [9.2 视觉属性映射](https://r4ds.hadley.nz/layers.html#aesthetic-mappings)

汽车数据 `mpg` 中，`displ` 是发动机排量（升），`hwy` 是公路燃油经济性（英里/加仑），`class` 是车型类别。`hwy` 越大，行驶相同距离所需燃油越少。

在 `aes()` 内指定变量或逐行表达式，如 `colour = displ < 5`，ggplot2 会按标度给值分配颜色，并用图例说明对应关系；位置映射由坐标轴说明。在几何对象的参数中设置 `colour = "blue"` 才会统一画成蓝色。把字符串放进映射会创造一个类别，其显示颜色取决于标度。

先判断变量是否有顺序。无序类别用颜色区分；大小和透明度容易暗示等级。默认离散形状标度只分配六种点形；将七类车型映射到形状，会使第七类 SUV 的 62 个观测无法绘制。遇到移除行的警告也应查标度。点形 0–14 用轮廓色，15–20 用实心颜色，21–25 可独立控制边色 `colour`、填色 `fill` 和边宽 `stroke`。固定点大小以毫米表示。[点形图](https://r4ds.hadley.nz/layers.html#fig-shapes) · [9.2.1 练习](https://r4ds.hadley.nz/layers.html#exercises)

## [9.3 几何对象](https://r4ds.hadley.nz/layers.html#sec-geometric-objects)

散点保留单条观测的位置，平滑线把多条观测合成拟合趋势，`se = FALSE` 可隐藏拟合均值的不确定性带。线可以用线型编码，点可以用形状编码。离散映射通常也确定组别，所以放置映射的位置会改变拟合的样本。共同的 x、y 放在 `ggplot()`，只用于点的颜色放在点层，便能给点分组着色并画一条总体趋势线。`aes(group = drv)` 只要求按驱动方式分别拟合；若还要读出各线代表哪一组，再映射颜色或线型。`show.legend = FALSE` 只隐藏该层的图例贡献。[示例：保留总体趋势](../examples/09-overall-trend.md)

局部映射可以补充或覆盖继承的属性，局部 `data` 可以换掉该层的输入。例如先画全体，再用只含双座车型的数据叠画醒目的空心圈，背景仍保留所有车型。比较分布时，直方图与密度曲线适合找多峰和偏态，箱线图便于找潜在离群点；箱须外的观测仍需回到数据解释。多组密度可用 ggridges 的 `geom_density_ridges()` 分行叠放，必要时让组别同时决定纵向位置、填色与边色。[9.3.1 练习](https://r4ds.hadley.nz/layers.html#exercises-1)

## [9.4 分面](https://r4ds.hadley.nz/layers.html#facets)

点太密或组别多时，按类别拆面板可减轻遮挡，同时会分开原来能直接对照的点。`facet_wrap(~cyl, nrow = 2)` 将观测按气缸数拆分后折成两行；对连续量直接分面会为每个不同值生成面板。`facet_grid(drv ~ cyl)` 以驱动方式为行、气缸数为列，空格表示该组合无观测。`.` 占位可以只排一列或一行。要比较不同组在横轴上的分布，把面板上下对齐可共用同一横向位置作为参照。

默认固定轴域适合比较绝对水平。若各组的取值跨度相差很大，可用自由标度看组内结构，但相同的图上距离可能代表不同数值。在网格中，`free_x` 允许不同列有不同横轴，`free_y` 允许不同行有不同纵轴，`free` 同时放开两者，同列横轴和同行纵轴仍共享。[9.4.1 练习](https://r4ds.hadley.nz/layers.html#exercises-2)

## [9.5 统计变换](https://r4ds.hadley.nz/layers.html#statistical-transformations)

从图上的一个标记反推其统计单位。散点常对应原始行；`geom_bar()` 默认用 `stat_count()`，按离散位置及分组计数；直方图与频数多边形先分箱再计数；平滑线显示拟合预测；箱线图显示中位数、上下四分位数、须与潜在离群点。每个 geom 有默认 stat，每个 stat 也有默认 geom。显式指定通常有三种理由。

- 已有汇总高度时，用 `geom_col()` 或 `geom_bar(stat = "identity")` 直接取 y。对汇总表使用默认的 `geom_bar()` 时，同时映射类别 x 和高度 y 会报错，因为 `stat_count()` 只接受其中一个位置变量。只映射类别 x 时，它会重新计算各类在汇总表中的行数；每类只有一行时，所有柱高都是 1。
- 要映射计算出的变量，先查该 stat 帮助页的 Computed variables，再用 `after_stat()` 取值。例如展示各类别占全部样本的比例，需让 `prop` 在同一组内计算；按 x 类别各自计算会得到一排 100%。[示例：核对比例分母](../examples/09-proportion-denominator.md)
- 要让读者直接看出计算了什么，可用 `stat_summary()` 给每个 x 的 y 计算中位数、最小和最大值。默认点线范围图的点表示中位数，线表示这里指定的全距，与标准误或置信区间含义不同。[9.5.1 练习](https://r4ds.hadley.nz/layers.html#exercises-3)

## [9.6 位置调整](https://r4ds.hadley.nz/layers.html#position-adjustments)

柱子的 `colour` 控制边框，`fill` 控制内部。用另一类别填色时，每段代表横轴类别与填色类别的一种组合。默认 `stack` 堆叠，柱顶显示总数；`fill` 将每根柱归一到 1，适合比较各横轴类别内部的构成；`dodge` 使子组并列并共用零基线，便于比较绝对数。`identity` 保留原位置，会令柱子相互遮住，可设置透明度或仅画轮廓。区分统计变换与位置调整：前者计算每段的数值，后者决定这些数值怎样排列。

取整后的连续值也会堆在相同坐标。`geom_point()` 默认保留位置；`mpg` 的 234 行只有 126 种排量与公路燃油经济性坐标组合。用 `geom_jitter(width = ..., height = ...)` 给显示位置加入轻微扰动，限制在测量分辨率附近；要保留某轴的精确读数，将该方向扰动设为零。若关心重合的次数，`geom_count()` 用点面积表达同一位置的记录数。[9.6.1 练习](https://r4ds.hadley.nz/layers.html#exercises-4)

## [9.7 坐标系](https://r4ds.hadley.nz/layers.html#coordinate-systems)

默认笛卡尔坐标将 x、y 独立定位。两个轴用同一单位时，`coord_fixed(ratio = 1)` 让一个单位在横纵方向具有相同长度；加上 `geom_abline(slope = 1, intercept = 0)` 可据点落在等值线的哪侧比较两个测量。绘制经纬度多边形时按边界标识分组，书中用 `coord_quickmap()` 近似调整经纬度纵横比，`coord_map()` 则按投影变换坐标。

`coord_polar()` 可把等宽分类柱弯成等角扇区，其半径代表柱高；若把单根堆叠柱的高度映射到角度（`theta = "y"`），则扇区角度表示各部分所占比例。两种图读数的部位不同。[9.7.1 练习](https://r4ds.hadley.nz/layers.html#exercises-5)

## [9.8 分层图形语法](https://r4ds.hadley.nz/layers.html#the-layered-grammar-of-graphics)

核对一个图层时，顺着“哪些原始行进入这一层、按什么组计算哪些值、一个几何标记对应什么、数值映射到哪些属性、重叠时如何摆放”逐项读。整张图再统一决定坐标系和分面。模板有七个要素：数据、映射、几何对象、统计变换、位置调整、坐标系和分面；主题另管整体外观。增加图层可更换前五项，无需重新定义全图。

## [9.9 小结](https://r4ds.hadley.nz/layers.html#summary)

需要新几何对象时，书中建议先查已有扩展；需要查看可用图层及默认参数时，查 ggplot2 函数参考。主题见第 11 章。[扩展目录](https://exts.ggplot2.tidyverse.org/gallery/) · [ggplot2 函数参考](https://ggplot2.tidyverse.org/reference/)
