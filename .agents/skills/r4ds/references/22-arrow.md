# 22 Arrow

## 22.1 在磁盘上分析矩形数据

已有 Parquet 文件时，可用 Arrow 的 dplyr 后端直接查询。已有数据库时，可用 dbplyr 在库内运算。从自己的 CSV 起步，原书建议拿有代表性的查询试跑两种方案，再决定数据放在哪里。CSV 便于人与不同软件交换，反复解析大文件则有时间和内存开销。[原书 22.1](https://r4ds.hadley.nz/arrow.html#introduction)

### 22.1.1 所需包

用 arrow 打开、写出数据集，用 dplyr 组织查询；需要由 DuckDB 执行 SQL 时再用 duckdb 和 dbplyr。[原书 22.1.1](https://r4ds.hadley.nz/arrow.html#prerequisites)

## 22.2 取得大文件

书中西雅图借阅快照约 9 GB，有 41,389,465 行，覆盖 2005 年 4 月至 2022 年 10 月。同一题名可按月重复出现，每行的 Checkouts 已经是借阅次数。下载大文件可用 curl::multi_download()，指定固定目标路径及 resume = TRUE，使中断后可续传。[原书 22.2](https://r4ds.hadley.nz/arrow.html#getting-the-data)

## 22.3 打开数据集

内存预算需包括读入后的对象与计算中间值。书中把文件体积的两倍作为粗估。当全部读入代价过高，用 open_dataset() 并指定 CSV 格式。打开时 Arrow 先扫描样本来推断列类型，打印数据集可查看文件数、格式与 schema；glimpse() 可进一步查看规模和示例值，可能触发读取。前段长期空缺的列容易误判，书中的 ISBN 前约八万行为空，应显式指定字符串类型，也可保留前导零。先筛选或汇总，再 collect() 将能装入内存的结果取回。年度借阅量应按年累加 Checkouts。[原书 22.3](https://r4ds.hadley.nz/arrow.html#opening-a-dataset) · [读取带前导零的 ISBN](../examples/22-csv-schema.md)

## 22.4 Parquet 格式

### 22.4.1 文件内部怎样组织

编码和压缩通常能缩小数据量，减少磁盘传输；列类型随文件保存，重新打开时无须猜测日期或标识符。按列布局让读取器只取查询涉及的列，行组使文件中的不同部分可并行处理；元数据足以排除不相关行组时还可跳读。代价是普通文本编辑器不能直接查看数据，需要相应的读取工具。[原书 22.4](https://r4ds.hadley.nz/arrow.html#sec-parquet) · [原书 22.4.1](https://r4ds.hadley.nz/arrow.html#advantages-of-parquet)

### 22.4.2 选择分区键

分区把记录按键值放到不同文件中。优先考虑查询常用于过滤、又能产生适度大小文件的列。过细会产生大量小文件，过粗则很少能跳过整个文件。书中转述的 Arrow 经验范围是避免文件小于 20 MB 或大于 2 GB，避免分区方案产生超过一万个文件；应根据数据分布、读取系统和实际查询试验。[原书 22.4.2](https://r4ds.hadley.nz/arrow.html#partitioning)

### 22.4.3 重写并核查布局

借阅数据常按年查询。对磁盘数据集 group_by() 后调用 write_dataset() 写入新目录，分组键决定分区。Hive 风格目录采用“键=值”，重新打开根目录可从路径恢复分区列。核对目录、文件数和实际大小，再判断转换的收益。书中该快照从一个约 9 GB 的 CSV 转为 18 个年度 Parquet 文件，总计约 4 GB。[原书 22.4.3](https://r4ds.hadley.nz/arrow.html#rewriting-the-seattle-library-data) · [按年分区并回读](../examples/22-year-partitions.md)

## 22.5 用 dplyr 查询 Arrow

对 Parquet 根目录调用 open_dataset()，再筛选、分组、汇总和排序。构建管道时由后端翻译表达式，打印查询可检查输出列、类型、分组和排序；调用 collect() 才执行并返回 R 对象。判断某个 R 表达式能否翻译时，查看所装版本的 help("acero", package = "arrow")。[原书 22.5](https://r4ds.hadley.nz/arrow.html#using-dplyr-with-arrow)

### 22.5.1 判断加速来自哪里

在相同过滤条件、聚合与排序下比较两种布局，计时范围包含 collect()，先核对结果一致。按年过滤可以排除其他年份的目录，按列读取只需访问筛选与计算所需的字段。书中单年查询的 elapsed 从约 11.4 秒降至 0.063 秒，比较中格式与分区同时改变，不能据此拆算各自贡献或预测另一台机器的耗时。[原书 22.5.1](https://r4ds.hadley.nz/arrow.html#sec-parquet-fast) · [对照两种布局的月度查询](../examples/22-compare-layouts.md)

### 22.5.2 切换到 DuckDB

to_duckdb() 将 Arrow 数据集交给 DuckDB 作为查询源，交接时无须先复制整张表进 R。之后 dplyr 由 dbplyr 翻译成 SQL，collect() 取回结果。本例的 SQL SUM(列) 只累加非 NULL 值；组内该列全为 NULL 时返回 NULL，在 R 结果中显示为 NA。[原书 22.5.2](https://r4ds.hadley.nz/arrow.html#using-duckdb-with-arrow) · [用 DuckDB 汇总 Arrow 数据](../examples/22-duckdb-query.md)

### 22.5.3 将练习转成分析决定

比较年度热门图书时，先界定材料范围，例如只统计纸书就筛选 MaterialType == "BOOK"；若包含电子书则一并纳入 "EBOOK"。再按年份和题名累加借阅次数，在年内排名并决定如何保留并列。估计某作者有多少种书，应先定义书目识别单位，按月重复的流通记录不能直接当作不同著作或馆藏复本。比较纸书和电子书趋势时，按同一时间单位分别汇总，并注意快照首尾年份覆盖不全。[原书 22.5.3](https://r4ds.hadley.nz/arrow.html#exercises)

## 22.6 小结

对反复查询且大于内存的数据，先判断一次性转换成本能否由后续读取节省抵消，再用实际查询验证选择。Parquet 仍要求接收方具备兼容读取器。[原书 22.6](https://r4ds.hadley.nz/arrow.html#summary)
