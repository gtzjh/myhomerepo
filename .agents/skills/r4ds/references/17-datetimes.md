# 第 17 章　日期与时间

## 17.1 时间尺度取决于问题

跨闰年计算周年、跨夏令时安排次日班次，都需要知道日历和地点。即使日期相邻，两地的钟表也可能经历不同的小时数。原章用 lubridate 处理时间，用 nycflights13 的航班说明记录方式如何影响分析。[17.1 导言](https://r4ds.hadley.nz/datetimes.html#introduction) · [17.1.1 所用包](https://r4ds.hadley.nz/datetimes.html#prerequisites)

## 17.2 创建日期和时间

按天记录的调查保留 `Date`；只关心一天内的钟点可用 hms；要对齐两个事件的发生瞬间，使用带明确时区解释的日期时间 `POSIXct`。它们在 tibble 中分别显示为 `<date>`、`<time>`、`<dttm>`。动态获取日期或时刻可用 `today()`、`now()`，当地午夜附近，“今天”要按目标时区确定。[17.2 创建时间对象](https://r4ds.hadley.nz/datetimes.html#sec-creating-datetimes)

**17.2.1 导入时。** readr 通常能识别 ISO 8601 的年-月-日以及日期加时间的文本。非标准格式用 `col_types` 配合 `col_date()` 或 `col_datetime()` 明示顺序。四位年用 `%Y`、月份用 `%m`、分钟用 `%M`；12 小时制应同时读入 `%I` 和 `%p`。缩写或全称月份（`%b`、`%B`）按数据语言指定 `locale()`，可查 `date_names_langs()` 或自定义 `date_names()`。同一歧义输入可能按不同格式都成功解析，R 统一的显示形式无法恢复原表顺序。[示例：导入日/月记录](../examples/17-import-date.md) · [17.2.1](https://r4ds.hadley.nz/datetimes.html#during-import) · [完整格式表](https://r4ds.hadley.nz/datetimes.html#tbl-date-formats)

**17.2.2 已有字符串。** 已知分量顺序而分隔符不一时，按原顺序选择 `ymd()`、`dmy()` 或 `mdy()`。数据包含时分或秒时选 `ymd_hm()` 或 `ymd_hms()` 等相应函数。仅解析日期时通常返回 Date；显式传入 `tz` 则把该日期解释为指定区的午夜。[17.2.2](https://r4ds.hadley.nz/datetimes.html#from-strings)

**17.2.3 已有分量列。** 年月日列送入 `make_date()`，带时分秒则用 `make_datetime()`。HHMM 整数整除 100 取小时，模 100 取分钟。原章过滤了缺少实际起降时刻的航班，所得分布只涵盖实际时刻齐全的记录。画频数图时，日期轴上宽度 1 代表一天，日期时间轴上代表一秒；固定 86,400 秒分箱和当地日历日分组在换钟附近可能不同。[示例：还原 HHMM](../examples/17-build-clock.md) · [17.2.3](https://r4ds.hadley.nz/datetimes.html#from-individual-components)

**17.2.4 转换类型。** 由时刻转为 `as_date()` 会舍弃日内信息，由日期转为 `as_datetime()` 会补入午夜，生成时须明确午夜属于哪一时区。数字若以 Unix 纪元 1970-01-01 为原点，秒偏移交给 `as_datetime()`，天偏移交给 `as_date()`；其他原点或单位需先核实。[17.2.4](https://r4ds.hadley.nz/datetimes.html#from-other-types)

**17.2.5 解析核对。** 用能区分月日顺序的已知样本核对数值，再查看解析产生的警告与新增缺失。无效日期可变为 NA；预先保留原字符串便于定位具体记录。[17.2.5](https://r4ds.hadley.nz/datetimes.html#exercises)

## 17.3 提取、取整与修正分量

**17.3.1 提取。** `year()`、`month()`、`hour()`、`minute()`、`second()` 取对应分量；`mday()`、`yday()`、`wday()` 分别表示月内第几日、年内第几日、星期几。对月或星期用 `label = TRUE` 得到按日历顺序排列的因子，`abbr = FALSE` 显示全名。按分钟汇总会合并所有小时的同一分钟。原章观察到计划出发集中于整点、半点和 5 的倍数；按实际出发分钟看到的延误低谷可能混入排班和提前起飞的影响。比较时保留每组样本数，并固定延误指标：原章实际分钟图用起飞延误，计划分钟图的代码用到达延误。[17.3](https://r4ds.hadley.nz/datetimes.html#date-time-components) · [17.3.1](https://r4ds.hadley.nz/datetimes.html#getting-components)

**17.3.2 取整。** `floor_date()` 将时刻归入包含它的时间段，`round_date()` 取最近边界，`ceiling_date()` 向上取界。按周报告时明确一周从哪天起，并检查首尾周是否覆盖完整。需要汇总一天内的活动分布时，可用时刻减去该日当地午夜，再用 `hms::as_hms()` 让坐标轴以时分秒显示；跨换钟日，这个差值表示午夜后实际经过的时间。[示例：按周一起算计数](../examples/17-week-count.md) · [17.3.2](https://r4ds.hadley.nz/datetimes.html#rounding)

**17.3.3 修正。** 已核实某个分量录错时，可用 `year(x) <- ...` 等赋值；需要同时修正多项、保留原始列时使用 `update()` 生成候选值。两种写法对月末的处理可能不同：将 2025 年 3 月 31 日的月份改为 2，`month(x) <- 2` 得到 NA，`update(x, month = 2)` 则进位到 3 月 3 日。修正后同时核对缺失和目标年月日。[示例：修正月份后核对日期](../examples/17-correct-component.md) · [17.3.3](https://r4ds.hadley.nz/datetimes.html#modifying-components)

**17.3.4 解释结果。** 回答“旅客选几点起飞”时，计划时间是购票时已知的信息；回答“几点真正离开”时才按实际起飞分组。怀疑提前出发导致某些分钟的低平均延误时，可按是否延误分层核对。比较飞行时长和起落时刻差时，要统一起讫机场时区，并区分离开登机口到抵达登机口与空中时间。[17.3.4](https://r4ds.hadley.nz/datetimes.html#exercises-1)

## 17.4 时间跨度

**17.4.1 固定时长 duration。** 两个日期或时刻相减产生 `difftime`，其显示单位可能变化。要数经过了多少秒，用 `as.duration()`；要以指定单位取数，可显式设置 `difftime()` 的 `units`。用 `dhours()`、`ddays()` 等建立可加、可倍乘的固定时长，一天恒为 86,400 秒，`dyears(1)` 按 365.25 天计算。它们适合计时器，遇到春季拨快时钟，加 24 小时可能落在次日更晚的钟点。[17.4](https://r4ds.hadley.nz/datetimes.html#time-spans) · [17.4.1](https://r4ds.hadley.nz/datetimes.html#durations)

**17.4.2 日历跨度 period。** 用 `days()`、`months()`、`years()` 表达当地历法中的日、月、年。安排“明天同一钟点”或“明年同一日期”时采用这种跨度，跨闰年、夏令时应以实际起点核对。只有起始日期的跨夜记录，可在已知采用同一时区、两端之间没有换钟、耗时少于 24 小时且结束钟点早于开始钟点时给结束日加一天。逻辑值在 `days()` 中按 TRUE 为 1、FALSE 为 0 转换，缺失仍为缺失；秋季时钟回拨时，同一天稍后的事件也可能显示更早的钟点。遇到换钟、跨区或可能超过一天的记录，查带 UTC 偏移的完整时间戳或原始日志，再确定结束日期。[示例：辨别回拨日班次](../examples/17-fall-back.md)[示例：安排跨夏令时读数](../examples/17-next-reading.md) · [示例：恢复跨夜班次](../examples/17-overnight.md) · [17.4.2](https://r4ds.hadley.nz/datetimes.html#periods)

**17.4.3 有端点的区间 interval。** 问题涉及某段实际日期包含多少日历单位时，用 `start %--% end` 保存两端，再除以目标单位。没有端点时，`years(1) / days(1)` 给出平均值 365.25；指定某年元旦到次年元旦才可区分 365 与 366。[示例：比较两个值班月](../examples/17-calendar-month.md) · [17.4.3](https://r4ds.hadley.nz/datetimes.html#sec-intervals)

**17.4.4 日历问题。** 生成逐月计划时从月初按日历月递增。问截至某日的周岁时，用生日和截至日构造区间，计算已满的整周年；固定天数换算会在生日附近误判。[17.4.4](https://r4ds.hadley.nz/datetimes.html#exercises-2)

## 17.5 时区

从来源确认 IANA 地区名，例如 `America/New_York`。EST 等缩写存在歧义，固定偏移也无法覆盖一个地区历次夏令时制度调整；有些地区的偏移还包含半小时。用 `Sys.timezone()` 查看系统判断的时区（可能为 NA），用 `OlsonNames()` 查看可用名称。解析当地时间时应指明地点，lubridate 的常用日期时间解析器默认按 UTC 解释；UTC 本身没有夏令时。[17.5](https://r4ds.hadley.nz/datetimes.html#time-zones)

对已经正确的瞬间，用 `with_tz()` 改显示时区，转换前后相减为零。仅当原钟面可信但时区标签错时，用 `force_tz()` 把同一钟面重新解释为另一地时间，真实瞬间随之改变。一个 POSIXct 向量共享显示时区；合并不同时区的时刻可能统一按首元素时区显示，需要追溯站点时另存原地区列。[示例：修正仪器标签并对时](../examples/17-zone-label.md)

## 17.6 小结

确定输入描述的是哪一天、一天中的哪个钟点，还是某个瞬间，再确定输出需要计量经过的秒数、安排日历日期，还是度量具体起止区间。用跨月、闰年和当地换钟边界的数据检验相应选择。[17.6](https://r4ds.hadley.nz/datetimes.html#summary)
