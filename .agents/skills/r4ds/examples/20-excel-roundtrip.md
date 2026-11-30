# Excel 往返能否保留因子和整数类型？

输入含一个有序因子和一个整数列。写出文件后重新读入，并检查实际类型。

```r
path <- tempfile(fileext = ".xlsx")
before <- data.frame(grade = ordered(c("B", "A"), levels = c("A", "B", "C")),
                     quantity = c(2L, 4L))
writexl::write_xlsx(before, path)
after <- readxl::read_excel(path)
print(vapply(after, typeof, character(1)))
stopifnot(identical(after$grade, c("B", "A")), identical(after$quantity, c(2, 4)))
```

grade 变为字符，quantity 变为 double。未出现的水平 C 和等级顺序也无法从读回的数据恢复。
