# 06 脚本与项目

## [6.1 脚本](https://r4ds.hadley.nz/workflow-scripts.html#scripts)

需要反复修改多行管道或图层时，把代码写进脚本编辑器，保留可编辑、可重新执行的版本。RStudio 可用 File → New File → R Script 新建脚本。

### [6.1.1 运行代码](https://r4ds.hadley.nz/workflow-scripts.html#running-code)

在 RStudio 把光标放在多行表达式内部，Cmd/Ctrl + Enter 会把完整表达式送入控制台，再把光标移到下一条语句。逐条运行适合检查中间结果；定期用 Cmd/Ctrl + Shift + S 运行整个脚本，检查步骤顺序。脚本开头集中加载所用的包，便于使用者准备依赖。安装包会改变使用者的环境，应作为单独的准备步骤。

### [6.1.2 编辑器诊断](https://r4ds.hadley.nz/workflow-scripts.html#rstudio-diagnostics)

遇到红色波浪线和叉号，查看悬停提示，定位使表达式无法解析的符号。黄色感叹号提示另一类问题：表达式可以执行，但含义可能偏离分析目的。例如将数值与 `NA` 比较会得到未知值；判断某项是否缺失应使用 `is.na()`。

### [6.1.3 保存和命名](https://r4ds.hadley.nz/workflow-scripts.html#saving-and-naming)

把脚本显式保存成能说明内容的文件。选用无空格、无特殊符号的名称，避免仅以大小写区分文件。存在先后依赖时，可用等宽数字前缀，如 `01-read.R`、`02-summarize.R`，让按文件名排序的结果反映执行顺序。需要区分报告日期或图序时使用一致的日期格式或编号；文件多时按用途分目录。

## [6.2 项目](https://r4ds.hadley.nz/workflow-scripts.html#projects)

### [6.2.1 以什么为分析依据](https://r4ds.hadley.nz/workflow-scripts.html#what-is-the-source-of-truth)

脚本与输入数据应能重建所需对象。单独保存工作区只能找回对象的某个状态，很难追溯计算过程。作者建议在 RStudio 的设置中关闭启动时恢复 `.RData`，并将退出时保存工作区设为 Never；也可通过 `usethis::use_blank_slate()` 调整相关设置。

检验遗漏步骤时，先在 Session → Restart R 重启 R，再从头运行脚本。若某个对象找不到，回到脚本补上读取或生成它的步骤。在原会话里整段重跑可能继续读到旧对象。RStudio Server 关闭浏览器标签后通常仍保留会话，应主动重启。[示例：从输入重建汇总文件](../examples/06-rebuild-summary.md)

### [6.2.2 工作目录](https://r4ds.hadley.nz/workflow-scripts.html#where-does-your-analysis-live)

相对路径读入或写出的位置取决于当前工作目录；用 `getwd()` 可以核对。把每项分析组织在自己的项目目录下，从该目录启动。将某台机器专有的 `setwd()` 调用写进脚本，会使换机运行依赖原来的目录结构。

### [6.2.3 RStudio 项目](https://r4ds.hadley.nz/workflow-scripts.html#rstudio-projects)

在 File → New Project 中选择新目录并创建项目，在项目内保存输入、脚本、结果与图形。重新打开 `.Rproj` 会恢复项目工作目录、编辑器文件和命令历史；按 6.2.1 设置后，对象由脚本重新生成。写出图表前先准备好目标子目录，将保存图形和数据的命令也写入脚本，之后即可从脚本找到生成文件的步骤。

### [6.2.4 相对路径与绝对路径](https://r4ds.hadley.nz/workflow-scripts.html#relative-and-absolute-paths)

从项目根目录启动时，`input/survey.csv` 指向项目内的文件，项目整体移动后这层关系依然成立。绝对路径固定到特定位置，在 macOS 或 Linux 上以 `/` 开头，在 Windows 上常带盘符或以双反斜杠引入网络位置。R 字符串用反斜杠引入转义，跨平台书写项目路径可统一用正斜杠。

## [6.3 练习](https://r4ds.hadley.nz/workflow-scripts.html#exercises)

本节通过练习编辑器操作、查阅诊断提示来熟悉 RStudio。处理具体提示时，可回看 6.1.2，先区分语法错误与可能改变计算含义的写法。

## [6.4 小结](https://r4ds.hadley.nz/workflow-scripts.html#summary)

以一个项目组织一项分析，用命名明确的脚本记录步骤，用项目相对路径连接输入与产物，最后在新会话中从头运行。
