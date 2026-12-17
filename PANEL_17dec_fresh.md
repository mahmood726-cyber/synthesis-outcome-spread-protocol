# Fresh review panel, study 42 (17 December 2026, AI reviewer)

This is an AI review, not a human one. PROGRESS files and other papers were not read. No file other than this one was deliberately changed; nothing was committed, pushed or sent. DOIs and public reference queries went to Crossref, PubMed and GitHub with no personal details.

Classes: **AI** = an AI can fix it; **H** = short human step; **X** = fundamental.

## Verdicts

| Panel | Verdict |
|---|---|
| Statistics | **Major revision** |
| Handling editor (PMC-indexed journal) | **Major revision**, contribution **2 / 5** |
| PMC / research integrity | **Major revision; blocking items present** |

## What I checked and what held

- Re-running extraction over the raw files (hashes verified) reproduced `pairs.json` (3,328) and `pairs_v2.json` (3,304) exactly.
- My own REML code (CR1, not CR2) reproduced both primary ratios and limits to 3 decimals, planned and revised.
- All 112 "estimate (CI)" strings in the manuscript and supplement match a result file, and all are in the .docx files. Flow table adds up.
- 25 tests pass.
- Timing: the public repository was created 18:58:11 UTC with tag v1.0 (18:58:00); `pairs.json` was written 19:02:47. The "deposited before comparison" claim is consistent with this.
- One outcome per trial does **not** drive the result. All eligible primary outcomes: CVR 1.015, change VR 1.045. Last eligible primary: 1.003, 1.041. All secondary outcomes (post hoc): 1.004, 1.040.
- Standard errors do not drive it (SD-only and SE-only strata agree).
- The margin does not flip the two primary verdicts at any margin of about 1.09 or wider. At 0.95 to 1.05 the change ratio (1.020 to 1.082) would be inconclusive.

## Problems (most important first)

All re-analyses below are post hoc, mine, on the planned data unless stated; the revised data give the same picture.

**1. The change-from-baseline conclusion depends on the scale of the ratio. (AI to report; X if the claim is kept as worded)**

| Change-from-baseline analysis | Ratio (95% CI) | Trials | Under the paper's rule |
|---|---|---|---|
| SD ratio (paper) | 1.051 (1.020 to 1.082) | 1,883 | no material change |
| CV ratio using absolute mean change, both means same sign | **0.865 (0.838 to 0.893)** | 1,585 | **material** |
| Same, both absolute means > 0.5 SD | 0.905 (0.878 to 0.933) | 963 | inconclusive |
| Same, both > 1 SD | 0.957 (0.926 to 0.988) | 528 | no material change |
| SD ratio adjusted to equal means (regression intercept) | 1.005 (0.977 to 1.034) | 1,585 | no material change |

