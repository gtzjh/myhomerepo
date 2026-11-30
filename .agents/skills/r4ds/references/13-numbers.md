# 第 13 章　数值

## [13.1 数值列](https://r4ds.hadley.nz/numbers.html#introduction)

先分清行级变换与组级汇总。前者通常给每行产生一个值，后者把一组观测缩成一个值。

### [13.1.1 准备](https://r4ds.hadley.nz/numbers.html#prerequisites)

基础 R 提供算术和多数统计函数。章节使用 tidyverse 组织表格、用 nycflights13 演示航班数据。

## [13.2 从文本读取数字](https://r4ds.hadley.nz/numbers.html#making-numbers)

数字可能来自表头转长表或导入后的字符列。字段约定只有数字时用 `readr::parse_double()`，科学记数法也可解析；预期有币种、千分位或百分号时，`parse_number()` 提取首个数值。先确认单位及地区小数点、分组符约定。百分号被移除后若要得到比例需再除以 100。 [百分比文本怎样变成可计算的比例？](../examples/13-parse-percentage.md)

## [13.3 计数](https://r4ds.hadley.nz/numbers.html#sec-counts)

`count(key)` 按键返回行数，`sort = TRUE` 将高频项排在前面，交互核查可用 `print(n = Inf)` 看全表。需要同时报告其他统计量时，用分组汇总中的 `n()` 获取当前组的行数。`n_distinct(x)` 数不同取值，`count(key, wt = x)` 求各组权重之和，可通过 `name` 指明结果单位。`sum(is.na(x))` 数缺失记录，在本书航班数据中，缺失实际起飞时间用来识别取消。 [各站点一共接收了多少件货物？](../examples/13-weighted-count.md)

### [13.3.1 练习中的核对](https://r4ds.hadley.nz/numbers.html#exercises)

可用 `count(is.na(x))` 同时观察缺失与非缺失的行数。拆开本地数据框的加权计数时，按键分组后用 `sum(x, na.rm = TRUE)`，再按需排序。部分权重缺失时，只累加已知值；若一组权重全缺失，结果为 0，解释该组时应注明没有有效观测。

## [13.4 数值变换](https://r4ds.hadley.nz/numbers.html#numeric-transformations)

在 `mutate()` 中先判断每个新值需要当前行、同组全部观测，还是组内此前的观测。

### [13.4.1 算术与循环补齐](https://r4ds.hadley.nz/numbers.html#sec-recycling)

基础 R 的算术和比较会循环使用较短向量，例如用同一个换算系数处理整列。多数 tidyverse 函数只扩展长度为 1 的输入，但 `filter(month == c(1, 2))` 中的比较由基础 R 执行。长度为 2 的比较向量循环后，奇数行只与 1 比，偶数行只与 2 比；总行数为偶数时，漏选也没有警告。筛选多个候选值用 `%in%`。 [如何保留所有指定月份的记录？](../examples/13-membership.md)

### [13.4.2 行内最小值与最大值](https://r4ds.hadley.nz/numbers.html#minimum-and-maximum)

`pmin()` 和 `pmax()` 对齐各列的同一位置，`na.rm = TRUE` 允许只用该行已有观测。`min()`、`max()` 汇总所有给定值，在 `mutate()` 中所得单值会重复到本组所有行。 [两台传感器中每时刻较高的读数是多少？](../examples/13-row-max.md)

### [13.4.3 整除与余数](https://r4ds.hadley.nz/numbers.html#modular-arithmetic)

HHMM 编码除以 100 的整数商给出小时，余数给出分钟。比较分钟差或按时段舍入前先转为午夜后的分钟。图 13.1 按**计划**小时分组才能把已取消、没有实际起飞时间的航班计入分母。每组 `mean(is.na(dep_time))` 为取消比例，点大小表示航班数；图中比例大致到晚间上升，随后下降。 [怎样把 HHMM 时刻就近归到五分钟？](../examples/13-round-clock.md)

