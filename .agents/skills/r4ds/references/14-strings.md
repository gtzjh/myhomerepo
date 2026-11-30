# 第 14 章 字符串

## [14.1 引言](https://r4ds.hadley.nz/strings.html#introduction)

[14.1.1 准备](https://r4ds.hadley.nz/strings.html#prerequisites)。字符向量的每个元素可以包含多个字符。stringr 的 `str_` 函数处理元素内容，tidyr 可将其中的字段拆回观测行或变量列。原书用 babynames 演示重复计数的姓名，以下例子自带数据。

## [14.2 创建字符串](https://r4ds.hadley.nz/strings.html#creating-a-string)

- [14.2.1 转义](https://r4ds.hadley.nz/strings.html#escapes)。单、双引号都能界定字符串；选与内容错开的引号可减少转义。普通字符串里用 `\\` 表示一个反斜杠，用反斜杠转义同一类型的引号。控制台一直出现续行提示 `+` 时检查引号是否闭合，在 RStudio 按 Esc 可取消输入。控制台打印会再次转义以便重建字面量，核查实际内容用 `str_view()` 或 `writeLines()`。
- [14.2.2 原始字符串](https://r4ds.hadley.nz/strings.html#sec-raw-strings)。R 4.0 起可用 `r"(…)"` 直接写含反斜杠、引号或多行的内容。若内容也有结束标记，改用方括号、花括号或带相同数量短横的界定符。
- [14.2.3 特殊字符](https://r4ds.hadley.nz/strings.html#other-special-characters)。普通字符串的 `\n`、`\t` 会产生换行和制表符，`\u`、`\U` 后的十六进制数字指定 Unicode 码点。原始字符串保留这些符号的字面形式。
- [14.2.4 练习要点](https://r4ds.hadley.nz/strings.html#exercises)。看似普通空格的位置可能藏有不换行空格 U+00A0，用可视化检查判断为什么分词失败。[检查标签中的空白](../examples/14-hidden-space.md)

## [14.3 从数据生成文本](https://r4ds.hadley.nz/strings.html#creating-many-strings-from-data)

- [14.3.1 逐元素拼接](https://r4ds.hadley.nz/strings.html#str_c)。`str_c()` 把对应位置的字段组成一条文本，标量可扩展到每一行，其他长度需一致。任一字段缺失会令该行结果缺失。在拼接前用 `coalesce()` 可给个别字段设默认值，在拼接后用则替换整条缺失标签。
- [14.3.2 模板](https://r4ds.hadley.nz/strings.html#sec-glue)。固定文字与多处变量交错时，`str_glue()` 的大括号内可直接计算表达式，`{{`、`}}` 输出字面括号。默认模板会把缺失显示为文字 NA，制作标签时先决定是否应保留真正的缺失。[给缺字段的样品生成标签](../examples/14-label.md)
- [14.3.3 组内合并](https://r4ds.hadley.nz/strings.html#str_flatten)。`mutate()` 适合每行生成标签，`summarise()` 中的 `str_flatten()` 将组内整个向量按已有顺序压成一个字符串，`collapse` 指定分隔符，`last` 可单设末项连接词。[按样地列出物种](../examples/14-inventory.md)
- [14.3.4 练习要点](https://r4ds.hadley.nz/strings.html#exercises-1)。从 `paste()` 迁移时注意其默认以空格分隔，`paste0()` 与 `str_c()` 默认无分隔；可给 `str_c()` 设 `sep = " "`。base 的拼接能将 NA 转为文本并循环较短的向量，替换函数前核对缺失和长度不等的输入。

## [14.4 从文本提取数据](https://r4ds.hadley.nz/strings.html#extracting-data-from-strings)

- [14.4.1 拆成行](https://r4ds.hadley.nz/strings.html#separating-into-rows)。每条记录含数量不定的同类值时，用 `separate_longer_delim()` 按字面分隔符拆成多行，其他列随每一项重复。紧凑编码里每项占相同字符数时，改用 `separate_longer_position(width = …)`。
- [14.4.2 拆成列](https://r4ds.hadley.nz/strings.html#sec-string-columns)。各位置代表固定字段时，`separate_wider_delim()` 由 `names` 指定输出列，名字设为 `NA` 可跳过那一段；`separate_wider_position()` 用具名整数 `widths` 指定每列字符数，不命名的宽度只消耗字符。拆得的数字外观字段仍是字符，先判断前导零是否属于标识。
- [14.4.3 诊断列数不符](https://r4ds.hadley.nz/strings.html#diagnosing-widening-problems)。按分隔符拆列时，`separate_wider_delim()` 默认遇到段数不符即报错。段数不足用 `too_few = "debug"`，段数过多用 `too_many = "debug"`，两者可以同时使用。保留原串，按 `字段_ok` 筛出失败行，检查 `字段_pieces` 和 `字段_remainder`。若分隔策略错误，修正后恢复默认报错；若字段确可缺省，`align_start` 向右补 NA，`align_end` 向左补。多余内容确可舍弃用 `drop`，属于最后一列用 `merge`。[诊断带连字符的样地说明](../examples/14-field-count.md)

  固定宽度的 `separate_wider_position()` 同样可先定位失败行，再检查原串和余串。它用 `字段_width` 记录实际字符数，宽度不足时可用 `align_start`，超宽时可用 `drop`。

## [14.5 长度和位置](https://r4ds.hadley.nz/strings.html#letters)

- [14.5.1 长度](https://r4ds.hadley.nz/strings.html#length)。`str_length()` 给每个元素返回码点数，缺失仍缺失。统计名称长度分布时，一行若已汇总多人，`count(length, wt = n)` 数的是人数；不加权数的是记录行。观测到相同最大长度时应查数据生产规则，书中关于姓名截断的说法是推测。
- [14.5.2 截取](https://r4ds.hadley.nz/strings.html#subsetting)。`str_sub(x, start, end)` 从 1 开始，含首尾；负位置从末尾回数，-1 为末字符。短串会返回可取部分，因此取到结果不证明原始记录达到规定长度。
- [14.5.3 练习要点](https://r4ds.hadley.nz/strings.html#exercises-2)。取中间字符要先决定偶数长度取左、右还是两个。讨论长度或首尾字母的流行趋势时，按年份分组并区分姓名记录频数与实际使用人数。

## [14.6 非英语文本](https://r4ds.hadley.nz/strings.html#sec-other-languages)

- [14.6.1 编码](https://r4ds.hadley.nz/strings.html#encoding)。字节的解释取决于编码，同一字节可在 Latin1 与 Latin2 中代表不同字符。用 `charToRaw()` 查看字节；readr 默认 UTF-8，遇旧系统文件优先查来源文档，再按 `read_csv(..., locale = locale(encoding = ...))` 解码。文档缺失时 `guess_encoding()` 可提供候选，长样本通常更有用，需用已知地名或文本复核。[解码历史站名](../examples/14-decode.md)
- [14.6.2 组合字符](https://r4ds.hadley.nz/strings.html#letter-variations)。同一带变音符号的字母可由单一码点或基本字母加组合记号组成。看起来相同却可能长度不同，按第一个位置截取可能丢失重音，`==` 也可能不等；要识别这两种规范等价写法可用 `str_equal()`。[核查站名的两种写法](../examples/14-equivalent.md)
- [14.6.3 区域设置](https://r4ds.hadley.nz/strings.html#locale-dependent-functions)。大小写与排序要服从文本语言，如土耳其语的带点 i、捷克语把 ch 排在 h 后。base R 的相关行为可受操作系统 locale 影响，stringr 的相关大小写和排序函数默认用英语。需要地区规则时为 `str_to_upper()`、`str_sort()` 明确给 `locale`，表格行排序用 `arrange(.locale = …)`。区域代码可带地区（如 en_GB），用 `stringi::stri_locale_list()` 查询。

## [14.7 小结](https://r4ds.hadley.nz/strings.html#summary)

文本若按字面分隔符或固定宽度即可解释，可直接拆分。需要描述可变文本模式、或按模式拆成多列（`separate_wider_regex()`）时，转看[第 15 章 正则表达式](https://r4ds.hadley.nz/regexps.html)。
