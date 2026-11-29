---
name: r-for-data-science
description: "Use when writing or modifying R code in scripts, R Markdown, Quarto, or packages. Do not use for review-only, planning-only, explanation-only, or execution-only tasks."
---

# R For Data Science

Use local R defaults and targeted R for Data Science (2e) references.

Load this skill when R code implementation starts. Apply its rules to the
implementation and its validation.

## Working Rules

Follow user instructions, then repository-local `AGENTS.md`, conventions, and
tooling. Preserve behavior and make the smallest complete fix. For scripts,
Rmd, Quarto, packages, and debugging, inspect relevant source and tests first;
read R4DS only for the topic at hand.

- Flag pipe changes for projects supporting R older than 4.1.
- Use concise descriptive names, focused functions, and
  tidyverse manipulation when it suits the task.
- Keep configurable values in parameters, module constants, or existing config.
  Do not add or rely on a CLI without a user request.
- Follow repo dependency style. Use `library(pkg)` once at module scope for
  declared dependencies and `pkg::fun()` for other package calls. Never use
  `require()` or load packages in functions.
- Use repo tools, docs, examples, tests, or `NEWS.md` only when their practice
  or the request calls for them.
- Inspect third-party source only when code, tests, and public docs cannot
  explain behavior or resolve a version discrepancy; identify version and need.

## Reference Routing

Choose one primary reference per specific topic. Add a secondary only for
cross-topic work; this is a default, not a cap. Start with relevant **Decision
Rules** and critical **Pitfalls**, then examples or checks. Use headings, not
fixed lines; read a short file when several sections apply.

- Chart/mapping: `01-data-visualization.md`; layers/grouping/stats/facets:
  `09-layers.md`; labels/themes/layout/export: `11-communication.md`.
- Exploration, variation, covariation, and outliers:
  `10-exploratory-data-analysis.md`; add `18-missing-values.md` for missingness.
- dplyr/grouping/summaries: `03-data-transformation.md`; tidy data/pivots/list
  columns: `05-data-tidying.md`; nested/hierarchical data: `23-hierarchical-data.md`.
- Text import: `07-data-import.md`; spreadsheets: `20-spreadsheets.md`;
  databases: `21-databases.md`; Arrow: `22-arrow.md`.
- Types: logical `12-logical-vectors.md`, numbers `13-numbers.md`, strings
  `14-strings.md`, regex `15-regular-expressions.md`, factors `16-factors.md`,
  dates `17-dates-and-times.md`, missing values `18-missing-values.md`, joins
  `19-joins.md`.
- Functions: `25-functions.md`; iteration/map: `26-iteration.md`; base R:
  `27-a-field-guide-to-base-r.md`; projects and reproducibility:
  `06-workflow-scripts-and-projects.md`.

## Verification And Reporting

After creating or modifying any `.R` file, run the `air` formatting check
and lint with both `jarl` and `lintr` on every `.R` file changed by the task
before other validation. Run all three checks even if one fails. If any
check fails, fix the reported issues and rerun all three checks on the
updated files. Repeat until all three pass in the same round.

Use focused existing checks: a relevant script, targeted test, or package check.
Use `R CMD check` only when repository practice or the task warrants it; do not
run unrelated examples. If validation is impractical, say why.

When references inform work, report their contribution, validation command and
result, and residual risk or unverified assumptions.
