# Regular Expressions

Source: https://r4ds.hadley.nz/regexps.html
License: CC BY-NC-ND 3.0 US

## Scope
Match, extract, replace, and validate text patterns with explicit regex syntax, escaping, boundaries, and matching mode.

## Agent Checklist
- Start with the smallest pattern and test it against representative positive and negative values.
- Decide whether matching is regex, literal (`fixed()`), or locale-aware (`coll()`).
- Escape metacharacters that must be literal and anchor patterns when partial matches are wrong.
- Capture groups only for extraction or backreferences; prefer several clear predicates over one opaque pattern.
- Use non-capturing groups when grouping is needed only for precedence.

## Decision Rules
- Use `str_detect()` for logical matches, `str_count()` for non-overlapping counts, and `str_extract()` for one matched substring.
- Use `str_replace()` for the first match, `str_replace_all()` for all matches, and `str_remove*()` as replace-with-empty shortcuts.
- Use `separate_wider_regex()` for a structured string column.
- Use `regex()` flags such as `ignore_case`, `multiline`, `dotall`, or `comments` only when their behavior is required.
- Build alternations from literal data with `str_escape()` before joining values with `|`.

## Core Patterns
```r
library(dplyr)
library(stringr)
library(tidyr)

df |>
  filter(str_detect(text, "\\b(error|failed)\\b")) |>
  mutate(
    n_digits = str_count(text, "\\d"),
    cleaned = str_replace_all(text, "\\s+", " ")
  )

df |>
  separate_wider_regex(
    code,
    patterns = c(prefix = "[A-Z]+", "-", number = "\\d+", suffix = "[a-z]?")
  )

choices <- c("red", "green", "blue")
pattern <- str_c("\\b(", str_flatten(str_escape(choices), "|"), ")\\b")

phone <- regex(
  r"(
    \(? (\d{3}) \)? [- ]?
    (\d{3}) [- ]? (\d{4})
  )",
  comments = TRUE
)
```

## Pitfalls
- R strings and regex both interpret backslashes: write `"\\d"` for regex `\d`.
- `.` needs escaping for a literal dot, and `^a|b$` is not the same as `^(a|b)$`.
- Patterns made from data need `str_escape()` unless regex syntax is intended.
- Regex matches do not overlap, and a leading `^` has different meaning inside a character class than outside it.

## Verification
- Use `str_view(sample_values, pattern)` and positive/negative `str_detect()` expectations before running at scale.
- For extraction or replacement, inspect failed-match debug rows and small before/after samples.
- Check mixed-case input when case sensitivity matters, and keep regex-engine differences in mind if moving a pattern to base R.
