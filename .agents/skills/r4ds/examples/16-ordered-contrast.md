# 怎样辨认有序等级在模型矩阵中的编码？

三个等级只知道先后。显式给出水平顺序，在 R 默认对比设置下检查线性模型使用的设计矩阵。

```r
grade <- ordered(c("中", "轻", "重"), levels = c("轻", "中", "重"))
print(grade)
print(colnames(model.matrix(~ grade)))
```

打印显示“轻 < 中 < 重”。矩阵含截距、grade.L 和 grade.Q，后两列分别对应线性、二次对比。编码本身不能证明等级之间的实际差值相同。
