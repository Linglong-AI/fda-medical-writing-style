# Annotated FDA Writing & Polishing Examples

> **Anti-Fabrication Note**: Where an example shows concrete figures, table numbers, or context missing from the "Before" snippet, those values come from the explicit `[Known Context]` header. **In actual tasks, never invent values absent from the user's input**—insert `[To verify: ...]` or list open questions outside the body text.

---

## 1. Sponsor Type B (EOP2) Briefing Package Question (Voice 1)

**Before (bundled subparts, open-ended, promotional):**

> **Question 1:** What does FDA think of our exciting Phase 3 development plan? Specifically: (1a) Is our pivotal trial design acceptable? (1b) We strongly believe BICR PFS is enough for approval—will FDA accept it? (1c) Can we use our MTD of 120 mg QD, which was very well tolerated in Phase 1?

**After (`[Known Context: randomized 1:1 open-label Phase 3 in previously untreated metastatic nonsquamous NSCLC without actionable EGFR/ALK alterations; Drug X + pemetrexed/platinum vs. pembrolizumab + pemetrexed/platinum; 80 mg vs. 120 mg QD compared in Phase 2 dose-optimization Cohort B, n = 40/arm; Module section cross-refs 5.2, 6.1, 6.4]`):**

> ### Clinical
>
> **Question 1:** Does the Agency agree that the proposed randomized, open-label Phase 3 trial design—comparing [Drug X] plus pemetrexed and platinum chemotherapy versus pembrolizumab plus pemetrexed and platinum chemotherapy in adults with previously untreated metastatic nonsquamous NSCLC without actionable *EGFR* or *ALK* genomic alterations—is acceptable to support a future [NDA/BLA] submission?
>
> **Sponsor Position:** The proposed design incorporates a concurrent US standard-of-care comparator and stratification by PD-L1 TPS, liver metastases, and region (Section 6.1).
>
> **Question 2:** Does the Agency agree that blinded independent central review (BICR)-assessed PFS as the primary endpoint, with OS evaluated as a key secondary endpoint (and prespecified safety endpoint), is acceptable to support traditional approval?
>
> **Sponsor Position:** The Sponsor proposes hierarchical testing of BICR-assessed PFS followed by OS, with a prespecified OS interim analysis to assess potential survival detriment (Section 6.4).
>
> **Question 3:** Does the Agency agree that the available clinical safety, activity, and exposure-response data support selection of [Drug X] 80 mg QD versus 120 mg QD (specifically, the proposed 120 mg QD dosage) for the Phase 3 trial?
>
> **Sponsor Position:** Cohort B evaluated randomized doses of 80 mg QD (n = 40) and 120 mg QD (n = 40). Exposure-response analyses, Grade ≥3 TEAE frequencies, and dosage modification rates supporting the proposed dosage are summarized in Section 5.2, Table 4, in accordance with FDA's dosage optimization guidance.

*Why it works*: Splits lettered subparts (`1a/1b/1c`) into separate numbered questions per PDUFA meeting guidance; replaces open-ended `"What does FDA think?"` and `"will FDA accept?"` with concrete yes/no-anchored questions; removes `exciting`, `strongly believe`, `very well tolerated`, and MTD-only rationale.

---

## 2. Response to an FDA Information Request (Voice 1)

**FDA Request (quoted verbatim):**
> *IR Comment 2 (Biostatistics): Clarify how intercurrent events—specifically initiation of subsequent anticancer therapy prior to documented radiographic progression—were handled in your primary PFS analysis, and provide a sensitivity analysis applying a treatment policy strategy.*

**Response (`[Known Context: Primary PFS censored at last adequate tumor assessment prior to new anticancer therapy; 14/210 (6.7%) experimental arm vs. 21/208 (10.1%) control arm initiated subsequent therapy before BICR progression; treatment-policy sensitivity HR 0.65 (95% CI: 0.51–0.83) vs. primary HR 0.62 (95% CI: 0.48–0.80); Seq 0014, Module 5.3.5.1, Table 14.2.1.4]`):**

