# Changelog

## v1.0.0 (2026-12-08)

Initial release of the English FDA medical & regulatory writing skill (`fda-medical-writing-style`), designed as the English companion to `medical-writing-style`.

### Highlights
- **Dual-Voice Architecture**: Supports both **Sponsor-to-FDA communications** (Type A/B/B[EOP]/C/D/INTERACT briefing packages, IR/DRL responses, eCTD Module 2.5/2.7, expedited program requests, CRL responses, ODAC briefing documents, USPI PLR labeling) and clearly labeled **simulated FDA official / reviewer voice** (Integrated Reviews, 4-dimension Benefit-Risk Framework, preliminary meeting comments, PMR/PMC language).
- **Three-Mode Routing**: Direct Drafting (`Mode A`), AI-Draft Polish (`Mode B`, with `Human Signals` off, anti-bloat cleanup, mandatory AI overreach audit, and tiered Change Log), and Human-Draft Polish (`Mode C`, minimal edits across `Internal` / `Moderate` / `Strict` registers).
- **FDA Regulatory & Statistical Rigor**: Grounded in 21 CFR 201.56/201.57 (non-promotional labeling; banning `well tolerated`, `safe`, `manageable`, `pivotal` in USPI Section 14), 21 CFR 10.115 (`must`/`required` vs. `should`/`recommends`), PDUFA Formal Meetings guidance (`≤10` separately numbered questions), ICH M4E(R2) Module 2.5.6, ICH E9(R1) estimands, and OCE oncology guidances (Project Optimus, Accelerated Approval, OS safety evaluation).
- **Comprehensive Lexical Guardrails & Anti-Coinage Rules**: 12 English style patterns (including Pattern 11 over-compression and Pattern 12 AI coinages / non-native & overly deferential sponsor pitfalls), 5 categories of competitive/investor/clinical jargon, US English spelling checks, and legitimate polysemous term whitelists.
- **Tooling & Evals**: Zero-dependency Python linter (`scripts/lint_medical_en.py`), safe sync helper (`scripts/sync_skills.sh`), and 16 regression eval cases (`evals/cases.md`).
