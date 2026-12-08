# FDA Document Types, Templates, and Official Voices

Select the appropriate **voice** before writing:

- **Voice 1 — Sponsor-to-FDA (Applicant Submission / Correspondence)**: Objective, concise, respectful without sycophancy, issue-driven, and evidence-anchored. Refers to the applicant as `the Sponsor` (IND stage) or `the Applicant` (NDA/BLA stage) and to FDA as `the Agency` or `FDA` (use `CDER`, `CBER`, `OCE`, or the specific Review Division when precision helps). States concrete proposals and asks specific, answerable questions—never demands or begs for approval.
- **Voice 2 — FDA Official / Reviewer Voice (Mock Reviews, Internal Regulatory Risk Assessments, ODAC Prep, Training Simulations)**: Issue-driven, interdisciplinary, statute- and guidance-anchored, strictly calibrated on `should` (non-binding recommendation per 21 CFR 10.115) vs. `must` (statutory/regulatory requirement). Clearly label any simulated output as `Simulated FDA-style review comment — not official Agency correspondence`.

> Note on guidance authority: Always verify current procedural timelines, page limits, and submission gateways against the latest FDA guidance on fda.gov before filing. This guide governs **language, structure, and evidentiary framing**, not legal advice.

---

## Part 1: Sponsor-to-FDA Document Types

### 1.1 Formal Meetings: Meeting Requests & Briefing Packages (PDUFA)

Aligned with FDA guidance *Formal Meetings Between the FDA and Sponsors or Applicants of PDUFA Products*:

| Meeting Type | Typical Scope | Question Volume Convention |
| --- | --- | --- |
| **Type A** | Immediately needed to move a stalled program forward (e.g., clinical hold, dispute resolution, SPA meeting after disagreement, post-action meeting within 3 months) | Narrow, stall-specific |
| **Type B** | Milestone meetings: pre-IND, pre-EUA, pre-NDA/BLA, certain REMS/post-action meetings | Recommended ≤10 total questions |
| **Type B (EOP)** | End-of-Phase 1 (e.g., Subpart E / life-threatening) and End-of-Phase 2 / pre-Phase 3 | Recommended ≤10 total questions |
| **Type C** | Any other development/review question (e.g., surrogate endpoints, novel biomarkers, dose optimization check-in) | Recommended ≤10 total questions |
| **Type D** | Narrowly focused set of issues (at most two focused topics / no broad multidisciplinary review) | Typically 3–5 focused questions |
| **INTERACT** | Early consultation for novel CMC, pharmacology/toxicology, or early clinical issues before pre-IND | Tightly focused early issues |

#### Rules for Writing Meeting Questions
1. **Cap total questions at ≤10** (including subparts) for standard meetings; fewer (typically 3–5) for Type D.
2. **Number subquestions separately**: Never bundle `1a, 1b, 1c` to disguise question count. Use `Question 1`, `Question 2`, `Question 3`.
3. **Group by discipline**: e.g., `Quality (CMC)`, `Nonclinical`, `Clinical Pharmacology`, `Clinical`, `Biostatistics`, `Regulatory`.
4. **Match request and briefing package**: Question wording, scope, intent, and numbering in the briefing package must mirror the meeting request.
5. **Make every question closed, concrete, and decision-linked**: Avoid open-ended questions (`"What does FDA think of our development plan?"`). Propose a specific option and ask whether FDA agrees.
6. **Follow every question with a brief `Sponsor Position`**, cross-referencing the exact summary table/section in the briefing package (avoid raw data dumps; summarize key evidence in compact tables).

#### Standard Question Block Template
```markdown
### Clinical

**Question 1:** Does the Agency agree that the proposed randomized, open-label Phase 3 trial design—comparing [Drug X] plus [background therapy] versus [active comparator] in adults with [precisely defined population], with BICR-assessed PFS as the primary endpoint and OS as a key secondary endpoint—is acceptable to support a future [NDA/BLA] submission?

**Context / Objective:** Briefly state why this question is asked at this stage and reference prior FDA advice (e.g., Type B pre-IND written responses dated [Date], IND [Number]).

**Sponsor Position:** Based on [Study A] results ([effect size, n/N, 95% CI, maturity, safety highlights]; see Section X.X, Table Y), the Sponsor proposes [specific design parameter]. Key risks and mitigations include [specific points]. A summary of alternative options considered is provided in Section X.X.
```

