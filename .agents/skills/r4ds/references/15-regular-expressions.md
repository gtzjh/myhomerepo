# 第 15 章　正则表达式

## 15.1 引言

正则表达式用模式描述一族字符串。先确定要找的文本、匹配单位和输出形状，再写模式。书中用 stringr 操作向量，用 tidyr 拆表列，用 babynames 区分名字记录和实际人数。stringr 自带的 fruit、words 和 sentences 可用来观察模式在更多输入上的行为。[原章](https://r4ds.hadley.nz/regexps.html#introduction) · [15.1.1 准备](https://r4ds.hadley.nz/regexps.html#prerequisites)

## 15.2 模式基础

给 `str_view(x, pattern)` 加上模式，它显示命中元素的原位置，并用尖括号圈出实际匹配的片段。先观察边界再汇总。普通字母数字按字面匹配，默认区分大小写，可以只匹配元素内部的一部分。点号消费一个字符，默认跳过换行。量词控制前一项出现次数，`?` 为零或一，`+` 为至少一，`*` 允许零次或多次。`[abc]` 从集合取一个字符，`[^abc]` 取集合外的一个字符。`|` 在多个模式之间择一，也可让整个单词成为候选项。[原书 15.2](https://r4ds.hadley.nz/regexps.html#sec-reg-basics)

## 15.3 常用函数

- **15.3.1 检测。** `str_detect()` 为每个元素返回一个逻辑值，可交给 `filter()` 筛行、用 `sum()` 数命中行、用 `mean()` 算命中行比例。按年汇总姓名记录时，若问题问的是婴儿占比，要用每行人数加权。缺失文本产生缺失逻辑值，需明确分母。`str_subset()` 直接取文本，`str_which()` 取原位置。[示例：两种分母](../examples/15-name-denominator.md) · [原书](https://r4ds.hadley.nz/regexps.html#detect-matches)
- **15.3.2 计数。** `str_count()` 返回每个元素内部的匹配次数，适合在 `mutate()` 中新增特征。每次从上一段结束之后继续，重叠的片段会被跳过。统计英文元音时，可列出两种大小写、开启忽略大小写，或先把工作列转小写供多个模式共用。`[^aeiou]` 包括数字、标点和大写元音，只有输入限定为小写英文字母时，才可据此计作辅音。[原书](https://r4ds.hadley.nz/regexps.html#count-matches)
- **15.3.3 替换。** `str_replace()` 在每个元素中改第一处，`str_replace_all()` 改所有非重叠命中。删除对应 `str_remove()` 和 `str_remove_all()`。分层清理格式时，下一次匹配读到的是上一步改写后的文本。[原书](https://r4ds.hadley.nz/regexps.html#replace-values)
- **15.3.4 拆列。** 分隔符固定可按分隔符拆，字段宽度固定可按位置拆，字段各有语法时用 `separate_wider_regex()`。从左到右描述整条记录。命名段进入结果列，未命名段也参与匹配，可消费分隔符或无需保留的字段。数字片段仍是字符，按分析需要另行转换。用 `too_few = "debug"` 检查匹配途中断在哪里。[示例：定位坏编号](../examples/15-parse-sample-id.md) · [原书](https://r4ds.hadley.nz/regexps.html#sec-extract-variables)
- **15.3.5 练习要点。** 区分元音个数与元音占名字长度的比例；设计电话号码模式时先确定需要接受的地区格式。替换路径分隔符涉及模式和替换文本各自的转义。[原书](https://r4ds.hadley.nz/regexps.html#exercises)

## 15.4 模式细节

1. **15.4.1 转义。** 下面不带引号的是模式，带引号的是 R 源码。字面点号的模式为 `\.`，R 源码写成 `"\\."`；字面反斜杠的模式为 `\\`，源码写成 `"\\\\"`。R 原始字符串 `r"{\\}"` 免去字符串层的转义，正则层仍生效。对点号、加号等也可用单元素字符集，如 `[.]`。[原书](https://r4ds.hadley.nz/regexps.html#sec-regexp-escaping)
2. **15.4.2 锚点。** `^` 和 `$` 约束开头、结尾，以下用两端锚点验证整项的例子假定输入是没有换行符的单行词条。ICU 的 `$` 也可匹配末尾换行符之前的位置；必须拒绝尾随换行时，用 `\A` 和 `\z` 严格定位整个字符串的首尾。`\b` 是词边界，可用于区分完整词和较长词内的片段。锚点只定位、不消费字符，替换独立锚点的效果是在该位置插入文本。[原书](https://r4ds.hadley.nz/regexps.html#anchors)
3. **15.4.3 字符类。** 类内首位的 `^` 表示取补集，`-` 可构造范围，反斜杠可将特殊字符转为字面值。`[a-z]` 只覆盖 ASCII 小写字母。快捷类 `\d`、`\s`、`\w` 分别匹配数字、空白、词字符，大写形式表示各自的补集。空白包含换行，词字符可含下划线；要求 ASCII 数字时直接用 `[0-9]`。[原书](https://r4ds.hadley.nz/regexps.html#character-classes)
4. **15.4.4 量词。** `{n}` 精确重复 n 次，`{n,}` 至少 n 次，`{n,m}` 在含端点的范围内重复。长度约束若用于整列编码的验证，应与两端锚点配合，否则长字符串里的一小段也能命中。[原书](https://r4ds.hadley.nz/regexps.html#sec-quantifiers)
5. **15.4.5 优先级。** 量词先结合紧邻的单元，所以 `ab+` 只重复 b，`(ab)+` 重复整个组合。分支符优先级低，`^a|b$` 接受所有以 a 开头或以 b 结尾的值；若只接受两个整值，用 `^(a|b)$`。[原书](https://r4ds.hadley.nz/regexps.html#operator-precedence-and-parentheses)
6. **15.4.6 捕获。** 普通括号捕获命中的子串，按左括号顺序编号。模式中的 `\1` 要求再次出现同一段文本；在替换串中可重新排列捕获段。`(?:...)` 只分组，避免改变后续组号。`str_match()` 输出矩阵，每个输入占一行，首列为完整命中，随后每列一组，未命中行为 NA。从句中搜索局部模式可用 `str_match()`；当模式覆盖整条记录，并希望将字段写入命名表列时，用 15.3.4 的拆列方法。[示例：调整编号顺序](../examples/15-reorder-id.md) · [原书](https://r4ds.hadley.nz/regexps.html#grouping-and-capturing)
7. **15.4.7 练习要点。** 读模式时先辨认是 R 字面量还是传给引擎的实际模式，再判断锚点、量词和捕获段的作用域。比较拼写变体时，把可选或替代规则限制在确有差异的片段。[原书](https://r4ds.hadley.nz/regexps.html#exercises-1)

## 15.5 控制匹配方式

- **15.5.1 标志。** 用 `regex(..., ignore_case = TRUE)` 忽略大小写。`dotall = TRUE` 让点号跨换行，`multiline = TRUE` 让行首行尾各自成为锚点位置，两项独立。`comments = TRUE` 配合原始字符串，把复杂格式分行并在段旁写注解；一般的空白和从 `#` 开始的行内注释会被忽略，需要字面匹配时要转义。[原书](https://r4ds.hadley.nz/regexps.html#sec-flags)
- **15.5.2 字面匹配。** 只找给定文本用 `fixed()`，即使输入含点号也按原样查找。它支持简单的忽略大小写；需要当地语言的对照规则用 `coll(..., locale = ..., ignore_case = TRUE)`，例如土耳其语中带点和不带点的 i 有不同配对。[原书](https://r4ds.hadley.nz/regexps.html#fixed-matches)

## 15.6 实践

- **15.6.1 核对命中。** 建立应命中和应排除的输入。句首词要同时检查句首锚点、整个候选组、词尾边界；仅在首项加锚点或直接匹配词首会引入误报。把实际发现的误报加到反例集合。[示例：检查告警行](../examples/15-alert-prefix.md) · [原书](https://r4ds.hadley.nz/regexps.html#check-your-work)
- **15.6.2 布尔组合。** 要求多项特征同时存在且次序任意时，对每个条件分别 `str_detect()` 并用 `&` 合并；`|` 表示任一条件，`!` 可把“完全由辅音组成”转为“没有元音”。后一种简化假定输入为非空的字母词。[原书](https://r4ds.hadley.nz/regexps.html#sec-boolean-operations)
- **15.6.3 由代码构造。** 先根据分析范围清理词表（如从颜色名去除带数字的色阶），再将字面词条用 `str_escape()` 转义、用 `str_flatten(..., "|")` 连接，最后按需要给整个组加边界。词表匹配只能说明拼写一致，如英语 snow 既可指色名也可指积雪。[示例：词表中带点的标签](../examples/15-build-tag-pattern.md) · [原书](https://r4ds.hadley.nz/regexps.html#creating-a-pattern-with-code)
- **15.6.4 练习要点。** 对同一组输入比较单模式与多条件的结果。检验拼写规律时同时搜支持和反例；由真实名称建立词表前，先去掉只属于目录排版的说明。[原书](https://r4ds.hadley.nz/regexps.html#exercises-2)

## 15.7 其他使用位置

- **15.7.1 tidyverse。** `matches()` 针对列名，可用于 `select()`、`rename_with()` 和 `across()`。`pivot_longer(names_pattern = ...)` 用一个带捕获组的模式把列名中的字段映射到 `names_to`。在 `separate_longer_delim()` 或 `separate_wider_delim()` 中，普通分隔符按字面处理，传入 `regex(", ?")` 则同时接受逗号和逗号后一个空格。[原书](https://r4ds.hadley.nz/regexps.html#tidyverse)
- **15.7.2 base R。** `apropos()` 按模式查找搜索路径中的对象名；`list.files(pattern = ...)` 按文件名筛选，扩展名前的点号应按字面匹配并约束结尾。stringr 经 stringi 使用 ICU，base R 的正则函数通常使用 TRE，支持 `perl = TRUE` 的函数可切换为 PCRE。迁移 Unicode 类或 `(?...)` 扩展语法时，在目标函数重跑正反例。[原书](https://r4ds.hadley.nz/regexps.html#base-r)

## 15.8 小结

遇到超出本章的语法，查看 `vignette("regular-expressions", package = "stringr")` 对 stringr 支持范围的说明。缺少操作函数时可继续查 stringi。[原书](https://r4ds.hadley.nz/regexps.html#summary)
