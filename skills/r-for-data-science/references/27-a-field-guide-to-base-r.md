# A Field Guide To Base R

Source: https://r4ds.hadley.nz/base-R.html
License: CC BY-NC-ND 3.0 US

## Scope
Use for reading or debugging base R subsetting and extraction, and for safe apply-family or preallocated-loop patterns.

## Agent Checklist
- Identify whether the object is an atomic vector, list, matrix, data frame, or tibble before subsetting.
- Use `[` to retain a container and `[[` to extract an underlying element; reserve `$` for literal exact names.
- Preserve data-frame shape with `drop = FALSE`, and preallocate `for`-loop output.
- Prefer project-consistent tools while recognizing base equivalents.

## Decision Rules
- Vectors accept positive/negative integer, logical, character, or empty indices; data frames use `df[rows, cols]`.
- Keep one column as a data frame with `df["col"]` or `drop = FALSE`; extract its vector with `df[["col"]]` or `df[[col_name]]`.
- Do not use `$` for a variable column name; base `data.frame` can partially match `$` names, unlike tibbles.
- Use `lapply()` for list output and `vapply()` for typed vector output.
- Use `for` loops where side effects, control flow, or indexing are clearer than apply-family tools.

## Core Patterns
```r
# Vector subsetting
x <- c(a = 10, b = 20, c = NA, d = 40)
x[c("d", "a")]
x[!is.na(x)]

# Data-frame row/column subsetting
df[df[["x"]] > 0 & !is.na(df[["x"]]), c("x", "y"), drop = FALSE]

# Extract one column by a variable name
col_name <- "x"
values <- df[[col_name]]

# Keep one column as a data frame
one_col <- df[, col_name, drop = FALSE]

# List extraction
item_list <- items["a"]     # still a list
item_value <- items[["a"]]  # extracted value

# Apply family
numeric_cols <- vapply(df, is.numeric, logical(1))
df[numeric_cols] <- lapply(df[numeric_cols], \(x) x * 2)

# Preallocated for loop
out <- vector("list", length(paths))
for (i in seq_along(paths)) {
  out[[i]] <- readr::read_csv(paths[[i]], show_col_types = FALSE)
}
combined <- purrr::list_rbind(out)

```

## Pitfalls
- Mixing positive and negative indices in one subsetting call.
- Forgetting that logical indices containing `NA` return `NA` rows/elements in base subsetting.
- Expecting `df[, "x"]` to always return a data frame; base `data.frame` drops to a vector unless `drop = FALSE`.
- Using `$` with partial column names in base `data.frame` and getting an unintended match.
- Using `[` on a list when `[[` is needed, leaving an extra list layer.
- Growing an object inside a loop with repeated `rbind()` or `c()` calls.

## Verification
- Before complex subsetting, inspect `str(obj)`, `class(obj)`, `names(obj)`, and `length(obj)`; confirm result shape with `str(result)`.
- Check `is.data.frame()`, `tibble::is_tibble()`, or `is.list()` when type changes behavior.
- For logical or character indices, check index length and unmatched names before trusting the result.
- In loops, verify `length(out)` and a sample result before binding; compare translations with `identical()` or `all.equal()`.
