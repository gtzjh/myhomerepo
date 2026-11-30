# 20 电子表格

## [20.1 导言](https://r4ds.hadley.nz/spreadsheets.html#introduction)

Excel 和 Google Sheets 把数据放在工作簿的工作表里。一张工作表还可以有说明、分组标题和为读者设置的格式。导入前先确定每行代表什么、表头在哪里、哪些单元格属于数据。设计供协作者填写的表格时，原书推荐 [Broman 与 Woo 的数据组织建议](https://doi.org/10.1080/00031305.2017.1375989)。

## [20.2 Excel](https://r4ds.hadley.nz/spreadsheets.html#excel)

### [20.2.1 准备](https://r4ds.hadley.nz/spreadsheets.html#prerequisites)

用 readxl 读取工作簿，用 writexl 导出。readxl 随 tidyverse 安装，调用时显式使用包名或加载该包。

### [20.2.2 选择读取函数](https://r4ds.hadley.nz/spreadsheets.html#getting-started)

给出本地文件路径，`readxl::read_excel()` 自动识别 XLS 或 XLSX；已知格式时也可调用对应的 `read_xls()`、`read_xlsx()`。读入后得到 tibble。

### [20.2.3 读表头、缺失值和混合输入](https://r4ds.hadley.nz/spreadsheets.html#sec-reading-spreadsheets-excel)

先试读并检查列名、行数、类型和异常值。要在 Excel 中查看时打开副本，R 脚本始终读取原件。默认第一行作为列名；给 `col_names` 传入新名称后，该行会被当成数据，原表有一行表头时配合 `skip = 1`。作者建议用 snake_case。空白和 Excel 的错误值（如公式 `=NA()`）通常读成缺失；文本占位符如 `"N/A"` 需根据表中含义通过 `na` 指定。

`col_types` 按列给出 `"skip"`、`"guess"`、`"logical"`、`"numeric"`、`"date"`、`"text"` 或 `"list"`。如果数量列含可解释的文字，强读数值会报警并把异常格转成缺失，失去原始内容。先读作文本，按已核实的含义替换后解析成数值，再核对缺失位置。[示例：保留并修正文字数量](../examples/20-recover-count.md)

### [20.2.4 多个工作表](https://r4ds.hadley.nz/spreadsheets.html#reading-worksheets)

默认读第一张表。用 `excel_sheets()` 枚举名称，再用 `sheet` 指定目标。原书各岛的企鹅表把缺测写成文本 `"NA"`，指定 `na = "NA"` 后测量列可推断为数值。各表记录同一类观测且字段含义、类型一致时，用 `bind_rows()` 纵向合并；核对行数等于各表行数之和。[示例：合并两站记录](../examples/20-combine-worksheets.md)

### [20.2.5 读取局部区域](https://r4ds.hadley.nz/spreadsheets.html#reading-part-of-a-sheet)

数据上下都有文字时，整表读入会把说明当成表头或观测，也可能让日期和数值列变为文本。可用 `skip`、`n_max` 控制行数；边界已知时作者推荐 `range`。A1 记法中，字母代表列、数字代表行，范围两端均包含在内。把真正的表头算入范围，所得观测行数比范围的行数少一。[示例：去掉表外说明](../examples/20-select-rectangle.md)

### [20.2.6 单元格类型](https://r4ds.hadley.nz/spreadsheets.html#data-types)

CSV 从字符开始解析，Excel 单元格可分别存储逻辑值、数字、日期时间或文本。数字按浮点数存储，日期用数值及日期格式表示。显示小数位数不决定精度，输入带前导单引号的数字会成为文本。先查看 readxl 推断出的列类型，再针对偏差重读。同一列确实需要保留异质数据时，指定 `"list"`，每个元素独立保留该格推断出的类型。若背景色或粗体本身编码数据，可查 tidyxl 的单元格和格式接口。[示例：保留异质单元格](../examples/20-mixed-cells.md)

### [20.2.7 写出 Excel](https://r4ds.hadley.nz/spreadsheets.html#sec-writing-to-excel)

`writexl::write_xlsx()` 可直接写出数据框；`col_names` 控制是否写表头，`format_headers` 控制默认表头样式。Excel 往返可能丢失因子水平及整数类型。交付表格后仍需保留完整 R 类型的中间结果时，可单独用 RDS 缓存。[示例：检查往返后的类型](../examples/20-excel-roundtrip.md)

### [20.2.8 设置输出格式](https://r4ds.hadley.nz/spreadsheets.html#formatted-output)

需要在工作簿中操作指定工作表或设置样式时，可用 openxlsx。函数采用 camelCase，参数顺序和工作簿对象的操作方式与 tidyverse 不同；先依据函数示例确认要操作的工作簿和工作表。[openxlsx 格式示例](https://ycphs.github.io/openxlsx/articles/Formatting.html)

### [20.2.9 练习中的导入判断](https://r4ds.hadley.nz/spreadsheets.html#exercises)

像编号这样的标识符按文本保留，计数按数值处理。分组标签占据合并单元格时先辨认组边界，再向下填充标签；嵌在记录间的品牌标题行需先提取品牌并向下传播，然后移除标题行，最后转换计数等列。现有表头可在导入后用 `janitor::clean_names()` 统一。指定格式的读取器须匹配真实文件格式。[示例：将嵌入的标题还原为分组列](../examples/20-restore-group.md)

## [20.3 Google Sheets](https://r4ds.hadley.nz/spreadsheets.html#google-sheets)

### [20.3.1 准备](https://r4ds.hadley.nz/spreadsheets.html#prerequisites-1)

googlesheets4 通过 Sheets API v4 操作在线工作簿；使用时显式加载或加包名前缀。

### [20.3.2 选择操作](https://r4ds.hadley.nz/spreadsheets.html#getting-started-1)

`read_sheet()`（别名 `range_read()`）接受工作簿 URL 或文件 ID。用 `gs4_create()` 新建工作簿，用 `sheet_write()` 将数据写入工作表。

### [20.3.3 读取 Google Sheets](https://r4ds.hadley.nz/spreadsheets.html#reading-google-sheets)

`/spreadsheets/d/` 后的文件 ID 定位整个工作簿，先用 `sheet_names()` 列出工作表，再用 `sheet` 选表、`range` 限定单元格。返回 tibble。可使用 `col_names`、`skip` 和 `na`；指定 `col_types` 时用紧凑的类型代码，如 `"dcccc"` 表示一列 double 后跟四列 character。原书学生年龄列混合数字、空白和文字，Sheets 默认返回列表列，Excel 示例默认返回字符列。[示例：读取公开表中的混合年龄列](../examples/20-public-sheet.md)

### [20.3.4 写入 Google Sheets](https://r4ds.hadley.nz/spreadsheets.html#writing-to-google-sheets)

`googlesheets4::sheet_write(data, ss = id, sheet = tab)`（别名 `write_sheet`）把数据框写入指定工作簿的工作表。明确目标工作表名称，已有同名表的内容会被替换。

### [20.3.5 认证](https://r4ds.hadley.nz/spreadsheets.html#authentication)

公开表可先调用 `gs4_deauth()` 匿名读取。读私有表或写表需要拥有相应权限的账户；需要明确账号时用 `gs4_auth(email = ...)`，按浏览器提示完成授权。[googlesheets4 认证说明](https://googlesheets4.tidyverse.org/articles/auth.html)

### [20.3.6 练习中的跨来源核对](https://r4ds.hadley.nz/spreadsheets.html#exercises-1)

对同一份 Excel 和 Sheets 数据，分别核对列类型、缺失位置与观测行数。如果后续要合并，先统一标识符、计数和分组标签的表示。

## [20.4 小结](https://r4ds.hadley.nz/spreadsheets.html#summary)

两个后端可用相近的参数定位表头、工作表和范围。移植导入代码时要调整列类型语法，并检查实际得到的列；输出时按本地文件或在线工作表选择写入接口。
