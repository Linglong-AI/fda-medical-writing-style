# Evidence, Statistics, Study Designs, and Editorial Standards (FDA)

This module defines evidentiary and statistical writing standards aligned with FDA/CDER/CBER/OCE review practices, ICH guidelines, and 21 CFR regulations. The core framework applies across all therapeutic areas (oncology, immunology, cardiometabolic, neurology, rare disease, infectious disease); oncology-specific endpoints and guidances are labeled where applicable.

---

## 1. Core Statutory & Evidentiary Standards

- **Substantial Evidence of Effectiveness** (FD&C Act § 505(d); 21 CFR 314.126): Requires *adequate and well-controlled* clinical investigations. Typically satisfied by two trials, or—when justified per FDA's guidance *Demonstrating Substantial Evidence of Effectiveness for Human Drug and Biological Products*—**one adequate and well-controlled clinical investigation plus confirmatory evidence** (e.g., mechanistic/PD data, related indication RCT, compelling natural history/external evidence). Never casually assert `"substantial evidence has been established"` before full Agency review; frame as `"intended to support a determination of substantial evidence of effectiveness"` (Sponsor voice) or `"provides / does not provide substantial evidence of effectiveness"` (Reviewer voice, upon completed review).
- **Avoid softening valid facts**: Removing promotional adjectives does *not* mean weakening legitimate conclusions. If a randomized Phase 3 trial met its prespecified, multiplicity-controlled primary endpoint, state clearly: `Study X met its primary endpoint of BICR-assessed PFS (median 11.2 vs. 6.8 months; HR 0.62, 95% CI 0.48–0.80; two-sided p < 0.0001).`
- **Preferred verbs**: `demonstrated` (only for adequate, well-controlled, multiplicity-controlled primary/key secondary endpoints), `showed`, `indicated`, `suggested`, `supported`, `observed`, `achieved`, `met the prespecified endpoint`, `did not meet the prespecified endpoint`, `remains immature`, `warrants further follow-up`.
- **Avoid**: `proved`, `confirmed definitively` (for single exploratory/interim analyses), `dramatically outperformed`, `crushed`, `established beyond doubt`, `revolutionary`.

---

## 2. Strict Governance of "Significant" and Statistical Reporting

1. **Reserve `significant` / `statistically significant` for formal multiplicity-controlled tests**: Use only when an endpoint underwent a **prespecified hypothesis test** with appropriate Type I error / multiplicity control (e.g., hierarchical/gatekeeping testing, graphical approach, alpha spending) and crossed the prespecified boundary. Never write `"significantly higher"` for descriptive differences, numerical trends, or unadjusted comparisons.
   - *Exception*: In regulatory safety law (`statistically significant` vs. `clinically significant` adverse reaction, `clinically significant endpoint` per FDASIA/BTD statutory language), qualify explicitly as `clinically significant`—never bare `significant`.
2. **Label nominal p-values explicitly**: If an endpoint was outside the formal multiplicity hierarchy, or tested after a higher-hierarchy endpoint failed, report it as `nominal p = [x]` (and state `not adjusted for multiplicity; formal statistical significance cannot be claimed` or omit p-values per labeling practice).
3. **Never dress up `p > α` as "almost significant"**: For `p = 0.06` (with α = 0.05), **ban** `marginally significant`, `borderline significant`, `approached significance`, `trended toward significance`, `strong trend`, `near miss`, or `narrowly missed`. Report the point estimate, 95% CI, and exact p-value, and state: `did not reach statistical significance at the prespecified alpha level.`
4. **Distinguish statistical significance from clinical meaningfulness**: A large trial can achieve `p < 0.05` with a negligible absolute difference. Always interpret effect size alongside **absolute benefit**, baseline prognosis, toxicity, and available therapies.
5. **Specify sidedness, censoring, and follow-up**: State whether p-values are one-sided or two-sided (two-sided is standard unless justified), median follow-up (and method, e.g., reverse Kaplan-Meier), data cutoff date, analysis population (`ITT`, `FAS`, `mITT`, `PPS`, `safety population`), and assessment method (`BICR` vs. `investigator-assessed`).
6. **Pair relative risks with absolute effects and denominators**:
   - Do **not** write only `"reduced the risk of progression or death by 38% (HR 0.62)"`. Always include the medians or landmark rates (`median PFS 11.2 vs. 6.8 months`, or `12-month PFS rate 48.2% vs. 29.1%`) and 95% CIs.
   - Always include numerators and denominators (`28/60 [46.7%]`), never reduce to `"nearly half"` or `"approximately 47%"`.
   - For binary differences, state whether percentages represent **absolute percentage-point differences** (e.g., `12.4 percentage points`) vs. **relative differences** so readers cannot confuse the two.

