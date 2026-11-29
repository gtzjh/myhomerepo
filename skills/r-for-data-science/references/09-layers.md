# Layers

Source: https://r4ds.hadley.nz/layers.html
License: CC BY-NC-ND 3.0 US

## Scope
Construct ggplot2 layers deliberately, including geoms, stats, grouping, positions, facets, and coordinate systems.

## Agent Checklist
- Identify the data, mappings, geom, stat, position, coordinate system, and facets.
- Keep shared mappings in `ggplot()` and layer-specific mappings/data inside each geom.
- Place background and reference layers before primary data.
- Decide whether each layer shows raw values, a summary, a distribution, or a relationship.
- Specify grouping when a line or summary should split by category.
- Choose a position adjustment intentionally for bars and overplotted points.
- Use facets when additional aesthetics would crowd the plot.
- Use coordinates for display geometry rather than filtering, unless filtering is intended.

## Decision Rules
- Use alpha, jitter, binning, or hex bins to reveal overplotted points.
- For `geom_smooth()`, choose `method`, `formula`, and `se` deliberately.
- `geom_bar()` counts rows; use `geom_col()` for precomputed y values.
- Use `after_stat()` for computed `count`, `prop`, or `density`.
- Use `facet_wrap(~var)` for one faceting variable and `facet_grid(rows ~ cols)` for two.
- Keep fixed facet scales for direct comparison; use `scales = "free"`, `"free_x"`, or `"free_y"` only when within-panel pattern visibility matters more.
- For bars, use default stacking for composition, `position = "fill"` for proportions, and `position = "dodge"` for side-by-side values.
- For maps use `coord_quickmap()` or `coord_sf()`; use `coord_fixed()` when x/y units need equal aspect.

## Core Patterns
```r
library(ggplot2)

# A local mapping prevents accidental grouping of the smoother.
ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point(aes(color = group_var), alpha = 0.6) +
  geom_smooth(method = "lm", se = FALSE)

# Highlight a subset in later layers.
highlight <- data |> dplyr::filter(flag)

ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point(alpha = 0.3) +
  geom_point(data = highlight, color = "red", size = 2) +
  geom_point(data = highlight, color = "red", shape = 1, size = 4)

# Facet a categorical split.
ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point() +
  facet_wrap(~group_var)

# Precomputed counts vs automatic counts.
data |>
  dplyr::count(category) |>
  ggplot(aes(x = category, y = n)) +
  geom_col()

ggplot(data, aes(x = category, y = after_stat(prop), group = 1)) +
  geom_bar()

# Position adjustments.
ggplot(data, aes(x = category_a, fill = category_b)) +
  geom_bar(position = "fill")

ggplot(data, aes(x = x_var, y = y_var)) +
  geom_jitter(width = 0.1, height = 0.1, alpha = 0.5)
```

## Pitfalls
- Putting all mappings in `ggplot()` and applying them to every layer.
- Expecting an unsupported aesthetic to affect a geom.
- Using `geom_bar()` with precomputed values when `geom_col()` is clearer.
- Comparing counts with stacked bars when unequal group totals require proportions.
- Using identity position for filled bars without transparency or outlines.
- Treating jittered positions as exact; jitter adds display noise.
- Freeing facet scales when the user needs direct cross-panel magnitude comparison.

## Verification
- Run `ggplot_build(plot)` to catch stat, mapping, and grouping warnings.
- Remove layers temporarily to isolate problems; inspect `layer_data(plot, i)` for computed variables.
- Confirm bar heights and positions represent the intended counts, proportions, or values.
- Inspect facets for empty panels, unreadable strips, or misleading free scales.
