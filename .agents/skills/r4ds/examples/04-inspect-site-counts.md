# 为什么站点 B 没进入最终结果？

输入是五条站点访问记录，每行一次访问。最终表只保留至少有两次有效读数的站点。先保存按站点汇总的表，核对每个站点的访问次数和有效读数次数，再执行筛选。

```r
library(dplyr)

visits <- tibble(
  site = c("A", "A", "A", "B", "B"),
  reading = c(4, NA, 8, 2, NA)
)

visits_by_site <- visits |>
  group_by(site) |>
  summarise(
    visits_n = n(),
    observed_n = sum(!is.na(reading)),
    .groups = "drop"
  )
print(visits_by_site)

eligible_sites <- visits_by_site |>
  filter(observed_n >= 2)
print(eligible_sites)
```

第一张表有两行。A 的三次访问中有两次有效读数，B 的两次访问中有一次有效读数。第二张表只保留 A。中间表保留了 B 被排除的依据；若直接查看最终表，只能看到 A。
