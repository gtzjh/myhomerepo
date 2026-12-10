---
name: writing-plan
description: Use when you have a spec or requirements for a multi-step task, before touching code
disable-model-invocation: true
---

# Writing Plans

## Overview

Write implementation plans for an engineer who has not seen this codebase or this spec. Assume they write idiomatic code in the project's language once they know the exact interface and the exact test, and that they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what you decided: which files, which names and signatures, which values from the spec, which tests prove each task. Document those. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD.

Do not include commit steps in plans or create commits as part of this workflow.

**Announce at start in the user's language.** In Chinese, say "我会用 PLAN 技能编写实施计划。" In English, say "I'm using the PLAN skill to create the implementation plan."

**Save plans to:** `.tmp/YYYYMMDD-HHMMSS-<task-name>/plan.md` relative to the project root.
- Follow the user's requested location or the project's applicable location rules when specified.

## Scope Check

If the spec covers multiple independent subsystems, it should have been broken into sub-project specs during brainstorming. If it wasn't, suggest breaking this into separate plans — one per subsystem. Each plan should produce working, testable software on its own.

## File Structure

Before defining tasks, list every file that will be created, modified, or deleted, using exact paths relative to the project root. For each file, state the planned change and its purpose; for deletions, state why the file is no longer needed. Include test, configuration, and documentation files. Explicitly write "None" for any change category that does not apply. This is where decomposition decisions get locked in.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- You reason best about code you can hold in context at once, and your edits are more reliable when files are focused. Prefer smaller, focused files over large ones that do too much.
- Files that change together should live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If the codebase uses large files, don't unilaterally restructure - but if a file you're modifying has grown unwieldy, including a split in the plan is reasonable.

This structure informs the task decomposition. Each task should produce self-contained changes that make sense independently.

## Acceptance Design

Define acceptance items before writing the task steps. Each item must identify:

- The requirement or observable behavior it verifies, with a stable ID such as `A1`.
- The input, fixture, or scenario used to check it.
- The verification method: an exact command and working directory, or concrete manual inspection steps.
- The expected result and explicit pass/fail criteria, including any required values or tolerances.
- The task responsible for satisfying it.

Cover the main behavior and relevant boundary, failure, and regression cases implied by the requirements. Choose checks proportional to the change: use automated tests where they provide meaningful evidence, and document inspection or other direct checks where appropriate. Do not treat a formatting check or a successful process exit as proof of functional correctness. Avoid vague items such as "tests pass" or "works correctly" without identifying what is checked and what result is required.

## Task Right-Sizing

A task is the smallest unit that carries its own test cycle and is worth a
fresh reviewer's gate. When drawing task boundaries: fold setup,
configuration, scaffolding, and documentation steps into the task whose
deliverable needs them; split only where a reviewer could meaningfully
reject one task while approving its neighbor. Each task ends with an
independently testable deliverable.

## Step Granularity

**Each step is one action with a checkable result:**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step

## Plan Document Header

**Every plan MUST start with this header:**

```markdown
# [Feature Name] Implementation Plan

> Execute the plan task by task. The coordinating agent tracks progress and
> reviews acceptance evidence. Subagents must implement the tasks and run the
> acceptance checks. Track each step with a checkbox (`- [ ]`).

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

**Spec:** [path to the spec/design doc this plan implements — the plan
argues from the spec, so the spec travels with it; executors read both]

## File Changes

[List every affected file. Use paths relative to the project root and mark
any unused change category as "None".]

| Action | File | Planned change and purpose |
| --- | --- | --- |
| Create | `exact/path/to/new-file` | [What this adds and why] |
| Modify | `exact/path/to/existing-file` | [What changes and why] |
| Delete | `exact/path/to/obsolete-file` | [Why it is no longer needed] |

## Acceptance Design

| ID | Requirement / behavior | Input / scenario | Method / command and working directory | Expected result / pass criteria | Owning task |
| --- | --- | --- | --- | --- | --- |
| A1 | [Observable requirement] | [Concrete input or fixture] | [Exact command or inspection steps] | [Required result, values, or tolerances] | Task 1 |

## Global Constraints

[The spec's project-wide requirements — version floors, dependency limits,
naming and copy rules, platform requirements — one line each, with exact
values copied verbatim from the spec. Every task's requirements implicitly
include this section.]

## Review Focus

[The five input classes or failure modes the spec implies but no task's
tests exercise that are most likely to bite a person using this software
— one line each, naming the input or condition and the behavior a
reasonable person would expect, most likely first. The spec is a vision
document: it says what the software must do, not everything it will
meet, and its silence on an input is not permission for that input to
break the program. Write the list here, once, with the spec in front of
you. Then, for each line, add the test that pins it to the task that
owns the code, in that task's own step style.]

---
```

