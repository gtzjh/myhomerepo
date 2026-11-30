# 第 16 章　因子

## 16.1 何时使用因子

当类别集合固定、需要表示尚未观测到的选项，或图表需要按业务顺序排列时，把类别存成因子。因子的每个观测值引用一个水平，同一个水平集合可以服务于排序、作图和建模。[16.1 原文](https://r4ds.hadley.nz/factors.html#introduction)

### 16.1.1 工具

基础 R 提供 `factor()` 和 `ordered()`。tidyverse 中的 forcats 提供严格构造、重排和合并水平的函数。[16.1.1 原文](https://r4ds.hadley.nz/factors.html#prerequisites)

## 16.2 构造因子

已知字典时，用 `levels` 明列合法标签和顺序。构造因子保留每行的位置；随后 `sort()` 才按水平顺序重排值。`factor()` 会把未列入字典的非缺失字符串静默转成 `NA`，可能混淆录入错误与原始缺失。希望拼错立即暴露时用 `forcats::fct()`。省略字典时，基础 R 通常按当前区域的字符排序规则建立水平，`fct()` 按首次出现建立水平。若要求数据换行序或换机器仍能复现展示顺序，就明确列出水平。用 `levels()` 查看全部合法选项；在导入时可用 `readr::cols(字段 = readr::col_factor(levels = 字典))` 指定类型，并查看解析问题。[核对季节编码](../examples/16-season-dictionary.md) · [16.2 原文](https://r4ds.hadley.nz/factors.html#factor-basics)

## 16.3 识别调查数据中的类别

`forcats::gss_cat` 是美国 General Social Survey 的抽样资料，收录部分问题。先查 `?gss_cat` 理解字段，再用 `count()` 查看样本里各标签的频数。打印 tibble 只能看到若干观测。要分清某类有零条记录还是根本没定义，分别看 `levels()` 和 `count(字段, .drop = FALSE)`。[16.3 原文](https://r4ds.hadley.nz/factors.html#general-social-survey)

### 16.3.1 从频数读懂标签

收入字段可能同时含金额段和拒答等状态；读图时先识别特殊值。比较最常见回答时看各类计数。判断宗派问题适用于哪些宗教时，交叉统计宗教和宗派，并区分“不适用”和实质回答。[16.3.1 原文](https://r4ds.hadley.nz/factors.html#exercises)

## 16.4 调整水平顺序

- 对本无自然顺序的类别，用 `fct_reorder(类别, 指标, .fun)` 按每类指标的汇总值从小到大排列，默认汇总函数是中位数。若已经得到每组一个均值，直接以该列排序。点图据此能读出哪些类别的均值相近。复杂变换先在 `mutate()` 中赋值，再映射到轴上，便于核对。[按等待时间排列地点](../examples/16-order-sites.md)
- 收入区间等已有实质顺序的水平应保留梯度。若只想把“不适用”放到一端，`fct_relevel(类别, "不适用")` 将指定项移到首位，其余项相对次序保持。
- 书中先剔除年龄缺失的记录，再按年龄和婚姻状况计数，用每个状态的人数除以同年龄的样本总人数；纵轴表示该年龄受访者的婚姻状况构成。折线用颜色区分类别时，`fct_reorder2(类别, x, y)` 默认按每类最大有效 x 处的 y 降序排列，让图例从上到下对应曲线末端的高度。各组结束时间不同，比较的是各自的末端。[让图例对应曲线末端](../examples/16-endpoint-legend.md)
- 对逐条记录绘制频数条形图时，`fct_infreq()` 将最常见水平放在首位；再接 `fct_rev()` 则把最高条放在横轴右侧。重排水平仅改变展示或排序的依据，记录及各类频数保持原值。[16.4 原文](https://r4ds.hadley.nz/factors.html#sec-modifying-factor-order)

### 16.4.1 检查排序依据

若每日看电视时长出现异常高值，先核查分布，比较均值和中位数能否代表典型回答，再决定按哪项排序。检查每个因子是否已有自然次序。读离散纵轴时，第一水平位于底部，移到首位的特殊类别也会出现在底部。[16.4.1 原文](https://r4ds.hadley.nz/factors.html#exercises-1)

## 16.5 改标签与合并类别

`fct_recode(字段, 新标签 = "旧标签")` 适合把缩写改成可读标签。未点名的水平保留，引用不存在的旧水平会警告。多个旧水平可指向同一个新标签；映射较长时，`fct_collapse()` 可为每个新组列出旧标签向量。合并会改变分组的定义和频数，例如合并“拒答”和“其他党派”会失去两者的区别。按分析问题先确定归属，再比较合并前后各组频数。[按调查含义合并类别](../examples/16-collapse-responses.md)

只为了简化展示时，可按频数归并。`fct_lump_lowfreq()` 尽量把低频水平并入一个仍为最小组的剩余类，集中程度高时可能只留下两组。`fct_lump_n(n = k)` 优先保留最大的 k 个原水平，其余归入 `other_level`；并列频数和同名剩余类都会影响最终显示的行数。若依据是最低样本量或最低占比，分别查 `fct_lump_min()`、`fct_lump_prop()`。[区分既有“其他”和低频余项](../examples/16-lump-remainder.md) · [16.5 原文](https://r4ds.hadley.nz/factors.html#modifying-factor-levels)

### 16.5.1 解释汇总结果

跨年比较政党认同时，统一各年的类别定义，并明确每年的比例分母是否包括无回答者。归并收入档应保留可解释的连续区间，单列非金额状态。书中宗教数据原有名为 Other 的常见水平，默认合并又使用 Other，因而显示九个另有名称的组及一个 Other；该行包含两种来源。[16.5.1 原文](https://r4ds.hadley.nz/factors.html#exercises-2)

## 16.6 有序因子

当“轻、中、重”有明确等级而等级间距未知，用 `ordered(x, levels = ...)` 显式给出由低到高的顺序，打印时以小于号连接各水平。普通因子也能控制图表顺序；声明有序还会改变下游默认行为。ggplot2 对有序因子的颜色或填充通常使用表示渐变的离散 viridis 色阶；在线性模型的标准对比设置下，有序预测变量使用多项式对比，读系数前先确认编码。[检查等级在模型中的编码](../examples/16-ordered-contrast.md) · [16.6 原文](https://r4ds.hadley.nz/factors.html#sec-ordered-factors)

## 16.7 延伸查阅

遇到其他类别操作，先按问题查 forcats 函数索引。需要比较基础 R 与 tidyverse 的类别处理方法时，原书推荐 McNamara 与 Horton 的《Wrangling categorical data in R》。[forcats 索引](https://forcats.tidyverse.org/reference/index.html) · [16.7 原文](https://r4ds.hadley.nz/factors.html#summary)
