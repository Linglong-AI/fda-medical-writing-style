# FDA Medical & Regulatory Writing Guide — Master Index

This directory uses progressive disclosure so agents load only the modules needed for the task at hand:

| File | Scope | When to Load |
| --- | --- | --- |
| [fda-document-types.md](fda-document-types.md) | Templates, structure, and voice rules for **Sponsor-to-FDA communications** (Type A/B/B(EOP)/C/D/INTERACT meeting requests & briefing packages, IR/DRL responses, eCTD Module 2.5 / 2.5.6 / 2.7.3–2.7.4, expedited program requests, CRL responses, ODAC briefing documents, PLR labeling under 21 CFR 201.56/201.57) and **FDA official / reviewer voice** (Integrated Review, Benefit-Risk Framework, preliminary meeting comments, advice letters, PMR/PMC language) | Required for any FDA regulatory document, briefing package, IR response, labeling draft, or mock FDA review |
| [evidence-and-statistics.md](evidence-and-statistics.md) | Statutory standard of substantial evidence, strict rules for `significant` / nominal p-values / `p > α`, relative vs. absolute effect sizes, safety reporting (AE vs. AR under 21 CFR 201.57(c)(7)), ICH E9(R1) estimands, study designs (RCT, non-inferiority, IA/FA, crossover, single-arm, RWE, MAIC/STC/NMA, Project Optimus dose optimization, Accelerated Approval, OS safety assessment, perioperative), and US FDA editorial/typography conventions | Required whenever clinical trial data, endpoints, statistics, safety, or study designs appear |
| [english-style-rules.md](english-style-rules.md) | Three-mode routing (Mode A Drafting / Mode B AI-Draft Polish / Mode C Human-Draft Polish), two-voice register (Sponsor-to-FDA vs. FDA Official/Reviewer), macro anti-AI structure rules, AI overreach audit, Edit Depth, Context Register, Six Hard Rules, English Pattern Library 1–12 (including Pattern 11 over-compression and Pattern 12 AI coinages / non-native phrasing), false-positive guardrails, and Pre-Delivery Checklist | Required for all English tasks |
| [lexicon-jargon.md](lexicon-jargon.md) | Banned AI formulas (Patterns 1–12), FDA-discouraged promotional/subjective terms (21 CFR 201.56/201.57), 5 categories of competitive/investor/clinical jargon, AI coinages & non-native/deferential sponsor pitfalls, `should` vs. `must` modal verb table (21 CFR 10.115), abbreviation whitelist, and legitimate polysemous term whitelist | Required for drafting self-checks and line-by-line polishing |
| [examples.md](examples.md) | Annotated before/after and from-scratch examples (with explicit `[Known Context]` tags to prevent fabrication): Type B question, IR response, Module 2.5.6 Benefit-Risk, Labeling Sections 6 & 14, FDA preliminary response simulation, Mode B AI-draft polish with tiered Change Log, No-Rewrite guardrails, and Mode C human-draft polish | Load when calibrating edit depth, tone, or document formatting |

## Quick Routing

- **Drafting a Briefing Package, IR Response, eCTD Module 2.5, or Labeling (Mode A)**: `fda-document-types.md` + `evidence-and-statistics.md` + `english-style-rules.md` + `lexicon-jargon.md`
- **Simulating FDA Preliminary Comments / Integrated Review / ODAC Critique**: `fda-document-types.md` (Section 2) + `evidence-and-statistics.md` + `lexicon-jargon.md`
- **Polishing an AI-Generated Draft (Mode B)**: `english-style-rules.md` + `lexicon-jargon.md` (+ `evidence-and-statistics.md` / `fda-document-types.md` if data or FDA submission context is present)
- **Polishing a Human Draft (Mode C)**: `english-style-rules.md` (+ `lexicon-jargon.md` and `examples.md` as needed)
- **Optional Deterministic Pre-Screen (long documents)**:
  ```bash
  python3 scripts/lint_medical_en.py path/to/draft.md
  ```

## Companion Chinese Skill

This skill covers **English-majority** text only. For Chinese-majority medical and regulatory text, use the sibling skill `medical-writing-style`.

## Priority Stack (Conflict Resolution)

1. **Evidentiary Accuracy**: Facts, numbers, denominators, absolute effects, endpoints, populations, assessment methods (BICR vs. INV), dates, citations, and uncertainties. Non-negotiable.
2. **Statutory, Regulatory, and Labeling Precision**: FD&C Act / 21 CFR terms, approval pathways, `must` vs. `should` (21 CFR 10.115), AE vs. AR distinctions, and controlled terminology. Non-negotiable.
3. **Statistical Exactness**: Estimands, effect sizes, CIs, exact p-values, multiplicity control, strict control of `significant`, and data maturity. Never weaken or inflate.
4. **Writing Quality Floor (Six Hard Rules)**: Delete filler without deleting information; replace posture with facts; do not turn routine updates into declarations; avoid scripted/marketing narration; never weaken epistemic qualifiers; never compress past comprehension.
5. **Style & Naturalness**: Directness, sentence rhythm, US English consistency, plain writing clarity, and register calibrated to voice and audience. Applied last.
