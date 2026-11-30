# 第 21 章　数据库

## 21.1 从数据库取数

需要反复改变抽取条件时，直接查询数据源可以按当时的条件取得结果。DBI 提供连接、读写和执行 SQL 的统一接口，后端驱动实现接口。dbplyr 负责把对远程表的 dplyr 操作翻译成 SQL，再经 DBI 执行。[21.1](https://r4ds.hadley.nz/databases.html#introduction) · [21.1.1 所需包](https://r4ds.hadley.nz/databases.html#prerequisites)

## 21.2 表与数据库管理系统

数据库表的列有名称和类型，磁盘表可大于 R 可用内存；索引能加快按键查找，是否使用由数据库决定。行式存储适合逐行事务，列式存储适合只扫描部分列的分析。多人共享数据库可连接集中式服务器；云数仓可按负载扩展计算资源；单人本地分析可用进程内的 SQLite 或 DuckDB。[21.2](https://r4ds.hadley.nz/databases.html#database-basics)

## 21.3 建立连接

用 `DBI::dbConnect()` 的第一个参数指定驱动，按后端要求提供主机、端口、身份凭据等。先查该系统的驱动，如 RPostgres 或 RMariaDB；走 ODBC 时还要安装和配置相应系统驱动。组织内部的连接信息可向管理员核实。[21.3](https://r4ds.hadley.nz/databases.html#connecting-to-a-database)

- **21.3.1 临时或持久。** DuckDB 默认连接内存数据库，适合每次从空表开始的试验。需要跨会话复用时，为 `dbdir` 指定项目内数据库文件路径。[原节](https://r4ds.hadley.nz/databases.html#in-this-book)
- **21.3.2 建表。** 数据已在 R 时，`dbWriteTable(con, "表名", 数据框)` 可把它写入库。CSV 文件可用 `duckdb::duckdb_read_csv()` 直接导入库表，已有 Arrow 对象可用 `duckdb::duckdb_register_arrow()` 注册以供查询，节省先把完整文件读入 R 的成本。[原节](https://r4ds.hadley.nz/databases.html#sec-load-data)
- **21.3.3 查看内容。** `dbListTables()` 列出当前连接可见的表。整表较小且确需全部行列时用 `dbReadTable()`；已知筛选条件可交给 `dbGetQuery()`，返回的 data.frame 仅包含结果集。[原节](https://r4ds.hadley.nz/databases.html#dbi-basics) · [查指定批次的合格样本](../examples/21-query-samples.md)

## 21.4 操作远程表

`tbl(con, "表名")` 创建远程引用；多层命名空间可用 `dbplyr::in_schema(schema, table)` 或 `in_catalog(catalog, schema, table)`；已有查询可作 `tbl(con, dbplyr::sql("SELECT …"))` 的起点。后续管道记录待执行步骤。打印对象只预览部分行，行数标为 `??` 说明未计算总数。用 `show_query()` 查看生成的 SQL；先筛行、选列、汇总到合适大小，再用 `collect()` 将当前结果取回为 tibble，交给仅在 R 中实现的分析函数。[21.4](https://r4ds.hadley.nz/databases.html#dbplyr-basics) · [比较各站有效读数](../examples/21-station-mean.md)

## 21.5 读懂生成的 SQL

原书用 `dbplyr::copy_nycflights13(con)` 载入航班数据，分别引用航班和飞机表。查看目标数据库实际生成的查询，尤其留意标识符引号、函数名称及 SQL 方言差异。[21.5](https://r4ds.hadley.nz/databases.html#sql)

| 小节 | 查询中的作用 |
| --- | --- |
| [21.5.1 SQL 基础](https://r4ds.hadley.nz/databases.html#sql-basics) | CREATE 定义表，INSERT 增加记录，SELECT 查询数据。SQL 关键字大小写均可。书写顺序 SELECT、FROM、WHERE、GROUP BY、ORDER BY；理解依赖时按 FROM 取来源、WHERE 筛行、GROUP BY 分组、SELECT 算输出、ORDER BY 排序。单纯计算常量时可省略 FROM。 |
| [21.5.2 SELECT](https://r4ds.hadley.nz/databases.html#select) | select、rename、relocate 控制输出列及顺序；mutate 把计算式加入 SELECT。SQL 用“原表达式 AS 新名称”起别名。标识符加引号可避开保留字冲突，有的驱动统一加引号，有的后端使用反引号。 |
| [21.5.3 FROM](https://r4ds.hadley.nz/databases.html#from) | 指定输入表，也可接子查询和连接。SELECT * 取来源中的全部列。 |
| [21.5.4 GROUP BY](https://r4ds.hadley.nz/databases.html#group-by) | 配合 summarize，每个分组键组合输出一行。n() 对应 COUNT(*)，包括组内有缺失字段的行；mean 对应 AVG，按该字段非空值计算。 |
| [21.5.5 WHERE](https://r4ds.hadley.nz/databases.html#where) | filter 对原始行的条件进入 WHERE。比较相等用 =，字符串用单引号，向量化或、与和集合判断分别对应 OR、AND、IN。NULL 参与一般算术和比较会传播未知值，WHERE 只保留判断为真的行。is.na 对应 IS NULL。AVG 等聚合会跳过 NULL，显式 na.rm = TRUE 可表明此意并消除 dbplyr 提醒。按汇总值筛组需要在分组后执行，生成 HAVING。 |
| [21.5.6 ORDER BY](https://r4ds.hadley.nz/databases.html#order-by) | arrange 按给出的键依次排序，desc 对应 DESC。关系表没有可依赖的默认行序，取“前几行”前应确定排序和并列处理。 |
| [21.5.7 子查询](https://r4ds.hadley.nz/databases.html#subqueries) | 后一表达式依赖刚创建的别名，或 WHERE 需要筛选刚算出的列时，dbplyr 可以将第一步放进内层 SELECT，再由外层取用。部分嵌套是翻译器的实现选择。 |
| [21.5.8 连接](https://r4ds.hadley.nz/databases.html#joins) | 在 FROM 中以 JOIN 增加表，用 ON 指定键的对应关系。INNER 保留匹配，LEFT、RIGHT、FULL 分别保留左、右、两侧未匹配记录。规范化数据库把事实分表保存，先确定主外键及表间关系再拼接；dm 可用已有约束推断、显示关系并辅助生成连接。 |
| [21.5.9 其他动词](https://r4ds.hadley.nz/databases.html#other-verbs) | distinct、部分 slice 系列、intersect 及部分 tidyr 变形可翻译。先查目标动词，再在实际后端试运行。[dbplyr 动词参考](https://dbplyr.tidyverse.org/reference/) |
| [21.5.10 练习中的核查方法](https://r4ds.hadley.nz/databases.html#exercises) | 对去重、限行、筛行或派生列，可先预判返回哪些行列，再用 show_query 和小数据核对；DuckDB 上 distinct 生成 SELECT DISTINCT，head 生成 LIMIT。 |

[筛选超阈值的换算结果](../examples/21-derived-filter.md) · [保留没有站点说明的观测](../examples/21-left-join.md)

## 21.6 R 函数如何翻译

同一个聚合函数在 summarize 中压缩行，在分组 mutate 中则需要把统计量放回每条观测，生成带 `OVER (PARTITION BY …)` 的窗口函数。lag 和 lead 还依赖前后次序，需为每组确定排序键；结果表最外层的 ORDER BY 自身不能规定窗口内部的顺序。检查生成的 OVER 是否含适当的 ORDER BY。[21.6](https://r4ds.hadley.nz/databases.html#sec-sql-expressions) · [算同站相邻两次读数之差](../examples/21-window-delta.md)

if_else、case_when 和 cut 可翻译为 CASE WHEN；分支按顺序匹配，手写阈值时核对等号、缺失和兜底值。分组中位数、字符串、日期时间函数的支持及具体 SQL 随后端和包版本而异。本地 DuckDB 2.0.1 后端提示需要 dbplyr 2.6.0 或更高版本以完整支持其翻译，较早版本的某些函数（如 n_distinct）可能失败。先用 show_query 检查翻译，再用小表执行并核对结果；确需本地 R 函数时先在库中缩小数据。[dbplyr 函数翻译说明](https://dbplyr.tidyverse.org/articles/translation-function.html) · [核对分段端点](../examples/21-cut-boundary.md)

## 21.7 小结

组合 DBI 和 dbplyr 可以在数据库中执行提取、变形和汇总。解释或交接查询时，指出输入、筛选阶段、输出粒度和排序条件。深入学习可依用途选择书中推荐的 *SQL for Data Scientists*（分析查询）或 *Practical SQL*（导入与管理数据库）。[21.7](https://r4ds.hadley.nz/databases.html#summary)