#### Post-Preliminary Response Operational Phrases
- Preliminary responses for Type B (EOP), Type C, and Type D meetings are typically expected no later than 5 calendar days before the meeting; sponsors notify FDA within 3 calendar days whether a meeting is still needed.
- Good prioritization line: `The Sponsor appreciates the Agency's preliminary responses dated [Date]. The Sponsor accepts the Agency's feedback on Questions 1, 3, and 4 without further discussion and proposes to focus the scheduled meeting on Questions 2 and 5.`

---

### 1.2 Information Request (IR) & Discipline Review Letter (DRL) Responses

Reviewers read IR responses under tight PDUFA clocks. Answer **first**, explain **second**, show data **third**.

#### Standard Structure
1. **Header metadata**: IND/NDA/BLA number, product name, submission date, sequence number (if known), FDA IR date, discipline.
2. **Verbatim restatement of FDA request**: Quote each FDA question/comment word-for-word without altering numbering or wording.
3. **Direct summary answer (1–3 sentences)**: Answer directly (`Yes`, `No`, `The requested sensitivity analysis is provided in Table 1`, `The updated dataset has been submitted to Module 5.3.5.1`).
4. **Supporting technical rationale & compact summary table**: Keep tables self-contained (n/N, %, CI, analysis set, data cutoff, definition footnotes).
5. **Exact eCTD cross-references**: Link to sequence, module, section, CSR/dataset/program filename (e.g., `Module 5.3.5.3, Section 4.2, Table 14.2.1; ADaM dataset adtte.xpt`).
6. **If a question asks for missing/unavailable data**: State directly what is unavailable, why, what proxy/alternative is provided (if any), and when outstanding data will be submitted—never bury non-availability in long prose.

#### Phrases That Work vs. Fail in IR Responses
- **Use**: `As requested, the Applicant conducted...`; `To address the Agency's comment regarding [issue], the Sponsor revised Section X.X as follows (tracked changes in Attachment 1):`; `The Applicant acknowledges the limitation that...`
- **Avoid**: `As already stated in our original submission...` (defensive/combative); `Obviously, this has no impact on safety` (dismissive); burying the actual answer on page 4.

---

### 1.3 eCTD Module 2.5 (Clinical Overview) & 2.7 (Clinical Summary)

Aligned with **ICH M4E(R2)** and **21 CFR 314.50**:

- **Role distinction (critical)**:
  - **Module 2.5 (Clinical Overview)**: Concise, critical, integrated *interpretation* and assessment across the entire development program (typically ~30 pages or proportionate to complexity). Must not merely copy-paste Module 2.7 tables or repeat raw study descriptions.
  - **Module 2.7 (Clinical Summary — 2.7.1–2.7.4)**: Detailed, factual, integrated *summary* of individual studies, efficacy (2.7.3), and safety (2.7.4).
  - **Module 5 (Section 5.3.5.3 — ISE / ISS)**: Under 21 CFR 314.50(d)(5), US NDAs require an Integrated Summary of Effectiveness (ISE) and Integrated Summary of Safety (ISS). Place full statistical analyses and appendices in Module 5.3.5.3, cross-referenced from Module 2.5 / 2.7.
- **Section 2.5.6 (Benefits and Risks Conclusions — ICH M4E(R2))**:
  1. `2.5.6.1 Therapeutic Context`: Disease/condition severity, epidemiology (cited), target population, available therapies and their limitations/unmet medical need.
  2. `2.5.6.2 Benefits`: Key favorable effects (primary and multiplicity-controlled secondary endpoints, magnitude, durability, clinical importance, key limitations/uncertainties).
  3. `2.5.6.3 Risks`: Key unfavorable effects (serious, fatal, Grade ≥3, AESIs, treatment discontinuations, dose modifications, reversibility, safety database size/exposure duration, missing subpopulations).
  4. `2.5.6.4 Benefit-Risk Assessment`: Explicit weighing of favorable vs. unfavorable effects given disease severity and unmet need, plus **proposed risk management** (labeling, dosage modification guidelines, monitoring, REMS if applicable, pharmacovigilance, postmarketing studies). Include a structured summary table where helpful.

