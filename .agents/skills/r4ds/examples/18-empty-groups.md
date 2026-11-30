# 怎样在汇总表里显示无人入组的类别？

输入预设两类人群，实际只有常规组两条记录。先对实际观测计算统计量，然后补齐因子水平，给新增类别填入人数零。

```r
library(dplyr)
library(tidyr)

survey <- tibble(
  cohort = factor(c("regular", "regular"), levels = c("regular", "new")),
  age = c(20, 30)
)
survey |>
  group_by(cohort) |>
  summarize(n = n(), mean_age = mean(age)) |>
  complete(cohort, fill = list(n = 0L))
```

预期 regular 组人数为 2、平均年龄为 25，new 组人数为 0、平均年龄为缺失。
