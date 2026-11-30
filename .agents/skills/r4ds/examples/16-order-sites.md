# 如何按典型等待时间排列地点？

两地各有三次等待记录（分钟）。用中位数比较典型等待时间，避免一次异常长等待主导展示顺序。

```r
site <- c("北站", "北站", "北站", "南站", "南站", "南站")
minutes <- c(4, 4, 90, 6, 6, 6)
ranked_site <- forcats::fct_reorder(site, minutes, .fun = median)
print(levels(ranked_site))
print(as.character(ranked_site) == site)
```

北站的中位数为 4，南站为 6，故依次为北站、南站。六个逐行比较均为 TRUE，可用新因子控制轴顺序。
