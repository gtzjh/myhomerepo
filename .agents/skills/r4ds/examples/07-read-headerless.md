# 读入带说明的无表头记录

第一行是仪器说明，后两行依次给站名和编号。站名中可能含逗号，文件用单引号包住这种字段。

```r
library(readr)

raw <- I("Instrument export\n'Bay, east',14\nInlet,18")
sites <- read_csv(
  raw,
  skip = 1,
  col_names = c("site", "code"),
  quote = "'",
  col_types = cols(site = col_character(), code = col_integer())
)
print(sites)
```

预期两行两列。首站完整名称为 Bay, east，编号 14；第二站为 Inlet，编号 18。
