# 第 12 章　逻辑向量

## 12.1 从一列数据得到一列判断

逻辑值有三种可能：成立、未成立、未知，分别写成 `TRUE`、`FALSE`、`NA`。先用 `c()` 构造一个含边界值和缺失值的短向量，检查条件在每个位置产生什么结果。同一表达式放进 `mutate()` 可保存为新列，放进 `filter()` 可据此选择行。比较与逻辑运算来自基础 R，表操作示例使用 dplyr。[12.1 导论](https://r4ds.hadley.nz/logicals.html#introduction) · [12.1.1 准备](https://r4ds.hadley.nz/logicals.html#prerequisites)

## 12.2 比较

逐元素用 `<`、`<=`、`>`、`>=`、`==`、`!=` 构造条件。筛选涉及多个条件时，在 `mutate()` 里分别命名，传入 `.keep = "used"` 把输入列和生成的标志并排检查，再组合标志筛选。阈值本身是否属于区间取决于等号。[12.2 比较](https://r4ds.hadley.nz/logicals.html#comparisons)

- **12.2.1 浮点相等。** 屏幕显示的位数可能掩盖计算残差。用 `print(x, digits = 17)` 查看更多有效数字。允许绝对误差的比较可用 `dplyr::near(x, y, tol = ...)`，其判断为两数之差的绝对值严格小于容差。按数据单位解释容差。[浮点比较](https://r4ds.hadley.nz/logicals.html#sec-fp-comparison) · [示例：计算值能否认作标称值](../examples/12-floating-target.md)
- **12.2.2 比较中的未知。** 普通大小和相等比较只要有一边缺失就得到 `NA`。例如缺测读数与阈值比较时，`NA > 8` 为未知；两个未知也无法判断是否相等。`filter()` 只留下明确为真的行，因此 `filter(x == NA)` 返回零行。[缺失的比较](https://r4ds.hadley.nz/logicals.html#sec-na-comparison)
- **12.2.3 定位缺失。** `is.na(x)` 对每个位置给出确定的逻辑值，适用于数值、字符和逻辑列。审查缺失行可用 `filter(is.na(x))`；如需让缺失记录排在最前同时保留全表，用 `arrange(desc(is.na(x)), x)`。[定位与排序](https://r4ds.hadley.nz/logicals.html#is.na)
- **12.2.4 检查判断。** 在多列各自生成缺失标志，按标志组合 `count()`，能看见哪些字段同时缺失。单独查看各列缺失数会丢失这种对应关系。[练习所涉及的方法](https://r4ds.hadley.nz/logicals.html#exercises)

## 12.3 组合条件

`a & b` 要求两项都成立，`a | b` 要求至少一项成立，`!a` 取反，`xor(a, b)` 要求恰有一项成立。要找只满足第一项的记录可写 `a & !b`。dplyr 的逐行条件采用向量化的 `&` 和 `|`；`&&` 和 `||` 供单个条件的短路判断使用。[12.3 布尔运算及集合图](https://r4ds.hadley.nz/logicals.html#boolean-algebra)

- **12.3.1 未知的传播。** 把未知分别设想为真和假。两种设想结果一致时答案已确定，因此 `FALSE & NA` 为假、`TRUE | NA` 为真。相反，`TRUE & NA`、`FALSE | NA` 和 `!NA` 都未知。[布尔运算中的缺失](https://r4ds.hadley.nz/logicals.html#sec-na-boolean)
- **12.3.2 运算顺序。** 每个比较都要写完整。`code == 2 | 3` 先算左侧比较，再与数值 3 做或运算。非零数值转换为真，整列都会通过，连缺失行也会留下。[运算顺序](https://r4ds.hadley.nz/logicals.html#sec-order-operations-boolean)
- **12.3.3 集合成员。** 用 `code %in% c(2, 3)` 检验每个编码是否出现在候选集中。返回向量与 `code` 等长，只有真、假两种结果。候选集显式含 `NA` 时也能匹配 `NA`。[成员关系](https://r4ds.hadley.nz/logicals.html#in)
- **12.3.4 从缺失推断事件。** 交叉检查相关字段，如出发与到达时间，先查哪些组合实际存在。若把缺失当作事件的代理指标，需说明假设。按日计算事件比例时分母可含所有记录，而仅在已完成事件中计算的时长均值使用另一批记录。[练习中的数据解释](https://r4ds.hadley.nz/logicals.html#exercises-1)

## 12.4 汇总条件

分组后，每组的一列逻辑值可汇总为一条组级记录。根据问题选取统计量。[12.4 汇总](https://r4ds.hadley.nz/logicals.html#sec-logical-summaries)

- **12.4.1 是否发生。** `any(flag)` 查组内是否至少一次成立，`all(flag)` 查是否每次都成立。有缺失且已知值不足以确定答案时返回 `NA`。`na.rm = TRUE` 将判断限制于已知值。当全组缺失时，去除后 `any()` 为假、`all()` 为真，应同时报告已知数，避免解读成实测结论。[逻辑汇总](https://r4ds.hadley.nz/logicals.html#logical-summaries)
- **12.4.2 次数和比例。** 算术中真记为 1，假记为 0。`sum(flag, na.rm = TRUE)` 计成立次数，`mean(flag, na.rm = TRUE)` 计已知记录中的成立比例。后者的分母为 `sum(!is.na(flag))`；若分母为零得到 `NaN`。[数值汇总](https://r4ds.hadley.nz/logicals.html#sec-numeric-summaries-of-logicals)
- **12.4.3 按指标取子集。** 在同一次 `summarise()` 中，`mean(x[flag], na.rm = TRUE)` 只让符合条件的已知值参与该项均值，其他指标仍能使用完整分组。`[` 会为未知下标保留缺失位置。若先对整表 `filter(flag)`，`n()` 也变成筛选后的行数，某些组会消失。[局部取子集](https://r4ds.hadley.nz/logicals.html#logical-subsetting) · [示例：按班次汇报超限](../examples/12-shift-exceedance.md)
- **12.4.4 解释统计量。** 对 `is.na(x)` 求和、求均值可直接得到缺失数和缺失率。对非空、无缺失的逻辑向量，乘积或最小值为 1 都表示全部成立；直接用 `all()` 更容易读出问题。[练习中的汇总关系](https://r4ds.hadley.nz/logicals.html#exercises-2)

## 12.5 按条件生成值

一项输入对应一项输出，保留行数；变化的是取值和可能的列类型。[12.5 条件转换](https://r4ds.hadley.nz/logicals.html#conditional-transformations)

- **12.5.1 两个分支。** `if_else(condition, true, false, missing = ...)` 按位置选值。两个分支可用常量，也可用等长向量，例如主读数缺失时选择同一行的备用读数。条件未知时默认产生对应类型的缺失值。若需要把未知条件标为“待核实”，或希望分支类型不兼容时立即报错，优先于基础 R 的 `ifelse()` 选用 `dplyr::if_else()`，它允许设置 `missing` 并检查各分支的共同类型。[二分选择](https://r4ds.hadley.nz/logicals.html#if_else)
- **12.5.2 多个分支。** `case_when()` 按给定顺序选第一个结果为真的 `条件 ~ 输出`。重叠条件将较具体的放在前面；连续阈值按同一方向排列，逐个检查临界点。条件为 `NA` 不会命中，可显式写 `is.na(x)`。无匹配时采用 `.default`，未指定则返回缺失。[多分支选择](https://r4ds.hadley.nz/logicals.html#case_when) · [示例：按阈值分配维护等级](../examples/12-maintenance-class.md)
- **12.5.3 统一输出类型。** 两个函数的各分支都须能转换到共同类型。逻辑与数值可合成数值，因子与字符可合成字符，日期与日期时间可合成日期时间；单独的 `NA` 可以转换成相应的缺失值。混合字符标签与数值编码会报错，应先确定输出列的含义和类型。[兼容类型](https://r4ds.hadley.nz/logicals.html#compatible-types)
- **12.5.4 核对分类。** 先在小样本上验证条件标志，再生成标签。按两个字段共同识别日期时，把月、日配对比较，加入一个只符合其中一个字段的反例。[练习中的分类检验](https://r4ds.hadley.nz/logicals.html#exercises-3)

## 12.6 迁移到其他列

字符串匹配或日期比较也能产生逻辑向量。得到标志后，同样可以选择行、汇总出现比例，或把条件映射为标签。[12.6 小结](https://r4ds.hadley.nz/logicals.html#summary)
