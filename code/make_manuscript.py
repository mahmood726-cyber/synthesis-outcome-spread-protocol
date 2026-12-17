"""Builds manuscript.md and supplement.md. Every result and count is read from results/*.json.
Written after the analysis; it is not part of the frozen protocol code."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R = json.loads((ROOT / "results/results.json").read_text(encoding="utf-8"))
C = json.loads((ROOT / "results/counts.json").read_text(encoding="utf-8"))
F = C["flow"]
V2 = json.loads((ROOT / "results/results_v3.json").read_text(encoding="utf-8"))
C2 = json.loads((ROOT / "results/counts_v3.json").read_text(encoding="utf-8"))
H = json.loads((ROOT / "results/posthoc.json").read_text(encoding="utf-8"))
HP, HR = H["planned"], H["revised"]
CVA = "change CV ratio on absolute means"
CV = "CV ratio, final values"
VR = "variability ratio, change from baseline"
P, S, Q, N = R["primary"], R["sensitivity"], R["secondary"], R["negative_control"]


def n(x):
    return f"{x:,}"


def est(d):
    return f"{d['ratio']:.3f} ({d['low']:.3f} to {d['high']:.3f})"


def pi(d):
    return f"{d['pi_low']:.2f} to {d['pi_high']:.2f}"


a, b = P[CV], P[VR]
assert a["verdict"] == b["verdict"] == "no material change", "text below assumes both verdicts"
bnd = S[VR]["bounded scales excluded"]
assert bnd["verdict"] == "inconclusive"
pp = N["placebo-placebo"]["variability ratio"]
fv = Q["variability ratio, final values"]
rf = Q["variability ratio on mean ratio, final values"]["slope_on_ln_mean_ratio"]
rc = Q["variability ratio on mean ratio, change"]["slope_on_ln_mean_ratio"]
others = [v for k, block in S.items() for name, v in block.items() if not (k == VR and name == "bounded scales excluded")]
assert all(v["verdict"] == "no material change" for v in others), "a sensitivity verdict differs; rewrite the text"

a2, b2 = V2["primary"][CV], V2["primary"][VR]
bnd2 = V2["sensitivity"][VR]["bounded scales excluded"]
assert a2["verdict"] == a["verdict"] and b2["verdict"] == b["verdict"] and bnd2["verdict"] == bnd["verdict"]

cva = HP[CVA]
assert cva["high"] < 0.90 and HR[CVA]["high"] < 0.90, "text assumes the mean-scaled change ratio is material"
big = "change SD ratio, standardised difference above 0.5"
bign = "change SD ratio, difference above 0.5, no bounded scales"

abstract = f"""**Background.** If a treatment helps some patients much more than others, outcomes may spread out more in the treated group than in the placebo group. We compared that spread across placebo-controlled trials in many fields.

**Methods.** We used randomised, parallel-group, placebo-controlled trials with results posted on ClinicalTrials.gov, taking one primary continuous outcome per trial. The protocol, code and data manifest were publicly deposited before any treatment-placebo comparison was computed. For final values we pooled the ratio of coefficients of variation (treatment/placebo); for changes from baseline, the ratio of standard deviations. Multilevel random-effects models had cluster-robust errors by sponsor. A 95% interval within 0.90 to 1.10 meant no material change in average spread.

**Results.** Of {n(F['trials downloaded'])} downloaded trials, {n(C['eligible trials'])} were eligible. The coefficient-of-variation ratio for final values was {est(a)} in {n(a['trials'])} trials, and the standard deviation ratio for changes was {est(b)} in {n(b['trials'])} trials. Both met the rule for no material change. The change result depended on the scale: in an analysis added after review, scaling spread by the absolute mean change gave {est(cva)}, meaning materially less relative spread under treatment. In trials with a standardised mean difference above 0.5, the change standard deviation ratio was {est(HP[big])}, inconclusive. Automated extraction failed its planned error limit, and still failed it after two rule revisions made with results known (revised ratios {est(a2)} and {est(b2)}). No person has checked the extraction, so the results are provisional.

