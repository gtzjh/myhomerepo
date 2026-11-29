# Data Visualization

Source: https://r4ds.hadley.nz/data-visualize.html
License: CC BY-NC-ND 3.0 US

## Scope
Choose a chart and establish clear, correct ggplot2 aesthetic mappings; see the other visualization guides for layers, EDA, and communication.

## Agent Checklist
- Inspect variable types before choosing a chart.
- Put data-driven aesthetics inside `aes()`; put fixed styling outside `aes()`.

## Decision Rules
- One categorical variable: use `geom_bar()`; reorder unordered levels when frequency order aids reading.
- One continuous variable: use `geom_histogram()` with an explicit `binwidth`; compare binwidths. Use `geom_density()` for a smooth summary.
- Continuous by categorical: start with `geom_boxplot()`, `geom_violin()`, density/frequency polygons, or faceted histograms depending on detail needed.
- Two categorical variables: use stacked bars for counts and `position = "fill"` for proportions.
- Two continuous variables: use `geom_point()`; add a meaningful trend summary only when needed.
- Three or more variables: prefer small multiples before piling on aesthetics.
- Use `shape` only for a few categories; its default palette is limited.

## Core Patterns
```r
library(ggplot2)

# Global x/y mapping; data-driven style belongs in aes().
ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point(aes(color = group_var, shape = group_var), na.rm = TRUE) +
  geom_smooth(method = "lm", se = FALSE, na.rm = TRUE)

# Distribution of a categorical variable.
ggplot(data, aes(x = forcats::fct_infreq(category_var))) +
  geom_bar() +
  labs(x = "Category", y = "Count")

# Distribution of a continuous variable.
ggplot(data, aes(x = numeric_var)) +
  geom_histogram(binwidth = bin_width, boundary = 0) +
  labs(x = "Numeric variable (units)", y = "Count")

# Categorical relationship as proportions.
ggplot(data, aes(x = category_a, fill = category_b)) +
  geom_bar(position = "fill") +
  labs(x = "Category A", y = "Proportion", fill = "Category B")

```

## Pitfalls
- Writing `aes(color = "blue")` when all points should be blue; use `geom_point(color = "blue")`.
- Mapping unordered categories to size or alpha, which implies an order.
- Letting global mappings split a smoother, line, or summary layer unintentionally.
- Ignoring warnings about removed rows; check missing values or limits.
- Using stacked counts when proportions are the actual comparison.
- Overloading one plot instead of using small multiples or simplifying.

## Verification
- Confirm `ggplot_build(plot)` succeeds without unexpected mapping or stat warnings.
- Inspect `dplyr::glimpse(data)` or `str(data)` and match variable types to the chart.
- Check removed rows, unknown aesthetics, and dropped shape values.
