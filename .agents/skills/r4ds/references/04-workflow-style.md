# 第 4 章　工作流：代码风格

## 4.1 命名

对象名要说明里面装的是什么。逐次观测和汇总表同时出现时，可把观测单位写进名字，如 `visits` 和 `visits_by_site`。相关对象共用前缀，便于通过自动补全一起找到。[原书 4.1](https://r4ds.hadley.nz/workflow-style.html#names)

## 4.2 空格

函数参数之间的逗号紧跟前一个参数，逗号后留一个空格，如 `round(x, 2)`。赋值符和常用双目运算符两侧留空格，幂运算符 `^` 两侧紧贴操作数，如 `area <- pi * radius^2`。原书允许在同一步定义多个变量时对齐等号，便于纵向比较计算式。[原书 4.2](https://r4ds.hadley.nz/workflow-style.html#spaces)

## 4.3 管道

沿每行开头的动词读一遍管道，应能看清筛选、分组、汇总的顺序。一个步骤计算多个命名结果时，把每个结果放在独立的一行。作者以约 10–15 行提示读者留意长管道；具体在哪里拆，取决于哪一步形成了可以命名、值得检查的中间结果。[原书 4.3](https://r4ds.hadley.nz/workflow-style.html#sec-pipes)

例如，宽表转成长表后，先看原列名中的信息是否进入了预期的键列，一行现在代表哪个观测。按组汇总后，一行代表一个组，可以在筛选之前打印汇总表，核对分组键、样本数和统计量。如果最后一步筛掉了某个组，这张表能解释它在哪个条件下被排除。[示例：核对筛选站点的依据](../examples/04-inspect-site-counts.md)

## 4.4 ggplot2

从数据处理接到图形时，用 `|>` 把表传给 `ggplot()`，再用 `+` 增加图层。若此前做了汇总，要按汇总表的行来解释点，例如一行一个月的表画出的是各月统计量。[原书 4.4](https://r4ds.hadley.nz/workflow-style.html#ggplot2)

## 4.5 分节注释

长脚本可用 `# 汇总站点记录 ----` 一类注释命名阶段，在 RStudio 的代码导航中跳转到该段。[原书 4.5](https://r4ds.hadley.nz/workflow-style.html#sectioning-comments)

## 4.6 练习

原书练习可用来检验是否能从排版后的管道读出两个不同的筛选对象：分组前筛的是原始航班，汇总后筛的是符合样本数条件的组。[原书 4.6](https://r4ds.hadley.nz/workflow-style.html#exercises)

## 4.7 小结

一致的风格能让协作者及日后重读脚本的人辨认代码结构。[原书 4.7](https://r4ds.hadley.nz/workflow-style.html#summary)