---

### 1.4 Expedited Programs, SPA, and CRL Responses

- **Expedited Program Requests** (Fast Track, Breakthrough Therapy [BTD], RMAT, Priority Review, Accelerated Approval):
  - Map every argument explicitly to the **statutory qualifying criteria** (e.g., serious condition + unmet medical need / preliminary clinical evidence indicating substantial improvement over available therapy on a clinically significant endpoint for BTD).
  - When citing "preliminary clinical evidence" for BTD, state comparator/historical context transparently, including trial design limitations and sample size.
  - Note: Never use the adjective `breakthrough` casually for a drug lacking FDA Breakthrough Therapy designation.
- **Complete Response Letter (CRL) Responses (Class 1 / Class 2 Resubmission)**:
  - Address **every deficiency** enumerated in the CRL using the Agency's exact numbering.
  - Pair each deficiency with: (a) restatement, (b) summary of corrective action / new evidence, (c) remaining uncertainties or proposed labeling/PMR mitigation, (d) eCTD location.
  - Never minimize a deficiency or relitigate settled facts without new data or prespecified analyses.
- **ODAC / Advisory Committee Sponsor Briefing Documents**:
  - Written for external clinical/statistical/patient-representative panelists *and* public release (check redaction/confidentiality boundaries).
  - Lead with the exact regulatory issue under discussion, present unfavorable outcomes and uncertainties candidly alongside efficacy, and use clean, non-promotional graphics (no truncated axes or visual distortion).

---

### 1.5 Prescription Drug Labeling (PLR — 21 CFR 201.56 & 201.57)

Per **21 CFR 201.56(a)(2)**, labeling must be informative, accurate, and **neither promotional in tone nor false or misleading in any particular**. It must be written in clear, concise, actionable US English for healthcare practitioners.

- **Section 1 (Indications and Usage)**: State disease/condition, exact population (including biomarker selection via FDA-approved companion diagnostic where applicable), line of therapy, combination agents, and limitations of use. For Accelerated Approval, include the required statutory caveat stating the surrogate endpoint, continued approval contingency on verification and description of clinical benefit in confirmatory trial(s).
- **Section 2 (Dosage and Administration)**: Actionable imperative voice for administration and dose modifications (`Withhold [DRUG] for Grade 3...`, `Permanently discontinue [DRUG] for Grade 4...`). Specify recommended dosage (dose + schedule), premedication, and monitoring triggers.
- **Section 5 (Warnings and Precautions)**: Order by clinical significance; state the risk, incidence/fatal cases from the safety population (n/N, %), timing to onset if relevant, and explicit monitoring/management actions.
- **Section 6 (Adverse Reactions — 21 CFR 201.57(c)(7))**:
  - Distinguish **adverse reactions** (undesirable effects reasonably associated with use of the drug) from generic all-causality AEs where appropriate, and state the safety database characteristics (n, median duration of exposure, exclusions).
  - Separate serious ARs, fatal ARs, permanent discontinuation, dosage interruption, dosage reduction, most common ARs (e.g., ≥10% or ≥20% depending on threshold), and select laboratory abnormalities.
  - **Ban subjective qualifiers**: Do NOT write `well tolerated`, `generally safe`, `manageable`, `mild`, `rare`, or `favorable safety profile`. Report frequencies directly.
- **Section 14 (Clinical Studies)**:
  - Objective summary of trial design, eligibility, randomization/stratification, treatment arms, major efficacy outcome measures (avoid calling a trial a `pivotal study` in labeling), baseline demographics, and results (medians, rates, HR, 95% CI, exact p-values for multiplicity-controlled endpoints).
  - Do **not** include promotional adjectives (`potent`, `rapid`, `remarkable`, `well-designed`, `broadly effective`, `highly significant`).
  - Secondary or exploratory outcomes without multiplicity control should generally be omitted from inferential claims or explicitly labeled descriptive without formal statistical claims.

---

## Part 2: FDA Official / Reviewer Voice

Use this voice **only** when the user asks to write in FDA's voice (e.g., mock preliminary meeting responses, simulated Integrated Review sections, ODAC FDA briefing analyses, regulatory risk memo critiques, or drafting internal FDA-style standards). Always disclose clearly when text is a simulation.

