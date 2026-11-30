# 23 层级数据

## [23.1 从树形记录到矩形表](https://r4ds.hadley.nz/rectangling.html#introduction)

先确定一行要代表什么，再决定如何处理父记录及其子记录。Web API 的一次响应可能包括总体状态、多条匹配和每条匹配的属性，直接摊平容易混淆这三层。[23.1.1](https://r4ds.hadley.nz/rectangling.html#prerequisites) 使用 tidyr 展开列表列，repurrrsive 提供真实响应的快照，jsonlite 解析 JSON。

## [23.2 列表](https://r4ds.hadley.nz/rectangling.html#lists)

原子向量的元素共用一种类型。列表可以同时装入数值向量、字符串、模型或下一级列表，子项可命名，也可只按位置访问。

### [23.2.1 查看层级](https://r4ds.hadley.nz/rectangling.html#hierarchy)

用 `list(a, b)` 保留两棵子树；`c(a, b)` 连接两个列表时把它们的顶层元素接到一起。先用 `str()` 看缩进、名称、类型和长度；层级很多时，RStudio 的 `View()` 能逐层展开并显示所选节点的取值路径。

### [23.2.2 把列表放进一列](https://r4ds.hadley.nz/rectangling.html#list-columns)

在 tibble 中，一行可对应一个任意大小的对象。筛选父行会带走整格内容，打印时看到的类型和长度只是摘要。用 `pull()` 取出整列再查看结构。重抽样结果和拟合模型也可如此保存。基础 R 的 `data.frame()` 通常把传入的列表当成多列，用 `I(list(...))` 才能在构造时将其保存在一列。

## [23.3 逐层展开](https://r4ds.hadley.nz/rectangling.html#unnesting)

### [23.3.1 按属性展开为列](https://r4ds.hadley.nz/rectangling.html#unnest_wider)

跨记录含义相同的命名属性适合用 `unnest_wider()`，按名字对齐，缺少标量属性的行补缺失值，父表行数保持。父子字段重名时用 `names_sep = "_"` 保留字段来源。

### [23.3.2 按观测展开为行](https://r4ds.hadley.nz/rectangling.html#unnest_longer)

一组同类、数量可变的子项适合用 `unnest_longer()`；父记录的标识随子项重复。长度为零默认贡献零行。若分析以全部父记录为分母，设置 `keep_empty = TRUE`，空组会留下一行，子项为缺失值。[保留没有读数的站点](../examples/23-empty-stations.md)

### [23.3.3 元素类型不一致](https://r4ds.hadley.nz/rectangling.html#inconsistent-types)

展开后仍出现列表列，先查看每一格的类型。数值、文本和布尔值混在子列表中，无法简化到共同的原子类型时，可以得到每格只含一个值的列表列。后续转换取决于值的含义，比如文本是否代表测量失败；强制转数值会抹去这一信息。

### [23.3.4 其他展开方式](https://r4ds.hadley.nz/rectangling.html#other-functions)

`unnest_auto()` 适合探索时试探方向。作者建议确定结构后显式指定方向，方便解释一行的含义。若每格本身是一张二维表，用 `unnest()` 可同时展开其中的行和列。

### [23.3.5 改变展开方向及对齐关系](https://r4ds.hadley.nz/rectangling.html#exercises)

无名元素也能按位置展开为列，需要 `names_sep` 生成带位置的列名，较短记录尾部补缺失。命名元素展开为行时，默认附带名称索引列；用 `indices_to` 指定其列名，或用 `indices_include = FALSE` 丢弃索引。并列列表若按位置一一配对，一次展开两列；分别展开会在同一父记录内形成全部组合。[保持时间与读数配对](../examples/23-paired-readings.md)

## [23.4 真实资料中的多层结构](https://r4ds.hadley.nz/rectangling.html#case-studies)

### [23.4.1 很宽的仓库记录](https://r4ds.hadley.nz/rectangling.html#very-wide-data)

原书的 gh_repos 快照从 6 组用户数据起步。把每组仓库按行展开得到 176 行，再将命名仓库对象展开成 68 个属性。用 `names()` 检视列，再选分析需要的字段。若要同时保留仓库和所有者的标识，展开 owner 时加来源前缀，区分 id 与 owner_id。[保留两级标识](../examples/23-owner-ids.md)

### [23.4.2 把多值关系拆成子表](https://r4ds.hadley.nz/rectangling.html#relational-data)

got_chars 的一行代表一个人物。先展开命名的人物属性，以 id 标识主表。头衔、别名等可以各自有多个值，分别取 id 和一列，展开为子表；这样每行只表示一种关系。头衔原始展开得到 59 行，其中包含空字符串，清除后剩 52 行。空字符串本身占一个元素，和没有元素的空列表行为不同。按需用 id 连接主表。[生成人物头衔表](../examples/23-title-table.md)

### [23.4.3 深层地理编码结果](https://r4ds.hadley.nz/rectangling.html#deeply-nested)

gmaps_cities 的响应先展开为 status 和 results，实际使用时先查失败状态。将 results 展成每个候选一行，再展开候选属性。书中五个查询得到七个候选，Washington 同时匹配州和城市，Arlington 匹配不同州的同名城市。保留格式化地址以识别候选。geometry 中的 location 给出一个点，bounds 给出矩形的两个对角。需要完整边界时分别命名东北、西南角，再一起展开并保留前缀。路径确定后，若只需少数字段，可用 `hoist()` 按路径提取，避免生成大量无关列。[从候选地址提取边界](../examples/23-location-bounds.md)

### [23.4.4 用结构检查解释结果](https://r4ds.hadley.nz/rectangling.html#exercises-1)

同一所有者在多个仓库重复，可先去重所有者对象，再核查是否一位所有者一行。记录的创建或更新时间只能约束采集时刻。将多个关系字段统一堆成长表前，确认各字段内部的数据类型和含义允许共用值列。地址分量数量随候选粒度变化；先按分量展开，再检查类型标签的位置是否有稳定含义，决定保留标签行还是生成位置列。

## [23.5 从 JSON 建立起始表](https://r4ds.hadley.nz/rectangling.html#json)

### [23.5.1 六种数据类型](https://r4ds.hadley.nz/rectangling.html#data-types)

null 表示缺值，解析后可能是 R 的 NULL。字符串必须用双引号；数字可用科学计数法，JSON 没有 Inf 和 NaN；逻辑值写作 true 和 false。这四种都是标量。数组用方括号按顺序容纳元素，允许混合类型；对象用花括号按字符串键保存属性。日期和时间通常编码成字符串，按含义用 `readr::parse_date()` 或 `parse_datetime()`；数字若用字符串传输，可用 `parse_double()` 并检查解析结果。

### [23.5.2 保留解析时的层次](https://r4ds.hadley.nz/rectangling.html#jsonlite)

文件路径传给 `jsonlite::read_json()`，已有 JSON 文本传给 `parse_json()`。它们默认保留数组与对象的列表结构。`fromJSON()` 默认尝试简化为向量或表，作者偏好在复杂资料中显式逐层展开，以便追踪类型和观测单位的变化。

### [23.5.3 区分顶层数组和对象](https://r4ds.hadley.nz/rectangling.html#starting-the-rectangling-process)

顶层数组若每个元素是一条记录，可直接把解析结果放入 tibble 的列表列，一行对应一条。若顶层是一次响应的命名对象，把整个对象再包一层 `list()`，得到一行，展开属性后再展开记录数组。仅当上下文可舍弃时才直接提取 results 数组。[保留响应元数据](../examples/23-response-context.md)

### [23.5.4 行式与列式 JSON](https://r4ds.hadley.nz/rectangling.html#exercises-2)

同一张表可以存成逐条对象的数组，也可以存成每个字段对应一个数组的对象。后者先展开字段，再按位置同步展开各列；null 占着原来的位置，不能事先删掉，否则其余字段会错配。[从两种编码还原同一张表](../examples/23-json-orientation.md)

## [23.6 小结](https://r4ds.hadley.nz/rectangling.html#summary)

每次只拆当前一层，检查新行对应的实体、父键及剩余列表，再选择下一步的展开方向。到达目标粒度即可停止，其他分支可以留在原结构中供别的问题使用。
