# Exploratory Data Analysis

Source: https://r4ds.hadley.nz/EDA.html
License: CC BY-NC-ND 3.0 US

## Scope
Use EDA to form and stress-test descriptive hypotheses about variation, covariation, data quality, outliers, and sensitivity before inferential claims.

## Agent Checklist
- Start with questions about variation, covariation, data quality, and expected ranges.
- Inspect structure, types, missingness, and key ranges.
- Visualize and summarize each important variable before interpreting relationships.
- Investigate unusual values in context: valid extremes, missing codes, or entry errors.
- Preserve raw data when cleaning; create derived cleaned variables or cleaned datasets.
- Repeat key findings with and without influential outliers.
- Treat EDA findings as hypotheses, not causal conclusions.

## Decision Rules
- Variation in categorical variables: use counts, proportions, and bar charts.
- Variation in continuous variables: use histograms, summaries, quantiles, and range checks.
- Missing values: count and map their pattern; ask whether it is informative.
- Unusual values: zoom with `coord_cartesian()` to inspect tails without dropping data.
- Continuous by categorical: use boxplots, violins, density/frequency polygons, or faceted histograms.
- Categorical by categorical: count combinations, then use `geom_count()`, tiles, stacked bars, or proportions.
- Continuous by continuous: use scatterplots; add alpha, jitter, `geom_bin2d()`, or `geom_hex()` for overplotting.
- Models or residuals can remove known relationships, but do not establish causation.

## Core Patterns
```r
library(dplyr)
library(ggplot2)

# First-pass structure and missingness
dplyr::glimpse(data)
summary(data)

data |>
  summarise(across(everything(), ~sum(is.na(.x))))

# Variation
data |>
  count(category, sort = TRUE)

ggplot(data, aes(x = category)) +
  geom_bar()

ggplot(data, aes(x = numeric_var)) +
  geom_histogram(binwidth = bin_width)

data |>
  summarise(
    n = n(),
    missing = sum(is.na(numeric_var)),
    min = if (any(!is.na(numeric_var))) min(numeric_var, na.rm = TRUE) else NA_real_,
    q25 = if (any(!is.na(numeric_var))) quantile(numeric_var, 0.25, na.rm = TRUE) else NA_real_,
    median = if (any(!is.na(numeric_var))) median(numeric_var, na.rm = TRUE) else NA_real_,
    mean = if (any(!is.na(numeric_var))) mean(numeric_var, na.rm = TRUE) else NA_real_,
    q75 = if (any(!is.na(numeric_var))) quantile(numeric_var, 0.75, na.rm = TRUE) else NA_real_,
    max = if (any(!is.na(numeric_var))) max(numeric_var, na.rm = TRUE) else NA_real_
  )

# Inspect and recode unusual values
ggplot(data, aes(x = numeric_var)) +
  geom_histogram(binwidth = bin_width) +
  coord_cartesian(ylim = c(0, 50))

data_clean <- data |>
  mutate(numeric_var = if_else(numeric_var < lower | numeric_var > upper, NA, numeric_var))

# Covariation
ggplot(data, aes(x = group, y = numeric_var)) +
  geom_boxplot()

data |>
  count(category_a, category_b) |>
  ggplot(aes(x = category_a, y = category_b, fill = n)) +
  geom_tile()

ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point(alpha = 0.2) +
  geom_smooth(se = FALSE)
```

## Pitfalls
- Starting with models before raw distributions and data quality.
- Removing inconvenient outliers.
- Dropping rows when one invalid field leaves other values useful.
- Using scale limits to zoom; prefer `coord_cartesian()` to preserve statistical data.
- Comparing raw counts across groups with very different denominators.
- Treating `NA` as random or ignorable; it can encode a process.
- Inferring causation from exploratory plots or correlations.
- Reporting one polished plot without testing alternate binwidths, groups, or transformations.

## Verification
- Confirm row counts before and after filtering; print missing and recoded counts.
- Inspect unusual records with identifiers and sorted values.
- Re-run key summaries with and without flagged outliers, and compare counts with proportions when denominators differ.
- Check removed-row warnings are expected; record exploratory decisions for reproducibility.
