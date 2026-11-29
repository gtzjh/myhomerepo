# Missing Values

Source: https://r4ds.hadley.nz/missing-values.html
License: CC BY-NC-ND 3.0 US

## Scope
Use this guide to interpret, detect, repair, and summarize explicit and implicit missing data, including `NA`, `NaN`, sentinels, filling, replacement, and completing expected observations.

## Agent Checklist
- Distinguish explicit missing cells (`NA`) from implicit missing observations (absent rows).
- Decide whether missing values mean unknown, not applicable, zero, carried-forward, or structural absence.
- Convert sentinel values to `NA` during import when possible.
- Use type-stable replacement helpers (`coalesce()`, `replace_na()`, `na_if()`).
- Use `complete()` to make expected combinations explicit, then recheck summaries.

## Decision Rules
- Use `is.na()` to detect both `NA` and `NaN`; use `is.nan()` only when distinguishing `NaN`.
- Use `fill()` when blanks mean last/next observation should carry forward/backward.
- Use `coalesce(x, value)` or `tidyr::replace_na()` when `NA` should become a known fixed value.
- Use `na_if(x, sentinel)` when values like `-99`, `"unknown"`, or `""` encode missingness.
- Use `pivot_wider()` to reveal missing combinations; use `values_drop_na = TRUE` only for structural missings.
- Use `complete(keys...)` when all combinations should exist.

## Core Patterns
```r
library(dplyr)
library(tidyr)

df |>
  mutate(
    value = na_if(value, -99),
    value = coalesce(value, 0),
    label = replace_na(label, "unknown")
  )

df |>
  fill(group_id, .direction = "down")

df |>
  complete(year = 2019:2026, quarter = 1:4)

df |>
  group_by(group) |>
  summarize(
    n = n(),
    n_missing = sum(is.na(value)),
    mean_value = mean(value, na.rm = TRUE),
    .groups = "drop"
  )

```

## Pitfalls
- `NA == NA` evaluates to `NA`.
- Replacing `NA` with 0 is only valid when missing truly means zero.
- `fill(everything())` can incorrectly carry forward measurement columns; select only intended columns.
- `NaN` usually behaves like `NA`, but it signals indeterminate math such as `0 / 0`.
- `complete()` can create large Cartesian expansions if too many variables are supplied.
- Empty groups produce zero-length summaries: `mean()` can return `NaN`, `min()` `Inf`, and `max()` `-Inf`.
- Completing after summaries can make counts `NA` even when the real count should be 0.

## Verification
- Profile missingness with `summarize(across(everything(), ~sum(is.na(.x))))`.
- Count sentinel values before conversion with `count(value)` or `sum(value == sentinel, na.rm = TRUE)`.
- After `complete()`, compare row counts and check newly explicit rows.
- After `fill()`, inspect boundary rows between groups to ensure values did not bleed across groups.