> **Applicant Response:**
> In the primary BICR-assessed PFS analysis, initiation of subsequent systemic anticancer therapy prior to documented radiographic progression or death was censored at the date of the last adequate tumor assessment before starting the new therapy (consistent with a hypothetical-like censoring rule in the SAP). A total of 14/210 patients (6.7%) in the [Drug X] arm and 21/208 patients (10.1%) in the control arm initiated subsequent anticancer therapy before documented progression.
>
> As requested, the Applicant performed a sensitivity analysis applying a treatment policy strategy (including all BICR-assessed progression events and deaths regardless of prior initiation of subsequent therapy). Results were consistent with the primary analysis:
>
> | Analysis (ITT Population; DCO [Date]) | [Drug X] (N = 210) Median, mo (95% CI) | Control (N = 208) Median, mo (95% CI) | HR (95% CI) |
> | --- | --- | --- | --- |
> | Primary PFS (censored at new therapy) | [To verify] | [To verify] | 0.62 (0.48–0.80) |
> | Sensitivity PFS (treatment policy) | [To verify] | [To verify] | 0.65 (0.51–0.83) |
>
> **Location in eCTD:** Sequence 0014, Module 5.3.5.1, Post-text Table 14.2.1.4 (ADaM dataset: `adtte.xpt`).

---

## 3. USPI Labeling Sections 6 & 14 Polish (21 CFR 201.56 / 201.57)

**Before (promotional and subjective):**

> In a well-designed pivotal study, DRUGX demonstrated a rapid, highly significant, and remarkable PFS improvement over chemo (38% risk reduction, p = 0.000). DRUGX was generally well tolerated with a clean, manageable safety profile and only mild, rare pneumonitis.

**After (`[Known Context: Study ABC, randomized 1:1 open-label, N = 418; median PFS 11.2 mo (95% CI: 9.4–13.1) vs. 6.8 mo (95% CI: 5.9–7.9); HR 0.62 (95% CI: 0.48–0.80); two-sided p < 0.0001; safety pop n = 207, median duration 8.4 mo; serious ARs 31%, fatal ARs 2.4% (5/207), permanent discontinuation 9.7% (20/207); ILD/pneumonitis 4.8% (10/207), Grade 3 in 1.4% (3/207), fatal in 0.5% (1/207)]`):**

> **Section 14 (Clinical Studies):** In Study ABC (N = 418), a randomized (1:1), open-label, active-controlled trial, DRUGX demonstrated a statistically significant improvement in BICR-assessed PFS compared with [specific chemotherapy regimen]. Median PFS was 11.2 months (95% CI: 9.4–13.1) in the DRUGX arm versus 6.8 months (95% CI: 5.9–7.9) in the control arm (HR 0.62, 95% CI: 0.48–0.80; two-sided p < 0.0001).
>
> **Section 6 (Adverse Reactions):** Among 207 patients who received DRUGX in Study ABC (median duration of exposure: 8.4 months), serious adverse reactions occurred in 31% of patients, fatal adverse reactions occurred in 2.4% (5/207), and permanent discontinuation due to an adverse reaction occurred in 9.7% (20/207). Interstitial lung disease (ILD)/pneumonitis occurred in 4.8% (10/207) of patients, including Grade 3 in 1.4% (3/207) and fatal ILD/pneumonitis in 0.5% (1/207).

*Note*: Removes `well-designed`, `pivotal`, `rapid`, `highly significant`, `remarkable`, `p = 0.000`, `well tolerated`, `clean`, `manageable`, `mild`, and `rare`.

---

## 4. Simulated FDA Preliminary Meeting Comment (Voice 2)

> *Simulated FDA-style review comment — not official Agency correspondence.*
>
> **FDA Preliminary Response to Question 1:**
> FDA does not agree that a single-arm trial evaluating ORR is adequate to support Accelerated Approval of [Drug X] in patients with previously untreated metastatic [disease]. Multiple FDA-approved regimens have demonstrated an overall survival benefit in this setting, and historical comparisons are subject to selection bias, temporal confounding, and differences in response assessment. In accordance with the FDA guidance *Clinical Trial Considerations to Support Accelerated Approval of Oncology Therapeutics*, FDA recommends conducting a randomized controlled trial against an appropriate US standard-of-care comparator. You should provide a statistical analysis plan detailing the primary estimand, multiplicity control, and a prespecified plan to evaluate overall survival to rule out a detrimental effect. Final determination of whether the data provide substantial evidence of effectiveness is a review issue upon submission of a complete marketing application.

