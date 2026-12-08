#!/usr/bin/env python3
"""Zero-dependency advisory linter for English FDA medical & regulatory writing.

Checks for:
- AI filler, metadiscourse, corporate buzzwords, hedging pile-ups
- FDA-discouraged promotional / subjective claims (21 CFR 201.56 / 201.57)
- Modal verb misuse citing non-binding guidance as law (21 CFR 10.115)
- Lettered PDUFA meeting subquestions (e.g., Question 1a)
- Five categories of competitive, investor, and clinical jargon
- AI coinages, harsh abbreviations, and non-native / deferential Sponsor tone
- Unguarded statistical terms ("significant", "robust", "p = 0.000")
- Over-compression markers and agency/pathway slashes
- UK vs. US English spellings (FDA submissions require US English)
- Mixed Phase notation (Phase 3 vs. Phase III) and ASCII >= / <=
- Optional contractions check (--strict-register) for formal FDA submissions

Output is advisory: adjudicate every finding in context using SKILL.md and references/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class Rule:
    rule_id: str
    category: str
    severity: str  # high | review | style
    pattern: re.Pattern[str]
    suggestion: str
    exclude_context: re.Pattern[str] | None = None
    strict_register_only: bool = False


@dataclass
class Finding:
    file: str
    line: int
    col: int
    rule_id: str
    category: str
    severity: str
    match: str
    suggestion: str
    snippet: str


def _phrase_re(phrases: Iterable[str], flags: int = re.IGNORECASE) -> re.Pattern[str]:
    ordered = sorted(phrases, key=len, reverse=True)
    parts = [r"\b" + re.escape(p) + r"\b" for p in ordered]
    return re.compile("|".join(parts), flags)


UK_TO_US = {
    "tumour": "tumor",
    "tumours": "tumors",
    "randomised": "randomized",
    "randomisation": "randomization",
    "analyse": "analyze",
    "analysed": "analyzed",
    "analysing": "analyzing",
    "haematologic": "hematologic",
    "haematological": "hematological",
    "oedema": "edema",
    "diarrhoea": "diarrhea",
    "anaemia": "anemia",
    "leukaemia": "leukemia",
    "paediatric": "pediatric",
    "paediatrics": "pediatrics",
    "oesophageal": "esophageal",
    "favour": "favor",
    "favoured": "favored",
    "favourable": "favorable",
    "unfavourable": "unfavorable",
    "centre": "center",
    "centres": "centers",
    "multicentre": "multicenter",
    "programme": "program",
    "programmes": "programs",
    "characterised": "characterized",
    "characterisation": "characterization",
    "utilised": "utilized",
    "optimise": "optimize",
    "optimised": "optimized",
    "optimisation": "optimization",
    "metastasised": "metastasized",
    "localised": "localized",
    "immunohaematology": "immunohematology",
}


RULES: list[Rule] = [
    # --- 1. AI Formulas & Metadiscourse ---
    Rule(
        "AI-01",
        "AI Formula / Throat-Clearing & Inflation",
        "high",
        _phrase_re(
            [
                "in recent years, the treatment landscape",
                "pivotal milestone",
                "paradigm shift",
                "paves the way",
                "paving the way",
                "poised to transform",
                "poised to revolutionize",
                "poised for approval",
                "underscores the importance",
                "underscores the critical",
                "highlights the critical importance",
                "delve into",
                "let us examine",
            ]
        ),
        "Delete throat-clearing/posture; open directly with the clinical fact, data, or regulatory issue.",
    ),
    Rule(
        "AI-02",
        "AI Formula / Metadiscourse",
        "high",
        _phrase_re(
            [
                "it is worth noting that",
                "it should be noted that",
                "it is important to emphasize that",
                "it is important to note that",
                "taken together",
                "collectively, these data",
                "this section will discuss",
                "this section provides an overview",
            ]
        ),
        "Remove metadiscourse and lead with the subject and evidence.",
    ),
    Rule(
        "AI-03",
        "AI Formula / Evaluative Adverbs",
        "review",
        re.compile(r"(?:^|[.!?]\s+)(?:Notably|Crucially|Importantly|Interestingly|Clearly|Remarkably),"),
        "Consider deleting the evaluative opener and letting the data carry importance.",
    ),
    Rule(
        "AI-04",
        "AI Formula / Corporate Buzzwords",
        "review",
        _phrase_re(
            [
                "leverage",
                "leveraging",
                "synergize",
                "holistic",
                "actionable insights",
                "tapestry",
                "ecosystem",
                "end-to-end",
                "empower",
                "deliver value",
                "streamline",
            ]
        ),
        "Prefer plain, concrete regulatory/scientific verbs (e.g., use, apply, combine, integrated).",
    ),
    Rule(
        "AI-05",
        "AI Formula / Vague Attribution",
        "high",
        _phrase_re(
            [
                "studies have shown",
                "multiple studies suggest",
                "multiple studies demonstrate",
                "experts agree",
                "growing evidence suggests",
                "it is widely recognized",
                "clinical consensus holds",
                "guidelines generally support",
            ]
        ),
        "Cite the exact trial name, publication/year, or guideline edition; otherwise flag [To verify: missing citation].",
    ),
    Rule(
        "AI-06",
        "AI Formula / Hedging Pile-Up",
        "high",
        re.compile(
            r"\b(?:may potentially|might potentially|could potentially|somewhat suggests?|"
            r"to some extent it is possible|in a certain sense|may possibly)\b",
            re.IGNORECASE,
        ),
        "Replace stacked empty hedges with a single precise epistemic qualifier tied to study scope.",
    ),
    Rule(
        "AI-07",
        "AI Formula / Press-Release Ending",
        "high",
        _phrase_re(
            [
                "holds great promise",
                "bright future",
                "bright outlook",
                "exciting advancement",
                "exciting option",
                "eagerly awaited",
                "well positioned for approval",
            ]
        ),
        "Stop on the last factual point, concrete uncertainty, or next regulatory milestone.",
    ),
    # --- 2. 21 CFR 201.56 / 201.57 Promotional & Nonspecific Safety ---
    Rule(
        "CFR-SAFE",
        "21 CFR 201.57(c)(7) / Nonspecific Safety",
        "high",
        _phrase_re(
            [
                "well tolerated",
                "well-tolerated",
                "generally well tolerated",
                "generally safe",
                "proven safe",
                "clean safety profile",
                "benign safety profile",
                "favorable safety profile",
                "acceptable safety profile",
                "manageable safety profile",
                "manageable toxicity",
                "no unexpected safety issues",
                "tolerated it easily",
            ]
        ),
        "Report exact frequencies by arm (Grade ≥3, serious, fatal, discontinuation, dose modification) and exposure duration.",
    ),
    Rule(
        "CFR-PROMO",
        "21 CFR 201.56/201.57 / Promotional Adjective",
        "high",
        _phrase_re(
            [
                "well-designed",
                "landmark trial",
                "potent",
                "dramatic",
                "dramatically",
                "remarkable",
                "striking",
                "impressive",
                "promising",
                "encouraging",
                "compelling",
                "highly significant",
                "very significant",
                "broadly effective",
                "effective across all patients",
                "exciting",
                "revolutionary",
                "proves",
                "proven",
                "establishes definitively",
                "confirmed definitively",
            ]
        ),
        "Replace subjective/promotional terms with objective trial design facts, effect sizes, 95% CIs, and exact p-values.",
    ),
    Rule(
        "CFR-PIVOTAL",
        "21 CFR 201.57 / 'Pivotal' (Review in Labeling)",
        "review",
        re.compile(r"\bpivotal\s+(?:study|trial|phase)\b", re.IGNORECASE),
        "Avoid 'pivotal study/trial' in USPI Section 14 labeling; describe exact design (e.g., randomized, controlled Phase 3 trial).",
    ),
    Rule(
        "CFR-BTD",
        "Regulatory Term / 'Breakthrough' (Verify BTD)",
        "review",
        re.compile(r"\bbreakthrough\b", re.IGNORECASE),
        "Reserve 'breakthrough' strictly for FDA Breakthrough Therapy designation; otherwise use neutral language.",
        exclude_context=re.compile(r"breakthrough\s+therapy", re.IGNORECASE),
    ),
    # --- 3. 21 CFR 10.115 Modal Precision & PDUFA Questions ---
    Rule(
        "MODAL-01",
        "21 CFR 10.115 / Guidance-as-Law Error",
        "high",
        re.compile(
            r"\b(?:FDA\s+)?guidance(?:s)?\s+(?:document\s+)?(?:requires?|mandates?|obligates?|forces?)\b",
            re.IGNORECASE,
        ),
        "FDA guidances are non-binding under 21 CFR 10.115(d); use 'recommends' / 'should' unless citing a statute or 21 CFR regulation.",
    ),
    Rule(
        "PDUFA-Q",
        "PDUFA Meeting / Lettered Subquestion",
        "review",
        re.compile(r"(?:\bQuestion\s+\d+[a-z]\b|\(\d+[a-z]\))", re.IGNORECASE),
        "Per PDUFA Formal Meetings guidance, number subquestions separately (1, 2, 3) rather than 1a, 1b, 1c (cap ≤10 total).",
    ),
    # --- 4. Five Categories of Competitive / Investor / Clinical Jargon ---
    Rule(
        "JARGON-BD",
        "Jargon / Investor & BD Pitch",
        "high",
        _phrase_re(
            [
                "best-in-class",
                "gold standard",
                "game-changer",
                "game-changing",
                "practice-changing",
                "blockbuster",
                "commercial upside",
                "crowded space",
                "crowded arena",
                "red ocean",
                "blue ocean",
                "white space",
                "moat",
                "differentiation play",
                "value proposition",
                "de-risked",
                "first-mover advantage",
                "fast follower",
                "front-runner",
                "laggard",
                "leapfrog",
                "unlock value",
                "inflection point",
                "moving target",
                "window of opportunity",
                "commercial window",
            ]
        ),
        "Replace investor/BD phrasing with factual clinical context, approved therapies, design differences, or milestones.",
    ),
    Rule(
        "JARGON-WIN",
        "Jargon / 'Window' (Verify Clinical vs. Commercial)",
        "review",
        re.compile(r"\bwindow\b", re.IGNORECASE),
        "If referring to commercial/competitive timing, replace with exact dates/milestones; keep clinical protocol windows.",
        exclude_context=re.compile(
            r"\b(?:visit|assessment|dosing|treatment|therapeutic|safety|washout|screening|observation|eligibility|follow-up|time)\s+window\b",
            re.IGNORECASE,
        ),
    ),
    Rule(
        "JARGON-CLIN",
        "Jargon / Informal Clinical Shorthand",
        "high",
        _phrase_re(
            [
                "chemo backbone",
                "chemotherapy backbone",
                "long tail",
                "tail of the curve",
                "plateauing tail",
                "curves separated early",
                "hugging curves",
                "naked monotherapy",
                "salvage fallback",
                "add-on play",
                "de-escalation play",
                "IO-IO",
                "IO-chemo",
                "TKI-chemo",
            ]
        ),
        "Use standard regimen names (e.g., background/platinum-based chemotherapy), landmark OS rates, and KM descriptions.",
    ),
    Rule(
        "JARGON-RANK",
        "Jargon / Ranking & Approval Prediction",
        "high",
        _phrase_re(
            [
                "benchmark",
                "yardstick",
                "strongest evidence",
                "hardest data",
                "weak spot",
                "Achilles' heel",
                "crushed",
                "outshone",
                "defeated",
                "narrowly missed",
                "fell just short",
                "near miss",
                "failed spectacularly",
                "high probability of approval",
                "slam dunk",
                "green light",
                "clear path to approval",
                "will be approved",
                "low regulatory risk",
                "no regulatory hurdles",
                "FDA will accept",
                "FDA will approve",
                "guarentee approval",
                "guarantee approval",
            ]
        ),
        "State endpoint, effect size, 95% CI, maturity, and approval status; never predict an FDA review outcome.",
    ),
    Rule(
        "JARGON-WAR",
        "Jargon / War & Sports Metaphor",
        "high",
        _phrase_re(
            [
                "battleground",
                "showdown",
                "armamentarium",
                "arsenal",
                "ammunition",
                "silver bullet",
                "trump card",
                "dark horse",
                "defending champion",
                "turf",
                "carve out",
            ]
        ),
        "Use neutral clinical/regulatory terminology (target indication, available therapies, investigational pipeline).",
    ),
    Rule(
        "JARGON-STAT",
        "Statistical / Magnitude Exaggeration",
        "high",
        _phrase_re(
            [
                "doubled",
                "tripled",
                "halved",
                "slashed",
                "slashing",
                "plummeted",
                "skyrocketed",
                "marginally significant",
                "borderline significant",
                "approached significance",
                "approaching significance",
                "trend toward significance",
                "trended toward significance",
                "strong trend",
                "marginal benefit",
            ]
        ),
        "Report exact arm values, 95% CI, and exact p-value; for p > α state 'did not reach statistical significance'.",
    ),
    Rule(
        "STAT-SIG",
        "Statistics / 'Significant' (Verify Multiplicity)",
        "review",
        re.compile(r"\bsignificant(?:ly)?\b", re.IGNORECASE),
        "Confirm endpoint passed a prespecified, multiplicity-controlled test; if nominal or descriptive, remove 'significant'.",
        exclude_context=re.compile(
            r"\b(?:statistically|clinically|not|marginally|borderline|highly|very)\s+significant|"
            r"statistical\s+significance|significance\s+level|trend\w*\s+toward\s+significan|"
            r"approach\w*\s+significan",
            re.IGNORECASE,
        ),
    ),
    Rule(
        "STAT-ROBUST",
        "Statistics / 'Robust' (Verify Context)",
        "review",
        re.compile(r"\brobust\b", re.IGNORECASE),
        "Keep 'robust' for sensitivity/assumption analyses; replace with exact data if praising efficacy casually.",
        exclude_context=re.compile(
            r"robust\s+across|sensitivity\s+analys\w*\s+(?:were\s+)?robust|robust\s+to\s+missing",
            re.IGNORECASE,
        ),
    ),
    Rule(
        "STAT-PZERO",
        "Statistics / Invalid p = 0.000",
        "high",
        re.compile(r"\bp\s*=\s*0\.0{2,}\b", re.IGNORECASE),
        "Never write p = 0.000; use p < 0.001 or p < 0.0001 per source precision.",
    ),
    # --- 5. Pattern 12: AI Coinages, Harsh Abbreviations & Sponsor Tone ---
    Rule(
        "COIN-01",
        "Pattern 12 / AI Coinage",
        "high",
        _phrase_re(
            [
                "evidence penetration",
                "evidence-penetration",
                "safety cleanliness",
                "durability runway",
                "regulatory optionality",
                "readout velocity",
                "data granularity",
                "commercial stickiness",
                "de-risking inflection",
                "dual-engine",
                "sandwich strategy",
                "sandwich approach",
                "backbone-plus",
            ]
        ),
        "Unpack synthetic buzzwords into plain subject-verb-object regulatory English (Source-Check Test).",
    ),
    Rule(
        "COIN-02",
        "Pattern 12 / Harsh or Informal Abbreviation",
        "high",
        re.compile(
            r"\b(?:mets|tox|ppx|subQ|combo|combos|pts)\b|"
            r"(?<!IO-)(?<!TKI-)\bchemo\b(?!-free|\s+backbone)",
            re.IGNORECASE,
        ),
        "Spell out formally in regulatory prose (metastases, toxicity, prophylaxis, subcutaneous, combination, patients, chemotherapy).",
    ),
    Rule(
        "SPON-TONE",
        "Pattern 12 / Non-Native or Over-Deferential Tone",
        "high",
        _phrase_re(
            [
                "kindly request",
                "kindly ask",
                "kindly approve",
                "earnestly hope",
                "kind permission",
                "we strongly believe",
                "obviously",
                "as FDA already knows",
                "as the Agency well knows",
                "as already stated in our original submission",
                "reach the FDA standard",
                "prove effective",
                "double endpoints reached",
                "accelerate the listing",
                "heavily pretreated",
            ]
        ),
        "Use neutral, evidence-anchored Sponsor phrasing (e.g., 'Does the Agency agree...', exact median prior lines).",
    ),
    # --- 6. Pattern 11: Over-Compression & Slashes ---
    Rule(
        "COMP-01",
        "Pattern 11 / Arrow Replacing Logic",
        "high",
        re.compile(r"→|->"),
        "Replace arrows with explicit words/predicates (do not invent unstated causal links).",
    ),
    Rule(
        "COMP-02",
        "Pattern 11 / Merged Agency or Pathway Slash",
        "review",
        re.compile(
            r"\b(?:FDA/EMA|EMA/FDA|FDA/NMPA|NMPA/FDA|accelerated/conditional|conditional/accelerated)\b",
            re.IGNORECASE,
        ),
        "Separate distinct regulatory agencies and statutory pathways rather than merging with a slash.",
    ),
    # --- 7. US vs. UK Spelling & Typography ---
    Rule(
        "TYPO-01",
        "Typography / ASCII Comparison Operator",
        "style",
        re.compile(r">=|<="),
        "Replace >= / <= with ≥ / ≤.",
    ),
    Rule(
        "REG-CONTRACT",
        "Strict Register / Contraction",
        "review",
        re.compile(
            r"\b(?:don't|doesn't|didn't|isn't|aren't|wasn't|weren't|won't|wouldn't|"
            r"can't|couldn't|shouldn't|haven't|hasn't|hadn't|it's|we're|we've|they're|that's)\b",
            re.IGNORECASE,
        ),
        "Avoid contractions in Strict FDA submissions; write the full form (e.g., do not, is not).",
        strict_register_only=True,
    ),
]

UK_PATTERN = _phrase_re(UK_TO_US.keys())


def _strip_inline_code(line: str) -> str:
    return re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)


def scan_text(
    text: str,
    filename: str,
    skip_code: bool = True,
    skip_inline_code: bool = False,
    strict_register: bool = False,
) -> list[Finding]:
    findings: list[Finding] = []
    lines = text.splitlines()
    in_fence = False
    in_frontmatter = False

    arabic_phase_lines: list[int] = []
    roman_phase_lines: list[int] = []

    for idx, raw_line in enumerate(lines, start=1):
        stripped = raw_line.strip()

        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue

        if skip_code and stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue

        line = _strip_inline_code(raw_line) if skip_inline_code else raw_line

        if re.search(r"\bPhase\s+[1-4]\b", line, re.IGNORECASE):
            arabic_phase_lines.append(idx)
        if re.search(r"\bPhase\s+(?:I|II|III|IV)\b", line):
            roman_phase_lines.append(idx)

        for rule in RULES:
            if rule.strict_register_only and not strict_register:
                continue
            for m in rule.pattern.finditer(line):
                if rule.exclude_context is not None:
                    win_start = max(0, m.start() - 32)
                    win_end = min(len(line), m.end() + 32)
                    if rule.exclude_context.search(line[win_start:win_end]):
                        continue
                s_start = max(0, m.start() - 22)
                s_end = min(len(raw_line), m.end() + 22)
                findings.append(
                    Finding(
                        file=filename,
                        line=idx,
                        col=m.start() + 1,
                        rule_id=rule.rule_id,
                        category=rule.category,
                        severity=rule.severity,
                        match=m.group(0).strip(),
                        suggestion=rule.suggestion,
                        snippet=raw_line[s_start:s_end].strip(),
                    )
                )

        for m in UK_PATTERN.finditer(line):
            uk = m.group(0)
            us = UK_TO_US.get(uk.lower(), uk)
            s_start = max(0, m.start() - 20)
            s_end = min(len(raw_line), m.end() + 20)
            findings.append(
                Finding(
                    file=filename,
                    line=idx,
                    col=m.start() + 1,
                    rule_id="SPELL-UK",
                    category="Editorial / UK Spelling (Use US English)",
                    severity="style",
                    match=uk,
                    suggestion=f"Use US English spelling for FDA submissions: '{us}'.",
                    snippet=raw_line[s_start:s_end].strip(),
                )
            )

    if arabic_phase_lines and roman_phase_lines:
        findings.append(
            Finding(
                file=filename,
                line=roman_phase_lines[0],
                col=1,
                rule_id="TYPO-02",
                category="Typography / Mixed Phase Notation",
                severity="style",
                match=f"Phase 1/2/3 (line {arabic_phase_lines[0]}) vs. Phase I/II/III (line {roman_phase_lines[0]})",
                suggestion="Standardize trial phase notation across the document (default: Phase 1, Phase 2, Phase 3).",
                snippet="",
            )
        )

    findings.sort(key=lambda f: (f.file, f.line, f.col, f.rule_id))
    return findings


def format_text(findings: list[Finding]) -> str:
    if not findings:
        return "OK: No lexicon or formatting hits found (still perform manual/model evidentiary review)."
    counts = Counter(f.severity for f in findings)
    out = [
        f"Total hits: {len(findings)} (high: {counts['high']}, review: {counts['review']}, style: {counts['style']})",
        "-" * 78,
    ]
    for f in findings:
        out.append(f"[{f.severity.upper():6}] {f.file}:{f.line}:{f.col} ({f.rule_id} · {f.category}) -> `{f.match}`")
        if f.snippet:
            out.append(f"         Context: ...{f.snippet}...")
        out.append(f"         Suggest: {f.suggestion}")
    return "\n".join(out)


def format_markdown(findings: list[Finding]) -> str:
    if not findings:
        return "No lexicon or formatting hits found (still perform evidentiary review)."
    counts = Counter(f.severity for f in findings)
    lines = [
        f"Total hits: **{len(findings)}** (`high`: {counts['high']}, `review`: {counts['review']}, `style`: {counts['style']}). Advisory hits—adjudicate in context:",
        "",
        "| Location | Severity | Rule | Match | Suggestion |",
        "| --- | --- | --- | --- | --- |",
    ]
    for f in findings:
        m_esc = f.match.replace("|", "\\|")
        s_esc = f.suggestion.replace("|", "\\|")
        lines.append(f"| `{f.file}:{f.line}` | `{f.severity}` | {f.rule_id} ({f.category}) | `{m_esc}` | {s_esc} |")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Advisory linter for fda-medical-writing-style (English FDA regulatory & medical texts)"
    )
    parser.add_argument("inputs", nargs="+", help="File paths to scan, or `-` for stdin")
    parser.add_argument("--format", choices=("text", "markdown", "json"), default="text")
    parser.add_argument("--include-code", action="store_true", help="Also scan fenced Markdown code blocks")
    parser.add_argument("--skip-inline-code", action="store_true", help="Skip backtick-enclosed inline code spans")
    parser.add_argument(
        "--strict-register",
        action="store_true",
        help="Also flag English contractions (recommended for formal FDA submissions)",
    )
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 if any `high` finding is present")
    args = parser.parse_args(argv)

    all_findings: list[Finding] = []
    for item in args.inputs:
        if item == "-":
            all_findings.extend(
                scan_text(
                    sys.stdin.read(),
                    "<stdin>",
                    skip_code=not args.include_code,
                    skip_inline_code=args.skip_inline_code,
                    strict_register=args.strict_register,
                )
            )
        else:
            p = Path(item)
            if not p.is_file():
                print(f"Error: file not found: {item}", file=sys.stderr)
                return 2
            all_findings.extend(
                scan_text(
                    p.read_text(encoding="utf-8"),
                    str(p),
                    skip_code=not args.include_code,
                    skip_inline_code=args.skip_inline_code,
                    strict_register=args.strict_register,
                )
            )

    if args.format == "json":
        print(json.dumps([asdict(f) for f in all_findings], ensure_ascii=False, indent=2))
    elif args.format == "markdown":
        print(format_markdown(all_findings))
    else:
        print(format_text(all_findings))

    if args.strict and any(f.severity == "high" for f in all_findings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
