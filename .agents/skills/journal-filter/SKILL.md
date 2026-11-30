---
name: journal-filter
description: >
  Apply a strict, user-maintained journal allowlist to ARS literature
  retrieval. Use only when the user includes the literal activation token
  journal-filter or explicitly invokes $journal-filter. Never activate merely
  because the user invokes ARS or requests literature retrieval. Overlay the
  installed ARS deep-research literature stages in lit-review,
  three-way-scan, full, and systematic-review modes.
disable-model-invocation: true
---

# Journal Filter

Restrict ARS literature retrieval to the journals defined in
`references/journals.yaml`. Keep this skill independent of the ARS plugin so
plugin updates cannot overwrite the allowlist.

## Activation Boundary

Activate this skill only when the user's request contains the standalone
literal token `journal-filter` or explicitly invokes `$journal-filter`.

Do not activate this skill for:

- an ordinary ARS request;
- `ars-lit-review`, `ars-3w`, or `ars-full` by itself;
- a general literature-search or journal-search request without the activation
  token.

After activation, remove the activation token from the task text and process
the remaining request through the workflow below. If no research topic or
question remains, ask the user for one.

## Required Inputs

Obtain the research topic or research question from the user. Preserve any
user-supplied year, language, document-type, database, or mode constraints.
Do not invent additional restrictions.

Read `references/journals.yaml` completely before constructing or evaluating
any literature search.

## CAS Ranking Lookup

When this skill is active and a task requires Chinese Academy of Sciences
(CAS, 中科院) journal rankings, query
[`references/中科院分区_2025.csv`](references/中科院分区_2025.csv) before searching
the web or consulting other ranking sources. Use this user-provided 2025 table
as the default edition; the user identifies 2025 as the final CAS ranking
release.

1. Read the CSV with `GB18030` / `GBK` encoding (not UTF-8). Its columns are
   `Journal`, `分区`, `Top`, and `Open Access`.
2. Match `Journal` case-insensitively after trimming surrounding whitespace.
   Resolve abbreviations through canonical titles or aliases in
   `references/journals.yaml`, or authoritative journal metadata. Do not use
   fuzzy title matching; leave missing or ambiguous matches unconfirmed.
3. Report `分区` as `中科院 2025 年 N 区`, citing the local CSV. Include `Top`
   and `Open Access` only when relevant. Do not treat CAS rankings as JCR
   quartiles or infer subject-category rankings not present in the table.
4. Use authoritative external sources only when the local file is unavailable
   or unreadable, a required record or field is missing or ambiguous, or the
   user explicitly requests a different year. Explain the fallback and label
   its source and edition. Never silently replace a confirmed local 2025
   value, hide a conflict, or present 2025 data as another year's ranking.

The CSV supplies ranking metadata, not allowlist membership. Its presence
must not expand the journal allowlist or change the activation boundary.

## ARS Integration

1. Load the installed ARS entry point or the corresponding literature
   retrieval workflow available in the current agent environment. Follow its
   routing and workflow instructions.
2. Do not copy, edit, or pin a versioned path inside the ARS plugin cache.
3. Apply this overlay only after the activation boundary above is satisfied.
4. Support the ARS `lit-review`, `three-way-scan`, `full`, and
   `systematic-review` modes. If the user does not specify a mode and asks only
   for literature discovery, use `deep-research` `lit-review` mode.
5. Leave ordinary ARS calls unchanged.

## Filtering Workflow

### 1. Constrain retrieval

Translate the research topic into the search syntax supported by each selected
bibliographic provider. Add the strongest available journal restriction:

- use provider source identifiers when supported;
- otherwise use ISSN/eISSN filters;
- otherwise use exact journal-title filters.

Do not silently expand retrieval beyond the allowlist. If a provider cannot
apply a journal restriction before retrieval, state that limitation and apply
the same allowlist during post-retrieval validation.

### 2. Validate journal membership

Normalize title matching case-insensitively and treat `&` and `and` as
equivalent only for exact canonical titles or aliases listed in the YAML file.
Do not use fuzzy title matching.

Accept a record only when at least one of these checks confirms membership:

- the provider source identifier matches an allowlisted identifier;
- an ISSN or eISSN matches an allowlisted identifier;
- authoritative bibliographic metadata gives an exact canonical title or
  listed alias.

When fields conflict, prefer a matching provider identifier or ISSN over a
title-only match. Treat unresolved conflicts as unverified.

### 3. Fail closed

Exclude records outside the allowlist from all formal results. Do not count
them as evidence and do not use them in synthesis.

Place records whose journal membership cannot be confirmed in a separate
`Unverified journal membership` section with the available title, DOI or URL,
reported journal, and reason verification failed. Never promote these records
automatically.

### 4. Report coverage

Include a `Journal coverage` table containing every allowlisted canonical
journal title and its number of accepted records. Show zero explicitly for
journals with no accepted records.

Keep this table separate from ARS source-quality grades: journal membership
confirms scope, not methodological quality or relevance.

## Output Requirements

Preserve the output contract of the selected ARS mode and add:

1. the active hard-allowlist policy;
2. the journal coverage table;
3. the unverified-journal-membership section, when non-empty;
4. any search-provider limitation that prevented pre-filtering;
5. the edition year and source for any CAS rankings reported, including any
   unresolved lookup or source conflict.

Do not claim comprehensive coverage unless the actual providers, queries,
dates, and limitations justify it.
