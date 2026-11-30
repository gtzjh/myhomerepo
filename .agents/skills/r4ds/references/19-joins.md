# 19 表连接

## 19.1 两张表要回答什么问题

给航班补上航空公司的名称，需要从公司表取列；只想知道哪些机场接待过航班，则只需判断机场是否出现。前一种用添加列的连接（mutating join），后一种用筛选行的连接（filtering join）。19.1.1 的五张示范表来自 nycflights13，连接函数来自 dplyr。[19.1 引言](https://r4ds.hadley.nz/joins.html#introduction) · [19.1.1 准备](https://r4ds.hadley.nz/joins.html#prerequisites)

## 19.2 键

**19.2.1 主键与外键。** 先写出每行代表什么。主键标识一条观测，可能由多列共同组成；外键从另一张表引用它，同一外键可多次出现。航班的 `carrier` 对应航空公司的 `carrier`，`tailnum` 对应飞机的 `tailnum`，出发地 `origin` 与目的地 `dest` 分别引用机场的 `faa`。天气每行是一个机场在一个时刻的记录，因此从航班查出发时天气要同时匹配 `origin` 与 `time_hour`。[原书](https://r4ds.hadley.nz/joins.html#primary-and-foreign-keys)

**19.2.2 验证候选主键。** 用 `count(origin, time_hour) |> filter(n > 1)` 找重复组合，再用 `filter(is.na(origin) | is.na(time_hour))` 查任一分量缺失的行。两项都应返回零行。一次只查一列会把不同机场同一时刻的合法记录误判为重复。[原书](https://r4ds.hadley.nz/joins.html#checking-primary-keys)

**19.2.3 代理键。** 在当前数据里唯一，还需要有业务理由相信这个组合能标识实体。例如航班的承运人、航班号与计划出发小时共同标识一次航班有实际含义，机场的海拔和纬度即使碰巧唯一，也缺少同样的识别依据。需要向人指明一条记录、天然键又过长时，可在未分组的表上用 `mutate(id = row_number(), .before = 1)` 一次性分配短编号；随后保留该列，重新排序后再生成会改变行与编号的对应关系。[原书](https://r4ds.hadley.nz/joins.html#surrogate-keys)

**19.2.4 关系图的检查。** 同一机场可以在不同关系中担任不同角色。为到达机场补天气，先确认天气表覆盖目的地，再选择对应的到达时刻。检验当地年月日小时组成的键时，留意时钟回拨造成同一小时标签出现两次。[练习背景](https://r4ds.hadley.nz/joins.html#exercises)

## 19.3 基本连接

**19.3.1 给观测补列。** 把要保留的观测表放左侧，查询表放右侧。用 `left_join()` 时，左表每行至少保留一次，右侧无匹配时新增列填 `NA`。按实际连接条件，每条左行最多匹配一条右行时，结果与左表行数相同。例如，等值连接使用的整组键在右表中唯一，就满足这个条件。可先在右表选择键和所需属性，使新增列和匹配条件都易于核对。[原书](https://r4ds.hadley.nz/joins.html#mutating-joins)

**19.3.2 指定匹配列。** 自然连接会取两表全部同名列作键。航班与飞机表的 `year` 分别是出发年和制造年；如果连同尾号一起匹配，会遗漏许多实际存在的飞机。此处写 `join_by(tailnum)`。同名非键列会带上 `.x`、`.y` 后缀，可预先改为能说明含义的列名。同名复合键用 `join_by(origin, time_hour)`，异名键用 `join_by(dest == faa)`，左侧是左表字段。旧代码的 `by = c("dest" = "faa")` 表示同一关系。[原书](https://r4ds.hadley.nz/joins.html#specifying-join-keys)

**19.3.3 根据另一张表筛行。** 用 `semi_join()` 挑出左表中至少有一次匹配的观测；用 `anti_join()` 找出一次也没匹配的观测。两者都保留左表列。要检查字典漏收了哪些编码，把观测表放左边，对结果键去重。仅查补入列的缺失值会混入“查到了记录、属性本身缺失”的情况。[查找未匹配的键](../examples/19-unmatched-keys.md) · [原书](https://r4ds.hadley.nz/joins.html#filtering-joins)

**19.3.4 确定连接前的粒度。** 要显示各目的地的平均延误，可先按目的地汇总，再补机场坐标；要保留热门目的地的每个航班，用热门目的地表筛选航班。给同一航班补两端坐标时，分两次关联机场表，并为起点和终点的坐标分别命名。[练习背景](https://r4ds.hadley.nz/joins.html#exercises-1)

## 19.4 从匹配行推导结果

把每条左表记录与每条右表记录配对，满足键条件的一对产生一行，带上两边的属性。`inner_join()` 只输出成功配对。`left_join()` 再补上无匹配的左行，`right_join()` 保留全部右行，`full_join()` 保留双方所有未匹配行。外连接在缺少记录的一侧补 `NA`。结果优先跟随左表顺序，右连接和全连接将仅在右表出现的行追加到末尾。集合图可提示保留哪边，却无法表达重复匹配或新增属性。[原书图解](https://r4ds.hadley.nz/joins.html#how-do-joins-work)

**19.4.1 每把键产生几行。** 等值内连接中，某个键在左右各出现 `m`、`n` 次，就产生 `m × n` 行。一条左行匹配两条右行，就会展开为两行。内连接同时丢弃零匹配的左行，因此输出总行数可能小于、等于或大于左表；左连接保留零匹配的左行，只要有一条左行展开，总行数就会增加。dplyr 对意外的多对多等值连接发出警告，单侧多重匹配也能发生展开。若右表应是字典，可用 `relationship = "many-to-one"` 使违反假设的匹配报错；有业务依据允许多对多时再显式声明 `"many-to-many"`。[定位连接增行的原因](../examples/19-row-growth.md) · [原书](https://r4ds.hadley.nz/joins.html#row-matching)

**19.4.2 筛选连接的行数。** 每条左行在半连接和反连接的结果中恰好出现于一边。多条右记录命中同一左行也只会使它通过一次；左表已有的重复记录仍逐条参与筛选。[原书](https://r4ds.hadley.nz/joins.html#filtering-joins-1)

## 19.5 非等值连接

等值连接默认合并两边的连接键。`keep = TRUE` 可分别查看它们，全连接中哪一侧的键缺失也随之可见。用不等式匹配时，两边的值可能不同；这类条件涉及的两侧键默认都会保留。[原书](https://r4ds.hadley.nz/joins.html#sec-non-equi-joins)

**19.5.1 交叉连接。** 要枚举两个集合的有序配对，用 `cross_join(x, y)`。行数为两表行数的乘积。把同一张表放在两侧会包含自己与自己的配对，也会同时出现两个方向。[原书](https://r4ds.hadley.nz/joins.html#cross-joins)

**19.5.2 不等式连接。** `join_by()` 可用 `<`、`<=`、`>`、`>=` 保留所有满足关系的配对。若每行有唯一编号，可用 `inner_join(x, x, join_by(id < id))` 枚举无序的两两组合；严格小于会同时排除自己和反向重复。[原书](https://r4ds.hadley.nz/joins.html#inequality-joins)

**19.5.3 滚动连接。** 要找交易时已经生效的最近一个价格，用 `closest(交易日 >= 生效日)` 选不晚于交易日的最大生效日，允许同日生效。反向的不等式会选择同日或之后最近的日期；严格不等式会排除同日。若有多个商品，应同时匹配商品键。第一条价格生效前的交易在左连接中价格缺失，同一生效日的并列记录仍可能产生多行。[查询当日有效价格](../examples/19-effective-price.md) · [原书](https://r4ds.hadley.nz/joins.html#rolling-joins)

**19.5.4 区间连接。** 默认端点都包含在内。`between(point, start, end)` 检查点落入区间；`within(a, b, start, end)` 要求整个左区间落入右区间；`overlaps(a, b, start, end)` 要求两区间至少共享一点。点应只落入一个区间时，先核对相邻端点。闭区间共用一天就会造成双重归属。用区间自连接可找重叠，用覆盖规则控制空档；内连接的 `unmatched = "error"` 会对任一侧未匹配行报错。若仅要求左侧观测均有归属，可分别设 `unmatched = c("error", "drop")`；需要唯一归属时还应约束匹配数量。[找相交的有效期](../examples/19-overlapping-periods.md) · [原书](https://r4ds.hadley.nz/joins.html#overlap-joins)

**19.5.5 核对配对。** 自连接排查区间冲突时，在 `overlaps()` 之外加 `id < id`，每对不同区间只报告一次。全连接排查来源时，同时保留左右键可区分只出现在一边的记录。[练习背景](https://r4ds.hadley.nz/joins.html#exercises-2)

## 19.6 小结

解读结果时回到原始观测单位。例如，要给每笔交易补一个价格，就要同时解释未命中的交易和命中多个价格的交易；两者对后续销售额汇总有不同影响。[原书](https://r4ds.hadley.nz/joins.html#summary)
