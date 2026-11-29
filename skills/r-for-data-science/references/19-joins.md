# Joins

Source: https://r4ds.hadley.nz/joins.html
License: CC BY-NC-ND 3.0 US

## Scope
Use this guide to combine data frames with dplyr joins and validate keys, cardinality, unmatched records, row expansion, filtering joins, non-equi matching, and careful intentional choices among multiple matches.

## Agent Checklist
- Identify the primary key of the lookup table and the foreign key in the data table.
- Verify primary keys are unique and non-missing before joining.
- Use explicit `by = join_by(...)`; avoid relying on natural joins when correctness matters.
- Check duplicate keys on both sides and unmatched foreign keys with `anti_join()` before a mutating join.
- Set `relationship =` to encode the expected cardinality.
- Use `semi_join()` and `anti_join()` for validation and filtering without row duplication.
- Inspect row counts and newly missing columns afterward.

## Decision Rules
- Use `left_join()` to add `y` columns while retaining `x`; use `inner_join()` only when dropping unmatched rows is intended, and `full_join()` to retain all keys.
- Prefer swapping inputs to `right_join()`; use `semi_join()` to keep matching `x` rows and `anti_join()` to find nonmatching ones.
- Use `join_by(a == b)` for different key names and `join_by(a, b)` when they match.
- Use `relationship = "many-to-one"` for fact-to-lookup joins, `"one-to-one"` when both keys are unique, and `"many-to-many"` only for intentional expansion.
- Use `multiple = "any"`, `"first"`, or `"last"` only when deliberately selecting one of several valid matches; otherwise assert the expected `relationship`.
- Use non-equi joins with `join_by(x >= y)`, `closest()`, `between()`, `within()`, or `overlaps()` for time, range, interval, or rolling lookups.

## Core Patterns
```r
library(dplyr)

# Primary key check for lookup table y.
y |>
  summarise(n = n(), .by = key) |>
  filter(n > 1)

y |>
  filter(is.na(key))

# Foreign keys in x that will not match y.
x |>
  anti_join(y, by = join_by(key))

# Lookup join: `relationship` errors if a foreign key matches multiple lookup rows.
x |>
  left_join(
    y,
    by = join_by(foreign_key == primary_key),
    relationship = "many-to-one"
  )

# Keep only records with valid keys, without adding columns.
x |>
  semi_join(y, by = join_by(key))

# Rolling lookup: closest prior effective date.
events |>
  left_join(
    rates,
    by = join_by(id, closest(event_date >= effective_date)),
    relationship = "many-to-one"
  )

# Interval lookup: `unmatched = "error"` makes this inner join reject unmatched rows on either input.
events |>
  inner_join(
    periods,
    by = join_by(id, between(event_date, start_date, end_date)),
    relationship = "many-to-one",
    unmatched = "error"
  )
```

## Pitfalls
- Natural joins can use same-named columns with different meanings; specify keys.
- Non-unique keys can duplicate rows and inflate totals; many-to-many joins can blow up combinatorially.
- `left_join()` retains `x` rows but duplicate matches expand them; missing keys need an explicit policy.
- Inspect `.x`/`.y` suffixes; `inner_join()` can hide quality issues by dropping unmatched rows.
- Filtering joins add no columns or duplicates; non-equi joins often need `closest()`, relationship checks, or post-join validation.

## Verification
- Check duplicates with `count(key) |> filter(n > 1)` and unmatched keys with `anti_join(x, y, by = join_by(...))`; reverse it when needed.
- Compare row counts and added-column missingness for joins expected to preserve rows; validate totals when duplicates would corrupt aggregates.
- Use `relationship` as an executable cardinality assertion and `multiple` only for intentional single-match selection.
- For interval joins, self-join the interval table with `overlaps()` to detect overlapping ranges if each event should match only one interval.
