# Data Tidying

Source: https://r4ds.hadley.nz/data-tidy.html
License: CC BY-NC-ND 3.0 US

## Scope
Use tidyr pivots to express one variable per column, one observation per row, and one value per cell.

## Agent Checklist
- Define the observational unit and classify columns as identifiers, name-encoded variables, or values before reshaping.
- Use `pivot_longer()` for variables stored in names and `pivot_wider()` for observations split across rows.
- Preserve meaningful missingness; discard only structural missing values from the layout.
- Normalize parsed name pieces to their intended type and check output keys.
- Resolve duplicate wider cells rather than accepting accidental list-columns.
- Record whether new `NA` combinations created by widening are expected implicit missingness.

## Decision Rules
- In `pivot_longer()`, pivot columns that are not already variables; use `names_to`/`values_to` for simple names.
- Split regular name components with `names_sep` and irregular components with regex capture groups in `names_pattern`.
- Use `names_to = c(".value", "key")` when names encode both output variable and key; `.value` determines output names.
- Use `names_transform` or a subsequent `mutate()` to give name-derived components their correct type.
- In `pivot_wider()`, state `id_cols`, use `names_from` for new column names and `values_from` for cell values.
- If widening finds duplicate keys, repair the key, add identifiers, or choose `values_fn` deliberately.
- Use `names_prefix`, `names_glue`, or explicit name repair when generated wide names must be valid and readable.

## Core Patterns
```r
library(dplyr)
library(tidyr)

df |>
  pivot_longer(
    cols = starts_with("wk"),
    names_to = "week",
    values_to = "rank",
    values_drop_na = TRUE
  ) |>
  mutate(week = readr::parse_number(week))

df |>
  pivot_longer(
    cols = -c(id, date),
    names_to = c("measure", "group"),
    names_sep = "_",
    values_to = "value"
  )

df |>
  pivot_longer(
    cols = -id,
    names_to = c(".value", "visit"),
    names_pattern = "(.+)_(visit\\d+)"
  )

df |>
  pivot_wider(
    id_cols = c(subject_id, date),
    names_from = measure,
    values_from = value
  )

df |>
  summarise(n = n(), .by = c(subject_id, date, measure)) |>
  filter(n > 1)
```

## Pitfalls
- `values_drop_na = TRUE` deletes real missing observations as well as structural missingness; use it only for the latter.
- `names_sep` breaks when the delimiter occurs inside a component; use `names_pattern` for that structure.
- Default `pivot_wider()` identifiers can preserve unintended rows or make list-columns.
- Pivoting before defining the observational unit often produces tidy-looking but semantically wrong data.
- Generated wide names may be invalid, duplicated, or too verbose unless their construction is controlled.

## Verification
- Explain the expected change in dimensions and inspect names, types, and key counts after pivoting.
- Before widening, run `count(subject_id, date, measure) |> filter(n > 1)` using the intended key.
- Check parsed components with `distinct()` and types, and find any list columns with `select(where(is.list))`.
- Run the smallest relevant script or expression and confirm that values, not just dimensions, survive the reshape as intended.