**Conclusions.** For final values, average relative spread did not differ materially between treatment and placebo. For changes from baseline no single conclusion holds: absolute spread was similar or slightly greater under treatment, while spread relative to the size of the change was smaller. Neither result shows whether treatments affect patients equally."""

THIRD = (ROOT / "third_sample.txt").read_text(encoding="utf-8").strip()
words = len(re.sub(r"\*\*[A-Za-z]+\.\*\*", "", abstract).split())
assert words <= 350, words

t1 = "\n".join(
    f"| {label} | {n(d['trials'])} | {n(d['sponsors'])} | {est(d)} | {pi(d)} | {d['tau2_sponsor']:.3f} | {d['tau2_trial']:.3f} |"
    for label, d in (("Coefficient-of-variation ratio, final values", a), ("Standard deviation ratio, changes", b)))

names = ["bounded scales excluded", "standard errors excluded", "groups matched by exact arm label only",
         "placebo or vehicle wording only", "ratios beyond 3-fold excluded", "skewed outcomes excluded"]
t2 = "\n".join("| " + " | ".join([nm.capitalize()] + [
    f"{est(S[k][nm])}; {n(S[k][nm]['trials'])}" if S[k].get(nm) else "not planned" for k in (CV, VR)]) + " |"
    for nm in names)

areas = sorted(set(Q[f"{CV}, by area"]) | set(Q[f"{VR}, by area"]))
t3 = "\n".join("| " + " | ".join([k] + [
    f"{est(Q[m + ', by area'][k])}; {n(Q[m + ', by area'][k]['trials'])}" if k in Q[m + ", by area"] else "too few"
    for m in (CV, VR)]) + " |" for k in areas)

drop = [("Trials downloaded", F["trials downloaded"]),
        ("Excluded: no primary outcome posted as a mean with SD or SE", F["trial excluded: no primary mean with SD or SE"]),
        ("Excluded: not parallel-group", F["trial excluded: not parallel-group"]),
        ("Excluded: no eligible row with both groups", F["trial excluded: no eligible row with both groups"]),
        ("Excluded: no identifiable placebo group", F["trial excluded: no identifiable placebo group"]),
        ("Excluded: cross-over wording", F["trial excluded: cross-over wording"]),
        ("Excluded: cluster wording", F["trial excluded: cluster wording"]),
        ("Eligible trials", C["eligible trials"])]
assert drop[0][1] - sum(v for _, v in drop[1:-1]) == drop[-1][1], "flow does not add up"
t4 = "\n".join(f"| {k} | {n(v)} |" for k, v in drop)

rows5 = [CVA, "change CV ratio, both means above 0.5 SD", "change CV ratio, both means above 1.0 SD",
         "change: SD ratio at equal means", "final: SD ratio at equal means", big, bign,
         "change SD ratio, standardised difference above 0.8", "change SD ratio, difference above 0.8, no bounded scales",
         "final CV ratio, standardised difference above 0.5", "final CV ratio, standardised difference above 0.8"]


def cell(block, k):
    v = block[k]
    if isinstance(v, dict):
        return f"{est(v)}; {n(v['trials'])}"
    lo, hi = block[k + ", interval"]
    return f"{v:.3f} ({lo:.3f} to {hi:.3f})"


t5 = "\n".join(f"| {k[0].upper() + k[1:]} | {cell(HP, k)} | {cell(HR, k)} |" for k in rows5)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig_rows = [("Final values: CV ratio", a, a2), ("Changes: SD ratio", b, b2), ("Changes: CV ratio (post hoc)", HP[CVA], HR[CVA]),
            ("Changes: SD ratio, difference > 0.5 (post hoc)", HP[big], HR[big]),
            ("Changes: same, no bounded scales (post hoc)", HP[bign], HR[bign])]
fig, ax = plt.subplots(figsize=(8, 3.6), dpi=300)
ax.axvspan(0.90, 1.10, color="0.9")
ax.axvline(1, color="0.5", lw=0.8)
for i, (_, x, y) in enumerate(fig_rows):
    for d, off, mark, col in ((x, -0.14, "o", "black"), (y, 0.14, "s", "tab:blue")):
        ax.plot([d["low"], d["high"]], [i + off] * 2, color=col, lw=1.2)
        ax.plot(d["ratio"], i + off, mark, color=col, ms=4)
ax.set_yticks(range(len(fig_rows)), [r[0] for r in fig_rows])
ax.invert_yaxis()
ax.set_xscale("log")
ax.set_xticks([0.8, 0.9, 1.0, 1.1, 1.2, 1.3], ["0.8", "0.9", "1.0", "1.1", "1.2", "1.3"])
ax.minorticks_off()
ax.set_xlabel("Ratio, treatment / placebo")
fig.tight_layout()
fig.savefig(ROOT / "figure1.png")

manuscript = f"""# Do active treatments change the spread of outcomes? A registry study of placebo-controlled trials

