# Communication

Source: https://r4ds.hadley.nz/communication.html
License: CC BY-NC-ND 3.0 US

## Scope
Turn an analytical graphic into a readable deliverable through labels, scales, annotation, layout, visual hierarchy, and deliberate export.

## Agent Checklist
- State the main finding in the title, not just the chart type.
- Replace raw variable names with readable labels and units.
- Add relevant source, date, filter, or caveat captions.
- Directly label important groups or points when this is clearer than a legend.
- Give axes and guides meaningful breaks, labels, and units.
- Choose accessible color scales; use `viridis` or colorblind-safe palettes when in doubt.
- Use `coord_cartesian()` for zooming that should not alter statistical layers.
- Apply a restrained theme and verify readability at final output size.
- Use patchwork or facets for multi-plot layouts with aligned scales and guides.
- Export with explicit size, dpi, and file type suited to the destination.

## Decision Rules
- Use `labs()` for title, subtitle, caption, axis names, and legend titles.
- Use `geom_text()` or `geom_label()` for data-driven labels; use ggrepel when they overlap.
- Use `annotate()` for one-off marks not stored as data rows.
- Use `geom_hline()`, `geom_vline()`, `geom_rect()`, or `geom_segment()` for references and callouts.
- Use `scale_*_continuous(breaks = ..., labels = ...)` for axis readability and number formatting.
- Use `scale_*_manual()` when stable categories need specific colors or shapes.
- Use `scale_color_viridis_*()` or `scale_fill_viridis_*()` for accessible continuous, discrete, or binned palettes.
- Use limits to standardize scales; use `coord_cartesian()` to zoom without dropping data.
- Prefer `theme_minimal()`, `theme_bw()`, or project themes, customizing only needed elements.
- Use patchwork `+`, `|`, `/`, `plot_layout()`, and `plot_annotation()` for composite figures.

## Core Patterns
```r
library(ggplot2)
library(scales)

# Labels, source, and visual hierarchy
p <- ggplot(data, aes(x = x_var, y = y_var, color = group_var)) +
  geom_point(alpha = 0.6) +
  geom_smooth(se = FALSE) +
  labs(
    title = "Main finding in plain language",
    subtitle = "Short qualifier or comparison context",
    x = "X variable (units)",
    y = "Y variable (units)",
    color = "Group",
    caption = "Source: data source."
  ) +
  theme_minimal()

# Direct labels from a prepared dataset
label_data <- data |>
  dplyr::group_by(group_var) |>
  dplyr::slice_max(x_var, n = 1, with_ties = FALSE) |>
  dplyr::ungroup()

p +
  ggrepel::geom_label_repel(
    data = label_data,
    aes(label = group_var),
    show.legend = FALSE
  ) +
  theme(legend.position = "none")

# Axis and legend formatting
ggplot(data, aes(x = amount, y = category, fill = group_var)) +
  geom_col(position = "fill") +
  scale_x_continuous(labels = label_percent()) +
  scale_fill_viridis_d(option = "D") +
  labs(x = "Share", y = NULL, fill = "Group")

# Zoom without changing statistical layers
ggplot(data, aes(x = x_var, y = y_var)) +
  geom_point() +
  geom_smooth() +
  coord_cartesian(xlim = c(x_min, x_max), ylim = c(y_min, y_max))

# Patchwork layout
p1 <- ggplot(data, aes(x = x_var, y = y_var)) + geom_point()
p2 <- ggplot(data, aes(x = group_var, y = y_var)) + geom_boxplot()

(p1 | p2) +
  patchwork::plot_annotation(title = "Shared figure title") &
  theme(legend.position = "bottom")

ggsave("figure.png", plot = p, width = 7, height = 5, units = "in", dpi = 300)
```

## Pitfalls
- Using a title that only restates the axes instead of the takeaway.
- Leaving cryptic column names, missing units, or unlabeled guides.
- Allowing annotation text to cover data or run outside the panel.
- Filtering or using scale limits for visual zoom; this can change smoothers and summaries.
- Using palette choices that fail in grayscale or for color vision deficiencies.
- Letting legends dominate when direct labels or collected guides are clearer.
- Combining plots with incompatible scales without warning the reader.
- Exporting a plot that looks acceptable in the RStudio viewer but is unreadable at report size.

## Verification
- Render at the exact target size and inspect every axis, guide, and annotation without the code.
- Confirm the title, subtitle, and caption do not overclaim; zooming did not change statistics.
- Check important colors in grayscale or a color-vision simulation.
- Ensure patchwork panels and guides align without clipping; confirm `ggsave()` dimensions.
