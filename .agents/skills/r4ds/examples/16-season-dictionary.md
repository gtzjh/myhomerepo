# 录入的季节标签能否通过字典检查？

输入有春季、拼错的“夏天”、秋季和一个原始缺失。比较两种构造方法对错误标签的处理。

```r
seasons <- c("春季", "夏季", "秋季", "冬季")
observed <- c("春季", "夏天", "秋季", NA_character_)
permissive <- factor(observed, levels = seasons)
print(which(is.na(permissive)))
print(levels(permissive))
tryCatch(
  forcats::fct(observed, levels = seasons),
  error = function(err) print(conditionMessage(err))
)
```

基础构造在第 2 和第 4 项都得到缺失，仍保留全部四个合法水平。严格构造抛出错误，指出缺少水平“夏天”；应回到原始标签核对。
