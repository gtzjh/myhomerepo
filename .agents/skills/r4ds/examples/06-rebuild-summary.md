# 新会话能否从输入重新生成调查均值？

在项目根目录准备 `input/` 和 `output/`。将下面三条观测保存为 `input/survey.csv`。

```csv
count
3
8
4
```

从该目录打开一个全新的 R 会话，连续运行整段代码。它显式读取输入、计算均值并写出一个文件。

```r
observations <- read.csv("input/survey.csv")
summary_table <- data.frame(mean_count = mean(observations$count))
write.csv(summary_table, "output/summary.csv", row.names = FALSE)
read.csv("output/summary.csv")
```

预期生成 `output/summary.csv`，读回的表只有一行，`mean_count` 为 5。重新启动 R 后，在相同项目根目录再运行整段，仍可从同一输入得到该结果。
