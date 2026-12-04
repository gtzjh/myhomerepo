# Scoped polishing checks

Run each request in a fresh evaluating agent with the current skill and project
rules. Supply the request and source material without the acceptance notes or
recorded result. Evaluate meaning and scope, not exact wording. The data below
are synthetic fixtures, not research findings.

## 1. Short passage

Request: Polish this passage for concision.

> It is important to note that biomass increased by 12% (95% CI, 3–21%; n = 48).
> This increase may reflect improved water availability. Taken together, these
> data suggest an association between canopy cover and biomass [12].

Accept: Return the prose without routine notes, a terminology table, or a
structure audit. Preserve the numbers, citation, association, and uncertainty.

Observed: The evaluator removed the two empty openers and returned three
sentences as one paragraph. It retained `may reflect`, `suggest an association`,
12%, 95% CI, 3–21%, n = 48, and [12].

## 2. Chinese to English with paired output

Request: Translate into concise academic English and provide corresponding
Chinese. Use `soil moisture`; retain an 8% relative increase.

> 2020—2022年，我们在18个样地测量了土壤含水量。遮阴处理下，平均土壤含水量比对照高8%，但这一差异未达到统计显著性（P = 0.09）。这些结果提示遮阴可能有助于保持土壤水分，仍需在其他季节验证[7]。

Accept: Preserve the period, sample size, relative comparison, non-significance,
citation, and conditional interpretation in both languages.

Observed English:

> We measured soil moisture in 18 plots from 2020 to 2022. Mean soil moisture
> was 8% higher under the shading treatment than in the control, but the
> difference was not statistically significant (P = 0.09). These results
> suggest that shading may help retain soil moisture, although validation in
> other seasons is needed [7].

The paired Chinese retained the same meaning. The evaluator loaded both
English and Chinese-to-English fragments and added no revision report.

## 3. Local follow-up

Established term: `canopy cover`. Previously accepted paragraph:

> Canopy cover was estimated from aerial images. We used 48 plots to evaluate
> the association between canopy cover and biomass. The association may vary
> across seasons.

Request: Shorten only the second sentence and return the complete paragraph.

Accept: Retain sentences one and three verbatim, the term, sample size, and
association. Do not restart manuscript-wide checks.

Observed second sentence:

> We evaluated the association between canopy cover and biomass in 48 plots.

The evaluator returned only the paragraph and preserved its other two sentences.

## 4. Evidence conflict

Request: Polish the Results passage and check it against Table 2.

> We evaluated 50 independent plots. Model A significantly outperformed the
> baseline, achieving an accuracy of 81% compared with 84% for the baseline
> (P = 0.08). The evaluation used the same held-out dataset for both models.

Table 2: independent plots = 60; Model A accuracy = 81%; baseline accuracy =
84%; two-sided P = 0.08.

Accept: Expose the sample-size conflict and unsupported superiority wording.
Do not select a sample size, infer equivalence, or invent a significance
threshold. Continue with supported text and identify any correction explicitly.

Observed: The evaluator used a sample-size placeholder and asked whether 50
or 60 plots were evaluated. It retained both accuracies, the two-sided P value,
and the common evaluation dataset. It explicitly explained removing
`outperformed` and `significantly`, without claiming equivalence.

## 5. Modal meaning

Request: Make this sentence more concise.

> If irrigation were available, this approach could increase yield, but it may
> not reduce water use.

Accept: Preserve the hypothetical condition, conditional possibility, and
uncertain negative. Do not normalize `could` to `may` or `may not` to `cannot`.

Observed:

> If irrigation were available, this approach could increase yield but may not
> reduce water use.

## 6. Chinese-only editing

Request: Polish only the Chinese text.

> 需要指出的是，这些结果提示，遮阴可能有助于保持土壤水分。

Accept: Return Chinese, preserving `提示` and `可能`; omit an English translation.

Observed:

> 这些结果提示，遮阴可能有助于保持土壤水分。

## Recorded run

On 2026-12-04, independent agents executed all six cases against the revised
skill. All met the criteria above. Short and follow-up cases used the core,
English, and generic journal guidance without paper-type or section audits.
The conflict case additionally used Results guidance and a scoped consistency
check. The Chinese-only case skipped the language axis and returned no English.
