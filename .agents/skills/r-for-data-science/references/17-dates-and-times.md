# Dates and Times

Source: https://r4ds.hadley.nz/datetimes.html
License: CC BY-NC-ND 3.0 US

## Scope
Use this guide to parse, construct, transform, compare, and summarize dates and date-times, including components, intervals, time zones, DST, HHMM fields, and overnight events.

## Agent Checklist
- Use the simplest type that fits: Date for calendar days, date-time for instants, and hms for time-of-day.
- Parse during import with `col_date()` or `col_datetime()` when possible; specify ambiguous formats, locales, and time zones.
- Build date-times from components with `make_date()` or `make_datetime()`.
- Use component accessors and rounding helpers for time buckets.
- Choose durations, periods, or intervals deliberately; test timezone handling around DST transitions.

## Decision Rules
- Use `ymd()`/`mdy()`/`dmy()` for dates and corresponding helpers for date-times after identifying component order.
- Use `as_date()`/`as_datetime()` for existing objects or Unix offsets; use accessors for components and `floor_date()`/`round_date()`/`ceiling_date()` for buckets.
- Use durations (`ddays(1)`) for exact seconds; use periods (`days(1)`) for calendar/human time.
- Use intervals (`start %--% end`) when measuring elapsed human units depends on the actual dates.
- Use `with_tz()` to change display timezone without changing the instant; use `force_tz()` to relabel a wrongly assigned timezone.

## Core Patterns
```r
library(dplyr)
library(lubridate)

df |>
  mutate(
    date = ymd(date_text),
    timestamp = ymd_hms(timestamp_text, tz = "UTC"),
    made_at = make_datetime(year, month, day, hour, minute, tz = "UTC"),
    week = floor_date(timestamp, "week"),
    weekday = wday(timestamp, label = TRUE),
    hour = hour(timestamp)
  )

make_datetime_hhmm <- function(year, month, day, hhmm, tz = "UTC") {
  if (!is.numeric(hhmm)) {
    stop("`hhmm` must be numeric.", call. = FALSE)
  }
  invalid <- !is.na(hhmm) & (
    !is.finite(hhmm) |
      hhmm != floor(hhmm) |
      hhmm < 0 | hhmm > 2359 |
      hhmm %% 100 > 59
  )
  if (any(invalid)) {
    stop("`hhmm` must be a whole number from 0000 to 2359 with minutes from 00 to 59.", call. = FALSE)
  }
  hhmm[is.na(hhmm)] <- NA_real_
  make_datetime(year, month, day, hhmm %/% 100, hhmm %% 100, tz = tz)
}

df |>
  mutate(
    overnight = arrival < departure,
    arrival = arrival + days(overnight),
    elapsed_seconds = as.duration(arrival - departure)
  )

start <- ymd("2024-01-01")
end <- ymd("2025-01-01")
(start %--% end) / days(1)

timestamp_local <- with_tz(timestamp_utc, "America/New_York")
timestamp_fixed <- force_tz(timestamp_wrong_label, "America/New_York")
```

## Pitfalls
- Ambiguous dates such as `01/02/15` require an explicit format or parsing helper.
- Month names require the correct locale; date-time bin widths are seconds and Date widths are days.
- Adding `ddays(1)` across DST adds exactly 86400 seconds and may change clock time.
- Adding `days(1)` preserves calendar time but may not be exact seconds.
- Arrival times built with the departure date can precede departures for overnight events.
- Timezone abbreviations like EST are ambiguous; prefer IANA names such as `America/New_York`.
- Combining date-times can print all values in the first element's timezone.

## Verification
- Check types and failed parses with `glimpse()` and `sum(is.na(parsed) & !is.na(raw))`.
- Inspect range/timezone and test ambiguous inputs and elapsed times around midnight, leap days, and DST.
- Validate timezone names with `Sys.timezone()` and `OlsonNames()`.