*Note*: Uses `should` / `recommends` for guidance recommendations (21 CFR 10.115), reserves final determination as a review issue, and stays completely free of cheerleading or confrontational language.

---

## 5. Mode B — AI-Draft Polish (With Tiered Change Log)

**Input (AI-generated competitive brief excerpt):**

> It is worth noting that in the increasingly crowded second-line NSCLC arena, Study X—a game-changing, chemo-free combo—delivered impressive efficacy that underscores its best-in-class evidence penetration. Notably, Study X beat standard chemo backbone by slashing progression risk by 32% (HR 0.68), proving its superiority. In other words, the regimen meaningfully delayed disease progression. ORR nearly doubled in heavily pretreated patients, and interim OS showed a strong trend toward significance (p = 0.06) with an encouraging long tail. From a safety standpoint, the regimen was well tolerated with manageable tox, and brain mets patients clearly won as well. FDA guidance requires randomized dose-finding, and taken together, multiple studies suggest this therapy is poised for approval with a bright future.

**Polished Output:**

> In second-line NSCLC, Study X evaluated the non-chemotherapy combination of [full nonproprietary regimen] versus [specific background chemotherapy regimen]. Treatment reduced the risk of disease progression or death by 32% (HR 0.68, 95% CI: [To verify]; median PFS [To verify] vs. [To verify] months; exact p-value and multiplicity status [To verify]). Objective response rate was [To verify]% ([n/N]) versus [To verify]% ([n/N]) in patients who had received [median/range] prior lines of systemic therapy. At the interim analysis, OS did not reach statistical significance (p = 0.06; HR, 95% CI, event count, maturity, and landmark OS rates [To verify]).
>
> Safety frequencies—including Grade ≥3 TEAEs, SAEs, fatal AEs, AESIs, and permanent discontinuation rates by arm—require verification from the primary report [To verify]. Efficacy claims in the brain metastases subgroup cannot be supported without subgroup sample size, point estimate, 95% CI, and interaction testing [To verify]. Note that FDA's dosage optimization guidance *recommends* (rather than legally requires) randomized dose comparisons when justified. Adequacy of the data for marketing approval can only be determined by FDA upon review of the complete application.

**Change Log (Tiered — Mode B Format):**

1. **Evidence, Statistical & Regulatory Corrections (Line-by-Line)**

| Original | Revised | Category | Rationale |
| --- | --- | --- | --- |
| `slashing progression risk by 32% (HR 0.68), proving its superiority` | `reduced the risk of disease progression or death by 32% (HR 0.68...)` + `[To verify]` | Endpoint precision / claim strength | Clarified PFS composite event; removed `proving its superiority`; flagged missing 95% CI, medians, p-value |
| `interim OS showed a strong trend toward significance (p = 0.06)` | `OS did not reach statistical significance (p = 0.06)` | Statistical rigor | `p > α` cannot be described as a "trend toward significance" |
| `well tolerated with manageable tox` | Specific AE categories flagged `[To verify]` | Safety (21 CFR 201.57) | Replaced vague subjective terms with concrete safety reporting requirements |
| `brain mets patients clearly won` | Flagged subgroup `n`, CI, interaction test | Subgroup caveat | Removed definitive subgroup claim without power/interaction evidence |
| `FDA guidance requires` | `FDA's dosage optimization guidance recommends` | Modal precision (21 CFR 10.115) | FDA guidance documents are non-binding recommendations, not legal mandates |
| `multiple studies suggest... poised for approval` | Removed phantom citation; stated review issue | Attribution / regulatory boundary | Unsupported attribution and improper approval prediction |

2. **Grouped Style, Redundancy & Jargon Cleanup**
- Deleted AI metadiscourse/filler (`It is worth noting that`, `Notably,`, `Taken together,`, `with a bright future`) and removed the tautological sentence (`In other words, the regimen meaningfully delayed disease progression.`).
- Replaced investor/war/clinical jargon (`crowded arena`, `game-changing`, `best-in-class`, `beat`, `chemo backbone`, `nearly doubled`, `long tail`, `combo`, `tox`, `brain mets`) and AI coinage (`evidence penetration`).

