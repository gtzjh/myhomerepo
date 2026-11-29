# Databases

Source: https://r4ds.hadley.nz/databases.html
License: CC BY-NC-ND 3.0 US

## Scope
Use DBI connections and dbplyr lazy queries to safely query databases and collect only reduced results.

## Agent Checklist
- Identify the DBMS, driver, credentials, schema/catalog, table names, and expected scale.
- Connect with `DBI::dbConnect()` and always close the connection explicitly or through function-scoped cleanup.
- List available tables or schemas before assuming names, then create lazy handles with `dplyr::tbl()`.
- Push filters, selects, summaries, and supported mutations to the database before `collect()`.
- Inspect non-trivial generated SQL with `show_query()` or `sql_render()`.
- Treat credentials and query parameters as sensitive; never paste untrusted values into SQL.

## Decision Rules
- Use DBI with a DBMS driver such as `RPostgres::Postgres()`, `RMariaDB::MariaDB()`, `RSQLite::SQLite()`, `duckdb::duckdb()`, `odbc::odbc()`, or a cloud connector.
- Use `tbl(con, "table")`, `tbl(con, dbplyr::in_schema("schema", "table"))`, or vetted `dbplyr::sql("SELECT ...")` as appropriate.
- Keep dbplyr operations lazy; call `collect()` only after reducing rows and columns, or `compute()` to materialize a useful intermediate result.
- Use `DBI::dbGetQuery()` for clear hand-written read-only SQL, and parameterized queries (`dbBind()` or backend equivalents) for user-provided values.
- Use `DBI::dbQuoteIdentifier()` when a dynamic table or column identifier is unavoidable.
- Make `na.rm = TRUE` explicit in summaries when SQL NULL dropping matters.
- Check driver documentation for transaction, temporary-table, time-zone, and identifier-quoting behavior before relying on database-specific features.

## Core Patterns
```r
library(DBI)
library(dplyr)
library(dbplyr)

summarise_sales <- function(db_path) {
  con <- DBI::dbConnect(duckdb::duckdb(), dbdir = db_path)
  on.exit(DBI::dbDisconnect(con, shutdown = TRUE), add = TRUE)

  DBI::dbListTables(con)
  sales_db <- tbl(con, "sales")

  query <- sales_db |>
    filter(order_date >= as.Date("2024-01-01")) |>
    select(order_id, customer_id, order_date, amount) |>
    group_by(customer_id) |>
    summarise(
      orders = n(),
      revenue = sum(amount, na.rm = TRUE),
      .groups = "drop"
    ) |>
    arrange(desc(revenue))

  query |> show_query()
  sql <- "SELECT COUNT(*) AS n FROM sales WHERE amount > ?"
  res <- DBI::dbSendQuery(con, sql)
  on.exit(DBI::dbClearResult(res), add = TRUE)
  DBI::dbBind(res, list(100))

  list(report = query |> collect(), count = DBI::dbFetch(res))
}
```

## Pitfalls
- Do not `collect()` an entire large table before filtering or selecting.
- Do not assume every R function has a SQL translation; inspect SQL and test small results.
- Database tables have no intrinsic row order; use `arrange()` when it matters.
- SQL `NULL` does not always match R `NA`, especially in aggregation.
- Do not use unqualified table names when schemas/catalogs matter, or leave connections open in scripts, tests, or notebooks.
- Do not assume local R semantics for dates, time zones, integer division, strings, or regular expressions across DBMS backends.
- Do not interpolate values or identifiers with string concatenation; bind values and use DBI identifier helpers when object names must be dynamic.

## Verification
- Confirm `DBI::dbIsValid(con)` and inspect available tables with `DBI::dbListTables(con)`.
- Inspect lazy sources with `tbl(con, ...)`, `glimpse()`, and a limited `head()` before long pipelines.
- Run `show_query()` for complex filters, summaries, mutations, and window functions; use `explain()` where supported for expensive queries.
- Collect a small result before the final reduced result, then validate aggregates, ranges, and key uniqueness independently.
- Exercise parameterized SQL with representative values and ensure each `dbSendQuery()` result is cleared before the function returns.
