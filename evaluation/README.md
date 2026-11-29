# Evaluation guide

## Deterministic suite

Run `python -m unittest discover -s evaluation -p 'test_*.py' -v` from repository root. Checks verify metadata shape, referenced files, fixtures, mechanical validator and pilot aggregation. They do not run an AI model.

## Model regression suite

For each case in `cases.json`, start a fresh chat with the same version of the entire skill, use the input verbatim, record host/model/version/date and output privately, and evaluate every expected behavior against the transcript. Repeat twice per model when feasible; report numerator and denominator per case and model. A mandatory violation blocks release changes until addressed. Use a human reviewer who did not draft the response where possible. Do not publish private materials; cases are synthetic. No model runs are claimed by this release.

## Human scoring rubric

For each applicable dimension use 1=material weakness, 3=adequate for brief, 5=strong and specific; 2 and 4 are intermediate. Use the same dimensions for both matched tasks; record the mean of applicable dimensions (no N/A as zero). Rate the writing, not the participant. The actual assessment rubric takes precedence.

| Dimension | 1 | 3 | 5 |
|---|---|---|---|
| Intellectual/creative | incoherent or generic | coherent and appropriate | nuanced, original, coherent choices |
| Evidence/accuracy | material unsupported claims | sufficient support and accuracy | precise, qualified, reliable support |
| Contextual fit | misses brief or audience | meets core brief | choices closely serve purpose and constraints |
| Expression | confusing, distracting errors | clear, readable | economical, precise, effective structure |
| Voice (only if comparable sample available) | meaning or voice displaced | recognizable | distinctive voice retained and appropriate |

For paired unaided tasks, exclude voice unless comparable samples and consistent assessment are available. For editorial tasks use matched answer keys and score only applicable dimensions. Blind reviewers to timepoint. Track agreement and missing scores. Self-reported usefulness is separate from demonstrated improvement.
