# Master Lexicon: Banned Formulas, Promotional Terms, Jargon, Modals & Whitelists

This file is the lexical source of truth for `fda-medical-writing-style`.

**Adjudication principle**: Replace listed high-risk formulas, promotional terms, jargon, and coinages even when they appear in isolation—and generalize to unlisted equivalents. Ask three questions:
1. Does the word market, rank, dramatize, or predict an FDA decision?
2. Does it substitute informal/investor slang, a coined compound, or a vague adjective for quantifiable clinical data or a standard regulatory term?
3. Does it blur legal bindingness (`must` vs. `should`) or statistical inference?

---

## 1. Statutory & Guidance Modal Verbs (21 CFR 10.115)

| Modal / Phrase | Legal Meaning in FDA Context | Use When | Avoid When |
| --- | --- | --- | --- |
| `must` / `shall` / `is required to` / `mandates` | **Legally binding obligation** | Citing FD&C Act, PHS Act, or 21 CFR regulations (e.g., `Under 21 CFR 314.50, the application must include...`) | Citing an FDA guidance document (guidances are non-binding under 21 CFR 10.115(d)) |
| `should` / `recommends` / `advises` | **Non-binding recommendation** | Describing FDA guidance, current Agency thinking, or preliminary meeting advice | Describing an explicit statutory/CFR mandate |
| `may` / `is permitted to` | **Discretionary / alternative option** | Indicating permissible alternative approaches that satisfy underlying statutes/regulations | Replacing a required action or weakening a safety mandate |
| `will` | **Statement of fact or committed future action** | Describing Sponsor commitments (`The Sponsor will submit the final CSR by Q4 2027`) or FDA review steps (`FDA will evaluate... as a review issue`) | Predicting uncertain approval outcomes (`FDA will approve...`) |

---

## 2. Banned English AI Formulas & Metadiscourse (Patterns 1–12)

| Pattern | Avoid | Replace With | Notes |
| --- | --- | --- | --- |
| 1 | `In recent years, the treatment landscape has evolved...` | Open directly with disease severity, available therapy, or the specific question | Cut generic throat-clearing |
| 1 | `underscores` / `highlights the critical importance of` | `shows`, `indicates`, `supports`, or state the clinical implication directly | Overused AI verb |
| 1 | `pivotal milestone` / `paradigm shift` / `paves the way` / `poised to` | Describe the concrete next development step or regulatory gate | Remove posture |
| 2 | `It is worth noting that` / `It should be noted that` | Delete; start with the subject | Empty metadiscourse |
| 2 | `Notably,` / `Crucially,` / `Importantly,` / `Interestingly,` / `Clearly,` | Delete (or cite the specific metric making it important) | Let data convey importance |
| 2 | `delve into` / `let us examine` / `This section will discuss` | State the section conclusion directly | No scripted narration |
| 2 | `Taken together,` / `Collectively, these data...` / `In conclusion,` (repeated) | State the integrated benefit-risk assessment directly, or stop on the last fact | Avoid repetitive recap openers |
| 3 | `leverage` / `utilize` / `synergize` / `holistic` / `ecosystem` / `tapestry` | `use`, `apply`, `combine`, `integrated`, `clinical setting` | Plain Writing Act clarity |
| 3 | `conduct an evaluation of` / `make a determination regarding` | `evaluate` / `determine` | Replace nominalizations |
| 4 | `not only X, but also Y` / `not merely X—rather, Y` | State X and Y plainly | Retain genuine distinctions (`not head-to-head, but descriptive`) |
| 5 | `Studies have shown` / `Experts agree` / `Growing evidence indicates` | Cite exact trial name, author/year, or guideline edition | Otherwise `[To verify: missing citation]` |
| 6 | `may potentially` / `somewhat suggests` / `to some extent possibly` | One precise qualifier (`may`, `suggests`, `exploratory`) tied to scope | Keep single meaningful hedges |
| 7 | `holds great promise` / `bright future` / `exciting option for patients` | Stop on the last fact, key uncertainty, or next regulatory milestone | Non-promotional close |
| 8 | `Key Highlights` / `Future Outlook` / `Core Takeaways` | Concrete topic/issue heading (e.g., `Primary Efficacy Results`) | Informative headings |
| 10 | Mid-sentence dramatic `—` / inline `Impact:` labels in body prose | Periods, commas, colons, parentheses, or subsections | Reserve bolding for headings/PLR rules |
| 11 | `A → B`, orphan fragments, `FDA/EMA accelerated/conditional` | Full predicates; separate agencies and approval pathways | Never invent unstated causality |
| 12 | `evidence penetration`, `safety cleanliness`, `combo`, `mets` | See Section 5 below | Apply Source-Check Test |

---

