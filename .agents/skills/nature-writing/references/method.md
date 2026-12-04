# Method writing guide

## Contents

- [Pre-writing questions](#pre-writing-questions)
- [Drafting order](#drafting-order)
- [Module content](#module-content)
- [Clarity check](#clarity-check)
- [Section skeleton](#section-skeleton)
- [Overview](#overview)
- [Implementation details](#implementation-details)

## Pre-writing questions

List the modules in the method. For each module, record how it runs, why it is
needed, and why it works. Use a table or mind map if it helps organize the answers.

## Drafting order

1. Sketch the technical pipeline.
2. Use the sketch to organize the subsections.
3. Identify each module's motivation, design, and technical advantages.
4. Draft the design first, then add motivation and advantages.

In the finished subsection, present the motivation before the design, followed
by the supported advantages.

## Module content

### Motivation

Explain the problem that makes the module necessary. Possible openings include:

- `A remaining challenge is ...`
- `Previous methods have difficulty in ...`

Examples: [Module motivation patterns](examples/method/module-motivation-patterns.md).

### Design

1. Define the representation, network, or data structure.
2. Describe the process in execution order, starting with the input and ending
   with the output.
3. Explain how the output is used or interpreted.

Possible sentence forms:

- `We represent ... with ...`
- `Given [input], we first ... then ... finally ...`
- `This produces [output], which is used for ...`

Example: [Instant-NGP module design](examples/method/module-design-instant-ngp.md).

### Technical advantages

Explain the advantage over alternatives and connect it to measurable behavior
where possible.

Example: [Motivation, design, and advantages together](examples/method/example-of-the-three-elements.md).

## Clarity check

- Can readers reconstruct the method's sequence from the subsection order?
- Does each paragraph develop one main point, with an opening that identifies it?
- Does each sentence explain a necessary part of the method and connect to the
  preceding sentence?
- Are terms consistent throughout the section?

## Section skeleton

```latex
\section{Method}
% Overview
% Section 3.1
% Section 3.2
% Section 3.3
```

Example: [Section skeleton](examples/method/section-skeleton.md).

## Overview

1. Describe the task setting in one or two sentences.
2. State the core contribution in one or two sentences.
3. If the pipeline or framework is novel, refer to its overview figure.
4. State what each following subsection covers.

Example: [Overview template](examples/method/overview-template.md).

## Implementation details

Place hyperparameters, such as layer count and feature dimensions, coordinate
transforms, normalization, and other details needed to understand or reproduce
the method near the end of Methods or in a dedicated subsection.

For planning examples, annotated figure text, and common problems, use the
[method examples index](examples/method-examples.md).
