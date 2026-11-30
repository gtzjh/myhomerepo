# 如何把评分旁的投票人数归给正确影片？

输入表格中，A 的评分提示同时含评分和人数，B 没有提示属性。定位各影片行后，只解析提示中人数所在的片段。

```r
library(rvest)

page <- minimal_html("
  <table><tbody>
    <tr><td>A</td><td><strong title='8.5 based on 1,240 user ratings'>8.5</strong></td></tr>
    <tr><td>B</td><td><strong>7.3</strong></td></tr>
  </tbody></table>")
rows <- html_elements(page, "tbody tr")
tooltip <- rows |> html_element("strong") |> html_attr("title")
vote_text <- stringr::str_match(tooltip, "based on ([0-9,]+) user ratings")[, 2]
ratings <- tibble::tibble(
  film = rows |> html_element("td") |> html_text2(),
  votes = readr::parse_number(vote_text)
)
print(ratings)
```

预期 A 对应 1240 票，B 对应 NA。
