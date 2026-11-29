# Factors

Source: https://r4ds.hadley.nz/factors.html
License: CC BY-NC-ND 3.0 US

## Scope
Use this guide for categorical variables, their levels and display/reference order, collapsing or lumping categories, and ordered-factor behavior in plots, summaries, and models.

## Agent Checklist
- Identify the valid level set and whether the order has meaning.
- Check levels before and after recoding, reordering, collapsing, or lumping.
- Preserve meaningful ordinal order; do not reorder ordered categories by arbitrary statistics.
- Use forcats helpers, not manual integer manipulation.

## Decision Rules
- Use `factor(x, levels = ...)` when invalid values may become `NA`; use `forcats::fct()` when invalid values should error.
- Use `fct_reorder()` for axis order by a numeric summary and `fct_reorder2()` for line legends ordered by rightmost y-values.
- Use `fct_relevel()` for reference levels; use `fct_infreq()` or `fct_rev()` for display order.
- Use `fct_recode()` for renaming, `fct_collapse()` for grouped merges, and `fct_lump_*()` for rare categories.
- Use `ordered()` only when levels are ranked and that ranking should affect downstream methods.

## Core Patterns
```r
library(dplyr)
library(forcats)
library(ggplot2)

levels_expected <- c("low", "medium", "high")

df |>
  mutate(
    priority = fct(priority, levels = levels_expected),
    priority = fct_relevel(priority, "high"),
    group = fct_lump_n(group, n = 8, other_level = "Other")
  ) |>
  count(priority, group, .drop = FALSE)

summary_df <- df |>
  group_by(category) |>
  summarize(value = mean(value, na.rm = TRUE), n = n(), .groups = "drop") |>
  mutate(category = fct_reorder(category, value))

df |>
  mutate(
    party = fct_collapse(
      party,
      rep = c("Strong republican", "Not str republican"),
      dem = c("Not str democrat", "Strong democrat"),
      other = c("No answer", "Don't know", "Other party")
    )
  )
```

## Pitfalls
- `factor()` silently converts values not listed in `levels` to `NA`.
- Default levels may be alphabetical and locale-dependent; specify order explicitly.
- Reordering an intrinsically ordered factor by a statistic can destroy the intended meaning.
- Collapsing different categories can hide important differences; document merges.
- Lumping creates an "Other" category defined by thresholds and data subset.
- Empty levels may disappear from counts and plots unless `.drop = FALSE` or `drop = FALSE` is set.
- Ordered factors can change ggplot2 color scales and model contrasts.

## Verification
- Check levels/counts and introduced missing values after conversion.
- In plots, verify axis/legend order from built data or labels.
- For modeling, inspect `contrasts(x)` or convert to unordered if ordered contrasts are not intended.