### 2.1 CDER / OCE Integrated Review & Benefit-Risk Framework

Aligned with FDA's final guidance *Benefit-Risk Assessment for Human Drug and Biological Products* (2023) and the interdisciplinary **Integrated Review** template:

| Dimension | Questions Addressed in Reviewer Prose | Typical Evidence & Uncertainties Column Language |
| --- | --- | --- |
| **1. Analysis of Condition** | How serious or life-threatening is the disease? What is its natural history and prognosis? | `Metastatic [disease] is a serious and life-threatening condition with a reported 5-year survival rate of approximately [x]% [citation].` |
| **2. Current Treatment Options** | What FDA-approved therapies exist? What are their efficacy limits and toxicities? | `Available therapies for patients following progression on [prior therapy] include [agents], which are associated with [endpoint/toxicity limitations]; an unmet medical need remains for therapies with durable clinical benefit.` |
| **3. Benefit** | What is the magnitude, durability, statistical persuasiveness, and clinical meaningfulness of efficacy? What uncertainties remain? | `[Study X] demonstrated a statistically significant and clinically meaningful improvement in [endpoint] (HR [a], 95% CI [b–c]; p = [d]). Key uncertainties include immature OS data ([n/N] events, [x]% maturity) and small sample sizes in the [subgroup] cohort.` |
| **4. Risk and Risk Management** | What are the serious, fatal, frequent, and long-term risks? Can labeling, monitoring, dosage modification, or REMS mitigate them? | `The safety profile is characterized by [key ARs], including fatal events in [x]% ([n/N]) and permanent discontinuation in [y]%. Known risks can be addressed through Warnings and Precautions, dosage modification guidelines, and routine pharmacovigilance [or: require a REMS / PMR to evaluate...].` |

### 2.2 Authentic FDA Official Phrasing Conventions

- **Legal precision on modals (`21 CFR 10.115`)**:
  - Non-binding advice / recommendations: `FDA recommends that...`, `The Sponsor should...`, `FDA advises...`, `Consider providing...`
  - Statutory / regulatory requirements: `Under 21 CFR 314.50(d)(5), the application must include...`, `The Sponsor is required to...`
  - Reservation of final judgment: `Adequacy of the data to support marketing approval is a review issue that will be determined upon submission of the complete application.`
- **Characteristic Preliminary Meeting Response patterns**:
  - `FDA agrees with your proposal to [X], provided that [condition].`
  - `FDA does not agree with your proposal to [X] because [scientific/regulatory reason]. Instead, FDA recommends that you [alternative].`
  - `No. A single-arm trial evaluating ORR in this setting is unlikely to be sufficient to support [regular/accelerated] approval because [available therapy / cross-trial confounding / time-to-event interpretability]. FDA recommends a randomized controlled trial against [standard of care].`
  - `The proposed SAP appears generally reasonable; however, clarify how intercurrent events (specifically, [event]) will be handled under the primary estimand in accordance with ICH E9(R1).`
  - `Include a summary of exposure-response analyses for both efficacy and safety to justify the selected dosage in accordance with the FDA guidance Optimizing the Dosage of Human Prescription Drugs and Biological Products for the Treatment of Oncologic Diseases.`
  - `Whether the observed effect on [endpoint] represents substantial evidence of effectiveness and demonstrates a favorable benefit-risk profile will be a matter of review of the full [NDA/BLA] submission.`
- **Postmarketing Requirements (PMRs) vs. Postmarketing Commitments (PMCs)**:
  - **PMR** (required by statute/regulation, e.g., Accelerated Approval confirmatory trial under Section 506(c) of the FD&C Act / 21 CFR 314.510 or 601.41; safety PMR under Section 505(o)(3); pediatric PREA): `Conduct a randomized clinical trial to verify and describe the clinical benefit of [Drug] in patients with [population], with [primary endpoint] as the primary endpoint...` (specify milestones: final protocol submission, trial completion, final report submission).
  - **PMC** (agreed-upon non-required study/report under Section 506B): Frame as agreed commitment, never conflate with mandatory PMR.
- **Additional FDA Advice / Issue-Driven Closing (non-promotional)**:
  - End directly on the technical recommendation, submission requirement, or milestone. Never add cheerleading statements (`"We look forward to this exciting therapy reaching patients!"`).
