# Data Transformation

Source: https://r4ds.hadley.nz/data-transform.html
License: CC BY-NC-ND 3.0 US

## Scope
Use dplyr verbs to change rows, columns, groups, and summary row shape while keeping those effects explicit.

## Agent Checklist
- Inspect names and types with `dplyr::glimpse()` before writing the pipeline.
- Put row filters before costly work when this preserves meaning.
- Remember verbs return a new data frame; assign results that must persist.
- State missing-value handling and include `n = dplyr::n()` when a grouped summary needs context.
- Prefer `.by` for one operation; use `group_by()` only for a shared sequence and `ungroup()` afterward.
- Compare row counts whenever the transformation should preserve, reduce, or duplicate rows.
- Inspect the key used for joins or deduplication before deciding that one row is representative.

## Decision Rules
- Use `filter()` for row conditions: `==` for equality, `%in%` for membership, and `is.na()` for missingness.
- Use `arrange()` for ordering (`desc()` for descending) and `distinct()` for unique keys; sort first if the retained first row matters.
- Use `mutate()` to create/change columns, `select()` for columns, `rename()` for names, and `relocate()` only for position.
- In `select()`, use tidyselect helpers such as `starts_with()`, `ends_with()`, `contains()`, and `where()` instead of manually listing broad column sets.
- Use `summarise()` for one row per group and `reframe()` when a group intentionally returns multiple rows.
- Use `slice_*()` for positional or ranked rows; set `with_ties = FALSE` when exactly `n` rows per group are required.
- Make `summarise()` grouping explicit with `.groups` if downstream behavior depends on it.
- Use `count(key, sort = TRUE)` for a compact frequency table and duplicate-key check.
- Use `across()` inside `mutate()` or `summarise()` when the same named operation applies to a selected set of columns.

## Core Patterns
```r
library(dplyr)

df |>
  filter(status %in% c("active", "pending"), !is.na(score)) |>
  mutate(rate = numerator / denominator, .after = denominator) |>
  arrange(desc(rate))

df |>
  summarise(
    mean_value = mean(value, na.rm = TRUE),
    n = n(),
    .by = group
  )

df |>
  select(id, starts_with("measure"), -ends_with("_raw")) |>
  rename(group_id = id) |>
  relocate(group_id)

df |>
  group_by(group) |>
  slice_max(value, n = 1, with_ties = FALSE) |>
  ungroup()

df |>
  count(key, sort = TRUE) |>
  filter(n > 1)
```

## Pitfalls
- `filter(x == "a" | "b")`; use `%in%`.
- Persistent `group_by()` changes later `mutate()`, `filter()`, `slice_*()`, and `summarise()` results.
- `summarise(mean(x))` becomes `NA` when any value is missing unless `na.rm = TRUE` is intended.
- `slice_max(..., n = 1)` keeps all tied extrema by default, and `distinct(key, .keep_all = TRUE)` retains the first row in current order.
- `filter(x = 1)` supplies a named argument; equality requires `filter(x == 1)`.

## Verification
- Inspect `glimpse(result)`, `group_vars(result)`, and key counts after the transformation.
- Compare `nrow()` before and after, and for summaries check `n` and missing-value counts by group.
- Run the smallest relevant expression or script after editing the pipeline, particularly when row shape feeds a later join or model.
