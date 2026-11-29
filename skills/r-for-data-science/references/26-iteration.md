# Iteration

Source: https://r4ds.hadley.nz/iteration.html
License: CC BY-NC-ND 3.0 US

## Scope
Use for repeated transformations across columns, inputs, groups, or output paths, including robust batch reads and writes.

## Agent Checklist
- Identify what varies: columns, inputs, groups, or output paths.
- Use `across()` inside dplyr verbs; use `map()` for values and `walk()` for side effects.
- Confirm schemas before `purrr::list_rbind()` and preserve file identity before binding.
- Handle expected read failures with `purrr::possibly()` or `purrr::safely()`.

## Decision Rules
- Prefer vectorized R for elementwise vector operations.
- Use `dplyr::across()` for columns and `if_any()` or `if_all()` in `filter()`; pass a function name without `()` or use `\(x)`.
- Use `.names` to create rather than replace columns, and tidy-select helpers such as `where(is.numeric)` declaratively.
- Use `map()` plus `list_rbind()` for homogeneous files; inspect heterogeneous schemas first.
- Prefer simple diagnostic `map()` stages for messy inputs; use `walk()`, `walk2()`, or `pwalk()` for writes.

## Core Patterns
```r
# Transform many columns
data |>
  dplyr::mutate(
    dplyr::across(where(is.numeric), \(x) tidyr::replace_na(x, 0), .names = "{.col}_filled")
  )

# Summarize many columns with multiple functions
data |>
  dplyr::summarize(
    dplyr::across(
      where(is.numeric),
      list(mean = \(x) mean(x, na.rm = TRUE), n_miss = \(x) sum(is.na(x))),
      .names = "{.col}_{.fn}"
    ),
    .groups = "drop"
  )

# Filter rows based on many columns
data |>
  dplyr::filter(dplyr::if_any(where(is.character), \(x) x == ""))

# Read and bind many files with filename metadata
paths <- list.files("data/raw", pattern = "[.]csv$", full.names = TRUE)

combined <- paths |>
  purrr::set_names(basename) |>
  purrr::map(readr::read_csv, show_col_types = FALSE) |>
  purrr::list_rbind(names_to = "source_file")

# Capture failures without losing successes
reader <- purrr::safely(\(path) readr::read_csv(path, show_col_types = FALSE))

read_results <- paths |> purrr::set_names() |> purrr::map(reader)
data_ok <- read_results |> purrr::map("result") |> purrr::list_rbind(names_to = "source_path")
read_errors <- read_results |> purrr::map("error") |> purrr::compact()

# Save many outputs
by_group <- data |>
  dplyr::group_nest(group) |>
  dplyr::mutate(path = glue::glue("outputs/{group}.csv"))

purrr::walk2(by_group$data, by_group$path, readr::write_csv)
```

## Pitfalls
- Writing `across(cols, mean())` instead of passing `mean` or `\(x) mean(x)`.
- Forgetting `.names` and overwriting source columns in `mutate(across())`.
- Assuming grouping columns are included in `across()`; dplyr preserves them separately.
- Binding files before checking that column names and types match.
- Losing source-file information before combining records.
- Letting one bad file stop all imports when partial success is useful.
- Using `map()` for side effects and accidentally retaining large unused outputs.

## Verification
- Inspect path count, sample paths, and duplicate basenames before reads.
- Compare `names()` and `vctrs::vec_ptype_full()` across imports; compare combined rows with expected input rows.
- Inspect failure paths before ignoring errors; verify saved paths with `file.exists()` and review a sample output.
- Run a small subset before the full iteration.