## 3. FDA-Discouraged Promotional & Subjective Terms (21 CFR 201.56 / 201.57)

Strictly prohibited in labeling (USPI) and avoided across Sponsor-to-FDA submissions and FDA-voice reviews:

| Avoid | Replace With | Regulatory Rationale |
| --- | --- | --- |
| `well tolerated` / `generally well tolerated` | Exact rates of Grade ≥3, serious, fatal, and discontinuation/modification ARs + exposure | Explicitly discouraged in FDA *Adverse Reactions* guidance as vague and subjective |
| `safe` / `proven safe` / `benign safety profile` / `clean safety profile` | Specific adverse reaction frequencies and risk-mitigation measures | No drug is completely without risk; reserve `safe and effective` strictly for statutory standard phrasing |
| `manageable toxicity` / `acceptable safety` (standing alone) | Event rate + severity + intervention (hold, reduce, steroids) + resolution + discontinuation rate | Unsupported reassurance without management data |
| `mild` / `rare` / `frequent` (without numbers) | Exact CTCAE Grade (e.g., Grade 1–2) and percentage (`n/N`) | Specific rates over nonspecific adjectives |
| `pivotal study` / `landmark trial` (in USPI Section 14) | `randomized, double-blind, placebo-controlled Phase 3 trial` (or exact design) | Discouraged promotional framing in labeling (`Clinical Studies` guidance) |
| `well-designed` / `rigorous` / `robust study` | Describe randomization, blinding, control, stratification, and sample size | Let design facts speak |
| `potent` / `rapid` / `dramatic` / `remarkable` / `striking` / `impressive` | Exact effect size, unit-time kinetics (e.g., median time to response `1.9 months`), 95% CI | Quantifiable metrics over subjective modifiers |
| `promising` / `encouraging` / `compelling` / `favorable activity` (unqualified) | `ORR of [x]% ([n/N], 95% CI [a–b]) and median DoR of [y] months` + single-arm caveat | Avoid hype for early/uncontrolled data |
| `highly significant` / `very significant` | `statistically significant (two-sided p < 0.001)` (exact p-value) | Statistical significance is binary relative to α; report exact p-value |
| `broadly effective` / `effective across all patients` | Specify enrolled eligibility criteria and observed subgroup precision | Prevents over-extrapolation beyond studied population |
| `breakthrough` (casual adjective) | Describe mechanism or clinical difference factually | **Reserve strictly** for FDA `Breakthrough Therapy designation` |
| `proven` / `proves` / `establishes definitively` | `demonstrated` (adequate/well-controlled met endpoint), `showed`, `indicated`, `supported` | Scientific/regulatory restraint |
| `superior` / `outperforms` (without head-to-head RCT) | `numerically higher in a descriptive cross-trial comparison (not head-to-head)` | Avoid unsubstantiated comparative claims |

---

## 4. Five Categories of Competitive, Investor & Clinical Jargon

### 4.1 Investor / Wall Street / BD Pitch Language
| Avoid | Replace With |
| --- | --- |
| `best-in-class` / `gold standard` / `king of the class` | `current standard of care`, `preferred guideline regimen`, or exact endpoint comparison |
| `first-in-class` (as marketing hype) | `first approved agent targeting [target]` (state factually if verified) |
| `game-changer` / `practice-changing` / `blockbuster` / `commercial upside` | Factual description of clinical benefit relative to available therapies (omit commercial hype in regulatory docs) |
| `crowded space` / `red ocean` / `blue ocean` / `white space` | `multiple approved agents exist` / `limited approved options; unmet medical need remains` |
| `moat` / `differentiation play` / `value proposition` / `de-risked` | Specific design, safety, dosing, or endpoint differences backed by data |
| `first-mover advantage` / `fast follower` / `laggard` / `front-runner` | Approval status, development stage, and follow-up duration |
| `leapfrog` / `disrupt` / `unlock value` / `catalyst` / `inflection point` | Planned milestone, data readout date, or regulatory submission event |
| `window of opportunity` / `commercial window` | Specific milestone or date *(preserve clinical `visit window` / `therapeutic window`)* |
| `moving target` | `standard-of-care control arm may evolve as new therapies are approved` |

