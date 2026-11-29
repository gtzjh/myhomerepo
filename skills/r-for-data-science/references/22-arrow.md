# Arrow

Source: https://r4ds.hadley.nz/arrow.html
License: CC BY-NC-ND 3.0 US

## Scope
Use parquet and Arrow datasets for lazy, larger-than-memory analysis with deliberate partitioning and backend boundaries.

## Agent Checklist
- Identify whether data is one file, many files, or a partitioned directory.
- Prefer parquet for repeated analytical reads; use CSV for interchange or one-off ingestion.
- Use `open_dataset()` for lazy datasets and declare a schema when guessing is unreliable.
- Push supported filters, selections, summaries, and mutations before `collect()`.
- Partition `write_dataset()` output on frequent, low/moderate-cardinality filters; inspect resulting files.
- Move to DuckDB only when Arrow cannot express the needed operation, then collect only reduced results.

## Decision Rules
- Use `arrow::read_parquet()` for a single in-memory parquet file and `arrow::open_dataset()` for directories, partitions, many files, or larger-than-memory data.
- Use `open_dataset(path, format = "csv")` for lazy large CSV access, then convert reused data to parquet.
- Use `schema()` for ambiguous identifiers or misleading early rows.
- For partition replacement, use `write_dataset(..., existing_data_behavior = "delete_matching")`; full rebuilds need a fresh or validated-empty path.
- Partition directory fields such as `year=2024` support pruning only when filters use those fields; balance pruning gains against file-count and metadata overhead.
- Keep files in practical analytical sizes, avoiding both many tiny files and oversized files that constrain parallel work.
- Use `collect()` to materialize in R. For unsupported operations, change the expression, collect a reduced result, or use `arrow::to_duckdb()` as a concise dbplyr/SQL bridge.

## Core Patterns
```r
library(arrow)
library(dplyr)

csv_ds <- open_dataset(
  sources = "data/large.csv",
  format = "csv",
  schema = schema(
    id = string(), year = int32(), month = int32(), value = float64()
  )
)

result <- csv_ds |>
  filter(year >= 2024) |>
  group_by(year, month) |>
  summarise(total = sum(value, na.rm = TRUE), .groups = "drop") |>
  arrange(year, month) |>
  collect()

csv_ds |>
  write_dataset(
    path = "data/large_parquet",
    format = "parquet",
    partitioning = "year",
    existing_data_behavior = "delete_matching"
  )

pq_ds <- open_dataset("data/large_parquet")
duck_tbl <- arrow::to_duckdb(pq_ds) # continue with dbplyr/SQL if needed
```

## Pitfalls
- Do not use `read_csv()` for data that cannot comfortably fit in memory; use `open_dataset()`.
- Do not assume Arrow supports every R or tidyverse function; unsupported expressions require a different expression, reduced collection, or DuckDB.
- Do not `collect()` before filtering, selecting, or summarising large datasets.
- Do not partition by unique IDs or rarely filtered columns; this creates needless tiny files.
- Do not rely on schema inference when early rows are blank or misleading.
- Parquet is not human-readable, and partition values may be encoded in paths such as `year=2024/part-0.parquet`.
- Do not expect a local R function to run on a dataset merely because it works for a tibble; backend support and type behavior can differ.

## Verification
- Inspect the dataset schema, file count, and partition fields, then use `glimpse(ds)` or a small `head() |> collect()` for representative values.
- Compare row counts or key totals before and after CSV-to-parquet conversion.
- Inspect partition output with `list.files(path, recursive = TRUE)` and `file.size()`; time representative filtered queries when performance motivated partitioning.
- Collect final pipelines and validate dimensions, types, missing values, and ranges.
- When using DuckDB, compare a small Arrow result with the bridged result for the same query.
- Record the Arrow package version and schema when results must be reproduced across machines or languages.