---

## 3. ICH E9(R1) Estimands and Intercurrent Events

FDA fully adopted **ICH E9(R1)** (May 2021) and routinely requests explicit estimand definitions in protocols, SAPs, Type B (EOP2) / Type C briefing packages, and CSRs. When writing about a primary or key secondary objective, specify all **5 estimand attributes** as appropriate:

1. **Treatment condition** (and comparator)
2. **Population** (target population defined by eligibility criteria)
3. **Variable / endpoint** (measured for each patient to answer the clinical question)
4. **Intercurrent events (ICEs)** and the handling strategy for each:
   - *Treatment policy* (outcome used regardless of ICE; aligns with ITT — generally preferred by FDA for pragmatic effectiveness; not applicable to terminal events such as death)
   - *Composite* (ICE incorporated into the variable definition, e.g., treatment failure or death)
   - *Hypothetical* (scenario envisaged in which the ICE would not occur — requires strong justification to FDA)
   - *Principal stratum* (subpopulation in which the ICE would/would not occur)
   - *While on treatment* (response prior to the ICE)
5. **Population-level summary** (e.g., hazard ratio, difference in means, difference in response proportions)

Also distinguish **sensitivity analyses** (exploring robustness of assumptions under the *same* estimand, e.g., missing-data imputation) from **supplementary analyses** (exploring a *different* estimand or supportive interpretation).

---

## 4. Safety Reporting Standards (21 CFR 201.57(c)(7) & ICH E3)

- **Distinguish Adverse Events (AEs) from Adverse Reactions (ARs)**:
  - Clinical trials record *adverse events* (any untoward medical occurrence regardless of causality, typically summarized as TEAEs) and investigator-attributed *treatment-related adverse events* (TRAEs).
  - Under **21 CFR 201.57(c)(7)**, US Prescribing Information Section 6 describes *adverse reactions* (undesirable effects reasonably associated with use of a drug). Reviewers also scrutinize all-causality TEAEs—do not present *only* TRAEs to hide toxicity.
