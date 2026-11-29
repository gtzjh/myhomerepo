# Numbers

Source: https://r4ds.hadley.nz/numbers.html
License: CC BY-NC-ND 3.0 US

## Scope
Parse, summarize, rank, bin, and offset numeric vectors with deliberate missingness, ordering, and vector shape.

## Agent Checklist
- Parse strings deliberately, check vector lengths before arithmetic, and include `n = n()` in grouped summaries.
- Choose row-wise `pmin()`/`pmax()` versus group or column `min()`/`max()`.
- State `na.rm = TRUE` only when missing values should be excluded.
- Arrange data before using `lag()` or `lead()`.
- Use `count()`, `n()`, `n_distinct()`, and weighted counts as quick checks of numeric coverage and grain.

## Decision Rules
- Use `parse_double()` for clean numeric text and `parse_number()` for numbers embedded in labels, currency, or percentages.
- Split encoded values with `%/%` and `%%`; use scale-then-`round()`, `floor()`, or `ceiling()` for precision rules.
- Use `cut()` for ordered bins, choosing interval closure with `right` and `include.lowest`.
- Choose the ranking helper for the desired tie behavior; `min_rank(desc(x))` ranks largest first.
- Use `cumsum(logical_flag)` for run identifiers beginning at event boundaries.
- Use `percent_rank()` or `cume_dist()` for relative rank, `dense_rank()` for consecutive tied ranks, and `row_number()` when ties need a deterministic row position.

## Core Patterns
```r
library(dplyr)
library(readr)

df |>
  arrange(group, time) |>
  mutate(
    amount = parse_number(amount_text),
    hour = hhmm %/% 100,
    minute = hhmm %% 100,
    band = cut(score, c(0, 50, 80, 100), include.lowest = TRUE),
    rank_desc = min_rank(desc(score)),
    delta = value - lag(value),
    run_id = cumsum(coalesce(new_run, FALSE)),
    .by = group
  )

df |>
  summarise(n = n(), mean_value = mean(value, na.rm = TRUE), .by = group)

df |>
  mutate(
    prop_of_group = value / sum(value, na.rm = TRUE),
    z = (value - mean(value, na.rm = TRUE)) / sd(value, na.rm = TRUE),
    .by = group
  )
```

## Pitfalls
- `x == c(1, 2)` recycles; use `%in%` for membership, and use `pmin(x, y)` rather than `min(x, y)` for row-wise minima.
- `round()` uses half-to-even behavior, and `cut()` yields `NA` outside its breaks.
- Unarranged `lag()`/`lead()` creates plausible but incorrect offsets.
- `n()` works only inside dplyr data-masking verbs; use a normal length calculation outside them.

## Verification
- Inspect `readr::problems()` after parsing and use ranges, summaries, and missing counts before trusting results.
- Check bin counts including empty levels, and verify ranks and offsets on a small arranged slice.
- Confirm grouped summaries carry their sample size and decide explicitly how small groups or zero denominators should behave.