---

## 6. Mode A — Direct Drafting (Module 2.5.6 Excerpt From Notes)

**Input notes:**
- Phase 2 single-arm Study Y (`N = 52`, data cutoff June 15, 2026), adults with HER2-positive unresectable/metastatic solid tumors after 2–4 prior lines of systemic therapy.
- BICR ORR: 19/52 (36.5%, 95% CI: 23.6%–51.0%); median DoR: 7.4 months (95% CI: 5.1–NR).
- Safety (`N = 52`): Grade ≥3 TEAEs 42.3% (22/52); ILD 5.8% (3/52, including 1 Grade 3, 0 fatal).
- Missing: median follow-up, median duration of exposure, SAEs, permanent discontinuation rate, PFS/OS.

**Drafted Output (Mode A):**

> Study Y was a single-arm Phase 2 trial (N = 52; data cutoff: June 15, 2026) evaluating [Drug Y] in adults with unresectable or metastatic HER2-positive solid tumors who had received 2–4 prior lines of systemic therapy. Blinded independent central review (BICR)-assessed ORR was 36.5% (19/52; 95% CI: 23.6%–51.0%), with a median DoR of 7.4 months (95% CI: 5.1–NR). Because Study Y lacked a concurrent control arm and enrolled a small sample across tumor types, these findings characterize tumor response within the enrolled cohort only and cannot establish comparative efficacy or overall survival benefit.
>
> Grade ≥3 treatment-emergent adverse events occurred in 42.3% (22/52) of patients. Interstitial lung disease (ILD) was reported in 5.8% (3/52) of patients, including 1 Grade 3 event (1.9%) and no fatal events. Assessment of the overall benefit-risk profile requires complete safety and follow-up characterization ([To verify: median follow-up, median exposure duration, SAE rate, and permanent discontinuation rate]).

**Information Gaps to Verify:**
- Median duration of follow-up (and calculation method) to interpret DoR maturity
- Median duration of treatment exposure (safety population)
- Rates of SAEs, fatal AEs, dosage interruptions, dosage reductions, and permanent discontinuations
- Updated PFS and OS data (if available) and FDA regulatory history (e.g., confirmatory trial plan)

---

## 7. No-Rewrite Guardrail Examples

### No-Rewrite 1: Legitimate Polysemous Terms & Controlled Statistical Language
> The protocol specified a ±7-day tumor assessment visit window. The primary endpoint of BICR-assessed PFS achieved statistical significance under the prespecified hierarchical testing procedure (HR 0.68, 95% CI: 0.54–0.85; two-sided p = 0.0007). Results were robust across prespecified sensitivity analyses addressing missing assessments and subsequent therapy. [Drug X] received FDA Breakthrough Therapy designation on March 12, 2025. Because the drug exhibits a narrow therapeutic window, hematologic monitoring is recommended prior to each cycle.

*Decision*: Keep intact. `visit window`, `therapeutic window`, `robust`, `statistical significance`, and `Breakthrough Therapy designation` are all legitimate, properly grounded terms.

### No-Rewrite 2: Single Meaningful Epistemic Qualifier
> This exploratory biomarker analysis suggests that ctDNA clearance at Cycle 2 may be associated with longer DFS; however, the analysis was unadjusted for multiplicity and requires prospective validation.

*Decision*: Keep intact. Do not strip `suggests` or `may` or collapse the caveats.

---

## 8. Mode C — Internal Human Draft vs. External Escalation

**Internal study-team note (Mode C, Internal register — preserve intact):**
> Site 04's baseline scan date doesn't match the EDC (off by 2 days). We checked with the CRC—they confirmed the radiology report is accurate and will fix the EDC by Friday.

**Same fact escalated to a formal Sponsor-to-FDA IR response (Strict register — only upgrade register, lose zero facts):**
> A 2-day discrepancy was identified between the baseline imaging date recorded in the electronic data capture (EDC) system and the source radiology report at Site 04. Following verification with site personnel, the source radiology report was confirmed as accurate, and the EDC record is scheduled for correction by [exact date].
