---
name: nature-writing
description: Draft or restructure scientific manuscript arguments, sections, and initial-submission materials from author-provided evidence. Use for 论文写作、章节起草、论证重构、正文压缩、首次投稿材料. Use nature-polishing for language-only edits to existing prose. Post-decision correspondence belongs to the applicable reviewer-response workflow.
disable-model-invocation: true
---

# Scientific manuscript writing

## Select guidance

1. Read [manifest.yaml](manifest.yaml) and its `always_load` files. The manifest
   defines task axes, defaults, file mappings, and reference triggers.
2. Infer the axis values from the request using the manifest's `detect` hints.
   State the selection briefly before drafting. Resolve material uncertainty
   under [workflow.md](static/core/workflow.md#3b-scoped-alignment-check).
3. Load the mapped fragments and references whose conditions apply. Skip the
   section axis for submission materials or an argument paragraph with no
   section context. Read deeper section guides only when the fragment is
   insufficient or the user requests the corresponding detail or examples.

For follow-ups, reuse established choices and loaded guidance. Load additional
files when the scope changes.

## Draft and check

For manuscripts, follow [workflow.md](static/core/workflow.md) at the requested
scale. Use the core evidence rules, then paper-type and section guidance,
task-specific requirements, journal constraints, and language conventions.
Follow applicable project writing rules and the user's established scope and
authorization.

For initial-submission materials, use the task fragment and
[submission-package.md](references/submission-package.md). Build its deliverable
matrix and readiness audit instead of a manuscript paragraph plan.

Return the requested material and applicable notes using
[output-format.md](static/core/output-format.md).

The shared Nature writing guides contain patterns derived from published
papers, initially NMI papers. They are writing guidance, not official policy.
The target journal's current instructions govern exact submission requirements.

## Task boundaries

- This skill prepares manuscript prose and initial-submission materials.
- Use the applicable reviewer-response workflow for revision letters,
  rebuttals, appeals, and other post-decision correspondence.
- Use a figure workflow for graphical abstracts and TOC graphics, and a review
  workflow for simulated peer review.
