# 第 05 章　数据整理

## 5.1 整理解决什么问题

同一套观测可以有多种表格布局。先把布局调整到下游函数所需的形式，计算、汇总和绘图就能共用一张表。透视操作改变观测值的排列位置；选择删除缺失行或合并重复值则会改变记录的范围或含义。[原书 5.1](https://r4ds.hadley.nz/data-tidy.html#introduction)

### 5.1.1 工具

两个透视函数来自 tidyr，加载 tidyverse 也可使用它们。[原书 5.1.1](https://r4ds.hadley.nz/data-tidy.html#prerequisites)

## 5.2 定义一行代表什么

先用一句话描述观测单位，例如“某国某年的统计”。每个变量占一列，每个观测占一行，每个单元格存一个值。以国家和年份为键时，病例数与人口数各自成列，逐行相除时分母便与分子对齐；按年份求病例总数、按国家连接历年病例数，也都可以直接使用这些列。统一布局让不同工具能接续使用，列向量则让 R 一次即可计算所有行。[原书 5.2](https://r4ds.hadley.nz/data-tidy.html#sec-tidy-data)

### 5.2.1 用计算检验观测单位

试着算每万人病例数。如果病例与人口分占两行，按国家和年份配对。指标类型（`type`）决定将该行的数值（`count`）填入病例数列还是人口数列。如果两数被拼成一个带斜线的字符串，先分开并转成数值。得到同一国家同一年的两项数据后，再用病例数除以人口数乘一万。[原书 5.2.1](https://r4ds.hadley.nz/data-tidy.html#exercises)

## 5.3 转成长表

录入表常把轮次、时期或类别排在表头，方便横向填写。先根据采集设计识别观测单位及变量；若同一列名有多种解释，向数据提供方确认。随后决定哪些信息留作标识、哪些表头需要转入行中。[原书 5.3](https://r4ds.hadley.nz/data-tidy.html#sec-pivoting)

### 5.3.1 表头存放变量值

用 `pivot_longer()` 的 `cols` 按 tidyselect 语法选择待展开列。`names_to` 指定接收原列名的新列，`values_to` 指定接收单元格值的新列，新名称写成字符串。周次若写成 `wk10`，可用 `readr::parse_number()` 取第一个数，再按周次先后排序或绘图。书中的排名图按曲目连线、反转排名轴，让第 1 名居上；超过 20 周仍在榜的曲目很少。若宽表为未发生的轮次预留了空格，`values_drop_na = TRUE` 可去掉这些行；已发生却漏记的轮次应保留，否则下游会低估观测次数。[原书 5.3.1](https://r4ds.hadley.nz/data-tidy.html#sec-billboard) · [示例：展开预排轮次](../examples/05-visit-rounds.md)

### 5.3.2 追踪每个单元格的去向

最简单的情形是将 n 行的 k 个同类测量列并成一个值列。保留缺失时，应得到 n × k 行。每个原行的标识复制 k 次，各测量列名在每个原行内出现一次。默认顺序先展开同一原行的各列，每个原测量值只搬一次。核对一个标识、一组列名及其值，能发现误选的列。[原书 5.3.2](https://r4ds.hadley.nz/data-tidy.html#how-does-pivoting-work)

### 5.3.3 一个表头含多个分类值

若每列表示多个分类条件的组合，如诊断方式、性别和年龄段，把 `names_to` 写成按原标签次序排列的名称向量，再用 `names_sep` 给出分隔符。类别编码可能带前导零，应按它的分类含义解读。若字段没有固定分隔符，可用 `names_pattern` 的正则捕获组匹配各部分。展开后每一行的值对应标识和全部分类条件的组合。[原书 5.3.3](https://r4ds.hadley.nz/data-tidy.html#many-variables-in-column-names) · [示例：拆分样方计数表头](../examples/05-count-classes.md)

### 5.3.4 一个表头兼有指标名和分类值

若表头的一部分决定测量指标，另一部分标记轮次，把指标所在位置在 `names_to` 中写为 `".value"`。tidyr 会据此命名多个输出值列，覆盖 `values_to` 的作用。属于同一标识和轮次的不同指标对齐在一行，数值、日期或文本可各保留自身类型。此时 `values_drop_na = TRUE` 仅删除所有值列均缺失的行；仍应先判断该行是否代表真实观测。[原书 5.3.4](https://r4ds.hadley.nz/data-tidy.html#data-and-variable-names-in-the-column-headers) · [示例：对齐各轮测量记录](../examples/05-paired-readings.md)

## 5.4 转成宽表

当目标是一行一个机构而原表一行一个机构指标时，用 `pivot_wider()` 将指标代码交给 `names_from`、测量值交给 `values_from`。可先用 `distinct()` 浏览指标代码与说明的对应关系，再给难懂的代码起简明列名。默认其余列共同作为行标识。指标说明随指标变化时，保留它作标识会把同一个机构拆成多行，结果出现大量空格。显式设置 `id_cols`，只保留定义目标行的标识列。[原书 5.4](https://r4ds.hadley.nz/data-tidy.html#widening-data) · [示例：每个站点整理成一行](../examples/05-station-metrics.md)

### 5.4.1 检查空格与重键

可将展宽理解为先用行标识的不同组合建立行、用指标的不同取值建立列，再按二者组成的键填值。未出现的组合默认成为显式 NA，不能直接解释成零。若一个键有多条记录，默认会给出警告并生成列表列。先按行标识与指标计数，定位频次大于一的组合。根据原始记录修正错误、补上遗漏的轮次标识，或在确实需要汇总时明确汇总函数；选择 `values_fn = list` 可有意保留整组数值。[原书 5.4.1](https://r4ds.hadley.nz/data-tidy.html#how-does-pivot_wider-work) · [示例：定位占用同一目标格的记录](../examples/05-repeated-key.md)

## 5.5 根据下一步分析选布局

跨轮次比较同一指标时，各轮次放在一列便于分组；同一次观测的两个指标需要逐行相除时，并排放在两列更直接。观测单位取决于问题，允许在不同计算阶段切换长宽表。更复杂的透视模式可查 `vignette("pivot", package = "tidyr")`。[原书 5.5](https://r4ds.hadley.nz/data-tidy.html#summary)