### [13.4.4 对数](https://r4ds.hadley.nz/numbers.html#logarithms)

正数跨数量级或呈指数增长时，对数可把倍数关系变成差值。作者建议用易解读的底数，`log2()` 增加 1 表示原值翻倍，`log10()` 增加 1 表示十倍。反变换分别为 `2^x`、`10^x`，自然对数 `log()` 对应 `exp()`。

### [13.4.5 舍入](https://r4ds.hadley.nz/numbers.html#sec-rounding)

`round(x, digits)` 以 10 的负 digits 次方为单位取最近值，负位数可取整到十、百或千。恰好居中时取偶数，1.5 和 2.5 均至 2。`floor()` 向下，`ceiling()` 向上；按任意正步长取整，先除以步长，取整后再乘回。

### [13.4.6 按区间分箱](https://r4ds.hadley.nz/numbers.html#cutting-numbers-into-ranges)

`cut()` 返回因子；断点可不等距，自定义标签数比断点少一。默认区间左开右闭，`right = FALSE` 可改为左闭右开，`include.lowest = TRUE` 可纳入原先敞开的最外端点。范围外与输入缺失都会产生 NA，核查时须回看原值。ggplot2 的 `cut_interval()`、`cut_number()`、`cut_width()` 分别面向等距、近似等频、指定宽度。 [如何检验分组边界和越界记录？](../examples/13-cut-boundaries.md)

### [13.4.7 累计与滚动](https://r4ds.hadley.nz/numbers.html#sec-cumulative-and-rolling-aggregates)

排序后，`cumsum()`、`cumprod()`、`cummin()`、`cummax()`、`dplyr::cummean()` 返回从组首到当前位置的和、积、极值及均值。固定窗口仅覆盖局部一段，可用 slider 定义；分组和排序共同决定哪些观测进入计算。

### [13.4.8 练习中的单位](https://r4ds.hadley.nz/numbers.html#exercises-1)

HHMM 在整点有数值跳跃，绘制时间轴可用连续分钟或小数小时。在连续时间尺度上就近归到 5 分钟，才能处理进位。三角函数的角度单位也需核对，基础 `sin()` 等接受弧度。

## [13.5 通用变换](https://r4ds.hadley.nz/numbers.html#general-transformations)

排名、位移与连续分段也适用于具有可比较顺序的非数值列。

### [13.5.1 排名](https://r4ds.hadley.nz/numbers.html#ranks)

`min_rank()` 默认升序、并列同名次且跳号，最高值排第一可加 `desc()`。`dense_rank()` 并列后连续编号；`row_number(x)` 按遇到顺序拆开并列。`percent_rank()` 以小于当前值的个数除以有效个数减一，`cume_dist()` 以小于等于当前值的个数除以有效个数。缺失排名保留 NA，基础 `rank()` 应明确 `ties.method` 与 `na.last = "keep"`。dplyr 动词内无参 `row_number()` 是当前组内行号。从 0 开始的行号对 k 取余得到轮流分配的 k 组，整除得到每 k 行一块。 [取前两名时并列者是否保留？](../examples/13-top-ties.md)

### [13.5.2 前后位移](https://r4ds.hadley.nz/numbers.html#offsets)

`lag(x, n)` 和 `lead(x, n)` 将当前值与前、后 n 个位置对齐，保持长度且边界默认补 NA。用当前值减前值求差，或用相等比较检测变化。先按实体分组、按时间排序；遇到缺测时间段，相邻行可能并非相邻的时间单位。

### [13.5.3 连续段编号](https://r4ds.hadley.nz/numbers.html#consecutive-identifiers)

若时间间隔达到阈值才开新段，对间隔条件的逻辑值取累加和。用同组第一个时间填首行前值，首个间隔自然为 0。 [如何按不活动时长划分访问会话？](../examples/13-session-gaps.md)

