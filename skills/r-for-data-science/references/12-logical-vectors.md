# Logical Vectors

Source: https://r4ds.hadley.nz/logicals.html
License: CC BY-NC-ND 3.0 US

## Scope
Build Boolean predicates, conditional columns, and summaries while making `NA` logic and output types explicit.

## Agent Checklist
- Confirm every predicate has the expected logical length; name intermediate conditions when a filter is complex.
- Use `is.na()` for missingness and `near()` for floating-point equality.
- Count logicals with `sum(..., na.rm = TRUE)` and proportions with `mean(..., na.rm = TRUE)` when excluded missingness is intended.
- Keep `if_else()` and `case_when()` branches type-compatible.
- Use `any()` and `all()` for group-level Boolean questions, making their missing-value handling explicit.

## Decision Rules
- Use vectorized `&`, `|`, `!`, and `xor()` inside data verbs; reserve `&&` and `||` for one-value control flow.
- Use `%in%` for a set of values and parentheses when mixing `&` and `|`.
- Treat `NA` as unknown: `NA | TRUE` is `TRUE`, `NA & FALSE` is `FALSE`, and other combinations often remain `NA`.
- Use `if_else()` for two cases; use ordered `case_when()` for multiple cases because the first match wins.
- Use `coalesce(flag, FALSE)` only when a missing flag should truly be treated as false.

## Core Patterns
```r
library(dplyr)

df |>
  mutate(
    valid_amount = !is.na(amount) & amount > 0,
    in_scope = status %in% c("active", "pending"),
    keep = valid_amount & in_scope,
    label = case_when(
      is.na(score) ~ "missing",
      score >= 90 ~ "high",
      score >= 70 ~ "medium",
      .default = "low"
    )
  ) |>
  filter(keep)

df |>
  summarise(
    any_missing = any(is.na(value)),
    n_value = sum(!is.na(value)),
    n_flag = sum(!is.na(flag)),
    all_positive = if (any(!is.na(value))) all(value > 0, na.rm = TRUE) else NA,
    prop_flagged = if (any(!is.na(flag))) mean(flag, na.rm = TRUE) else NA_real_
  )
```

## Pitfalls
- `filter()` drops rows where the predicate is `NA`. Decide how missing rows should behave.
- `month == 11 | 12` is not membership, and `&&`/`||` reduce vectors to one result.
- Overlapping `case_when()` conditions silently use the first match, so order specific cases before broad cases.

## Verification
- Inspect intermediate predicates with `.keep = "used"`, then count `TRUE` and `NA` values for each flag.
- Compare input/output row counts for filters and check conditional output types if branches fail.
- For a complex filter, tabulate each component and the final predicate before discarding the intermediate columns.