## Task Structure

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py` — [Purpose]; `tests/exact/path/to/test.py` — [Behavior covered]
- Modify: `exact/path/to/existing.py` — [Change and purpose; relevant symbol or lines]
- Delete: `exact/path/to/obsolete.py` — [Reason for removal]

[Use "None" for any unused category. Classify test files as Create,
Modify, or Delete too; keep this list consistent with File Changes.]

**Acceptance:**
- [Acceptance IDs owned by this task, such as A1 and A2. The verification
  steps below must cover their scenarios, methods, and pass criteria.]

**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

- [ ] **Step 3: Implement `function(input: InputType) -> ResultType` in `exact/path/to/file.py`**

One line on the approach when the signature and the test leave a choice
(which library call, which data structure); a code block only for an
algorithm they do not determine.

- [ ] **Step 4: Verify the task's acceptance items**

Working directory: project root
Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS; assertions verify [the exact behavior and values required by A1].
[Add any additional commands or inspection steps needed to cover this
task's remaining acceptance items, with expected results for each.]
````

## What a Step Contains

A step is done when the implementer can write exactly one reasonable thing
from it. That is the whole requirement: unambiguous, not complete. Each kind
of step carries what makes it unambiguous and nothing more:

- **A test step:** the test's name and its assertions, as code, with the
  spec's exact values in them.
- **A code step:** the exact signature (name, parameters, return type), the
  file it lives in, and the specific values the spec pins. The implementer
  writes the body. A body appears only for an algorithm the signature and
  tests do not determine, or for exact copy the spec fixes.
- **A verification step:** the command to run and the output that means it
  passed.
- **A reference to another task:** that task's Interfaces block says what
  to use; the plan does not repeat that task's code.

A plan is the set of decisions the implementer cannot make alone. A plan
longer than the code it describes has written the code instead. Lines that
decide nothing ("TBD", "handle edge cases", "add appropriate validation",
"write tests for the above", a type or function no task defines) are the
opposite failure, and the self-review catches both.

## Self-Review

After writing the complete plan, look at the spec with fresh eyes and check the plan against it. This is a checklist you run yourself — not a subagent dispatch.

**1. Spec coverage:** Skim each section/requirement in the spec. Can you point to a task that implements it? List any gaps.

**2. Step scan:** Every step must let the implementer write exactly one reasonable thing, and no step may carry more than that: a line that decides nothing is a gap, a function body the signature and tests already determine is a transcript. Fix both.

**3. Type consistency:** Do the types, method signatures, and property names you used in later tasks match what you defined in earlier tasks? A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

**4. Review Focus:** For each input class or failure mode the spec implies, is there a task whose tests exercise it? The five uncovered ones most likely to bite a person go in the Review Focus section, and each line there gets its test added to the owning task. An empty section means you checked and found none, not that you skipped the check.

**5. Proportion:** Compare the plan's length to the spec's. A plan several times longer than the spec it implements is a transcript of the program, not a plan. If code blocks are most of the document, replace bodies with signatures, test names and assertions, and check that each step is still unambiguous.

**6. File coverage:** Does File Changes list every file created, modified, or deleted, including tests, configuration, and documentation? Do task-level file lists agree with it, with exact relative paths, purposes, and "None" for unused categories?

**7. Acceptance coverage:** Does every required outcome have an acceptance item with a concrete scenario, verification method, and pass criteria? Does each item map to a task with the corresponding verification steps? Ensure checks verify the intended behavior, not merely the implementation's structure.

If you find issues, fix them inline. No need to re-review — just fix and move on. If you find a spec requirement with no task, add the task.

## Execution Handoff

After saving and self-reviewing the completed plan as a Markdown file,
link the actual saved document, briefly summarize the file changes and
acceptance design, and offer the user both options below.

In both options, the coordinating agent organizes the task order, tracks
progress, and reviews and summarizes acceptance evidence. Subagents must
perform all implementation work and run the acceptance checks. Start each task
only after a subagent has been assigned to it.

1. **Hand off to another agent:** Provide a copyable prompt for the user to
   give another agent. Include the actual project root and exact plan path
   relative to that root. State in the prompt that the receiving agent
   coordinates execution and must assign the implementation work and
   acceptance checks to subagents.
2. **Execute here:** Ask whether the user wants to execute the plan directly.
   If selected, the same agent that wrote the plan coordinates execution.
   The user assigns the subagents that will implement the tasks and run the
   acceptance checks.

Wait for the user's choice before starting implementation.
