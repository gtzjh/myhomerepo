# Hierarchical Data

Source: https://r4ds.hadley.nz/rectangling.html
License: CC BY-NC-ND 3.0 US

## Scope
Use for list-columns, nested API or JSON responses, and deliberate conversion of hierarchical data to rectangular tibbles.

## Agent Checklist
- Inspect structure with `str()`, `glimpse()`, or the list-column itself before rectangling.
- Start with top-level records in a tibble list-column.
- Widen named child elements; lengthen repeated children; use `hoist()` for known deep fields.
- Use `names_sep` for colliding names and `keep_empty = TRUE` when parent rows must survive.
- Normalize inconsistent scalar types and separate repeated child tables when denormalization is inappropriate.

## Decision Rules
- Treat JSON objects as named lists and arrays as unnamed lists.
- For a top-level array, use `tibble(json = parsed_json)`; for an object, wrap it in `list()` or first extract its relevant array.
- Use `jsonlite::read_json()` for files and `jsonlite::parse_json()` for strings when rectangling explicitly.
- Prefer explicit rectangling to `jsonlite::fromJSON()` simplification for complex or unstable schemas.
- Widen named lists with stable fields; lengthen arrays containing zero, one, or many records.
- Use `hoist(col, new = c("path", "to", "field"))` to extract specific deep fields while leaving the rest nested.
- Use `unnest_longer()` then `unnest_wider()` repeatedly for arrays of objects.
- Use `tidyr::unnest()` only when list elements are already data frames and both rows and columns should expand.

## Core Patterns
```r
library(dplyr)
library(tidyr)
library(jsonlite)

parsed <- read_json("data/input.json")

# Top-level array of objects.
tibble(json = parsed) |>
  unnest_wider(json, names_sep = "_")

# Top-level object with repeated results.
tibble(json = list(parsed)) |>
  unnest_wider(json) |>
  unnest_longer(results, keep_empty = TRUE) |>
  unnest_wider(results, names_sep = "_")

# Repeated nested child table.
parents |>
  select(parent_id, children) |>
  unnest_longer(children, keep_empty = TRUE) |>
  unnest_wider(children, names_sep = "_")

# Extract known deep fields.
df |>
  hoist(
    geometry,
    lat = c("location", "lat"),
    lng = c("location", "lng")
  )

# Detect remaining list-columns.
df |>
  select(where(is.list))
```

## Pitfalls
- Printing a tibble hides list-column detail; inspect the list-column itself.
- `unnest_longer()` drops empty elements by default; use `keep_empty = TRUE` when parent rows must survive.
- Inconsistent child names produce sparse columns with many `NA` values after widening.
- Inconsistent scalar types can leave single-value list-columns instead of atomic vectors.
- Widening nested objects with repeated names can fail or repair names unexpectedly; specify `names_sep`.
- Repeated child arrays duplicate parent fields after `unnest_longer()`; split into child tables when parent data should not be repeated.
- JSON dates and date-times usually arrive as strings; parse them explicitly.
- JSON numbers may arrive as strings or imprecise doubles; parse or validate before numeric analysis.
- Automatic simplification can hide schema irregularities that matter for robust code.

## Verification
- Inspect shape before and after each step, including unhandled list-columns via `select(result, where(is.list))`.
- Compare parent counts and duplicated keys after lengthening repeated children.
- Verify required fields with `setdiff(required_names, names(result))` and scalar types with targeted checks.
- Run the smallest relevant script or expression, for example `Rscript -e "source('path/to/rectangling.R')"`.
