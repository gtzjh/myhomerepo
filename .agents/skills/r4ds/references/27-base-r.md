# 27　读懂基础 R 工作流

## 27.1　基础函数的使用场合

读旧代码时，先认清函数接收的是整张表、列向量还是列表，再对照熟悉的 tidyverse 操作。书中用 tidyverse 对照语义，基础索引、循环和汇总本身无需加载该包。两套写法可以混用。[27.1 简介](https://r4ds.hadley.nz/base-R.html#introduction) · [27.1.1 前置条件](https://r4ds.hadley.nz/base-R.html#prerequisites)

## 27.2　用单方括号选取多个元素

### 27.2.1　向量

正整数指定取值位置，可重排和重复，因而结果甚至可以长于原向量。负整数删除指定位置。命名向量可用字符下标按名字取值，同样允许重复。空下标 `x[]` 保留全部元素。逻辑下标逐位置保留 TRUE 对应的值，FALSE 跳过，NA 产生未知结果；若只需确定命中的值，应显式处理 NA。[按清单重复取值](../examples/27-repeat-index.md) · [官网](https://r4ds.hadley.nz/base-R.html#subsetting-vectors)

### 27.2.2　数据框

`df[rows, cols]` 分别选择行、列，逗号一侧留空就保留那一维。方括号不会自动把条件里的变量解析为表内列，应写明来源，如 `df$value`。基础 data.frame 只选一列时通常降为列向量；若下游接受二维表，用 `drop = FALSE` 保持维度。tibble 的单方括号始终保留表结构。[筛选并保留一列表](../examples/27-filter-missing.md) · [官网](https://r4ds.hadley.nz/base-R.html#subsetting-data-frames)

### 27.2.3　对应的 dplyr 操作

- `filter()` 只保留条件为 TRUE 的行。用基础下标表达时，可先排除未知条件，或用 `which(condition)` 取得 TRUE 的位置。
- `arrange()` 对应把 `order()` 产生的排列传给行下标。多个排序键按传入次序破除并列；全部降序可用 `decreasing = TRUE`，单个键需要逆序可对该键使用负秩，并另行明确缺失值排位。
- `select()` 和 `relocate()` 都可借助有序列名向量表达。手写列序模拟移动时，需列全仍要保留的列。
- `subset(df, 条件, 列)` 可同时筛行和选列，表达式中能直接写列名。对分组表按组计算条件、用 `starts_with()` 等助手选列时，应保留对应的 dplyr 语义。[官网](https://r4ds.hadley.nz/base-R.html#dplyr-equivalents)

### 27.2.4　检查删选条件的边界

选偶数位置要对位置序列运算，选偶数观测才对值取模。丢弃末项先考虑空输入。特别留意 `-which(condition)`：没有 TRUE 时得到空整数下标，选出的向量也为空；若条件含 NA，它与逻辑取反对未知位置的处理也不同。[复现空下标](../examples/27-empty-exclusion.md) · [官网](https://r4ds.hadley.nz/base-R.html#exercises)

## 27.3　用双括号和美元符提取单个元素

### 27.3.1　数据框的列

`df[[2]]` 按位置提取一列，`df[["mass"]]` 与 `df$mass` 按名取列。若名称存在变量 `field` 中，用 `df[[field]]`。列可直接传给 `max()`、`levels()` 等函数；管道中可用 `pull()` 按名或位置取得列。通过 `df$new <- ...` 或双括号赋值可建立新列。旧代码中的 `transform()`、`within()` 也可生成更新后的表，`with()` 则在列名上下文计算表达式。[官网](https://r4ds.hadley.nz/base-R.html#data-frames)

### 27.3.2　列名匹配

基础 data.frame 的 `$` 会匹配唯一前缀，列名变动可能让缩写指向意外的列；找不到匹配一般静默返回 NULL。tibble 要求完整列名，通过 `$` 访问不存在的列会给警告并返回 NULL。[核对缩写列名](../examples/27-column-name.md) · [官网](https://r4ds.hadley.nz/base-R.html#tibbles)

### 27.3.3–27.3.4　列表和边界检查

列表的 `[` 保留外层容器，即使只选一个成员，结果仍是列表。`[[` 或 `$` 取出成员本身，少一层包装；成员自身仍可能是列表。同一原则解释了 `df["mass"]` 与 `df[["mass"]]` 的不同。调试嵌套结构时，用 `str()` 核对每一步。用单个越界正整数做 `[[` 下标会报错；用不存在的名字做 `[[` 下标，列表返回 NULL，命名原子向量报错。读多层下标时每一步都须先确定当前对象类型。[取得嵌套批次的读数](../examples/27-nested-member.md) · [官网列表](https://r4ds.hadley.nz/base-R.html#lists) · [边界练习](https://r4ds.hadley.nz/base-R.html#exercises-1)

## 27.4　apply 函数族

数据框由列组成，`lapply(df, f)` 把每列传给函数并返回列表，对应 `purrr::map()` 的常见用法。purrr 另有进度显示和失败元素定位。要实现类似 `across()` 的更新，先选择目标列，再将各列结果按位置写回。交互检查可用 `sapply()` 自动简化；输入形状变化时结果可能变成列表或矩阵，可复用函数中以 `vapply()` 指定返回类型及长度，如 `logical(1)`。purrr 的相关简化函数是 `map_vec()`。[仅换算数值列](../examples/27-numeric-columns.md) · [官网](https://r4ds.hadley.nz/base-R.html#apply-family)

`tapply(x, group, f)` 适合单项分组汇总，单个分组因子和标量汇总通常得到带组名的一维数组，可按组名取值。需要把多个分组变量和多个指标放回同一张表时，分组后 `summarize()` 更直接。矩阵和数组可用 `apply()` 指定沿行或列计算；对异质数据框用 `apply(df, 2, f)` 会先转矩阵，可能把数值也转成字符，逐列保留原类型应使用 `lapply()`。[按区查询均值](../examples/27-group-mean.md)

## 27.5　for 循环

每个元素仅触发副作用（如逐文件追加内容）时，直接遍历元素，与 `walk()` 的用途相同。需要收集结果时，先按输入长度分配列表，用 `seq_along()` 遍历位置并写入同一下标，空输入也能自然跳过循环。每次读取一张表时可在结束后用 `do.call(rbind, parts)` 一次拼接，先保证各表列可对齐。逐圈向增长中的表反复 `rbind()` 会重复复制已有结果，数据量增加后尤其耗时。[收集多批读数](../examples/27-collect-batches.md) · [官网](https://r4ds.hadley.nz/base-R.html#for-loops)

## 27.6　基础绘图

快速探索一个数值变量的分布可读作 `hist(df$value)`，两数值变量的关系可读作 `plot(df$x, df$y)`。两者直接接收提取出的向量。读直方图注意分箱边界，读散点图同时看方向、离散程度和稀疏区域。书中钻石示意图显示重量右偏、重钻少见，价格随重量升高且散布变宽。ggplot2 在自动生成图例等方面提供统一接口。[复核直方图频数](../examples/27-histogram.md) · [官网](https://r4ds.hadley.nz/base-R.html#plots)

## 27.7　总结

编写函数前先确定输入单位和输出形状。基础 R 常把列向量作为独立实参；需要保持表、提取向量或保留嵌套层级时，相应选择索引和迭代接口，使下游收到预期类型。[官网](https://r4ds.hadley.nz/base-R.html#summary)
