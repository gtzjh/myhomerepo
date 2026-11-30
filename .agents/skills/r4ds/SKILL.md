---
name: r4ds
description: 编写或修改 R 脚本、R Markdown、Quarto 或 R 包中的 R 代码时使用。仅审阅、规划、解释或运行已有代码时不启用。
---

# R 数据科学

先读项目规则、相关源码和现有测试，确认这次改动的输入、输出和需要保留的行为。从下表选择与当前实现有关的笔记。笔记依《R for Data Science》第 2 版的章节顺序编排，链接到书中对应小节和可以单独运行的示例。

## 项目实现偏好

- 在项目内优先用 `renv` 管理 R 依赖，以 R 或 Rscript 运行代码。排除 conda 及其他第三方环境管理器运行 R 的方式。
- 字符串插值优先用 `glue`，控制台日志优先用 `logger`，数据处理优先用 tidyverse，单元测试优先用 testthat，绘图优先用 ggplot2。
- 沿用项目的依赖声明、目录和调用方式。脚本顶层用 `library(pkg)` 加载已声明的依赖，其余按需用 `pkg::fun()`，禁用 `require()` 加载包。可配置值放在现有配置、形参或模块常量中，仅在用户要求时加入命令行接口及 `commandArgs()`。仅在仓库或用户要求时用 `setwd()`，可复用分析脚本将装包留给项目环境。
- 管道遵循项目惯例；未指定且最低 R 版本支持时优先用原生 `|>`（R 4.1 起）。改写 magrittr 管道前核对占位符与求值方式。
- 修改条件表达式时，核对向量长度、短路和缺失传播。数值数据中的 `NaN %in% NA` 为假，而 `is.na(NaN)` 为真，调整前确认数据所需的缺失定义。

## 按当前任务选读

| 正在实现的任务 | 何时读哪一章 |
| --- | --- |
| 确定图表和分析问题 | 首次选择变量、映射、几何对象时读 [01 数据可视化](references/01-data-visualization.md)。寻找分布、异常与共变时读 [10 探索性分析](references/10-exploratory-data-analysis.md)。 |
| 构造图层和交付图形 | 区分分组、统计变换、位置与分面时读 [09 图层](references/09-layers.md)。调整标注、标度、图例、布局和导出时读 [11 图表表达](references/11-communication.md)。 |
| 组织分析脚本 | 为分析决定记录原因时读 [02 注释](references/02-workflow-basics.md)。在数据形状变化处分开管道、查看中间结果时读 [04 代码风格](references/04-workflow-style.md)。组织项目路径、脚本及独立会话时读 [06 脚本与项目](references/06-workflow-scripts.md)。 |
| 变换数据表 | 筛行、选列、分组和汇总读 [03 数据转换](references/03-data-transform.md)。确定观测单位、宽长转换和复合列名读 [05 整洁数据](references/05-data-tidying.md)。选择匹配键、处理未匹配行及一对多关系读 [19 表连接](references/19-joins.md)。 |
| 写条件或数值计算 | 筛选、缺失传播与分支读 [12 逻辑向量](references/12-logicals.md)。计数、排名、窗口与数值汇总读 [13 数值](references/13-numbers.md)。判断显式缺失、补全组合或保留空组读 [18 缺失值](references/18-missing-values.md)。 |
| 处理文本与类别 | 拼接、提取字段及字符编码读 [14 字符串](references/14-strings.md)。设计匹配模式、捕获与验证边界读 [15 正则表达式](references/15-regular-expressions.md)。类别顺序、水平合并与缺失类别读 [16 因子](references/16-factors.md)。 |
| 处理日历与时刻 | 日期解析、历时、时区与夏令时读 [17 日期时间](references/17-datetimes.md)。 |
| 从文件获取数据 | 分隔文本的表头、解析类型及批量导入读 [07 文本导入](references/07-data-import.md)。Excel 工作表、非矩形布局与 Google Sheets 读 [20 电子表格](references/20-spreadsheets.md)。 |
| 查询数据库或分区文件 | 在数据库执行 dplyr 操作、检查 SQL 和取回结果读 [21 数据库](references/21-databases.md)。处理多文件数据集、Parquet、分区与 Arrow/DuckDB 协作读 [22 Arrow](references/22-arrow.md)。 |
| 整理嵌套记录或采集网页 | 拆解列表列、JSON 与嵌套记录读 [23 层级数据](references/23-hierarchical-data.md)。只在任务涉及网页采集时读 [24 网页采集](references/24-web-scraping.md)，按记录定位节点并处理字段缺失或重复。 |
| 封装和重复运算 | 封装向量、表及绘图函数，区分数据列和函数形参时读 [25 函数](references/25-functions.md)。对列、组或多个文件重复操作时读 [26 迭代](references/26-iteration.md)。需要理解或衔接下标、列表、循环、公式等写法时读 [27 Base R](references/27-base-r.md)。 |
| 复现故障或生成报告 | 缩减输入并验证最小可复现示例时读 [08 获取帮助](references/08-workflow-help.md)。编写可复现报告、指定缓存依赖、排查渲染错误或按参数生成报告时读 [28 Quarto](references/28-quarto.md)。 |

## 验收

对本次新增或修改的 R 文件，在配置了仓库钩子的项目根目录运行 `pre-commit run --files path/to/changed.R`，实际传入本次改动的全部 R 文件，核对 Air、Jarl、lintr 的结果，修正后对全部改动文件重查。静态检查通过后，从实际入口运行相关脚本、现有测试或包检查。汇报参考资料支持的选择、验证命令、结果和仍待核实的条件。
