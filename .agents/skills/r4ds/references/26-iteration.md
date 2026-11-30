# 第 26 章　迭代

## [26.1 迭代](https://r4ds.hadley.nz/iteration.html#introduction)

先辨认重复的单位。`2 * x` 已对向量元素逐一计算；分面、分组汇总和展开列表列也分别按子集或元素完成重复操作。若还有重复，按列变换用 `across()`，对独立对象收集结果用 `map()`，仅需写文件等副作用用 `walk()`。

### [26.1.1 所用工具](https://r4ds.hadley.nz/iteration.html#prerequisites)

本章用 dplyr 处理表中的列与分组，用 purrr 把函数应用到向量或列表的各元素。

## [26.2 修改多列](https://r4ds.hadley.nz/iteration.html#sec-across)

一组列共享计算时，把列的范围和运算分别交给 `.cols`、`.fns`。`summarize()` 决定结果压缩为每组一行，`mutate()` 保留各行；`.names` 决定结果写入哪些列。

### [26.2.1 选择列](https://r4ds.hadley.nz/iteration.html#selecting-columns-with-.cols)

`.cols` 使用 tidy-select。连续列可用 `a:d`，名称可用 `starts_with()`，按类型用 `where(is.numeric)`、`where(is.character)` 等。用 `&`、`!` 组合或排除条件。`everything()` 遍历可选的非分组列；汇总时分组键已由外层动词保留。数值编码的 ID 若无统计意义，也要从测量列中排除。

### [26.2.2 传入一个函数](https://r4ds.hadley.nz/iteration.html#calling-a-single-function)

写 `across(a:d, median)` 让 dplyr 把当前列传给 `median`。写成 `median()` 会在没有输入时求值并报错。

### [26.2.3 给函数传参或同时做多种计算](https://r4ds.hadley.nz/iteration.html#calling-multiple-functions)

用 `\(x) median(x, na.rm = TRUE)` 固定额外参数；这是 `function(x)` 的简写。中位数默认遇缺失会返回 NA，排除缺失后最好同时报告各列缺失数。向 `.fns` 传命名函数列表，会为每对输入列和函数生成一列。`n()` 则计算组内总行数。[例：各站中位数与缺失数](../examples/26-group-summary.md)

### [26.2.4 决定输出列名](https://r4ds.hadley.nz/iteration.html#column-names)

单函数保留输入列名，因此在 `mutate()` 里会覆盖原列。若要保留原值和处理后值，用 `.names = "{.col}_filled"` 生成新列，并先判断填充值是否有业务含义。命名函数列表默认用 `{.col}_{.fn}`，可改为 `{.fn}_{.col}`；名称模板改变标签，调整排列次序另用 `relocate()`。

### [26.2.5 用多列筛行](https://r4ds.hadley.nz/iteration.html#filtering)

`if_any(cols, predicate)` 把各列判断按行取“或”，`if_all()` 取“且”。例如用 `is.na` 区分至少一个指标缺失与所有指标缺失。结果是一条与行对齐的逻辑向量，可直接交给 `filter()`。[例：筛出缺测记录](../examples/26-flag-missing.md)

### [26.2.6 把逐列运算封装成函数](https://r4ds.hadley.nz/iteration.html#across-in-functions)

若规则固定，可直接选择所有 Date 列，用命名函数列表的 `year`、`month`、`mday` 派生年月日，原日期可保留作核对。若调用者要选列，把选择参数写成 `{{ measures }}` 传进 `.cols`；参数可默认按类型选，并允许调用时传入多个名称或范围。[例：用户选择均值列](../examples/26-selected-means.md)

### [26.2.7 何时转成长表](https://r4ds.hadley.nz/iteration.html#compare-with-pivot_longer)

多个同类列各自计算时，逐列汇总得到宽表。若后续要用指标名分组、画图或连接，先 `pivot_longer()`，再按指标汇总能直接得到每指标一行。若要还原宽表，`pivot_wider()` 的 `names_glue` 控制名称、`names_vary` 控制多统计量的排列。每种指标各有数值和权重时，让 `.value` 从列名的一部分生成配对的值列与权重列，长表每一行保留同一观测的配对关系。[例：分指标加权均值](../examples/26-paired-weights.md)

### [26.2.8 练习中的诊断](https://r4ds.hadley.nz/iteration.html#exercises)

根据数据语义选计算：分类字段可计不同值，数值测量可按若干分组键求均值并保留样本数。在函数内用 `group_by(pick({{ group_vars }}))` 接收调用者选择的多个分组键，再用 `across({{ summary_vars }}, ...)` 选择每组内需要汇总的测量列。未命名函数列表会以位置编号命名结果。日期拆分之后是否删除原日期取决于下游需要。`where()` 的谓词也可查看整列内容，如 `any(x > 0)` 用来只留存在正缺失计数的列；若要保留所有分组标识，单独选择键，避免把计数判据误用于键。

## [26.3 读取多个文件](https://r4ds.hadley.nz/iteration.html#reading-multiple-files)

先列出输入路径，逐一读取为表的列表，确认结构后再纵向合并。相同格式的多个 CSV 也可直接传路径向量给 readr 的读取函数。

### [26.3.1 列出路径](https://r4ds.hadley.nz/iteration.html#listing-files-in-a-directory)

`list.files(path, pattern = "[.]xlsx$", full.names = TRUE)` 在给定目录筛选以 .xlsx 结尾的文件；`[.]` 匹配点号，`$` 限制文件名末尾。保留目录部分，后面的读取调用才能在当前工作目录正确定位输入。