- **Required granularity**: Report separately by treatment arm, with safety population `N` and **median duration of treatment exposure**:
  - Serious adverse events (SAEs)
  - Fatal adverse events (Grade 5; specify whether on-treatment or within X days of last dose)
  - Grade ≥3 (or Grade 3–4 separately from Grade 5) AEs/ARs (cite CTCAE version, e.g., NCI CTCAE v5.0)
  - AEs leading to permanent discontinuation, dosage interruption, and dosage reduction
  - Adverse events of special interest (AESIs) / immune-mediated adverse reactions (imARs)
  - Clinically notable laboratory abnormalities (e.g., Hy's Law / ALT-AST and bilirubin shifts)
- **Differential exposure**: When median follow-up or exposure differs meaningfully between arms, acknowledge the imbalance and provide exposure-adjusted incidence rates (EAIRs, e.g., per 100 patient-years) alongside crude percentages.
- **Banned nonspecific safety claims** (FDA *Adverse Reactions Section of Labeling* guidance): Do **not** write `well tolerated`, `generally well tolerated`, `safe`, `clean safety profile`, `benign toxicity profile`, `mild and manageable`, or `no unexpected safety issues` as substitutes for frequency data. To discuss clinical management, specify the exact event, severity, intervention (e.g., holding drug, corticosteroids, prophylaxis), resolution rate/time, and permanent discontinuation rate.
- **Standard neutral safety phrasing**:
  - `The safety profile of [Drug] was generally consistent with prior experience in [population/class].`
  - `No new safety signals were identified with additional follow-up through [date].`
  - `Grade ≥3 TEAEs occurred in 42.3% (22/52) of patients, including fatal AEs in 1.9% (1/52) and AEs leading to permanent discontinuation in 7.7% (4/52).`

---

## 5. Study Designs & Modern FDA Oncology/CDER Considerations

| Design / Topic | Required Elements to State | Prohibited / Misleading Framing |
| --- | --- | --- |
| **Non-Inferiority (NI) Trials** | Prespecified NI margin (and basis: historical M1 effect, preserved fraction M2), assay sensitivity/constancy assumptions, upper/lower CI bound vs. margin, consistency across ITT and per-protocol (PP) analyses | Calling NI `"equivalent"`, `"just as effective"`, or `"no difference in efficacy"` |
| **Interim vs. Final Analyses** | Prespecified analysis number (e.g., IA1), event maturity (`n/N` events, `%`), stopping boundary / alpha spent (e.g., O'Brien-Fleming), independent DMC role, whether trial stopped early | Presenting IA as mature final data without event count or stopping boundary |
| **Crossover & Subsequent Therapy** | Proportion of control-arm patients crossing over or receiving subsequent active therapy; potential attenuation of OS difference; methodological assumptions/limitations of adjustment models (e.g., RPSFT, IPCW) | Claiming `"OS showed no benefit"` without noting crossover, OR `"crossover-adjusted analysis proves OS benefit"` as primary evidence |
| **Subgroup Analyses** | Prespecified vs. post hoc, stratification factor status, sample size (`n`), CI width, multiplicity/power limitations, formal treatment-by-subgroup interaction test | `"Consistent benefit proven across all subgroups"`, `"PD-L1 negative clearly benefits"` without adequate power or interaction test |
| **Exploratory / Biomarker Analyses** | Assay/cutoff definition, retrospective vs. prospective testing, hypothesis-generating status, missing tissue/evaluable subset (`n/N` of ITT) | `"Validated predictive biomarker"` or `"definitively guides patient selection"` without prospective validation |
| **Single-Arm Trials & External Controls** | Non-randomized nature, lack of concurrent comparator, selection/assessment/calendar-time bias, historical benchmark caveats, regulatory pathway rationale | Cross-trial ranking or superiority claims (`"outperforms standard of care"`) |
| **Real-World Evidence (RWE / RWS)** | Data source (EHR, claims, registry), fit-for-use reliability/relevance, retrospective vs. prospective design, confounding adjustment (e.g., propensity score weighting), unmeasured confounding, missingness, differential assessment schedules | Treating observational associations as randomized causal proof |
| **Indirect Comparisons (MAIC / STC / NMA)** | Anchored vs. unanchored, matching covariates, post-matching effective sample size (ESS), cross-trial heterogeneity, transitivity/consistency assumptions, residual bias | Presenting MAIC/NMA as head-to-head evidence or definitive product ranking |
| **Dose Optimization (Project Optimus)** *(FDA Final Guidance, Aug 2024)* | Rationale for dosage (dose *and* schedule), shift beyond MTD-only selection, exposure-response for efficacy and safety, randomized dose comparison data when applicable, tolerability (low-grade symptomatic AEs, dose modifications) | Selecting RP2D solely because `"it was the MTD with acceptable acute DLTs"` |
| **Accelerated Approval (AA)** *(FDA Guidance, Mar 2023; FDORA)* | Surrogate / intermediate endpoint *reasonably likely to predict clinical benefit*; note **RCT is preferred** over single-arm when feasible; status of confirmatory trial (e.g., underway at time of approval); caveat that continued approval is contingent on verification of clinical benefit | Conflating Accelerated Approval with regular/traditional approval |
| **Overall Survival (OS) Assessment** *(FDA Draft Guidance, Aug 2025)* | Even when PFS/ORR is the primary endpoint, address OS as a **prespecified safety endpoint** to evaluate potential detriment (point estimate, CI, event count, maturity, follow-up plan, early crossing/harm assessment) | Dismissing an unfavorable OS HR (e.g., HR > 1.0) purely as `"immature"` without quantifying events, CI, and follow-up plan |
| **Perioperative / Multiphase Trials** | Separate assessment of neoadjuvant vs. adjuvant **contribution of components** where relevant; surgical completion/delay rates; uncertainty around pCR/MPR/EFS surrogacy for OS | Equating higher pCR directly with cure or OS prolongation |

---

## 6. US FDA Editorial, Naming, and Typography Conventions

Keep formatting consistent throughout each document (defer to a specific submission template if the user specifies one):

- **US English spelling only** (mandatory for FDA submissions): `tumor` (not `tumour`), `randomized` (not `randomised`), `analyze` (not `analyse`), `hematologic` (not `haematologic`), `edema` (not `oedema`), `diarrhea` (not `diarrhoea`), `anemia` (not `anaemia`), `leukemia` (not `leukaemia`), `pediatric` (not `paediatric`), `esophageal` (not `oesophageal`), `favorable` (not `favourable`), `center` (not `centre`), `program` (not `programme`), `characterized` (not `characterised`).
- **Drug names**: Use lowercase USAN/INN nonproprietary names (`pembrolizumab`, `carboplatin`, `pemetrexed`). Establish development code mapping once at first use (e.g., `sacituzumab tirumotecan [sac-TMT; MK-2870/SKB264]`). Use full regimen names rather than colloquial shorthands (`pembrolizumab plus pemetrexed and platinum chemotherapy`, not `Keytruda chemo combo`). For labeling, follow FDA proprietary/established name conventions (e.g., `DRUGNAME (nonproprietary name)`).
- **Trial phase**: Default to `Phase 1`, `Phase 2`, `Phase 3` (capitalized `Phase` + Arabic numeral; keep consistent if a protocol/journal mandates lowercase `phase 3` or Roman numerals, never mix within one document).
- **Numbers, decimals, and ranges**:
  - Preserve exact decimal places from the source document; do not round (`36.5%` stays `36.5%`, not `~37%`).
  - Use en-dash (`–`) without spaces for numeric ranges and confidence intervals (`95% CI: 0.48–0.80`; `2–4 prior lines`; spell out `to` when negative numbers could cause ambiguity, e.g., `-2.1 to 0.4`).
  - Use `≥` and `≤` (not `>=` or `<=`).
  - Include leading zeros before decimals (`0.62`, not `.62`, including `p = 0.004`).
  - Use consistent p-value symbol and precision (`p = 0.004`, `p < 0.001` or `p < 0.0001` per source; never write `p = 0.000`).
- **Dates**: Prefer unambiguous format (`June 15, 2026` or `15 Jun 2026` or `2026-06-15`); avoid numeric `06/08/2026` (ambiguous US vs. EU day/month order).
- **Plain Writing Act clarity**: Favor active voice with clear actors (`The Sponsor evaluated...`, `Patients received...`, `FDA recommends...`), concise sentences (average 15–25 words where practical), concrete nouns over nominalizations (`evaluate` instead of `conduct an evaluation of`; `adjust` instead of `make an adjustment to`), and tables for dense multi-arm comparisons.
- **No internal commentary in external submissions**: Strip draft notes, team politics, commercial hype, and internal task attributions before external delivery.
