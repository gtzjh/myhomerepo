# Workflow: Scripts And Projects

Source: https://r4ds.hadley.nz/workflow-scripts.html
License: CC BY-NC-ND 3.0 US

## Scope
Organize R project scripts, paths, and generated artifacts so the work reruns cleanly from source inputs.

## Agent Checklist
- Treat scripts, Quarto files, and raw inputs as the source of truth, not the interactive workspace.
- Put constants near the top unless repo style differs.
- Use project-relative paths such as `data/raw/file.csv` and `outputs/fig-01.png`.
- Keep generated artifacts reproducible from checked-in code.
- Name scripts and outputs so ordering and purpose are clear, for example `01-load-data.R`.

## Decision Rules
- Prefer `here::here()` only when the repo already uses `here`; otherwise plain relative paths are enough inside an R project.
- Use forward slashes in paths across operating systems.
- Separate raw and derived data, figures, reports, and scripts as a project grows.
- Save figures and derived data from code, not manual IDE actions.

## Core Patterns
```r
# Script skeleton
library(readr)
library(dplyr)

input_path <- "data/raw/input.csv"
output_path <- "data/derived/clean.csv"

raw <- readr::read_csv(input_path)

clean <- raw |>
  dplyr::filter(!is.na(id))

dir.create(dirname(output_path), recursive = TRUE, showWarnings = FALSE)
readr::write_csv(clean, output_path)

# Project-relative figure output
figure_path <- "outputs/figures/fig-01-distribution.png"
dir.create(dirname(figure_path), recursive = TRUE, showWarnings = FALSE)

ggplot2::ggsave(
  filename = figure_path,
  plot = p,
  width = 6,
  height = 4
)

# Clean-session smoke check
# From the project root:
# Rscript scripts/01-load-data.R
```

## Pitfalls
- Relying on `.GlobalEnv` objects instead of code that recreates them.
- Using absolute paths with drive letters, home directories, or machine-specific folders.
- Using workspace `.RData` as the sole analysis record.
- Naming files `final`, `new`, `temp`, `code.R`, or names differing only by case.
- Mixing generated and raw data without clear directories.
- Assuming selected interactive chunks prove a script works.

## Verification
- In a fresh R session, run `Rscript path/to/script.R` from the project root.
- Check each input exists, outputs are project-relative, and generated files recreate from code.
- Search for absolute paths before finalizing.