### [26.3.2 把多个表放进列表](https://r4ds.hadley.nz/iteration.html#lists)

列表允许每个位置存一张完整的表，不用生成每年一个变量。`files[[3]]` 取出第三张表，命名列表还可按名称用双中括号提取。

### [26.3.3 逐个读取再合并](https://r4ds.hadley.nz/iteration.html#purrrmap-and-list_rbind)

`map(paths, readxl::read_excel)` 对每个路径调用一次并返回等长列表，能先抽查一张表。用匿名函数指定 `n_max = 1` 可从每个文件各读一行做预览。`list_rbind()` 按列名纵向合并兼容的表；同名列类型冲突时须先诊断。

### [26.3.4 恢复路径中的数据](https://r4ds.hadley.nz/iteration.html#sec-data-in-the-path)

内容里缺少来源年份时，先用 `set_names(basename)` 以文件名命名路径向量，`map()` 会保留名称，`list_rbind(names_to = "source")` 才能把该来源写进每条记录。文件名只有年份一个数字时可用 `parse_number()`。目录层级含站点、文件名含多项编号等情况，用 `set_names()` 保留完整路径，依据已知目录层级和分隔符拆成字段。[例：工作簿年份](../examples/26-source-year.md)

### [26.3.5 保存整理结果](https://r4ds.hadley.nz/iteration.html#save-your-work)

合并并补回来源后，将整洁表写到 CSV 供下游读取；较大或类型丰富的数据可选 Parquet。原书建议用如 `0-cleanup.R` 的名称提示准备脚本先运行；输入持续变化时可用 targets 追踪依赖并触发重算。

### [26.3.6 分轮整理](https://r4ds.hadley.nz/iteration.html#many-simple-iterations)

只在第一张表上打磨完整清理函数，容易遗漏其他输入的差异。可以先逐一读入，再对列表里的所有表分别做同一步过滤、统一标识、宽转长，每步查看异常。列已对齐且这些变换跨文件合并后仍有相同含义时，更简单的是先合并再用普通表操作；按文件分组才有意义的计算须保留文件边界。

### [26.3.7 诊断异构表](https://r4ds.hadley.nz/iteration.html#heterogeneous-data)

同名列一个为数值、另一个为文本时，行绑定可能报错；同义字段异名则可能合并出两列并引入缺失。先对每个文件生成字段名、完整类型和缺失数，带来源合并，再将类型表铺宽比较。确定差异后用 `map_if()` 按条件或 `map_at()` 按元素名称定向修复，再尝试合并。[例：找出类型不一致的测量列](../examples/26-schema.md)

### [26.3.8 保留成功输入并诊断失败](https://r4ds.hadley.nz/iteration.html#handling-failures)

普通 `map()` 中一次读取报错会中止，调用者拿不到这次映射的完整返回值。用 `possibly(reader, NULL)` 捕获错误后，其余文件继续读取，`list_rbind()` 忽略 NULL。务必先用 `map_lgl(tables, is.null)` 找出失败路径，再用同一个 reader 和原导入参数单独重读，以便看见具体错误；合并所得仅覆盖成功输入。[例：找回失败工作簿](../examples/26-failed-import.md)

## [26.4 保存多份输出](https://r4ds.hadley.nz/iteration.html#saving-multiple-outputs)

只需产生写库、写文件等副作用时使用 `walk()`；对象与路径都逐项变化时，使用 `walk2()` 对齐两组输入。

### [26.4.1 逐批追加到数据库](https://r4ds.hadley.nz/iteration.html#sec-save-database)

数据总量超过内存时，可先入库，再用 dbplyr 查询所需部分。若驱动能批量读该格式（原书举 DuckDB 直接读多份 CSV），可省去 R 中转。其他格式可取一份有代表性的表，补齐来源字段，用 `DBI::dbCreateTable()` 从模板的列名与类型建空表；随后逐文件读取并 `dbAppendTable()`。模板本身不会插入，首份文件也要走一次追加。最后按来源查行数，重复在已有表上追加会造成重复记录。[例：分批入库并核对各年行数](../examples/26-append-db.md)

### [26.4.2 按组写 CSV](https://r4ds.hadley.nz/iteration.html#writing-csv-files)

`group_nest()` 生成每组一行的表，键放在外层，其他字段在 `data` 列的子表里。根据外层键构造每组唯一的路径，让 `walk2(data, path, write_csv)` 逐对写出。若读取者需要在文件内容中找到分组键，嵌套时可设 `keep = TRUE`。[例：按站点分别导出](../examples/26-group-csv.md)

### [26.4.3 按组存图](https://r4ds.hadley.nz/iteration.html#saving-plots)

先把作图函数在一组数据上运行，确认图层和尺度，再 `map()` 生成图对象列表。生成对应路径后，把路径和图显式成对传给 `ggsave()`，给定尺寸；依赖最近显示的图会让输出内容难以追踪。[例：每站保存一张曲线图](../examples/26-group-png.md)

## [26.5 总结](https://r4ds.hadley.nz/iteration.html#summary)

从重复单位和目标结果选择方法：表内多列由 `across()` 处理，独立输入需留结果用 `map()`，只要副作用用 `walk()`。需要配对输入时使用双输入变体。原书将显式 `for` 循环放在下一章的 Base R 语境中讲解。
