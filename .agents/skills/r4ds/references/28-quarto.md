# 第 28 章　用 Quarto 编写可复现报告

## 28.1 报告的读者和环境

面对决策者，展示结论及支持结论的图表；面向协作者，让他们也能追溯计算；给自己做分析笔记，保留试过的做法和理由。这三种用途可以共享一份含代码、输出和解释的源文件。Quarto 是命令行工具，RStudio 可代为调用。R 代码在本章使用 knitr 执行；Quarto 的功能选项查其官方文档。[28.1 引言与前置条件](https://r4ds.hadley.nz/quarto.html#introduction)

## 28.2 从源文件到成品

`.qmd` 由可选的 YAML 文件头、Markdown 正文和可执行代码块组成。用三个短横线围住 YAML，在其中指定标题、日期和目标格式。逐块执行适合探索；整篇 Render 才能检验块顺序、正文中的动态值和最终的排版。RStudio 可用 Render 或在 R 中调用 `quarto::quarto_render("report.qmd")`。对于 R 文档，knitr 执行代码并生成带结果的 Markdown，Pandoc 再转换为 HTML、Word 或 PDF。判断错误发生在哪一步，有助于缩小排查范围。[28.2 基础](https://r4ds.hadley.nz/quarto.html#quarto-basics)

## 28.3 可视化编辑器

熟悉文字处理软件时可在可视化界面按标题、引用、表格、脚注等语义组织文档；行首输入 `/` 可调出插入菜单。粘贴本地图像会生成项目内图片副本及相对引用，可再添加尺寸、说明和替代文字。源文件仍是纯文本，可随时切换视图检查生成的标记。[28.3 可视化编辑器](https://r4ds.hadley.nz/quarto.html#visual-editor)

## 28.4 源码编辑器

Pandoc Markdown 用标题层级组织段落，用列表呈现条目，用链接、管道表格和带替代文字的图片连接材料。源码视图便于检查缩进、定界符和属性；从其他编辑器粘贴格式化内容后，也可切到源码核对其结构。[28.4 源码编辑器](https://r4ds.hadley.nz/quarto.html#sec-source-editor)

## 28.5 可执行代码块

每块完成一个可说明的任务，块首用 `#|` 逐行写选项。短而唯一的标签用连字符分词，便于导航、形成可识别图件名和声明缓存依赖。RStudio 笔记本模式会在首次执行其他块前运行名为 `setup` 的块。命名重复会中断正常渲染。[28.5.1 块标签](https://r4ds.hadley.nz/quarto.html#chunk-label)

- 仅展示语法用 `eval: false`，代码不会执行。准备数据用 `include: false`，后续块可用其对象，成品隐藏该块的代码和输出。
- 报告只展示结果时用 `echo: false`。针对输出类型可选 `results: hide`（打印结果）、`fig-show: hide`（图）、`message: false` 和 `warning: false`。全局压制警告会令分析问题更难发现。
- `error: true` 允许一个块出错后继续渲染，便于展示错误或诊断；平常采用遇错终止的默认行为。[28.5.2 块选项](https://r4ds.hadley.nz/quarto.html#chunk-options)

全篇通用项放 YAML 的 `execute` 下，个别块可覆盖默认值；knitr 特有的全局项放 `knitr.opts_chunk`（YAML 两层键），如控制代码和输出是否合并、控制输出注释前缀。正文中用行内 R，例如 `` `r nrow(observations)` ``，让报告中的记录数与数据同步；`format()` 可统一有效数字和千位分隔符。[28.5.3 全局设置](https://r4ds.hadley.nz/quarto.html#global-options) · [28.5.4 行内计算](https://r4ds.hadley.nz/quarto.html#inline-code)

## 28.6 图形

外部图片需随源文件提供，代码块生成的图会自动插入。绘图设备的 `fig-width`、`fig-height`（英寸）及 `fig-asp`（高宽比）决定绘制空间；`out-width`、`out-height` 控制插入成品的尺寸。同一设备宽度画出的图缩得越小，字也越小。原书建议以 6 英寸绘图、宽度占正文 70% 居中为起点；降为 50% 时设备宽度同比降到约 4.3 英寸，可保持字号接近。并排比较多图时用 `layout-ncol`，再检查缩放后的标签。[28.6.1 图形尺寸](https://r4ds.hadley.nz/quarto.html#figure-sizing)

为图块使用 `fig-` 标签、`fig-cap` 图注并在正文写 `@fig-名称`，便于重排后仍引用正确编号。教程可用 `fig-show: hold` 集中在代码后显示图。PDF 默认矢量图适合清晰缩放；大量点使文件太大时，可评估 `fig-format: png` 的体积和清晰度。[28.6.2 其他图形选项](https://r4ds.hadley.nz/quarto.html#other-important-options)

## 28.7 表格

小型固定内容可用 Markdown 表格；数据派生表用计算生成，数据改变时可同步重算。直接输出数据框通常得到控制台样式，`knitr::kable()` 可生成排版表格；更细的样式需求可考虑 gt 等工具。用 `tbl-` 标签配 `tbl-cap`，正文以 `@tbl-名称` 引用对应表格。[28.7 表格](https://r4ds.hadley.nz/quarto.html#tables)

## 28.8 缓存及依赖

默认重新渲染从干净会话开始。耗时计算可单块启用 `cache: true`，或在 YAML 的 `execute` 下启用全篇缓存。knitr 保留块的计算结果和对象；再次渲染可复用它们。修改块代码能使该块的缓存失效，但外部输入内容和跨块依赖需要显式表达。

读取块用 `cache.extra: !expr file.mtime("counts.csv")` 把输入文件的修改时间计入缓存；缓存的汇总块用 `dependson` 列出它所依赖的全部块标签。只登记文件，可能复用旧汇总；只登记块，可能从缓存读回旧数据。块名与主要产物对应，依赖图更易检查。原书提到定期清理缓存。据 knitr 文档，在源文档的代码块内调用 `knitr::clean_cache()`，默认只列出已改名或删除的块留下的缓存；确认后用 `clean = TRUE` 清理这些遗留文件。要检验当前报告的全部计算，可执行 Quarto 官方命令 `quarto render counts.qmd --cache-refresh`，强制重新计算当前缓存块并核对输出。[knitr 源码说明](https://github.com/yihui/knitr/blob/master/R/cache.R) · [Quarto 强制刷新](https://quarto.org/docs/computations/caching.html#rendering) · [28.8 缓存](https://r4ds.hadley.nz/quarto.html#sec-caching) · [验证文件更新如何传到汇总](../examples/28-cache-dependencies.md)

## 28.9 渲染排错

先看报错位置。复制块造成的标签重复应修正标签。R 计算失败时重启 R，从头依次运行所有块，看能否复现；确认对象是在文内较早的块创建，包也在文内加载。交互成功而渲染失败时，先在出错块前打印 `getwd()`；独立报告通常以文档所在目录执行，控制台可能在另一目录。再检查相关文件路径、对象值、类型和设置。可局部临时开启 `error: true`，用 `print()`、`str()` 查看渲染会话实际拿到的值；修复后恢复遇错中止并重渲染。[28.9 排错](https://r4ds.hadley.nz/quarto.html#troubleshooting) · [重现并修复缺失对象](../examples/28-render-debug.md)

## 28.10 YAML 文件头

- **单文件 HTML。** 默认报告通常依赖同目录中以 `_files` 结尾的资源目录（例如 `station.qmd` 通常生成 `station_files/`）；部署时一起传送。需以单个文件交付静态报告时，设 `format → html → embed-resources: true` 将依赖嵌入 HTML。[28.10.1 单文件输出](https://r4ds.hadley.nz/quarto.html#self-contained)
- **参数。** 在 `params` 声明默认值，R 块和行内 R 均可读取只读列表 `params`。让数据筛选条件与正文标签读取同一参数；下一次渲染时覆盖输入值。数字、字符串等可直接写入 YAML，日期等可用 `!expr` 从 R 表达式得到。[28.10.2 参数](https://r4ds.hadley.nz/quarto.html#parameters) · [实际生成两份站点报告](../examples/28-report-parameters.md)
- **参考文献。** `bibliography` 指向文献库，`csl` 可指向格式文件。可视化编辑器支持 DOI、Zotero 与文献服务检索，并可自动建立书目文件及 YAML 引用。源码中用 `[@key]` 括注、`@key` 叙述式引用、`[-@key]` 省略已写出的作者，多个条目用分号隔开，页码可放在键后。成品末尾生成实际引用的条目，作者可加参考文献标题。[28.10.3 文献与引用](https://r4ds.hadley.nz/quarto.html#bibliographies-and-citations)

## 28.11 分析笔记的工作流

以能区分任务的文件名和标题记录分析；首段写问题，YAML 的日期以 YYYY-MM-DD 写明开始时间。每完成一个计算，邻近文字说明决定、理由及解读；走不通的路径保留简短说明，以免以后重复。少量手动数据可用 `tibble::tribble()` 排清行列；修正数据错误用可追溯的代码并记理由，保留原始数据。收工前按 28.8 的强制刷新方法重新渲染全篇，按项目归档。长期复现可用 renv 记录并恢复包版本，`sessionInfo()` 只能记录当时环境供排查。[28.11 工作流](https://r4ds.hadley.nz/quarto.html#workflow)

## 28.12 延伸

报告发布和格式功能更新查 Quarto 官方文档；协作中的历史追踪可延伸到 Git，面向读者的解释则需另外检查行文。[28.12 小结和延伸阅读](https://r4ds.hadley.nz/quarto.html#summary)
