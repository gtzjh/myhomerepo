# 如何从公开 Google 表格读出可核查的年龄原值？

输入为原书公开的学生表，无需登录。已知表头占第一行，第五列混有数字和文字，指定字符型以保留修正线索。

```r
googlesheets4::gs4_deauth()
sheet_id <- "1V1nPp1tzOuutXFLb3G9Eyxi3qxeEhnOXUzL5_BcCQ0w"
students <- googlesheets4::read_sheet(
  sheet_id, skip = 1, na = c("", "N/A"), col_types = "dcccc",
  col_names = c("id", "name", "food", "plan", "age")
)
print(students$age)
stopifnot(identical(students$age, c("4", "5", "7", NA_character_, "five", "6")))
```

按原书公开数据应得到六个年龄，第四项缺失、第五项保留文字 five。运行依赖外网和工作簿的公开读取权限。
