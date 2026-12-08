# fda-medical-writing-style

An evidence-centered **English** medical and FDA regulatory writing Agent Skill compatible with Claude Code, Codex, GitHub Copilot, and any agent supporting `SKILL.md`.

Built to align with **FDA CDER/CBER/OCE** conventions, **21 CFR 201.56 / 201.57** (non-promotional prescription drug labeling), **21 CFR 10.115** (Good Guidance Practices: `should` vs. `must`), **PDUFA Formal Meetings** guidance, **ICH M4E(R2)** (eCTD Module 2.5 / 2.5.6 Benefit-Risk), **ICH E9(R1)** (Estimands & Intercurrent Events), and modern OCE oncology guidances (Project Optimus, Accelerated Approval, Overall Survival assessment).

> Looking for **Chinese-majority** medical writing? Use the companion skill `medical-writing-style`.

## Supported Voices & Document Types

1. **Sponsor-to-FDA Communications (`Voice 1`)**:
   - Formal Meeting Requests & Briefing Packages (`Type A`, `Type B`, `Type B [EOP]`, `Type C`, `Type D`, `INTERACT`) — enforces ≤10 numbered questions, no lettered subparts (`1a/1b`), discipline grouping, and `Sponsor Position` blocks
   - Information Request (`IR`) & Discipline Review Letter (`DRL`) responses
   - eCTD Module 2.5 Clinical Overview (`2.5.6` Benefit-Risk), Module 2.7.3/2.7.4 summaries, and Module 5.3.5.3 ISE/ISS cross-references
   - Expedited Program requests (`FTD`, `BTD`, `RMAT`, `Priority Review`, `Accelerated Approval`), `SPA`, `CRL` responses, and `ODAC` briefing documents
   - Draft US Prescribing Information (`USPI` / PLR Sections 1, 2, 5, 6, 14)
2. **FDA Official / Reviewer Style (`Voice 2` — clearly labeled as simulated)**:
   - CDER/OCE Integrated Review & 4-dimension Benefit-Risk Framework
   - Preliminary meeting comments, advice letters, mock ODAC critiques, and PMR/PMC wording
3. **Medical / Scientific Executive**:
   - Internal governance briefs, advisory prep, and evidence-anchored slide copy

## Three Operational Modes

- **Mode A — Direct Drafting**: Generates new text from bullets, PDFs, or multi-source notes with macro anti-AI structure rules (bottom line up front, no symmetric recaps, no table narration, no bold-bullet waterfalls, `[To verify: ...]` gap markers).
- **Mode B — AI-Draft Polish**: Polishes previously AI-generated drafts. Disables `Human Signals` preservation, cuts tautologies and repetitive framing, strips 21 CFR 201.57 promotional adjectives / 5-category jargon / AI coinages / UK spelling, flags AI evidentiary overreach, and outputs a **tiered Change Log**.
- **Mode C — Human-Draft Polish**: Minimal-edit polishing for human-authored drafts, preserving authentic voice matched to register (`Internal`, `Moderate`, or `Strict`).

## Repository Layout

```text
fda-medical-writing-style/
├─ SKILL.md                                # Main router: 3 modes, 2 voices, priority stack, templates, guardrails
├─ README.md                               # Overview, installation, usage examples
├─ CHANGELOG.md                            # Release notes
├─ agents/
│  └─ openai.yaml                          # Agent interface config (Codex / OpenAI)
├─ references/
│  ├─ fda-writing-style.md                 # Master index & quick-routing table
│  ├─ fda-document-types.md                # Sponsor-to-FDA & FDA official templates and voice rules
│  ├─ evidence-and-statistics.md           # Substantial evidence, "significant" rules, ICH E9(R1), study designs, US editorial style
│  ├─ english-style-rules.md               # 3-mode rules, macro anti-AI structure, Edit Depth, Patterns 1–12, checklist
│  ├─ lexicon-jargon.md                    # Modal verbs (21 CFR 10.115), banned formulas, 21 CFR 201.57 bans, 5-cat jargon, coinages, whitelists
│  └─ examples.md                          # Annotated examples (Type B Q, IR response, USPI, mock FDA response, Mode A/B/C, No-Rewrite)
├─ scripts/
│  ├─ lint_medical_en.py                   # Zero-dependency Python advisory linter (incl. US vs. UK spelling & modal checks)
│  └─ sync_skills.sh                       # Local multi-agent sync script (defaults to --dry-run)
└─ evals/
   └─ cases.md                             # 16 manual regression test cases
```

## Installation

Copy or symlink this folder into your agent's user-level skills directory as `fda-medical-writing-style`:

| Tool | macOS / Linux | Windows |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/fda-medical-writing-style` | `%USERPROFILE%\.claude\skills\fda-medical-writing-style` |
| Codex | `~/.codex/skills/fda-medical-writing-style` | `%USERPROFILE%\.codex\skills\fda-medical-writing-style` |
| GitHub Copilot | `~/.copilot/skills/fda-medical-writing-style` | `%USERPROFILE%\.copilot\skills\fda-medical-writing-style` |

Sync helper (defaults to dry-run preview; add `--apply` to write):

```bash
bash scripts/sync_skills.sh ~/.codex/skills/fda-medical-writing-style
bash scripts/sync_skills.sh --apply ~/.codex/skills/fda-medical-writing-style
```

## Usage Examples

**1. Direct Drafting — Type B (EOP2) Briefing Package Question (Mode A, Sponsor Voice):**
```text
Use fda-medical-writing-style to draft 3 Clinical questions and Sponsor Positions for our Type B (EOP2) briefing package from the attached Phase 2 summary. Mark missing data as [To verify].
```

**2. Polishing an AI-Generated Draft (Mode B):**
```text
This eCTD Module 2.5.6 draft was generated by AI. Use fda-medical-writing-style (Mode B) to remove promotional terms, jargon, coinages, and repetition, fix any must/should or statistical issues, flag unsupported claims, and provide a tiered Change Log.
```

**3. Simulated FDA Preliminary Comments (Voice 2):**
```text
Use fda-medical-writing-style in simulated FDA reviewer voice to critique these Type C briefing questions and draft mock preliminary responses following CDER/OCE conventions.
```

**4. Advisory Linter Pre-Screen (Optional):**
```bash
python3 scripts/lint_medical_en.py path/to/briefing_package.md
python3 scripts/lint_medical_en.py --format markdown path/to/draft.md
cat draft.txt | python3 scripts/lint_medical_en.py -
```

## Disclaimer

This skill addresses **language, structure, and evidentiary framing**. It does not provide legal advice, replace regulatory/biostatistical review, or verify underlying clinical source data. Always confirm active procedures and guidance requirements against fda.gov prior to submission.
