# Strings

Source: https://r4ds.hadley.nz/strings.html
License: CC BY-NC-ND 3.0 US

## Scope
Create, clean, compare, combine, and separate ordinary character data with intentional missingness, encoding, and locale behavior.

## Agent Checklist
- Prefer vectorized `stringr::str_*` functions in tidyverse pipelines.
- Use `str_c()` for concatenation and `str_glue()` for readable interpolation; handle missing inputs deliberately.
- Inspect actual contents with `str_view()` or `writeLines()` when whitespace or escapes matter.
- Set encoding and locale explicitly for non-simple English UTF-8 text.
- Use tidyr separation helpers when one string column represents several variables, rather than extracting pieces by position ad hoc.

## Decision Rules
- Use ordinary quotes for ordinary strings and raw strings such as `r"(text\\with\\slashes)"` when many escapes obscure the text.
- Use `str_flatten()` to collapse a vector to one string.
- Use `separate_longer_delim()` when components become rows, and `separate_wider_delim()` or `separate_wider_position()` for fixed components that become columns.
- Set `too_few = "debug"` or `too_many = "debug"` before choosing how to repair malformed separated values.
- Use locale-aware comparison when Unicode-equivalent text or sorting matters.
- Use `str_length()` and `str_sub()` for character counts and safe first/last-character extraction.

## Core Patterns
```r
library(dplyr)
library(stringr)
library(tidyr)

df |>
  mutate(
    name_clean = str_squish(name),
    greeting = str_c("Hi ", coalesce(name_clean, "there"), "!"),
    label = str_glue("{id}: {name_clean}")
  )

df |>
  separate_wider_delim(
    code, delim = "-", names = c("prefix", "number", "suffix"),
    too_few = "debug", too_many = "debug"
  )

df |>
  separate_longer_delim(tags, delim = ",")

df |>
  mutate(n_chars = str_length(text), first_char = str_sub(text, 1, 1))
```

## Pitfalls
- Printed strings show escapes, not always their literal display text; inspect the value before changing it.
- `str_glue()` can render missing values as `"NA"`, and fixed-width separation needs malformed rows handled explicitly.
- Locale affects case and sort order; visually identical accented text can use different Unicode representations.
- `str_sub()` returns the available substring for short strings rather than failing, so an empty or short value can pass silently.

## Verification
- Use `str_view()` or `writeLines()` for spaces, tabs, newlines, and escapes.
- Count delimiter pieces before separation and inspect the generated `_ok`, `_pieces`, and `_remainder` debug columns.
- For uncertain imports, use `readr::guess_encoding()` and test candidate `locale(encoding = ...)` values.
