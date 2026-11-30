# 第 24 章　网页采集

需要从网页提取重复记录、属性或 HTML 表格时查阅。原书使用 rvest。[官网第 24 章](https://r4ds.hadley.nz/webscraping.html)

## 24.1 选择数据入口

站点提供结构化 API 时，作者建议优先查找相应 R 包或接口，直接取得 JSON，减少页面改版带来的影响。采集 HTML 时显式加载 rvest，加载 tidyverse 不会自动附加它。[导言](https://r4ds.hadley.nz/webscraping.html#introduction) · [24.1.1 准备](https://r4ds.hadley.nz/webscraping.html#prerequisites)

## 24.2 确定采集和使用范围

本节是作者对采集决策的考量。批量请求应留间隔，缓存已取页面，减少服务器负荷；原书用 polite 包说明这两项措施。[采集伦理与法律](https://r4ds.hadley.nz/webscraping.html#scraping-ethics-and-legalities)

- **24.2.1 服务条款。** 查清访问是否需要账号、是否明确同意条款、站点对采集的要求。条款的约束力取决于地区和访问方式。[原节](https://r4ds.hadley.nz/webscraping.html#terms-of-service)
- **24.2.2 可识别个人的信息。** 公开资料汇集后仍可能暴露个人身份。决定采集哪些字段和向谁发布时，应考虑组合识别的风险。[原节](https://r4ds.hadley.nz/webscraping.html#personally-identifiable-information)
- **24.2.3 版权。** 分清事实值与原创文字、图片，同时考虑当地对数据库的保护。采集原创内容用于研究时，把范围限于研究所需，具体用途与当地规则仍影响判断。[原节](https://r4ds.hadley.nz/webscraping.html#copyright)

## 24.3 把页面读成树

重复出现的结构常常对应重复记录。先在正文找到包住一条完整记录的元素，然后沿它的后代找字段。[HTML 基础](https://r4ds.hadley.nz/webscraping.html#html-basics)

- **24.3.1 元素。** `head` 存元数据，`body` 包含页面正文。`section`、`li` 等可形成记录的边界，段落中还可嵌套链接和强调标记。父元素的文本包含其后代的文字。[原节](https://r4ds.hadley.nz/webscraping.html#elements)
- **24.3.2 属性。** `class` 和 `id` 常用于定位，链接的 `href`、图片的 `src` 则可能直接存有所需的值。[原节](https://r4ds.hadley.nz/webscraping.html#attributes)

## 24.4 选节点，再取值

`read_html()` 把原始 HTML 解析为文档树。试验选择器时可用 `minimal_html()` 固定一小段输入，保留典型记录和一个缺字段的记录。[数据提取](https://r4ds.hadley.nz/webscraping.html#extracting-data)

### 24.4.1 找元素

选择器 `p` 按标签、`.price` 按类、`#catalog` 按文档内唯一的 ID 匹配。`html_elements()` 收集全部匹配，零匹配会得到长度为零的节点集；`html_element()` 对每个输入取首个匹配，零匹配时保留缺失节点。对整份文档使用单数函数只会得到一个位置。[原节](https://r4ds.hadley.nz/webscraping.html#find-elements)

### 24.4.2 缺字段时保留记录位置

用复数函数选出所有记录容器，再对同一批容器用单数函数逐列取字段。中间一条缺价时，该条的价格转为 NA，后一条的价格仍跟随自己的标识。如果在整页分别取名字和价格，缺项会使价格提前；某条的重复价格甚至能补足总长度，让错配难以察觉。如果字段本应唯一，先按容器数匹配数，检查超过一项的记录。若业务上允许多项，则保留每个容器的全部匹配及其记录标识。[原节](https://r4ds.hadley.nz/webscraping.html#nesting-selections) · [示例：缺价与重复价格同时出现](../examples/24-align-records.md)

### 24.4.3 正文与属性

读浏览器中近似可见的文字用 `html_text2()`，它处理嵌套元素、空白和换行，解析后的 `&amp;` 会还原成 `&`。取链接地址等属性用 `html_attr()`，返回字符值，之后按字段含义解析为数值或日期。[原节](https://r4ds.hadley.nz/webscraping.html#text-and-attributes)

### 24.4.4 表格

确认源 HTML 使用 `table`、行 `tr`、表头 `th` 和数据单元 `td`。对文档调用 `html_table()` 得到每表一个 tibble 的列表，对单个表节点调用则直接得到 tibble。默认类型推断会把形似数字的代码转为数值，前导零随之丢失。需要保留原值时用 `convert = FALSE`，之后单独解析测量列。[原节](https://r4ds.hadley.nz/webscraping.html#tables) · [示例：保留站点编号](../examples/24-preserve-table-codes.md)

## 24.5 验证选择器

在浏览器 Inspect 面板对照多条记录的共同祖先、类与 ID。SelectorGadget 可根据点选的正反例生成候选，Copy as Selector 通常只定位一个具体节点。对候选检查是否遗漏目标、是否误收导航或推荐栏，并抽查所选记录的标识和字段。网页改版后重新验证。[原节](https://r4ds.hadley.nz/webscraping.html#sec-css-selectors)

## 24.6 把页面整理成数据框

网页结构和字段顺序都可能随时间变化。以下是原书页面及存档的处理依据。[综合案例](https://r4ds.hadley.nz/webscraping.html#putting-it-all-together)

- **24.6.1 影片卡片。** 原书页面每个 section 代表一部电影。先验证七个容器，再从每个容器取标题、导演及整块开场文字。上映日期位于首个段落，去掉固定前缀后解析为 Date。页面若调整段落顺序，要重新确定日期选择器。[原节](https://r4ds.hadley.nz/webscraping.html#starwars)
- **24.6.2 IMDb 存档。** 表格读出的是复合单元格。保留排名片名列与评分列，归一换行和缩进，再按开头排名、片名、末尾括号中的年份拆列。拆出的排名与年份仍为字符。投票人数藏在评分元素的 title 属性里，先取人数片段，再解析千位分隔符；对整句直接取首个数字会得到评分。将人数并回表时使用同一批数据行，检查每行对应的影片。[原节](https://r4ds.hadley.nz/webscraping.html#imdb-top-films) · [示例：取出每行的投票人数](../examples/24-extract-votes.md)

## 24.7 浏览器里有数据，读入后却找不到

先比较原始 HTML 和浏览器 Elements 面板里的节点。若数据由 JavaScript 后加，静态 `read_html()` 没有执行脚本，修改 CSS 选择器也找不到节点。可回查数据接口，或考虑能执行脚本的浏览器会话，代价是启动浏览器并等待内容就绪。原书描述了 chromote/Chrome 的实现方向。[原节](https://r4ds.hadley.nz/webscraping.html#dynamic-sites)

## 24.8 收尾

按页面的观察单位核对结果，每行对应一条原始记录，可选字段的缺值位置可追溯。在决定保存或发布哪些字段时，回到 24.2 的用途与可识别性判断。[小结](https://r4ds.hadley.nz/webscraping.html#summary)
