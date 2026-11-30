# 按配置中给出的完整列名取测量值

上游偶尔把变量名简写，表内只有 mass_g。核对基础数据框和 tibble 如何处理该简写，再按配置提取真实列。

```r
samples <- data.frame(mass_g = c(2, 4))
tbl <- tibble::as_tibble(samples)
print(samples$mass)
print(tbl$mass)
field <- "mass_g"
print(tbl[[field]])
```

基础数据框凭唯一前缀得到 2、4。tibble 发出未知列警告并返回 NULL。最后用完整列名从 tibble 得到 2、4。
