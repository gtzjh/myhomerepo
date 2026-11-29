# Data Import

Source: https://r4ds.hadley.nz/data-import.html
License: CC BY-NC-ND 3.0 US

## Scope
Read and write rectangular text data reliably, with explicit parsing for messy or typed fields.

## Agent Checklist
- Inspect the delimiter, header, comments, missing-value sentinels, encoding, and column names.
- Use the most specific readr reader and declare parsing options when source data is not clean.
- Keep IDs, codes, phone numbers, ZIP codes, and other numeric-looking labels as character.
- Inspect dimensions, names, types, parsing problems, missingness, and representative rows after import.
- Use RDS or parquet for typed intermediate data; use CSV/TSV for interchange.

## Decision Rules
- Use `readr::read_csv()` for comma-delimited files, `readr::read_tsv()` for tab-delimited files, and `readr::read_csv2()` for semicolon-delimited files with decimal commas.
- Use `readr::read_delim(delim = ...)` for custom delimiters; avoid guessing in production code.
- Use `readr::read_fwf()` with `fwf_widths()` or `fwf_positions()` for fixed-width files, and `readr::read_table()` for whitespace-aligned tables.
- Set `na`, `skip`, `comment`, `col_names`, and `col_types` explicitly when needed; use `cols_only()` to import only required columns.
- Prefer explicit `col_types` for reproducibility; increase `guess_max` only for late-appearing values when types cannot be declared.
- Set `locale = locale(encoding = ...)` for non-default encodings and `name_repair` when duplicate or invalid source names need a deliberate policy.
- Parse character fields with `parse_number()`, `parse_date()`, or a matching parser only after inspecting their raw values and failures.
- Use `arrow::write_parquet()` or `arrow::write_dataset()` for large or cross-language output; use RDS for exact R-object round trips.

## Core Patterns
```r
library(readr)
library(dplyr)

df <- read_csv(
  "data/input.csv",
  na = c("", "NA", "N/A", "."),
  col_types = cols(
    id = col_character(),
    amount = col_character(),
    date = col_date(),
    .default = col_character()
  )
)

problems(df)
glimpse(df)

cleaned <- df |>
  rename(record_id = id) |>
  mutate(amount = parse_number(amount))

write_csv(cleaned, "data/cleaned.csv", na = "")
write_rds(cleaned, "data/cleaned.rds")
```

## Pitfalls
- Do not let readr guess identifiers as numbers: leading zeros and precision can be lost.
- Do not assume strings such as `"N/A"`, `"."`, `"NULL"`, or `"-"` are missing; declare them with `na`.
- Do not ignore `problems()` after forcing column types; it identifies failed rows and columns.
- Rename non-syntactic column names or refer to them with backticks in dplyr.
- Do not use CSV as an exact typed cache; factors, dates, and other types must be reconstructed on read.
- Do not silently combine heterogeneous files; verify matching names and types before binding.
- Do not overwrite a raw source while inspecting it; keep cleaning transformations in code and write derived output separately.

## Verification
- Run `readr::problems(df)` and explain every issue.
- Check `dim(df)`, `names(df)`, `dplyr::glimpse(df)`, and `summary(df)` against source expectations.
- Assert critical types, for example `stopifnot(is.character(df$id))` or `inherits(df$date, "Date")`.
- Round-trip written output with `read_csv()`, `read_rds()`, or `arrow::read_parquet()` and compare dimensions and types.
- For a script, run `Rscript path/to/import-script.R` from the project root and retain its parsing diagnostics.
