# `nature-writing` skill

[中文说明](README.md)

Draft and restructure scientific manuscripts and prepare initial-submission
materials from author-provided figures, results, research notes, or drafts.

## Tasks

- Draft titles, abstracts, introductions, methods, results, discussions,
  conclusions, or significance paragraphs.
- Organize claims around evidence and allocate results across the main text,
  captions, and supplementary information.
- Turn Chinese research notes into English manuscript prose.
- Prepare initial-submission materials and check completeness for the target
  journal and submission stage.

[manifest.yaml](manifest.yaml) selects section and journal guidance by task.
The shared Nature writing guides derive from published papers, initially NMI
papers. The target journal's current instructions govern submission requirements.

## Example requests

- "Write an English abstract from these figures and results."
- "Rebuild the logic of this introduction."
- "Turn these Chinese results into an English Results paragraph."
- "Prepare the initial-submission package from this manuscript."

## Inputs and outputs

Provide the target section, main claims and evidence, verified references,
claim boundaries, and any established length, language, or terminology requirements.

The default output is prose and material factual gaps. Outlines, claim-evidence
maps, and structural notes accompany substantial restructuring or a user request.
Results or full-manuscript restructuring also includes a compact allocation audit
and before/after word counts. Full audit tables are provided when needed.

Submission tasks return the requested materials, missing inputs, and readiness
status, using [LaTeX templates](templates/submission/) when requested. See the
[output rules](static/core/output-format.md) and
[submission guide](references/submission-package.md).

## Task boundaries

- Results, statistical significance, mechanisms, and references need evidence.
  Mark missing facts for completion.
- Use `nature-polishing` for language edits to existing prose.
- Use the corresponding workflow for literature search, figures, or simulated review.
- Use the applicable reviewer-response workflow for revision letters, rebuttals,
  and appeals.