- The revised data give 0.866 for the CV version.
- McCutcheon (the paper's ref 4) reports CVR 0.86 for antipsychotic change scores, so this is a scale readers will ask about.
- The reason given for the SD ratio (means near zero) is sound, but the abstract must say the answer changes with the scale.

**2. "Supports scaling by the mean" is not supported. (AI)**
- A CV ratio assumes the log SD ratio rises with the log mean ratio with slope 1. The observed slopes are 0.35 (final) and 0.13 (change), so CV scaling over-corrects.
- By direction of the mean difference, final values give: treatment mean higher, VR 1.128 and CVR 0.875; lower, VR 0.889 and CVR 1.121. The overall value near 1 is partly two opposite scale effects cancelling.
- Change outcomes: larger mean change under treatment, VR 1.131 (unbounded 1.262); smaller, 0.924.
- The mean-adjusted intercept (final 0.991; change 1.005) is the better support for the conclusion and is not reported.

**3. Trials with no average effect dilute the answer. (AI)**
The question is about differences in response, which is mostly of interest where the treatment does something. Change SD ratio by observed effect size:

| Subset | All change outcomes | Bounded scales excluded |
|---|---|---|
| \|z\| ≤ 1.96 | 1.031 | 1.105 |
| Standardised difference > 0.5 | 1.094 (1.037 to 1.155) | 1.194 (1.093 to 1.304) |
| Standardised difference > 0.8 | 1.141 (1.067 to 1.220) | 1.258 (1.089 to 1.453) |

All the "> 0.5" and "> 0.8" change results are inconclusive under the paper's rule. The final-value CVR stays near 1.01 to 1.03. Selecting on observed effects is imperfect, but the paper must address this.

**4. The revised extraction also appears to fail the protocol's error limit. (AI to redo; H for the human check)**
- The limit is more than 4 wrong rows in 80. The paper reports "3 clear errors and 3 doubtful rows" for the second sample and never says whether that passes.
- At least two "doubtful" or unlisted rows are clearly wrong against the raw record:
  - NCT00313313: the row used is the "Week 24 Mean" HbA1c level (7.83), classed as a change. The record has a separate change row.
  - NCT02490371: the row used is the "At 4th week" level (565 mV; baseline 600), classed as a change.
- That makes at least 5 wrong. Fail-closed, the revised extraction did not pass either.
- I also saw probable standard errors posted as SDs: NCT03463031 (SD 0.17 with n = 222; baseline SD 1.41) and NCT01460654 (SD 0.02, n = 14).
- The level-for-change error looks systematic: excluding "adjusted" rows can leave the level row of a change outcome.
- The first-sample result and the 80/80 number match have no per-row record in `results/` (AI: save one).

**5. Extreme ratios and registry errors are in the pool. (AI)**
- 49 change trials and 41 CV trials have ratios beyond 3-fold; several are plainly impossible (for example NCT05071430, SD 986 on a 7-point scale; NCT04587271, SD 3,102 against 0.8).
- Excluding ratios beyond 1.5-fold gives 1.012; beyond 3-fold 1.030. Verdicts hold.
- The between-trial variance and the prediction interval 0.42 to 2.61 are probably inflated by these errors. The paper reads that interval as real variation between trials ("individual trials can plausibly have..."). Do not do so without cleaning.
- Time-to-event and drug-concentration outcomes also get through (for example NCT00723450, NCT01120964, NCT02000973).

**6. Comparison with Cortés is on different scales. (AI)**
- Cortés' 0.89 is a **variance** ratio. On the SD scale it is about 0.94 (0.90 to 0.985).
- "Our estimates sit nearer to 1 than ... 0.89" roughly doubles the apparent gap. "Scale of the ratio" is too vague to warn a reader.

**7. Claims stronger than the evidence. (AI)**
- Without bounded scales the change ratio is 1.128 (1.074 to 1.185): more spread, point estimate above the margin. "Leave this less certain" understates it.
- Title and Discussion say 3,328 trials; the two primary analyses hold 3,174 (154 final-value trials are in neither).
- The abstract does not say the row check was done by AI or that no person has checked any extraction.
- Therapy areas with intervals away from 1 (Immune 1.43, Oncology 1.13) are tabulated but not mentioned.

**8. References.** All 12 DOIs resolve in Crossref with matching titles; 9 are in PubMed (8, 10 and 11 are not). No invented or retracted item seen among those cited.
- [2] (full text read) does support "within-trial variance ratios in Cochrane data". It does **not** use differences in spread as a signal of effects differing between patients, so "[1,2]" should be [1]. (AI)
- [7] is a 2011 paper on the results database, cited for API version 2. Cite it for the database and describe the API separately. (AI)
- [12] is cited as the reporting guideline but no item-by-item checklist exists. (AI)
- Kuss 2023 (doi:10.1007/s00125-023-05951-2; 174 placebo-controlled trials, small increase in HbA1c spread) is in NOVELTY.md and not cited. (AI)
- References 3 to 6 support their sentences from abstracts. 8 to 11 were checked for identity only, apart from 9's abstract.

**9. Other. (AI unless marked)**
- The negative control is uninformative (between-sponsor variance 1.45 on 62 pairs points to bad rows). Inspect them; consider a better control such as baseline SDs between arms.
- The deposited PROTOCOL.md says "not yet publicly deposited" and FREEZE.md says it is not an external timestamp, while the paper says it was publicly deposited. Explain, with the repository creation time. A GitHub tag can be moved; an archive DOI would settle this (H).
- Extracted pairs and raw files are not deposited, so no outsider can reproduce the numbers; the registry will change (H for the deposit).
- Revised code is not under a tag.
- No figures. A flow diagram and a distribution or forest plot are needed.
- "Other work by the authors" leaves the related study unconfirmed (H).
- The public repository already shows this draft, with its placeholders, and both check samples (H: owner to decide).
- Contribution (editor): large data and a clear question, but the headline is a single average over unlike drugs and outcomes, disease-specific and one cross-medicine study precede it, and the answer depends on problems 1 to 3. **2 / 5**.

## Blocking integrity items

1. No person has checked the extraction, and the manuscript still reads "[HUMAN CHECK NOT YET DONE]". **H**
2. Second-sample errors exceed the protocol limit and this is not stated (problem 4). **AI**, then H
3. Authors, contributions, funding, competing interests, AI model versions and the human review done are blank. AI cannot take authorship or responsibility. **H**
4. Extracted data and results have no repository or DOI ("[TO BE ADDED]"). **H**
5. Abstract and conclusions omit that the change-outcome verdict reverses on a mean-scaled ratio. **AI**

Nothing here requires dropping the study. The fundamental limit is that arm-level spread cannot show whether effects differ between patients, and that "average spread" has no scale-free meaning across mixed outcomes (**X**): the claim has to be narrowed to match.

## Quality gate

| # | Item | Status | Note |
|---|---|---|---|
| 1 | Numbers trace to result files | open | I found 0 mismatches; no verify script or CHECKS.md in the folder |
| 2 | Re-run reproduces | pass | Exact re-extraction; primaries reproduced; 25 tests |
| 3 | Pre-specification stated honestly | pass | Deviation disclosed; fix the deposit wording (problem 9) |
| 4 | Independent review accept or minor | fail | Major |
| 5 | Claims no stronger than evidence | fail | Problems 1, 2, 7 |
| 6 | Limitations cover main threats | fail | Scale dependence, null-effect dilution, failed second check missing |
| 7 | Structured abstract, checklist, availability, COI | fail | Abstract fine; no checklist; placeholders |
| 8 | References resolved | pass | All resolve; support faults in problem 8 |
| 9 | Figures, legends, alt text, docx | fail | No figures; tables and docx present |
| 10 | JATS, style checker, journal check | open | No JATS in the folder |
| 11 | Only owner facts left open | fail | Human check and repository also open; no CHECKS.md |
| 12 | No invented items, private text or local paths | pass | None seen in the paper; test_code.py has a fixed Windows R path |
| 13 | Public contradictions listed for owner | open | PROTOCOL.md wording (problem 9) |
| 14 | Editor panel major or better | pass | Major |
| 15 | Integrity panel, no blocking items | fail | Five above |
| 16 | Limitations classed F / H / X | fail | No triage for this paper |

## Suggested order of work

1. Fix level-versus-change and SE-as-SD handling, remove impossible values, log it as deviation 2, draw a third sample.
2. Add the scale, mean-adjusted and effect-size analyses as labelled post hoc, and rewrite the abstract and conclusion around them.
3. Fix the Cortés comparison and references; add figures, checklist, CHECKS.md and data deposit.
4. Human: row check, author facts, deposit DOI.