若状态切换就开新段，`consecutive_id()` 可接受一列或多列，任一列改变便增加段号。按段号取首行，可保留同一状态中断后再次出现的位置。 [同类状态再次出现时怎样保留每段起点？](../examples/13-run-start.md)

### [13.5.4 练习中的比较口径](https://r4ds.hadley.nz/numbers.html#exercises-2)

定义前十时交代是否保留边界并列；分组取当前顺序的前三行与按延误排名取前三回答不同问题。比较承运人可限于共同服务的目的地，识别异常速度可先建立同航线的参照值。比较相邻小时的延误，要核对缺小时、组内样本数以及时间顺序。

## [13.6 数值汇总](https://r4ds.hadley.nz/numbers.html#numeric-summaries)

选择指标前先确定关注典型水平、尾部风险、离散程度还是特定观测。

### [13.6.1 中心位置](https://r4ds.hadley.nz/numbers.html#center)

大致对称时均值便于概括，长尾时中位数对极端值更稳定。图 13.2 的代码按年月日汇总；少数特别晚的航班将**每日**平均延误拉到中位数之上。离散值可能有多个众数，连续值常几乎不重复；基础 R 的 `mode()` 查询对象的模式。若需统计众数，可按值计数，保留频数最高的所有取值。 [少数长延误会怎样影响典型延误？](../examples/13-skewed-delay.md)

### [13.6.2 极值与分位数](https://r4ds.hadley.nz/numbers.html#sec-min-max-summary)

`min()`、`max()` 表示观测边界，`quantile(x, 0.95)` 描述高端阈值，较少受最极端的少数记录支配。第 50 百分位对应中位数。计算时明确缺失处理及有效样本数。

### [13.6.3 离散程度](https://r4ds.hadley.nz/numbers.html#spread)

`sd()` 汇总相对均值的波动，`IQR()` 为第 75 与第 25 百分位之差，量度中间一半的跨度。按机场对汇总距离，EWR–EGE 和 JFK–EGE 的四分位距均为 1 英里，提示核查原始记录；这一差异本身不能确定机场位置变化。

### [13.6.4 分布](https://r4ds.hadley.nz/numbers.html#distributions)

同一均值可能对应不同分布。先看全体直方图，再放大主体范围并比较各组的频率多边形。航班延误的长右尾遮住零附近的主峰，各日曲线形态相似，支持采用相同的日汇总指标。可分别描述提前与延误；考虑对数时要先处理零或负值的含义。组统计应附样本量。

### [13.6.5 按位置取值](https://r4ds.hadley.nz/numbers.html#positions)

`first()`、`last()`、`nth()` 可为每组取一项，`order_by` 指定局部顺序，`na_rm` 决定是否剔除缺测，`default` 提供位置不存在时的返回值。它们可用于其他类型。若需要整条记录和所有并列行，按名次筛选会保留其余列，组内行数可能超过一。 [如何按采样次序取第二个有效测量值？](../examples/13-position.md)

### [13.6.6 在 mutate() 中使用汇总](https://r4ds.hadley.nz/numbers.html#with-mutate)

用组统计量逐行计算，可在保留明细时得到组内份额、Z 分数 `(x - mean(x)) / sd(x)`、极差缩放 `(x - min(x)) / (max(x) - min(x))` 或相对首值指数 `x / first(x)`。明确分组与排序；总和、标准差、极差或基准为零时，相应比值无定义。 [怎样保留明细并计算每项在本组的占比？](../examples/13-group-share.md)

### [13.6.7 练习中的指标选择](https://r4ds.hadley.nz/numbers.html#exercises-3)

研究乘客抵达体验应看抵达延误；研究离港作业应看出发延误。解释航速变异或距离异常时可进一步按时间、机型或其他可用字段检查，区分记录差异与机制解释。

## [13.7 小结](https://r4ds.hadley.nz/numbers.html#summary)

数值变换的输出受行、组和顺序支配。把分母、并列规则和缺失处理写清，汇总结果才与分析问题对应。
