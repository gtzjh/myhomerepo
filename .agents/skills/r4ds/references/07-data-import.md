# 07 数据导入

## [7.1 从文本到矩形表](https://r4ds.hadley.nz/data-import.html#introduction)

一份纯文本文件存的是字符。把它读成可分析的表，需要确定记录和字段的边界，再解释每个字段的值。[7.1.1 所需包](https://r4ds.hadley.nz/data-import.html#prerequisites)介绍 tidyverse 中的 readr 包，本章用它读写矩形文本文件并解析字段值。

## [7.2 读入文件](https://r4ds.hadley.nz/data-import.html#reading-data-from-a-file)

CSV 通常首行写列名，后面每行一条记录，以逗号划分字段。给 `read_csv()` 提供项目相对路径或数据 URL，得到 tibble。先将控制台报告的行列数、分隔符、各类型的列名与原始文本对照；`spec()` 能取出完整列规格。确认规格后可用 `show_col_types = FALSE` 关闭提示，这个参数只影响显示。

### [7.2.1 检查名称、缺失值和变量含义](https://r4ds.hadley.nz/data-import.html#practical-advice)

看实际值，区分字符串标记和 R 的缺失值。如果空字段、`NA` 和 `N/A` 都代表缺测，将三个标记一起传入 `na`，因为显式设置会替换默认列表。含空格或以数字开头的列名可用反引号引用；少量改名用 `dplyr::rename()` 明确新旧对应，整表统一为蛇形名称可用额外的 janitor 包的 `clean_names()`。

类别标签可用 `factor()` 转为因子，显示的文字相同，类型和水平已经改变。若数值列混入拼写形式的数字，先核实含义，再用 `dplyr::if_else()` 对每个值按条件选择替换值或原值，最后解析数值。跳过修正直接解析可能把有效观测变成缺失。[恢复混合记录中的测量值](../examples/07-recover-measurement.md)

### [7.2.2 定位表头和首条记录](https://r4ds.hadley.nz/data-import.html#other-arguments)

固定行数的前置说明用 `skip` 跳过；注释带统一标记时可指定 `comment`，注意该标记之后的行内文字也可能被忽略。无表头文件用 `col_names = FALSE` 生成 X1、X2 等列名，也可传入列名向量，两种方式都会保留首条记录。用 `I("…")` 传入含换行的原始文本就能试读一个小片段。[读入带说明的无表头记录](../examples/07-read-headerless.md)

### [7.2.3 按字段边界选择读取器](https://r4ds.hadley.nz/data-import.html#other-file-types)

| 原始记录 | 读取方式 |
| --- | --- |
| 分号分列，逗号作小数点 | `read_csv2()` |
| 制表符分列 | `read_tsv()` |
| 竖线等自定义分隔符 | `read_delim(delim = "\|")`；省略分隔符时会尝试推断 |
| 字段占固定字符位置 | `read_fwf()` 配合 `fwf_widths()` 给宽度，或 `fwf_positions()` 给起止位置 |
| 若干空白分开各列 | `read_table()` |
| Apache 风格日志 | `read_log()` |

### [7.2.4 从异常形状回查原文](https://r4ds.hadley.nz/data-import.html#exercises)

整行挤进一列先查分隔符；列数忽多忽少，检查表头字段数、数据行是否缺字段或多字段、字段内部的分隔符是否被正确引用。CSV 默认用双引号包围字段，源文件若用单引号，应匹配 `quote`。字符型数值列还可能源于数据中重复出现的表头。先查看原始行再决定如何修正。

## [7.3 控制列类型](https://r4ds.hadley.nz/data-import.html#sec-col-types)

### [7.3.1 理解推断](https://r4ds.hadley.nz/data-import.html#guessing-types)

readr 默认在全文件首尾之间均匀取最多 1,000 行，对每列排除缺失值后推断类型。依次考虑逻辑值（T/F、TRUE/FALSE，忽略大小写）、数值（含科学计数和 Inf）、ISO 8601 日期或日期时间，其余通常保留为字符。稀有值恰好落在样本外时，增加 `guess_max` 可扩大取样；类型有明确业务含义时应显式声明。

### [7.3.2 定位缺失编码和解析问题](https://r4ds.hadley.nz/data-import.html#missing-values-column-types-and-problems)

异常字符串出现在样本内时，整列可能被推为字符且读入成功。按预期类型重读可暴露不一致处：解析失败产生警告，对应值变为缺失。`problems()` 列出源行、列、预期类型和实际文本。回查编码说明，只有明确代表缺失的标记才加入 `na`，重新读取并复核问题表和结果。[查出把数值列变为字符的标记](../examples/07-diagnose-marker.md)

### [7.3.3 按用途声明规格](https://r4ds.hadley.nz/data-import.html#column-types)

`col_types` 可接收以源列名命名的解析器列表。逻辑量用 `col_logical()`，实数用 `col_double()`，在取值范围允许时用 `col_integer()` 存整数，每个元素占用约为双精度的一半。电话和编码即使全是数字也用 `col_character()`，保留前导零和长数字串。已知离散类别用 `col_factor()`，日期和日期时间分别用 `col_date()`、`col_datetime()`。货币等带前后缀的数字用 `col_number()`；它会忽略部分非数字文本，因此不适合检查字段是否完全符合数值格式。

不需要的列可用 `col_skip()` 略过，减少读入开销；只需少数几列时，用 `cols_only()` 指定保留列及其类型。来源不清要保留字面值时，可用 `cols(.default = col_character())` 先把各列读成字符，再逐列解析。

## [7.4 合并同结构文件](https://r4ds.hadley.nz/data-import.html#sec-readr-directory)

将路径或 URL 向量交给 `read_csv()`，记录会按行堆叠。文件多时用 `list.files()` 按模式收集，正则中的文件扩展点要转义，末尾用 `$` 限定后缀，`full.names = TRUE` 保留目录。设 `id = "source"` 将每条记录的源文件写进一列，便于追查某期异常。[按月合并读数并保留来源](../examples/07-stack-files.md)

## [7.5 选择输出格式](https://r4ds.hadley.nz/data-import.html#sec-writing-to-a-file)

文本交换用 `write_csv()` 或 `write_tsv()`，传入数据和目标路径，可设 `na` 控制缺失标记、`append` 追加记录。重新读入时要重新解释文本，例如因子标签仍在，水平信息已丢失。若中间结果需在 R 内完整恢复，用 `write_rds()` 与 `read_rds()`。跨语言读写列式二进制表可选 arrow 包的 `write_parquet()` 与 `read_parquet()`；书中指出 Parquet 通常比 RDS 快，具体取决于数据和运行环境。[检验因子缓存是否保留未使用的水平](../examples/07-cache-factor.md)

## [7.6 手工录入小表](https://r4ds.hadley.nz/data-import.html#data-entry)

一列一组值时，`tibble::tibble()` 可按名称并列写各个向量；若核对重点是同一条记录的几个字段，用 `tibble::tribble()` 以波浪号标记列头，逐行录入以逗号分隔的值，更易发现某行的错配。

## [7.7 小结和后续入口](https://r4ds.hadley.nz/data-import.html#summary)

本章的读法针对矩形纯文本。若来源是工作簿、数据库、Parquet 数据集、嵌套 JSON 或网页，分别转到书中第 20、21、22、23、24 章选择对应接口。
