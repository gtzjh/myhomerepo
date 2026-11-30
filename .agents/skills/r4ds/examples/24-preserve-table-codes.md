# 如何读取表格并保留站点编号的前导零？

输入页面的第一张表是目录，第二张才是观测表。站点编号用于关联，温度用于计算。

```r
library(rvest)

page <- minimal_html("
  <table><tr><td>Index</td></tr></table>
  <table id='obs'><tr><th>site</th><th>temp</th></tr>
    <tr><td>007</td><td>2.5</td></tr></table>")
observations <- page |>
  html_element("#obs") |>
  html_table(convert = FALSE) |>
  dplyr::mutate(temp = readr::parse_double(temp))
print(observations)
```

预期得到一行，site 是字符串 `"007"`，temp 是数值 2.5。