### 4.2 Clinical Colloquialisms & Informal Regimen Names
| Avoid | Replace With |
| --- | --- |
| `chemo backbone` | `background chemotherapy` or exact regimen (e.g., `platinum-based chemotherapy`, `taxane chemotherapy`) |
| `chemo-free` | `chemotherapy-free` (acceptable briefly if clear) or `non-chemotherapy regimen` / `replacing chemotherapy with [drug]` |
| `long tail` / `tail of the curve` / `plateauing tail` | `durable long-term survival`, exact `landmark OS rate` (e.g., `3-year OS rate of [x]%`), and number at risk |
| `curves separated early` / `hugging curves` | `Kaplan-Meier curves diverged at approximately [X] months` / `curves overlapped during early follow-up` (note proportional hazards if crossing) |
| `patients tolerated it easily` / `easy to handle` | Exact AE incidence, dose-modification rates, and discontinuation rates |
| `cost of toxicity` / `price paid` | `additional toxicity` / `higher incidence of [specific AE]` |
| `add-on play` / `de-escalation play` | `add-on combination therapy` / `treatment de-intensification` |
| `salvage fallback` / `naked monotherapy` | `later-line therapy` / `single-agent therapy` |
| `combo` / `chemo` / `mono` / `IO-IO` / `IO-chemo` / `TKI-chemo` | `combination`, `chemotherapy`, `monotherapy`, and full nonproprietary regimen names |
| `Keytruda` / `Opdivo` (informal shorthand in scientific text) | `pembrolizumab` / `nivolumab` (USAN/INN lowercase; use proprietary name only per labeling/product-identification rules) |
| `heavily pretreated` (vague when used alone) | `patients who received a median of [X] prior lines of systemic therapy (range, [a–b])` |

### 4.3 Evidence Ranking & Approval Prediction
| Avoid | Replace With |
| --- | --- |
| `benchmark` / `yardstick` (ranking drugs) | `reference trial`, `historical comparator`, or `current standard of care` |
| `strongest evidence` / `hardest data` / `most mature/complete package` | State trial phase, sample size, primary endpoint, follow-up duration, and event maturity |
| `weak spot` / `Achilles' heel` / `soft data` | Specific evidence gap, unpowered subgroup, short follow-up, or single-arm limitation |
| `won` / `beat` / `defeated` / `crushed` / `outshone` | `demonstrated superiority over` (head-to-head RCT) or `resulted in higher/longer [endpoint]` |
| `narrowly missed` / `fell just short` / `failed spectacularly` / `blew up` | `did not meet the prespecified primary endpoint` (with HR, 95% CI, exact p-value) |
| `high probability of approval` / `slam dunk` / `green light` / `clear path to approval` / `will be approved` | `Adequacy of the data to support approval will be determined upon Agency review of the complete application` |
| `low regulatory risk` / `no regulatory hurdles` / `FDA will accept` | `The Sponsor proposes [X] for the Agency's concurrence; key review issues include [Y]` |

### 4.4 War & Sports Metaphors
| Avoid | Replace With |
| --- | --- |
| `battleground` / `arena` / `turf` / `front line` (figurative) | `target indication` / `first-line setting` |
| `head-to-head showdown` / `clash` / `duel` / `race` | `head-to-head randomized trial` / `concurrent development programs` |
| `arsenal` / `armamentarium` / `ammunition` / `silver bullet` / `trump card` | `available therapies` / `investigational pipeline` / `treatment options` |
| `dark horse` / `defending champion` / `breakout` / `carve out` | Neutral approval status, population subset, and study evidence |

### 4.5 Statistical & Magnitude Exaggeration
| Avoid | Replace With |
| --- | --- |
| `doubled` / `tripled` / `halved` / `slashed` / `plummeted` / `skyrocketed` | Exact arm-by-arm values + absolute and relative difference (`from 40.0% to 20.0%`) |
| `marginally significant` / `borderline significant` / `approached significance` / `trend toward significance` / `strong trend` | Exact estimate, 95% CI, exact p-value + `did not reach statistical significance` |
| `significant` (without multiplicity-controlled test) | `numerical difference`, `higher observed rate`, or exact values |
| `robust` (praising efficacy casually) | Exact effect size, CI width, and subgroup consistency *(preserve for sensitivity analyses)* |
| `dramatic reduction` / `substantial leap` / `huge bar` / `hurdle` | Exact reduction + `prespecified efficacy threshold` / `target effect size` |

---

## 5. AI Coinages, Harsh Abbreviations & Non-Native Sponsor Pitfalls (Pattern 12)

