# 缺价和重复价格会不会把商品错配？

输入有三个商品，B 缺价，C 同时展示现价和旧价。页面规定现价在前。先逐条检查匹配数，再按该约定取首个价格。

```r
library(rvest)

page <- minimal_html("
  <ul>
    <li data-id='A'><b class='price'>12</b></li>
    <li data-id='B'></li>
    <li data-id='C'><b class='price'>8</b><s class='price'>10</s></li>
  </ul>")
items <- html_elements(page, "li")
prices <- tibble::tibble(
  id = html_attr(items, "data-id"),
  matches = purrr::map_int(items, \(item) length(html_elements(item, ".price"))),
  price = items |> html_element(".price") |> html_text2() |> as.integer()
)
print(prices)
```

预期 A、B、C 的匹配数分别为 1、0、2，现价为 12、NA、8。全页抓取会得到 12、8、10，长度同样为三，但后两行已错配。
