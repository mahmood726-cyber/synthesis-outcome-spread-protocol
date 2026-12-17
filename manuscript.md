# Do active treatments change the spread of outcomes? A registry study of placebo-controlled trials

**Authors:** [OWNER TO CONFIRM]
**Affiliations, ORCID, corresponding author:** [OWNER TO CONFIRM]

## Abstract

**Background.** If a treatment helps some patients much more than others, outcomes may spread out more in the treated group than in the placebo group. We compared that spread across placebo-controlled trials in many fields.

**Methods.** We used randomised, parallel-group, placebo-controlled trials with results posted on ClinicalTrials.gov, taking one primary continuous outcome per trial. The protocol, code and data manifest were publicly deposited before any treatment-placebo comparison was computed. For final values we pooled the ratio of coefficients of variation (treatment/placebo); for changes from baseline, the ratio of standard deviations. Multilevel random-effects models had cluster-robust errors by sponsor. A 95% interval within 0.90 to 1.10 meant no material change in average spread.

**Results.** Of 17,944 downloaded trials, 3,328 were eligible. The coefficient-of-variation ratio for final values was 1.012 (0.989 to 1.037) in 1,291 trials, and the standard deviation ratio for changes was 1.051 (1.020 to 1.082) in 1,883 trials. Both met the rule for no material change. The change result depended on the scale: in an analysis added after review, scaling spread by the absolute mean change gave 0.865 (0.838 to 0.893), meaning materially less relative spread under treatment. In trials with a standardised mean difference above 0.5, the change standard deviation ratio was 1.094 (1.037 to 1.155), inconclusive. Automated extraction failed its planned error limit, and still failed it after two rule revisions made with results known (revised ratios 1.018 (0.993 to 1.043) and 1.057 (1.024 to 1.092)). No person has checked the extraction, so the results are provisional.

**Conclusions.** For final values, average relative spread did not differ materially between treatment and placebo. For changes from baseline no single conclusion holds: absolute spread was similar or slightly greater under treatment, while spread relative to the size of the change was smaller. Neither result shows whether treatments affect patients equally.

## Background

Trials report average differences. The same average benefit can arise from a similar effect in everyone or from large effects in some and none in others. If an effect were the same for every patient, on the scale measured, the treated and control groups would have the same standard deviation. Differences in spread have therefore been used as a signal of effects that differ between patients [1].

The signal has been examined within particular fields, for example antipsychotic drugs [3,4] and antidepressants [5]. Across medicine, Cortés and colleagues reviewed 208 parallel trials with any type of control and estimated a treated-to-control variance ratio of 0.89 (95% CI 0.81 to 0.97), about 0.94 as a standard deviation ratio [6]. In 174 placebo-controlled diabetes trials, Kuss and colleagues found slightly more spread of HbA1c under treatment (difference in log standard deviations 0.037, 95% CI 0.004 to 0.069) [13]. Kulinskaya and Hoaglin have described within-trial variance ratios in Cochrane data [2].

We asked a narrower question at larger scale: in placebo-controlled trials registered with results, is the spread of the primary continuous outcome different under active treatment? Because treatments also move the mean, and the standard deviation often grows with the mean, we used a mean-scaled ratio for final values.

## Methods

