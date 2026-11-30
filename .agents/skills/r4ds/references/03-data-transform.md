# 第 3 章 数据转换

## [3.1 从分析问题到数据表](https://r4ds.hadley.nz/data-transform.html#introduction)

**[3.1.1 准备](https://r4ds.hadley.nz/data-transform.html#prerequisites)**　本章用 dplyr 变换表、用 ggplot2 查看汇总后的关系。加载 tidyverse 后，遇到同名函数可明确写出命名空间，例如筛选行用 `dplyr::filter()`，时间序列滤波用 `stats::filter()`；`lag()` 同样存在同名实现。

**[3.1.2 识别观测与类型](https://r4ds.hadley.nz/data-transform.html#nycflights13)**　`nycflights13::flights` 每行是一条 2013 年纽约出港航班记录，共 336,776 行、19 列。查 `?nycflights13::flights` 确认字段及单位。tibble 打印会截断行和列；用 `glimpse()` 查看所有列的类型和值样本，用 `print(x, width = Inf)` 展开所有列，交互查看可用 `View(x)`。整型、双精度、字符和日期时间分别显示为 int、dbl、chr、dttm，列的存储类型决定能做哪些运算，字段含义决定运算是否合理。

**[3.1.3 动词的接口](https://r4ds.hadley.nz/data-transform.html#dplyr-basics)**　本章动词的第一个参数接表，其余参数通常直接引用列名，结果是一张新表。需要后续使用时用 `<-` 保存，给新对象取能反映内容的名字。先判断要改变哪些观测、哪些变量，还是每行代表的分析单位；跨表连接见第 19 章。

## [3.2 行](https://r4ds.hadley.nz/data-transform.html#rows)

**[3.2.1 按条件筛行](https://r4ds.hadley.nz/data-transform.html#filter)**　`filter()` 只保留条件为 TRUE 的行，保留原顺序和各列。用 `>`、`>=` 等明确界值是否计入；多个条件用逗号或 `&` 取交集，用 `|` 取并集。同一列可接受多个值时用 `%in% c(...)`。

**[3.2.2 比较错误](https://r4ds.hadley.nz/data-transform.html#common-mistakes)**　相等比较用 `==`，单个 `=` 在调用中给参数命名。`month == 1 | 2` 把常数 2 当成真，会意外放行其他月份。把两侧都写成完整条件，或直接测试月份是否属于集合。

**[3.2.3 排序](https://r4ds.hadley.nz/data-transform.html#arrange)**　`arrange()` 保留原有记录，按给定键依次升序排列，后一个键打破前一个键的并列。只对需要降序的键套 `desc()`；键也可以是计算表达式。

**[3.2.4 唯一值和频数](https://r4ds.hadley.nz/data-transform.html#distinct)**　空参数的 `distinct()` 按整行去重；传入列名后，每个键组合仅返回一次，默认只输出键列。加 `.keep_all = TRUE` 会留下该键最先出现的完整记录，故先排序会影响代表记录。需要出现次数时用 `count(key1, key2, sort = TRUE)`，高频组合排在前面。[按业务键选代表记录](../examples/03-latest-reading.md)

**[3.2.5 分析判断](https://r4ds.hadley.nz/data-transform.html#exercises)**　“至少两小时”和“超过两小时”的边界不同。筛选条件仅依赖本行取值时，先筛后排可减少排序量；有位置、排名或组内统计参与时，应按问题确定计算范围。核查日覆盖时按年、月、日组合去重，再与预期日期比较。

## [3.3 列](https://r4ds.hadley.nz/data-transform.html#columns)

**[3.3.1 派生列](https://r4ds.hadley.nz/data-transform.html#sec-mutate)**　`mutate()` 保持行数，可添加或更新列，同一次调用可引用刚算出的列。以起飞延误减到达延误，正值表示途中追回的分钟；英里除以空中飞行分钟再乘 60，才得到英里每小时。新列默认在右侧，`.before`、`.after` 可按位置或列名放置。`.keep = "used"` 把计算使用的输入与结果并排，便于核算。

**[3.3.2 选择列](https://r4ds.hadley.nz/data-transform.html#sec-select)**　直接列名按所列顺序取列；`a:b` 取原表中两端之间的全部列，含两端；`!(a:b)` 表示排除。旧代码也用负号排除；作者采用 `!` 方便与 `&`、`|` 组合。按类型用 `where(is.character)`；按名字用 `starts_with()`、`ends_with()`、`contains()`、`num_range()`，正则匹配用 `matches()`。选择时写 `新名 = 原名` 同时改名。

**[3.3.3 重命名](https://r4ds.hadley.nz/data-transform.html#rename)**　需要保留其余字段时用 `rename(新名 = 原名)`。大量不一致的字段可用 `janitor::clean_names()` 批量规范名称。

**[3.3.4 调整列顺序](https://r4ds.hadley.nz/data-transform.html#relocate)**　`relocate()` 将所选列移到最前面，或用 `.before`、`.after` 指定相邻位置。这样可以把实测量与其单位或预测值放在一起查看。

**[3.3.5 选择与单位的边界](https://r4ds.hadley.nz/data-transform.html#exercises-1)**　重复选择同一未改名列只会保留一份。若给定一组可能缺失的字段名，`any_of(names_vec)` 取存在的列；字段匹配助手如 `contains()` 默认忽略大小写，可设 `ignore.case = FALSE`。提前删掉后续排序所需列会报错。航班时刻的 HHMM 编码须转换成统一时间尺度并处理跨日，直接相减无法得到延误分钟。

## [3.4 管道](https://r4ds.hadley.nz/data-transform.html#sec-the-pipe)

`x |> f(y)` 把 x 作为 f 的第一个参数。按执行顺序组织“确定研究对象 → 派生指标 → 保留分析所需字段 → 按指标排序”，每步的输入均为上一步的输出。中间结果需要复用或检查时再命名保存。书中采用 R 4.1 起内置的 `|>`；旧代码的 magrittr `%>%` 在这种简单的首参数传递中作用相同。[计算指定路线的速度排名](../examples/03-route-speed.md)

## [3.5 分组](https://r4ds.hadley.nz/data-transform.html#groups)

**[3.5.1 标记组](https://r4ds.hadley.nz/data-transform.html#group_by)**　`group_by(site)` 为表添加分组信息，原行与原顺序保留。以后的计算按站点分别进行，可从 tibble 表头的 Groups 核实当前分组。

**[3.5.2 汇总](https://r4ds.hadley.nz/data-transform.html#sec-summarize)**　`summarize()`（亦写作 `summarise()`）用标量统计量把每组压缩成一行。均值遇缺失会传播 NA；用 `na.rm = TRUE` 时，均值只代表有观测的记录。可同时返回 `n()` 与 `sum(!is.na(x))`，分别给出总行数和有效观测数；全缺失组没有可解释的均值。[核对分组均值的分母](../examples/03-observed-mean.md)

**[3.5.3 在组内取原行](https://r4ds.hadley.nz/data-transform.html#the-slice_-functions)**　`slice_head()`、`slice_tail()` 按现有次序取首尾，`slice_min()`、`slice_max()` 按某列取极值对应的整行，`slice_sample()` 随机抽行。`n` 指定条数，`prop` 指定比例。极值默认保留并列，故每组取第一名可能返回多行；业务要求最多一条时，先按明确的次级规则排序，再取一条，或对极值函数设 `with_ties = FALSE` 并确认原顺序的含义。

**[3.5.4 多键分组](https://r4ds.hadley.nz/data-transform.html#grouping-by-multiple-variables)**　按年、月、日分组后做每组一行的汇总，结果每行是一天，默认仍按年、月分组。第二次汇总会作用于月。用 `.groups = "drop_last"` 明确移除最后一级，`"drop"` 移除全部，`"keep"` 保留全部。

**[3.5.5 解除分组](https://r4ds.hadley.nz/data-transform.html#ungrouping)**　`ungroup()` 清除组信息并保留现有数据。随后一次标量汇总把整张表当作一个组，得到一行。

**[3.5.6 单次分组](https://r4ds.hadley.nz/data-transform.html#by)**　从未分组的表开始，dplyr 1.1 起可在 `summarize()`、`mutate()` 等支持的动词内用 `.by = site` 或 `.by = c(site, month)`。范围只限本次调用，适用于下一步要立即恢复总体计算的情况。

**[3.5.7 识别计算范围](https://r4ds.hadley.nz/data-transform.html#exercises-2)**　组内 `mutate()` 会把组均值带回原观测，`summarize()` 输出组层级的表。`count()` 在未分组表上相当于按键分组并用 `n()` 计数。负数 `n` 在切片中表示从组的大小扣除相应条数，并列规则仍适用。比较航司均值前查看航司与目的地交叉频数，航线构成差异会影响总体排名，只有一方运营的航线缺乏同路线对照。

## [3.6 汇总量与样本量](https://r4ds.hadley.nz/data-transform.html#sec-sample-size)

原书用棒球员累计安打数除以累计打数来计算打击率。分母是获得的打击机会数，按球员统计的记录行数不能替代它。先将比例与分母一起画出，横轴为机会数，纵轴为比例，点的透明度与平滑线帮助判断散布和趋势；数据处理用管道，ggplot 图层用 `+`。作者为该图选取打数大于 100 的球员，此界线仅服务于该图。

机会少时，单次成败便会极大改变比例，只按比例排序容易把偶然的满分排在最前。机会增加时散布趋窄；图上的平均表现还随机会数上升，作者以强打者往往得到更多上场机会来解释，不能据此断言多上场导致能力提高。[比较成功率时保留机会数](../examples/03-success-rate.md)

## [3.7 小结](https://r4ds.hadley.nz/data-transform.html#summary)

核对输出时依次看观测是否被筛除或重排、变量是否被创建或删去、每行所代表的单位及保留的分组。涉及具体列类型的计算，可再查本书相应的变量转换章节。