**Authors:** [OWNER TO CONFIRM]
**Affiliations, ORCID, corresponding author:** [OWNER TO CONFIRM]

## Abstract

{abstract}

## Background

Trials report average differences. The same average benefit can arise from a similar effect in everyone or from large effects in some and none in others. If an effect were the same for every patient, on the scale measured, the treated and control groups would have the same standard deviation. Differences in spread have therefore been used as a signal of effects that differ between patients [1].

The signal has been examined within particular fields, for example antipsychotic drugs [3,4] and antidepressants [5]. Across medicine, Cortés and colleagues reviewed 208 parallel trials with any type of control and estimated a treated-to-control variance ratio of 0.89 (95% CI 0.81 to 0.97), about 0.94 as a standard deviation ratio [6]. In 174 placebo-controlled diabetes trials, Kuss and colleagues found slightly more spread of HbA1c under treatment (difference in log standard deviations 0.037, 95% CI 0.004 to 0.069) [14]. Kulinskaya and Hoaglin have described within-trial variance ratios in Cochrane data [7].

We asked a narrower question at larger scale: in placebo-controlled trials registered with results, is the spread of the primary continuous outcome different under active treatment? Because treatments also move the mean, and the standard deviation often grows with the mean, we used a mean-scaled ratio for final values.

## Methods

