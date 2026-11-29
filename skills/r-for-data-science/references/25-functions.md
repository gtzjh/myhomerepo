# Functions

Source: https://r4ds.hadley.nz/functions.html
License: CC BY-NC-ND 3.0 US

## Scope
Use for extracting repeated code, designing reusable R helpers, and forwarding data-masked or tidy-select arguments safely.

## Agent Checklist
- Separate copied code into constants and varying arguments.
- Use a descriptive verb-led name and put data-frame input first for pipe-friendly helpers.
- Expose adjustable values as defaults; return the useful vector, data frame, plot, or side-effect status.
- Cover relevant `NA`, empty-input, and grouped-data cases.
- State expected input shape and return invariants when missing or grouped data have special semantics.
- Keep non-base dependencies explicit with `pkg::fun()` where project style supports it.

## Decision Rules
- Extract a function when a block repeats or a name clarifies a step.
- Use vector helpers inside dplyr verbs when their output lengths fit; use data-frame helpers for repeated pipelines.
- Embrace forwarded data-masked or tidy-select arguments with `{{ arg }}`.
- Use `.data[[name]]` for string column names and `pick({{ cols }})` for tidy-selection in data-masking verbs.
- Set `.groups = "drop"` in summary helpers unless retention is intentional; return plot helpers so callers can add layers.

## Core Patterns
```r
# Vector helper: finite values are rescaled; constants map to 0; non-finite values map to NA.
rescale01 <- function(x) {
  finite <- is.finite(x)
  if (!any(finite)) return(rep(NA_real_, length(x)))

  rng <- range(x[finite])
  if (diff(rng) == 0) return(replace(rep(NA_real_, length(x)), finite, 0))
  replace((x - rng[[1]]) / diff(rng), !finite, NA_real_)
}

# Data-frame helper with data-masking
summarize_by <- function(data, group, value) {
  data |>
    dplyr::group_by({{ group }}) |>
    dplyr::summarize(
      mean = mean({{ value }}, na.rm = TRUE),
      n = dplyr::n(),
      .groups = "drop"
    )
}

# Tidy-select helper with across()
normalize_cols <- function(data, cols = where(is.numeric)) {
  data |>
    dplyr::mutate(
      dplyr::across({{ cols }}, rescale01, .names = "{.col}_scaled")
    )
}

# String column-name helper
flag_missing <- function(data, col_name) {
  data |>
    dplyr::mutate(missing = is.na(.data[[col_name]]))
}

# Plot helper
histogram_for <- function(data, var, binwidth = NULL) {
  label <- rlang::englue("Histogram of {{ var }}")

  data |>
    ggplot2::ggplot(ggplot2::aes(x = {{ var }})) +
    ggplot2::geom_histogram(binwidth = binwidth) +
    ggplot2::labs(title = label)
}
```

## Pitfalls
- Forgetting `{{ }}` or using data masking where tidy-selection is required, and vice versa.
- Returning inconsistent types across branches or retaining groups unintentionally.
- Loading packages inside reusable functions or hardcoding adjustable constants.
- Giving helpers overly general names that hide domain assumptions.

## Verification
- Test a minimal example and an edge case; check returned type and size.
- For tidy-evaluation errors, use `rlang::last_trace()`; for grouped input, inspect `dplyr::group_vars(result)`.
- Run existing tests or `Rscript -e "source('R/helpers.R'); print(rescale01(c(1, 2, NA)))"`.
