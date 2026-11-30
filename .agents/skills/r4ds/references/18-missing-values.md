# 18 缺失值

## 18.1 引言

先确定观测单位。一次应有的测量可以有记录而测量值为 `NA`，也可以整行未录入。只对已有列调用 `is.na()` 会漏掉后一种。另有一种情形是分类定义了某个水平，样本里恰好没有该类成员。18.1.1 所用的表操作主要来自 dplyr、tidyr。[引言](https://r4ds.hadley.nz/missing-values.html#introduction) · [准备](https://r4ds.hadley.nz/missing-values.html#prerequisites)

## 18.2 显式缺失

表中已有行时，先弄清录入者如何使用空格或特殊编码，再决定是否改变单元格。[原书](https://r4ds.hadley.nz/missing-values.html#explicit-missing-values)

### 18.2.1 沿用上次记录

手工表格可能仅在一段记录的首行填写名称。保留录入顺序，对采用这种简写的列用 `tidyr::fill()`，默认向下传播最近的已知值；记录采用段末标注时可用 `.direction = "up"`。若不同批次各自录入，在批次内填充，避免名称跨批次传播。真正漏测的读数仍应保留 `NA`。[原书](https://r4ds.hadley.nz/missing-values.html#last-observation-carried-forward) · [恢复省写的样点名](../examples/18-fill-site.md)

### 18.2.2 固定值

记录规范明确“空白表示零次”时，`dplyr::coalesce(count, 0L)` 保留原有计数，仅在缺失处取零。反过来，旧软件可能用某个数值代表未知。若全文件采用同一保留编码，读取时可将它加入 `readr::read_csv(na = ...)` 的缺失标记；若某列的 99 代表缺失、另一列的 99 是实测值，应只对前者用 `dplyr::na_if(x, 99)`。替换方向由字段定义决定。[原书](https://r4ds.hadley.nz/missing-values.html#fixed-values)

### 18.2.3 NaN

`0 / 0`、`Inf - Inf` 或实数域的 `sqrt(-1)` 等运算会产生 `NaN`。它和数值型 `NA` 都会通过 `is.na()` 检查，与普通数值比较也都会得到 `NA`。若要追踪计算中产生的未定义结果，用 `is.nan()` 单独标记，再回看产生该结果的输入。[原书](https://r4ds.hadley.nz/missing-values.html#nan)

## 18.3 隐式缺失

判断“一行缺失”要先给出预期键。例如每站每月应有一行时，表中某站某月的读数为空，与该站该月完全没有记录，可以分别计数。[原书](https://r4ds.hadley.nz/missing-values.html#sec-missing-implicit)

### 18.3.1 宽长转换

`pivot_wider()` 展开后，每个已出现的行键与列键交叉处都要占一个格子。原来没有观测的组合可因此显示为 `NA`，与原来显式缺失的格子无法直接区分。回转为长表时默认保留空格；只有空格确实源于表格布局时才使用 `values_drop_na = TRUE`，否则真正漏测的观测行也会一起消失。[原书](https://r4ds.hadley.nz/missing-values.html#pivoting)

### 18.3.2 补齐预期组合

对本来就应交叉出现的键，用 `complete(site, month)` 把缺行补进长表。若某个月份在所有站都没出现，应提供计划月份，如 `month = 1:12`。若已知首尾齐全且间隔固定，用 `tidyr::full_seq(month, 1)` 填补范围内部的缺口。站点分期启用时，逐站的采样计划才是合法键表，可将其与观测按键 `full_join()`，同时保留计划外记录供复核。[原书](https://r4ds.hadley.nz/missing-values.html#complete) · [区分漏报与漏测](../examples/18-complete-months.md)

### 18.3.3 用连接发现缺行

若要知道观测中出现的哪些编号没有对应档案，先以 `distinct()` 取观测编号，再对档案键作 `anti_join()`。每个未匹配编号只列一次。交换左右表则回答“哪些档案未被观测用到”。[原书](https://r4ds.hadley.nz/missing-values.html#joins)

### 18.3.4 未匹配记录是否集中于某组

需要解释缺档模式时，保留观测表中的分组字段，再按组统计未匹配的记录或不同编号。注明分母及计数单位，同一编号的反复出现会影响两种统计的解读。[原书练习](https://r4ds.hadley.nz/missing-values.html#exercises)

## 18.4 因子和空组

想在表和图里呈现样本数为零的类别，先用因子水平声明所有类别。默认计数会略去空组；`count(category, .drop = FALSE)` 保留水平并显示零。ggplot2 离散轴默认也略去未见水平，`scale_x_discrete(drop = FALSE)` 可保留刻度，该位置不会凭空多出观测。[原书](https://r4ds.hadley.nz/missing-values.html#factors-and-empty-groups)

用 `group_by(category, .drop = FALSE)` 汇总空组时，函数收到长度为零的向量。一行缺测则有一个元素，组内行数为 1。对空数值向量，均值为 `NaN`（0/0），标准差为 `NA`，最小值、最大值分别为 `Inf` 和 `-Inf`，后两者保证合并另一组极值时仍能取到实际数据的极值。报告中可先汇总实际出现的组，再用 `complete()` 补齐水平；新增行默认连计数也是 `NA`，可仅把已知的空组计数填零，其他统计量留空。[空组汇总示例](../examples/18-empty-groups.md)

## 18.5 小结

选择检查依据时，单元格用字段定义和录入规则解释，缺行用预期键或参照表识别，空组用因子水平识别。重塑或汇总之前记录需要区分的缺失来源，否则不同来源可能得到相同输出。[原书](https://r4ds.hadley.nz/missing-values.html#summary)
