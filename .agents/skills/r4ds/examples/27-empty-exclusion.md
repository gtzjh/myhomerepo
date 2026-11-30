# 避免零个命中时丢掉全部元素

设定只保留已知且不超过上限的读数。输入没有任何读数超标，同时含有一个缺失值。

```r
values <- c(2, NA, 3)
print(values[-which(values > 5)])
print(values[values <= 5])
print(values[!is.na(values) & values <= 5])
```

三次输出依次为空向量、含 NA 的 2、NA、3，以及符合要求的 2、3。整数空下标的负号仍产生空下标。
