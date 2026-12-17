# Deviations from the frozen protocol

## 1. Extraction rules revised after results (17 December 2026)
**Trigger.** The protocol says that if more than 4 of 80 sampled rows are wrong, extraction is revised and reported as a
deviation. An AI pre-check (not the planned human check) of `results/human_check_80.csv` found all numbers copied
correctly but at least 10 trials wrong in kind: pre-treatment measurements taken as outcomes (NCT04036110,
NCT02690194), change scores classed as final values (NCT00638027, NCT00663858, NCT03112681, NCT03300570), levels classed
as changes (NCT00223080, NCT03106740), a clock time read as a duration (NCT01528787) and a model estimate
(NCT04436497).

**When.** After the frozen results had been seen. The revised rules were written and committed before the revised
analysis was run. They use titles, descriptions, row labels and the sign of the means, not treatment-placebo differences.

**Changes** (`code/extract_v2.py`): exclude outcomes that only name a pre-treatment measurement; more wording for change
scores; post-treatment rows are levels; final values with both means negative are changes; clock times ignored when
choosing the latest row; Bayesian and repeated-measures model estimates excluded.

**Reporting.** The frozen results stay the pre-specified results. The revised ones are reported beside them. A new sample
of 80 rows (seed "n4-2026-12-r2") is needed to judge the revised extraction, because the first sample informed the fix.

## 2. Further extraction fixes and post hoc analyses (17 December 2026)
**Trigger.** An AI review judged that the revised extraction still exceeded the limit of 4 wrong rows in 80.
**Changes** (`code/extract_v3.py`, committed before it was run): where a measure has rows naming a change, only those are
used; where it has a baseline row, its other rows are levels; "shift" outcomes are changes; means described as adjusted
for baseline are excluded; "before treatment" values are excluded.
**Post hoc analyses** (`code/posthoc.py`), requested by the review after it had computed some of them: CV ratio on
absolute mean change; SD ratio at equal means; subsets by observed standardised difference.