**Protocol.** An AI system wrote the protocol and code. They were hashed, committed and deposited publicly (https://github.com/mahmood726-cyber/synthesis-outcome-spread-protocol, tag v1.0) before any treatment-placebo comparison of standard deviations, coefficients of variation or means was computed on the data (the public repository was created at 18:58 UTC on 17 December 2026; the protocol file's own wording was written before the deposit). Before that, the extraction code had read arm values to apply eligibility rules (group size, non-zero dispersion, sign of the mean), and extraction rules had been refined using counts and registry titles and descriptions.

**Data.** One download on 17 December 2026 through the ClinicalTrials.gov API version 2 of the registry and its results database [8] of randomised interventional studies with posted results and a placebo-comparator arm. File hashes are in the data manifest.

**Eligibility.** Parallel-group randomised trials with a placebo-comparator arm. We used the first primary outcome, in registry order, posted as a mean with a standard deviation or standard error for both a placebo group and a treatment group of at least 10 participants each. Counts, percentages, pharmacokinetic measures and model-adjusted means were excluded by text rules. One comparison was taken per trial; with several treatment groups, the largest. Placebo groups had to be described as something inert. Standard errors were converted to standard deviations. The full rules, including how results groups were linked to protocol arms, are in the protocol.

**Estimands.** For final values with positive means on a ratio-compatible unit, the log ratio of coefficients of variation, treatment over placebo, with small-sample correction [9]. For changes from baseline, whose means can be near zero or negative, the log ratio of standard deviations. Each was judged separately.

**Model and decision rule.** Sponsor and trial random effects, fitted by restricted maximum likelihood, with cluster-robust (CR2) standard errors by sponsor and Satterthwaite degrees of freedom [10,11]. Ratios of 0.90 to 1.10 were set in advance as no material change: an interval wholly inside met that rule, wholly outside was material, and otherwise the result was inconclusive. No adjustment was made for having two primary ratios.

**Checks.** A second implementation in R, using metafor [12], re-derived both primary ratios and agreed within the planned tolerance of 0.001. It was written by the same AI system and used the same extracted data, so it checks the model and not the extraction. The protocol set a limit of 4 wrong rows in 80 randomly drawn group rows, above which the extraction rules would be revised. A human check is planned: [HUMAN CHECK NOT YET DONE].

**Deviations from the protocol.** An AI system checked 80 sampled rows. All numbers matched the registry, but at least 10 trials were wrong in kind, mainly pre-treatment measurements taken as outcomes and change scores classed as final values. We revised the rules after the planned analysis had been seen and reran it. A second sample also matched on numbers, but by our reading and a separate AI review it still exceeded the limit, so we revised the rules again. {THIRD} The planned results remain primary and the latest revision is shown beside them.

**Analyses added after review (post hoc).** For changes from baseline: the ratio of coefficients of variation using absolute means, where both groups changed in the same direction; the standard deviation ratio expected at equal means, from the regression of the log standard deviation ratio on the log mean ratio; and subsets defined by the observed standardised mean difference. An AI reviewer had computed some of these before we specified them. Selecting on observed differences can bias the result.

We consulted guidance on reporting meta-epidemiological research [13].

## Results

**Trials.** Table 1 shows the flow. The {n(C['eligible trials'])} eligible trials came from {n(C['sponsors'])} sponsors. Both groups were matched to protocol arms by exact label in {n(C['both groups matched by exact arm label'])}; the rest were linked by the other planned rules.

**Table 1. Flow of trials.**

| Step | Trials |
|---|---|
{t4}

**Primary results (Table 2).** Both planned ratios met the rule for no material change. The ratio for changes from baseline was above 1, with an interval excluding 1, so absolute spread was slightly greater under treatment, inside the margin set in advance. Prediction intervals were wide, but the pool contains implausible registry values, so these intervals should not be read as real variation between trials.

**Table 2. Primary results, treatment relative to placebo.**

| Ratio | Trials | Sponsors | Estimate (95% CI) | 95% prediction interval | Variance between sponsors | Variance between trials |
|---|---|---|---|---|---|---|
{t1}

**Revised extraction (deviation).** The latest rules gave {n(C2['eligible trials'])} eligible trials. The coefficient-of-variation ratio was {est(a2)} in {n(a2['trials'])} trials and the change-from-baseline ratio {est(b2)} in {n(b2['trials'])}; without bounded scales the latter was {est(bnd2)}. All three verdicts were unchanged.

**Secondary results.** The unscaled standard deviation ratio for final values was {est(fv)} in {n(fv['trials'])} trials. The log standard deviation ratio rose with the log ratio of means: slope {rf['estimate']:.2f} (95% CI {rf['low']:.2f} to {rf['high']:.2f}) for final values and {rc['estimate']:.2f} ({rc['low']:.2f} to {rc['high']:.2f}) for changes. A coefficient-of-variation ratio assumes a slope of 1, so it over-corrects for the observed relation. Results by therapy area are in Table 3; by outcome type and drug in the supplement. These are many comparisons without adjustment and should be read as descriptive.

**Table 3. Primary ratios by therapy area (estimate, 95% CI; trials).**

| Therapy area | Coefficient-of-variation ratio | Standard deviation ratio, changes |
|---|---|---|
{t3}

**Sensitivity analyses (Table 4).** Every planned analysis but one met the same rule as the primary. Excluding bounded scales, the change-from-baseline ratio was {est(bnd)}: its interval crosses 1.10, so it is inconclusive.

**Table 4. Sensitivity analyses (estimate, 95% CI; trials).**

| Analysis | Coefficient-of-variation ratio | Standard deviation ratio, changes |
|---|---|---|
{t2}

**Negative control.** Comparing two placebo groups within {pp['trials']} trials gave {est(pp)}. This interval is too wide to show whether the method is free of bias. The other planned control, duplicate same-treatment groups, had too few pairs.

**Scale and size of effect (post hoc, Table 5).** The change-from-baseline result depended on the scale. Relative to the absolute mean change, treatment groups were less spread; this remained material or inconclusive when means near zero were removed by requiring both to exceed half a standard deviation. The standard deviation ratio expected at equal means was {HP['change: SD ratio at equal means']:.3f} for changes and {HP['final: SD ratio at equal means']:.3f} for final values. In trials whose groups differed more on average, the change standard deviation ratio was higher. Figure 1 shows the main estimates.

**Table 5. Post hoc analyses, planned and latest revised extraction (estimate, 95% CI; trials).**

| Analysis | Planned | Revised |
|---|---|---|
{t5}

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
7. See reference 2.
8. Zarin DA, Tse T, Williams RJ, Califf RM, Ide NC. The ClinicalTrials.gov results database: update and key issues. N Engl J Med. 2011;364:852-860. doi:10.1056/NEJMsa1012065
9. Nakagawa S, Poulin R, Mengersen K, Reinhold K, Engqvist L, Lagisz M, et al. Meta-analysis of variation: ecological and evolutionary applications and beyond. Methods Ecol Evol. 2015;6:143-152. doi:10.1111/2041-210X.12309
10. Tipton E. Small sample adjustments for robust variance estimation with meta-regression. Psychol Methods. 2015;20:375-393. doi:10.1037/met0000011
11. Pustejovsky JE, Tipton E. Small-sample methods for cluster-robust variance estimation and hypothesis testing in fixed effects models. J Bus Econ Stat. 2018;36:672-683. doi:10.1080/07350015.2016.1247004
12. Viechtbauer W. Conducting meta-analyses in R with the metafor package. J Stat Softw. 2010;36(3). doi:10.18637/jss.v036.i03
13. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22:139-142. doi:10.1136/ebmed-2017-110713
14. Kuss O, Opitz ME, Brandstetter LV, Schlesinger S, Roden M, Hoyer A. How amenable is type 2 diabetes treatment for precision diabetology? A meta-regression of glycaemic control data from 174 randomised trials. Diabetologia. 2023;66:1622-1632. doi:10.1007/s00125-023-05951-2
"""

# one reference list without the duplicate entry 7
manuscript = manuscript.replace("7. See reference 2.\n", "")
manuscript = manuscript.replace("in Cochrane data [7].", "in Cochrane data [2].")
for old in range(8, 15):
    manuscript = manuscript.replace(f"\n{old}. ", f"\n{old - 1}. ")
for old, new in (("[8]", "[7]"), ("[9]", "[8]"), ("[10,11]", "[9,10]"), ("[12]", "[11]"), ("[13]", "[12]"), ("[14]", "[13]")):
    manuscript = manuscript.replace(old, new)

sup = ["# Supplement: primary ratios by outcome type and by drug", "",
       "Estimate (95% CI); trials; sponsors. Strata are shown with at least 10 trials and 5 sponsors. No adjustment for multiple comparisons.", ""]
for m in (CV, VR):
    for by in ("family", "drugs"):
        sup += [f"## {m.capitalize()}, by {'outcome type' if by == 'family' else 'intervention term'}", "",
                "| Stratum | Estimate (95% CI) | Trials | Sponsors |", "|---|---|---|---|"]
        sup += [f"| {k} | {est(v)} | {v['trials']} | {v['sponsors']} |" for k, v in Q[f"{m}, by {by}"].items()]
        sup.append("")

(ROOT / "manuscript.md").write_text(manuscript, encoding="utf-8")
(ROOT / "supplement.md").write_text("\n".join(sup), encoding="utf-8")
print("abstract words", words, "| manuscript words", len(manuscript.split()))