**Protocol.** An AI system wrote the protocol and code. They were hashed, committed and deposited publicly (https://github.com/mahmood726-cyber/synthesis-outcome-spread-protocol, tag v1.0) before any treatment-placebo comparison of standard deviations, coefficients of variation or means was computed on the data (the public repository was created at 18:58 UTC on 17 December 2026; the protocol file's own wording was written before the deposit). Before that, the extraction code had read arm values to apply eligibility rules (group size, non-zero dispersion, sign of the mean), and extraction rules had been refined using counts and registry titles and descriptions.

**Data.** One download on 17 December 2026 through the ClinicalTrials.gov API version 2 of the registry and its results database [7] of randomised interventional studies with posted results and a placebo-comparator arm. File hashes are in the data manifest.

**Eligibility.** Parallel-group randomised trials with a placebo-comparator arm. We used the first primary outcome, in registry order, posted as a mean with a standard deviation or standard error for both a placebo group and a treatment group of at least 10 participants each. Counts, percentages, pharmacokinetic measures and model-adjusted means were excluded by text rules. One comparison was taken per trial; with several treatment groups, the largest. Placebo groups had to be described as something inert. Standard errors were converted to standard deviations. The full rules, including how results groups were linked to protocol arms, are in the protocol.

**Estimands.** For final values with positive means on a ratio-compatible unit, the log ratio of coefficients of variation, treatment over placebo, with small-sample correction [8]. For changes from baseline, whose means can be near zero or negative, the log ratio of standard deviations. Each was judged separately.

**Model and decision rule.** Sponsor and trial random effects, fitted by restricted maximum likelihood, with cluster-robust (CR2) standard errors by sponsor and Satterthwaite degrees of freedom [9,10]. Ratios of 0.90 to 1.10 were set in advance as no material change: an interval wholly inside met that rule, wholly outside was material, and otherwise the result was inconclusive. No adjustment was made for having two primary ratios.

**Checks.** A second implementation in R, using metafor [11], re-derived both primary ratios and agreed within the planned tolerance of 0.001. It was written by the same AI system and used the same extracted data, so it checks the model and not the extraction. The protocol set a limit of 4 wrong rows in 80 randomly drawn group rows, above which the extraction rules would be revised. A human check is planned: [HUMAN CHECK NOT YET DONE].

**Deviations from the protocol.** An AI system checked 80 sampled rows. All numbers matched the registry, but at least 10 trials were wrong in kind, mainly pre-treatment measurements taken as outcomes and change scores classed as final values. We revised the rules after the planned analysis had been seen and reran it. A second sample also matched on numbers, but by our reading and a separate AI review it still exceeded the limit, so we revised the rules again. In a third sample, an AI check found the numbers matched in all 80 rows but judged 9 rows wrong in kind (6 if the three most arguable calls are dropped) and 12 doubtful, so the latest rules also fail the limit of 4. The main faults were model-adjusted means posted as means and values from the wrong time point. We did not revise the rules again. The extraction therefore did not meet the protocol's quality limit, and all results should be read as provisional. The planned results remain primary and the latest revision is shown beside them.

**Analyses added after review (post hoc).** For changes from baseline: the ratio of coefficients of variation using absolute means, where both groups changed in the same direction; the standard deviation ratio expected at equal means, from the regression of the log standard deviation ratio on the log mean ratio; and subsets defined by the observed standardised mean difference. An AI reviewer had computed some of these before we specified them. Selecting on observed differences can bias the result.

We consulted guidance on reporting meta-epidemiological research [12].

## Results

**Trials.** Table 1 shows the flow. The 3,328 eligible trials came from 1,126 sponsors. Both groups were matched to protocol arms by exact label in 2,472; the rest were linked by the other planned rules.

**Table 1. Flow of trials.**

| Step | Trials |
|---|---|
| Trials downloaded | 17,944 |
| Excluded: no primary outcome posted as a mean with SD or SE | 10,287 |
| Excluded: not parallel-group | 2,088 |
| Excluded: no eligible row with both groups | 1,235 |
| Excluded: no identifiable placebo group | 932 |
| Excluded: cross-over wording | 58 |
| Excluded: cluster wording | 16 |
| Eligible trials | 3,328 |

**Primary results (Table 2).** Both planned ratios met the rule for no material change. The ratio for changes from baseline was above 1, with an interval excluding 1, so absolute spread was slightly greater under treatment, inside the margin set in advance. Prediction intervals were wide, but the pool contains implausible registry values, so these intervals should not be read as real variation between trials.

**Table 2. Primary results, treatment relative to placebo.**

| Ratio | Trials | Sponsors | Estimate (95% CI) | 95% prediction interval | Variance between sponsors | Variance between trials |
|---|---|---|---|---|---|---|
| Coefficient-of-variation ratio, final values | 1,291 | 571 | 1.012 (0.989 to 1.037) | 0.61 to 1.69 | 0.020 | 0.048 |
| Standard deviation ratio, changes | 1,883 | 728 | 1.051 (1.020 to 1.082) | 0.42 to 2.61 | 0.054 | 0.160 |

**Revised extraction (deviation).** The latest rules gave 3,283 eligible trials. The coefficient-of-variation ratio was 1.018 (0.993 to 1.043) in 1,333 trials and the change-from-baseline ratio 1.057 (1.024 to 1.092) in 1,877; without bounded scales the latter was 1.131 (1.078 to 1.188). All three verdicts were unchanged.

**Secondary results.** The unscaled standard deviation ratio for final values was 0.989 (0.966 to 1.012) in 1,445 trials. The log standard deviation ratio rose with the log ratio of means: slope 0.35 (95% CI 0.20 to 0.49) for final values and 0.13 (0.08 to 0.18) for changes. A coefficient-of-variation ratio assumes a slope of 1, so it over-corrects for the observed relation. Results by therapy area are in Table 3; by outcome type and drug in the supplement. These are many comparisons without adjustment and should be read as descriptive.

**Table 3. Primary ratios by therapy area (estimate, 95% CI; trials).**

| Therapy area | Coefficient-of-variation ratio | Standard deviation ratio, changes |
|---|---|---|
| Cardiovascular | 0.974 (0.911 to 1.041); 86 | 1.033 (0.968 to 1.103); 169 |
| Digestive | 1.012 (0.797 to 1.285); 32 | 1.058 (0.917 to 1.220); 49 |
| Endocrine, metabolic and nutritional | 1.061 (0.985 to 1.144); 106 | 1.090 (0.983 to 1.209); 324 |
| Eye | 0.976 (0.860 to 1.108); 24 | 1.023 (0.973 to 1.075); 62 |
| Immune | 1.434 (1.028 to 2.000); 21 | too few |
| Infection | 0.937 (0.763 to 1.150); 11 | 1.101 (0.988 to 1.228); 13 |
| Mental and behavioural | 1.037 (1.004 to 1.070); 329 | 1.008 (0.960 to 1.059); 417 |
| Musculoskeletal | 0.945 (0.832 to 1.072); 36 | 0.997 (0.961 to 1.033); 61 |
| Neurological | 0.953 (0.879 to 1.033); 73 | 1.038 (1.004 to 1.072); 144 |
| Oncology | 1.126 (1.016 to 1.248); 48 | 1.073 (0.964 to 1.194); 73 |
| Other or unclassified | 0.998 (0.952 to 1.046); 385 | 1.107 (1.023 to 1.199); 234 |
| Respiratory | 1.010 (0.955 to 1.068); 81 | 1.067 (0.982 to 1.158); 159 |
| Skin | 0.984 (0.861 to 1.124); 28 | 1.005 (0.906 to 1.114); 104 |
| Urogenital | 0.930 (0.810 to 1.068); 31 | 1.041 (0.949 to 1.142); 69 |

**Sensitivity analyses (Table 4).** Every planned analysis but one met the same rule as the primary. Excluding bounded scales, the change-from-baseline ratio was 1.128 (1.074 to 1.185): its interval crosses 1.10, so it is inconclusive.

**Table 4. Sensitivity analyses (estimate, 95% CI; trials).**

| Analysis | Coefficient-of-variation ratio | Standard deviation ratio, changes |
|---|---|---|
| Bounded scales excluded | 0.992 (0.956 to 1.030); 571 | 1.128 (1.074 to 1.185); 592 |
| Standard errors excluded | 1.018 (0.992 to 1.044); 1,097 | 1.050 (1.023 to 1.077); 1,606 |
| Groups matched by exact arm label only | 0.998 (0.972 to 1.025); 1,014 | 1.057 (1.022 to 1.094); 1,345 |
| Placebo or vehicle wording only | 1.016 (0.994 to 1.039); 1,216 | 1.052 (1.020 to 1.085); 1,849 |
| Ratios beyond 3-fold excluded | 1.018 (0.998 to 1.039); 1,250 | 1.030 (1.018 to 1.042); 1,834 |
| Skewed outcomes excluded | 0.990 (0.962 to 1.019); 577 | not planned |

**Negative control.** Comparing two placebo groups within 62 trials gave 1.087 (0.777 to 1.522). This interval is too wide to show whether the method is free of bias. The other planned control, duplicate same-treatment groups, had too few pairs.

**Scale and size of effect (post hoc, Table 5).** The change-from-baseline result depended on the scale. Relative to the absolute mean change, treatment groups were less spread; this remained material or inconclusive when means near zero were removed by requiring both to exceed half a standard deviation. The standard deviation ratio expected at equal means was 1.005 for changes and 0.991 for final values. In trials whose groups differed more on average, the change standard deviation ratio was higher. Figure 1 shows the main estimates.

**Table 5. Post hoc analyses, planned and latest revised extraction (estimate, 95% CI; trials).**

| Analysis | Planned | Revised |
|---|---|---|
| Change CV ratio on absolute means | 0.865 (0.838 to 0.893); 1,585 | 0.835 (0.809 to 0.863); 1,568 |
| Change CV ratio, both means above 0.5 SD | 0.905 (0.878 to 0.933); 963 | 0.877 (0.850 to 0.904); 890 |
| Change CV ratio, both means above 1.0 SD | 0.957 (0.926 to 0.988); 528 | 0.944 (0.905 to 0.985); 428 |
| Change: SD ratio at equal means | 1.005 (0.977 to 1.034) | 1.012 (0.984 to 1.041) |
| Final: SD ratio at equal means | 0.991 (0.968 to 1.014) | 0.997 (0.975 to 1.021) |
| Change SD ratio, standardised difference above 0.5 | 1.094 (1.037 to 1.155); 612 | 1.103 (1.044 to 1.165); 614 |
| Change SD ratio, difference above 0.5, no bounded scales | 1.194 (1.093 to 1.305); 206 | 1.203 (1.100 to 1.315); 212 |
| Change SD ratio, standardised difference above 0.8 | 1.141 (1.066 to 1.220); 347 | 1.161 (1.084 to 1.243); 349 |
| Change SD ratio, difference above 0.8, no bounded scales | 1.258 (1.088 to 1.454); 118 | 1.279 (1.101 to 1.487); 122 |
| Final CV ratio, standardised difference above 0.5 | 1.015 (0.949 to 1.085); 373 | 1.043 (0.979 to 1.111); 391 |
| Final CV ratio, standardised difference above 0.8 | 1.014 (0.912 to 1.128); 196 | 1.035 (0.935 to 1.145); 204 |

![Treatment-to-placebo ratios of outcome spread on a log scale, with the margin of 0.90 to 1.10 shaded. The final-value ratio and the change standard deviation ratio lie inside the margin; the change ratio scaled by the mean lies below it; the ratios for trials with larger mean differences lie around or above its upper edge.](figure1.png)

**Figure 1.** Main estimates with 95% confidence intervals, planned (circles) and latest revised extraction (squares). The shaded band is the margin for no material change.

## Discussion

For final values, the average relative spread of the primary outcome under treatment was close to that under placebo. For changes from baseline the answer depends on what is held fixed. Standard deviations were similar, a little higher under treatment, and close to equal after adjustment for the difference in means; relative to the mean change, spread was lower under treatment, as has been reported for antipsychotic trials [4]. Among trials with larger average differences, standard deviations were higher under treatment by an amount our rule cannot call immaterial or material. An average over trials in which many treatments had little effect may dilute differences that exist where treatments work.

The earlier cross-medicine estimate of 0.89 is a variance ratio, about 0.94 as a standard deviation ratio [6]. The studies differ in source, years, comparators and outcome selection, and we cannot say which explains the remaining gap.

**What this does not show.** Equal standard deviations do not imply equal effects. Effects can differ between patients without changing the spread, for example if those who benefit most start from the worst values. Nor does unequal spread alone show differing effects, because scale limits and links between mean and variance can produce it. The average over trials also says nothing about a particular trial; the prediction intervals are wide.

**Bounded scales.** Many outcomes are rating scales with a floor and a ceiling, which can compress spread when a group moves towards one end. Without them, change-from-baseline outcomes showed more spread under treatment, and the estimate was above 1.10 with an interval crossing it.

**Limitations.**

- Extraction was automated, all three versions failed the planned error limit, the revisions were made after results were seen, and no person has yet checked any version.
- Relative and absolute measures of spread disagree for changes from baseline, and neither is scale-free across mixed outcomes.
- Averaging across unlike drugs and diseases, including treatments with little effect, can hide differences in particular ones.
- Implausible values posted in the registry remain in the data.
- About 8 in 10 downloaded trials contributed nothing, mostly because no primary outcome was posted as a mean with a standard deviation or error. The results do not describe all placebo-controlled trials, and unregistered trials and trials without posted results are absent.
- The registry does not link results groups to protocol arms; some links rest on titles.
- Change and final values were told apart from free text. Mislabelled standard errors and standard deviations, and count outcomes missed by the text rules, may remain.
- One outcome per trial was used.
- The negative control was uninformative.
- The second implementation was not independent of the first.
- The margin of 0.90 to 1.10 is a judgement.

## Data and code availability

Protocol, code and the data manifest: https://github.com/mahmood726-cyber/synthesis-outcome-spread-protocol (tag v1.0). The source data are public on ClinicalTrials.gov. Results files and extracted pairs: [REPOSITORY AND DOI TO BE ADDED]. Licence: [OWNER TO CONFIRM].

## Relation to other work by the authors

A separate study from the same project, on reference values for standard deviations, uses the same registry and part of the same download code, with a different question, sample and analysis: [OWNER TO CONFIRM its status and citation].

## Declarations

**AI use:** An AI system (Claude, Anthropic) designed the study, wrote the code, ran the analysis and drafted this text: [OWNER TO CONFIRM model versions, and add the review actually done by the authors].
**Ethics:** Public summary data only; no individual participant data.
**Funding:** [OWNER TO CONFIRM]
**Competing interests:** [OWNER TO CONFIRM]. If the author submitting is an editor of the target journal, an independent editor must handle the paper.
**Contributions:** [OWNER TO CONFIRM]

## References

1. Mills HL, Higgins JPT, Morris RW, Kessler D, Heron J, Wiles N, et al. Detecting heterogeneity of intervention effects using analysis and meta-analysis of differences in variance between trial arms. Epidemiology. 2021;32:846-854. doi:10.1097/EDE.0000000000001401
2. Kulinskaya E, Hoaglin DC. Alternatives to mean-difference-based inference when arm-level variances differ within studies. Stat Med. 2026;45:e70859. doi:10.1002/sim.70859
3. Winkelbeiner S, Leucht S, Kane JM, Homan P. Evaluation of differences in individual treatment response in schizophrenia spectrum disorders. JAMA Psychiatry. 2019;76:1063. doi:10.1001/jamapsychiatry.2019.1530
4. McCutcheon RA, Pillinger T, Mizuno Y, Montgomery A, Pandian H, Vano L, et al. The efficacy and heterogeneity of antipsychotic response in schizophrenia: a meta-analysis. Mol Psychiatry. 2021;26:1310-1320. doi:10.1038/s41380-019-0502-5
5. Munkholm K, Winkelbeiner S, Homan P. Individual response to antidepressants for depression in adults: a meta-analysis and simulation study. PLoS One. 2020;15:e0237950. doi:10.1371/journal.pone.0237950
6. Cortés J, González JA, Medina MN, Vogler M, Vilaró M, Elmore M, et al. Does evidence support the high expectations placed in precision medicine? A bibliographic review. F1000Res. 2018;7:30. doi:10.12688/f1000research.13490.5
7. Zarin DA, Tse T, Williams RJ, Califf RM, Ide NC. The ClinicalTrials.gov results database: update and key issues. N Engl J Med. 2011;364:852-860. doi:10.1056/NEJMsa1012065
8. Nakagawa S, Poulin R, Mengersen K, Reinhold K, Engqvist L, Lagisz M, et al. Meta-analysis of variation: ecological and evolutionary applications and beyond. Methods Ecol Evol. 2015;6:143-152. doi:10.1111/2041-210X.12309
9. Tipton E. Small sample adjustments for robust variance estimation with meta-regression. Psychol Methods. 2015;20:375-393. doi:10.1037/met0000011
10. Pustejovsky JE, Tipton E. Small-sample methods for cluster-robust variance estimation and hypothesis testing in fixed effects models. J Bus Econ Stat. 2018;36:672-683. doi:10.1080/07350015.2016.1247004
11. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3). doi:10.18637/jss.v036.i03
12. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22:139-142. doi:10.1136/ebmed-2017-110713
13. Kuss O, Opitz ME, Brandstetter LV, Schlesinger S, Roden M, Hoyer A. How amenable is type 2 diabetes treatment for precision diabetology? A meta-regression of glycaemic control data from 174 randomised trials. Diabetologia. 2023;66:1622-1632. doi:10.1007/s00125-023-05951-2