| Category | Avoid | Replace With |
| --- | --- | --- |
| **AI Coinages** | `evidence penetration`, `safety cleanliness`, `durability runway`, `regulatory optionality`, `readout velocity`, `data granularity`, `commercial stickiness` | Plain subject-verb-object English describing the exact evidence, AE rate, DoR follow-up, regulatory pathway, or level of detail |
| **Quoted Labels** | `"sandwich" approach`, `"dual-engine" regimen`, `"backbone-plus" strategy` | `perioperative (neoadjuvant plus adjuvant) regimen`, `dual-agent combination` |
| **Harsh Abbreviations** | `mets`, `tox`, `ppx`, `subQ`, `stats`, `labs`, `pts` (in body prose), `dx`/`tx`/`hx` | `metastases`, `toxicity`, `prophylaxis`, `subcutaneous`, `statistical analyses`, `laboratory assessments`, `patients`, `diagnosis`/`treatment`/`history` |
| **Non-Native / Overly Deferential Sponsor Phrasing** | `We kindly ask FDA to approve...`, `We earnestly hope FDA agrees...`, `We sincerely appreciate your kind permission` | `Does the Agency agree with the Sponsor's proposal to...?`, `The Sponsor seeks the Agency's concurrence on...` |
| **Subjective / Combative Sponsor Phrasing** | `We strongly believe...`, `We are confident that...`, `Obviously...`, `As FDA already knows...`, `As previously stated...` | `Based on [Study X] data, the Sponsor proposes...`, `The available evidence supports...`, `For convenience, the relevant summary from [Sequence/Section] is reproduced below` |
| **Chinglish / Literal Transfers** | `prove effective`, `double endpoints reached`, `reach the FDA standard`, `accelerate the listing`, `market launch approval`, `first-line patients` (ambiguous) | `demonstrate effectiveness`, `both dual primary endpoints met prespecified statistical significance`, `support a marketing application`, `support marketing approval`, `patients with previously untreated [disease]` |
| **Guidance-as-Law Error** | `FDA guidance requires/mandates...` | `FDA guidance recommends...` *(use `requires` only for FD&C Act / 21 CFR)* |

---

## 6. Abbreviation & Legitimate Polysemous Term Whitelists

### 6.1 Abbreviations Generally Familiar to FDA Reviewers *(still expand if document policy requires or audience is non-specialist)*
- **Regulatory**: `FDA`, `CDER`, `CBER`, `OCE`, `IND`, `NDA`, `BLA`, `eCTD`, `CFR`, `ICH`, `PDUFA`, `REMS`, `USPI`, `PMR`, `PMC`, `SAP`, `CSR`, `DMC`, `IRB`
- **Efficacy / Stats**: `OS`, `PFS`, `DFS`, `EFS`, `ORR`, `DCR`, `DoR`, `CR`, `PR`, `SD`, `PD`, `HR`, `OR`, `RR`, `CI`, `ITT`, `RCT`, `KM`, `NR`, `NE`, `SD` (standard deviation — clarify if `stable disease` also appears!)
- **Safety / Clinical**: `AE`, `SAE`, `TEAE`, `TRAE`, `DLT`, `MTD`, `PK`, `PD`, `SOC`, `ECOG`, `PS`

**Always expand at first use** (examples): `BICR` (blinded independent central review), `INV` (investigator assessment), `AESI` (adverse event of special interest), `imAR` (immune-mediated adverse reaction), `FAS` (full analysis set), `PPS` (per-protocol set), `mITT` (modified intent-to-treat), `ICE` (intercurrent event), `MAIC` (matching-adjusted indirect comparison), `STC` (simulated treatment comparison), `NMA` (network meta-analysis), `ESS` (effective sample size), `EAIR` (exposure-adjusted incidence rate), `ILD` (interstitial lung disease), `pCR` (pathologic complete response), `MPR` (major pathologic response), `MRD` (minimal residual disease), `ctDNA` (circulating tumor DNA), `PRO` (patient-reported outcome), `RP2D` (recommended Phase 2 dose), `DRL` (discipline review letter), `IR` (information request), `CRL` (complete response letter), `BTD` (Breakthrough Therapy designation), `SPA` (Special Protocol Assessment), `ISE` (Integrated Summary of Effectiveness), `ISS` (Integrated Summary of Safety), `PLR` (Physician Labeling Rule).

### 6.2 Legitimate Polysemous Terms (Do NOT Misclassify / Replace)
- `visit window`, `assessment window`, `dosing window`, `treatment window`, `therapeutic window`, `safety window`, `washout window`
- `Breakthrough Therapy designation` / `Breakthrough Therapy` (when referring to actual FDA designation)
- `Fast Track designation`, `Priority Review`, `Accelerated Approval`, `RMAT designation`
- `robust` / `robustness` in sensitivity analyses (e.g., `results were robust across sensitivity analyses`)
- `statistically significant` / `significance level` / `not statistically significant` (when tied to formal multiplicity-controlled test)
- `clinically significant` (when used per statutory/regulatory definition, e.g., `clinically significant endpoint` or `clinically significant adverse reaction`)
- `safe and effective` (strictly when referencing the statutory standard under the FD&C Act, not as a blanket product claim)
- `adequate and well-controlled`, `substantial evidence`, `reasonably likely to predict clinical benefit`
- `significant` inside exact verbatim quotations from FDA letters, guidance titles, or 21 CFR text
