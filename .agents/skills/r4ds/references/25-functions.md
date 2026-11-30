# 第 25 章 函数

## [25.1 何时提取函数](https://r4ds.hadley.nz/functions.html#introduction)

当同一段计算已有三份副本，书中建议考虑为它取名。逐份对照变化的输入，尤其留意只改了一半的列名；把共同计算收进一个函数后，修正一次就能作用到所有调用。判断接口时先问调用者需要哪个结果：每行一个值、每组一行的表，还是能继续加图层的图。

[25.1.1 准备](https://r4ds.hadley.nz/functions.html#prerequisites)中原书用 tidyverse 和 nycflights13 演示。下列示例自带小数据。

## [25.2 向量函数](https://r4ds.hadley.nz/functions.html#vector-functions)

- [25.2.1 编写](https://r4ds.hadley.nz/functions.html#writing-a-function)　先取一列，使计算能在管道外独立运行。把各副本中随调用变化的值设为形参，把共同的表达式写入函数体，最后一个表达式的值即返回值。用能手算的数和一个缺失值核对结果，再放回 `mutate()`。
- [25.2.2 改进](https://r4ds.hadley.nz/functions.html#improving-our-function)　缩放到 0–1 时，一次 `range()` 即可取得两端。若上界是无穷，有限值可能全被压到 0；用有限值估计两端能保留它们之间的距离。此时原位置的无穷仍是无穷，缺失仍是缺失。仅一个有限数值水平时分母为零，需由分析目的决定常数列的口径。[示例：按有限观测缩放](../examples/25-rescale-finite.md)
- [25.2.3 返回等长向量的变换](https://r4ds.hadley.nz/functions.html#mutate-functions)　用在 `mutate()` 的等长向量函数保留行对应关系；等长逻辑向量还可供 `filter()` 筛行。标准分数用整列或当前组的均值居中，再除以相应的标准差；截断只替换区间外的值。字符转换也要保留各位置：如只替换首字母，或在去掉百分号、货币符号和千位逗号前先标记百分数，以便仅对百分数除以 100。将特殊数码改成缺失值须依据该数据的编码说明。
- [25.2.4 汇总](https://r4ds.hadley.nz/functions.html#summary-functions)　供 `summarize()` 调用的函数把每组向量收成一个值。列举组内名称可合并成一个字符串；缺失数可用 `sum(is.na(x))`。变异系数用标准差除以均值，需让两个计算共享同一个 `na.rm`；均值为零时无法据此比较。计算平均绝对百分比误差时，观测与预测须逐项配对，实测零值会使相对误差无定义。书中计算式返回比例，按百分数呈现时需换算。
- [25.2.5 练习提示](https://r4ds.hadley.nz/functions.html#exercises)　提炼前先写下输出长度、单位和特殊输入的含义。例如把两个向量里**同一位置**均缺失的条目数作为一个汇总，必须先按同一批记录对齐。

## [25.3 数据框函数](https://r4ds.hadley.nz/functions.html#data-frame-functions)

多个动词经常成组出现时，以数据框为第一参数可直接接入管道。按函数承诺返回表或提取的向量。

- [25.3.1 间接引用](https://r4ds.hadley.nz/functions.html#indirection-and-tidy-evaluation)　在 dplyr 的数据掩蔽环境里，裸名首先查找数据列。封装 `group_by(group_var)` 时，输入恰有 `group_var` 列甚至会安静地按错误的列分组。用 `group_by({{ group_var }})` 转交调用者写的表达式。
- [25.3.2 判断哪些参数需转交](https://r4ds.hadley.nz/functions.html#sec-embracing)　查被包装函数**对应形参**的文档。`<data-masking>` 可写对列的计算或筛选条件，`<tidy-select>` 可写列范围、名称模式或组合，两者均可用 `{{ }}` 转交。给普通形参传值时可直接写 `count(sort = sort)` 或 `geom_histogram(binwidth = width)`。这一原则应用到筛选条件时，要区分数据列和函数形参：若数据中也有 `limit` 列，`filter({{ x }} > limit)` 会按每行的列值比较。要使用函数形参指定的统一阈值，写 `filter({{ x }} > .env$limit)`。
- [25.3.3 常见用途](https://r4ds.hadley.nz/functions.html#common-use-cases)　汇总函数可接收已分组表，并接受对列的计算表达式；同时报告总数和缺失数，便于解释剔除缺失后的统计量。书中建议在返回每组结果时用 `.groups = "drop"` 显式解除分组。类别计数再除以计数之和得到比例，先明确当前分组对应的分母。若需返回满足条件的唯一值，可转交条件给 `filter()`，再用同一列去重、排序。专用于固定数据集的子集函数可保留识别行所需的键列，再加上调用者选择的字段。[示例：按组汇总观测表达式](../examples/25-grouped-mean.md)
- [25.3.4 在计算上下文选多列](https://r4ds.hadley.nz/functions.html#data-masking-vs.-tidy-selection)　`group_by(c(a, b))` 会拼接列值，长度变为两倍；`group_by(pick({{ keys }}))` 才能把调用者指定的多列作为联合键。制作列联表时同样可先用 `pick()` 选择行、列维度，计数后交给 `pivot_wider()`，用 `names_from` 选列维度、`values_from` 选计数，缺少的组合填 0。零表示在这些已呈现的类别中未观察到该组合。[示例：按复合键计算缺测次数](../examples/25-missing-by-keys.md)
- [25.3.5 练习提示](https://r4ds.hadley.nz/functions.html#exercises-1)　筛出符合条件的记录与按组计算这类记录的数量有不同的输出粒度。封装前明确哪些列或条件由调用者指定，哪些仅为普通阈值；需接受任意多个分组表达式时，可用 `...` 转交给计数动词。

## [25.4 绘图函数](https://r4ds.hadley.nz/functions.html#plot-functions)

`aes()` 使用数据掩蔽，映射列时转交 `{{ var }}`；图层的固定组距作为普通实参。返回 ggplot 对象，调用者可用 `+` 补标题、坐标或图层。

- [25.4.1 增加变量](https://r4ds.hadley.nz/functions.html#more-variables)　分别转交横纵坐标。比较线性关系时，可在同一散点图叠加直线拟合与局部平滑，查看趋势在哪些范围偏离直线。点重叠严重时可用六边形分箱，在每个格内汇总第三个变量；颜色表示该统计量，解释时要交代格子大小与汇总方法。
- [25.4.2 合并整理和绘图](https://r4ds.hadley.nz/functions.html#combining-with-other-tidyverse)　按频数排列水平条形时，先用 `fct_infreq()` 排因子，再用 `fct_rev()` 让最高频出现在纵轴顶部。若在原列更新水平，用 `mutate({{ var }} := ...)` 生成调用者提供的列名。只对一部分记录作图时，先传递条件并筛行，之后的图层统计使用这个子集。
- [25.4.3 自动标签](https://r4ds.hadley.nz/functions.html#labeling)　用 `rlang::englue()` 同时插入映射表达式的名称（双花括号）和普通参数的值（单花括号），使标题随调用变化。[示例：标出直方图的变量与组距](../examples/25-histogram-label.md)
- [25.4.4 练习提示](https://r4ds.hadley.nz/functions.html#exercises-2)　图形封装可逐层核对：先确认映射正确，再叠加拟合、补标题，每步仍返回可扩展的图对象。

## [25.5 命名与排版](https://r4ds.hadley.nz/functions.html#style)

函数名通常用动词说明动作，参数名说明对象或尺度；熟悉的统计量及对象属性可以直接用名词。长名称若能说清做什么，值得保留。书中用大括号和两格缩进表示函数体层级，`{{ var }}` 内留空格以便辨认转交的表达式。[25.5.1 练习](https://r4ds.hadley.nz/functions.html#exercises-3)可用于核对命名：只看调用能否辨认匹配方向、输入角色和返回量。

## [25.6 延伸](https://r4ds.hadley.nz/functions.html#summary)

输入输出清楚后再决定复用层级：逐列计算用向量函数，多动词的转换用数据框函数，重复的图形映射及图层用绘图函数。把同一函数系统地用于多列见第 26 章；更多参数转交与绘图封装的文档见本节原书链接。
