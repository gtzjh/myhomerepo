# Spreadsheets

Source: https://r4ds.hadley.nz/spreadsheets.html
License: CC BY-NC-ND 3.0 US

## Scope
Import and write Excel or Google Sheets while controlling sheets, ranges, mixed cells, and authentication.

## Agent Checklist
- Determine whether the source is local Excel (`.xls`/`.xlsx`) or Google Sheets.
- Inspect sheet names and the target range before reading the analysis table; leave the original workbook unchanged.
- Use `sheet`, `range`, `skip`, `n_max`, `col_names`, `na`, and `col_types` to isolate the data rectangle.
- Read ambiguous columns as text, then clean and parse explicitly in R.
- Bind repeated worksheets only after confirming aligned headers, ranges, and compatible types.
- For Google Sheets, use `gs4_deauth()` only for public reads; authenticate deliberately for private or write access.
- Verify dimensions, names, types, missing values, and coercion warnings.

## Decision Rules
- Use `readxl::read_excel()` for local workbooks; use `read_xls()` or `read_xlsx()` only when the format must be explicit.
- Use `readxl::excel_sheets()` before selecting `sheet`, and prefer `range = "A1:F20"` when notes, titles, blanks, or footers surround the table.
- Use `skip` only for rows strictly above the table and `n_max` only when its row count is stable.
- Treat an explicit A1 range as the contract for a report-shaped sheet; use a named sheet rather than a numeric position when names are stable.
- Use readxl `col_types`: `"skip"`, `"guess"`, `"logical"`, `"numeric"`, `"date"`, `"text"`, or `"list"`; reserve `"list"` for cells needing individual inspection.
- Use `writexl::write_xlsx()` for simple output; use `openxlsx` only when accepted project requirements include styling, multiple sheets, or workbook mutation.
- Use `googlesheets4::read_sheet()` with the same range and type controls; use `write_sheet()` or `sheet_write()` only with known authenticated targets.

## Core Patterns
```r
library(readxl)
library(dplyr)
library(readr)

excel_path <- "data/input.xlsx"
excel_sheets(excel_path)

df <- read_excel(
  excel_path,
  sheet = "Data",
  range = "A2:F200",
  col_names = c("id", "name", "category", "amount", "date", "notes"),
  na = c("", "NA", "N/A"),
  col_types = c("text", "text", "text", "text", "date", "text")
) |>
  mutate(amount = parse_number(amount))

writexl::write_xlsx(df, path = "data/output.xlsx")

library(googlesheets4)
gs4_deauth() # public read-only sheets only

sheet_df <- read_sheet(
  "google-sheet-id-or-url", sheet = "Data", range = "A:F",
  na = c("", "NA", "N/A"), col_types = "cccccc"
)
```

## Pitfalls
- Do not trust displayed cell formatting: it can hide the stored type or precision.
- Do not force numeric types when human-entered corrections are expected; read text, clean, then parse.
- Empty-looking cells can contain formulas, spaces, or formatting artifacts.
- Do not rely on the first sheet, bind unaligned sheets, or treat `.xlsx` as a faithful typed cache.
- Do not call `gs4_deauth()` for private sheets or writes, or hard-code personal credentials in scripts.
- Merged cells commonly populate only the upper-left cell; fill or reshape them in R only after confirming their intended meaning.

## Verification
- Run `excel_sheets(path)` or `sheet_names(ss)` and confirm the selected sheet exists.
- Check `dim(df)`, `names(df)`, `glimpse(df)`, and boundary rows from the imported range.
- Review `read_excel()` or `read_sheet()` warnings and validate missing values with `summarise(across(everything(), ~sum(is.na(.x))))`.
- Before binding sheets, compare `names()` and `vapply(df_list, nrow, integer(1))`.
- Reopen written output and compare key columns, dimensions, and types.
