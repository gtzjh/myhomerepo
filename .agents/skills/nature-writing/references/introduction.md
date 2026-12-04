# Introduction writing guide

## Contents

- [Plan from the contribution](#plan-from-the-contribution)
- [Part A: Task and application](#part-a-task-and-application)
- [Part B: Technical challenge](#part-b-technical-challenge)
- [Part C: Contribution and design](#part-c-contribution-and-design)
- [Quality check](#quality-check)

## Plan from the contribution

Before choosing a structure, identify:

1. The technical problem, why it remains unresolved, and the metrics that define
   the intended improvement.
2. The contribution, such as a new task, metric, technical problem, or method.
3. Why the approach addresses the problem and what evidence supports its
   advantage or insight.
4. Which prior methods explain the remaining challenge. For an existing task,
   identify the comparison that establishes the contribution's benefit.

Write the introduction in reader order: define the task and its applications,
explain the unresolved challenge through relevant prior work, then present the
contribution, its design rationale, and a brief account of supporting experiments.
Choose the variants below to fit the supplied material.

## Part A: Task and application

### Version 1: Define an unfamiliar task

Use when the task is unfamiliar to the target readers.

1. Define what output the task estimates or reconstructs from what input.
2. Explain the objective or scope if needed.
3. Give representative applications.

Possible opening: `The task estimates [output] from [input] for applications such
as [examples].`

Example: [Task before application](examples/introduction/version-1-task-then-application.md).

### Version 2: Start with the application

Use when readers already know the task. Explain its application value, then
state a relevant requirement, such as accuracy, efficiency, or robustness, if
that requirement motivates the work.

Possible opening: `[Task] is used in [applications], where [requirement] matters
because [reason].`

Example: [Application first](examples/introduction/version-2-application-first.md).

### Version 3: Define a new setting within a familiar task

1. Introduce the general task and its value.
2. Specify the setting studied here.
3. Define the setting's input, output, and scope.

Possible opening: `[General task] supports [applications]. Here we address
[specific setting], in which [input] is used to estimate [output].`

Example: [General task to specific setting](examples/introduction/version-3-general-to-specific-setting.md).

### Version 4: State the challenge in the opening

Use when the task is familiar and the technical challenge can be explained in
the first paragraph.

1. State the application value.
2. Explain how representative prior methods work.
3. Identify a failure case or unmet requirement and its technical cause.
4. In later paragraphs, explain what other methods resolve and what remains.

Possible sentences: `Given [input], previous methods [process]. They fail under
[condition] because [technical reason].`

This version introduces the challenge before the detailed prior-work comparison.
Versions 1 to 3 can establish it after readers understand the task and setting.

Example: [Challenge in the opening](examples/introduction/version-4-open-with-challenge.md).

## Part B: Technical challenge

Describe the challenge the method actually addresses. For existing tasks, explain
why relevant earlier and recent methods were developed and what they leave
unresolved. For a new task, define its challenges directly.

Use representative prior methods to establish the technical limitation. Avoid
building the novelty argument around an oversimplified alternative.

### Version 1: Existing task and methods

1. State the general challenge.
2. Summarize traditional methods and their limitations.
3. Explain the relevant recent approaches and the technical causes of their
   remaining limitations.
4. End with the specific challenge addressed by the present method.

Possible sentences: `Traditional methods [approach], but [limitation]. Recent
methods [change], yet [remaining limitation] because [technical reason].`

Example: [Existing task](examples/introduction/technical-challenge-version-1-existing-task.md).

### Version 2: Insight supported by traditional methods

Use when the contribution's insight has a precedent in traditional methods.

1. State the limitation of current methods.
2. Explain the earlier approach that contains the relevant insight.
3. Identify why that approach remains insufficient.
4. Explain the unresolved technical issue in current methods and how it
   motivates the present approach.

Possible sentences: `[Insight] has been explored in [earlier work]. That
approach [limitation], while current methods still [unresolved issue].`

Example: [Traditional insight and current limitations](examples/introduction/technical-challenge-version-2-existing-task-insight-backed-by-traditional.md).

### Version 3: New task without direct prior methods

1. State the goal.
2. Separate the independent challenges.
3. For each challenge, describe an observable limitation and its technical cause.
4. Explain which aspects the proposed approach addresses.

Use as many challenge points as the material supports. An enumeration can use
`First`, `Second`, and `Finally` when it makes the distinctions easier to follow.

Example: [New task](examples/introduction/technical-challenge-version-3-novel-task.md).

## Part C: Contribution and design

Choose the structure that matches the contribution. Explain the concrete design
and its supported benefits so readers can connect it to the preceding challenge.

### Version 1: One contribution with several advantages

1. Introduce the central framework or representation for the task.
2. Refer to a preview figure that explains the basic idea.
3. State the contribution in one sentence.
4. Explain the concrete design steps.
5. Describe the advantages relative to relevant alternatives.

Possible sentence forms:

- `We propose [framework or representation] for [task].`
- `Figure [number] illustrates [design].`
- `Specifically, [design steps].`
- `Compared with [alternative], [supported advantage].`

Example: [One contribution, several advantages](examples/introduction/pipeline-version-1-one-contribution-multi-advantages.md).

### Version 2: Two contributions addressing distinct problems

1. Introduce the framework and refer to its preview figure.
2. Explain the first contribution and its advantage.
3. Identify the problem that remains.
4. Explain how the second contribution addresses that problem.

Possible transition: `[First contribution] addresses [problem]. A remaining
challenge is [second problem], which motivates [second contribution].`

Example: [Two contributions](examples/introduction/pipeline-version-2-two-contributions.md).

### Version 3: A new module in an existing pipeline

1. Describe the existing pipeline.
2. Identify the new module.
3. State the observation that motivates its design.
4. Explain the module's mechanism.
5. Compare it with alternatives using supported advantages.

Possible sentences: `We observe [finding]. This motivates [module design],
which [mechanism]. Compared with [alternative], [supported advantage].`

Example: [New module](examples/introduction/pipeline-version-3-new-module-on-existing-pipeline.md).

### Version 4: An observation motivates the contribution

1. State the contribution.
2. Explain the observation that motivated it.
3. Describe the design.
4. Explain the technical advantage and measured gain.

Possible sentences: `We introduce [contribution]. The design follows the
observation that [finding]. It [mechanism], with [measured benefit].`

Example: [Observation-driven contribution](examples/introduction/pipeline-version-4-observation-driven.md).

### Avoid abstract novelty claims without a design

Explain the concrete design even when the method is simple. New names and
abstract insights alone do not explain what the method does or why it works.

Example to diagnose: [Abstract-only contribution](examples/introduction/pipeline-not-recommended-abstract-only.md).

## Quality check

- Does each paragraph develop one main point, with an opening that identifies it?
- Are the technical challenge, its cause, and the proposed solution explicit?
- Do the experiments support the introduction's claims?
- Are terms consistent throughout the section?

For additional examples, use the [introduction examples index](examples/introduction-examples.md).
