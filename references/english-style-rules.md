# English Style Rules, Three-Mode Routing, and Pattern Library (1–12)

This guide covers English-body medical and FDA regulatory writing: direct drafting, polishing AI-generated drafts, and polishing human-authored drafts. The goal is never stylistic ornament or arbitrary brevity; it is **evidence-centered, legally precise, readable, non-promotional prose**.

---

## 1. Three-Mode Routing (Select Before Writing)

| Dimension | Mode A: Direct Drafting | Mode B: AI-Draft Polish | Mode C: Human-Draft Polish |
| --- | --- | --- | --- |
| **Trigger** | User asks to draft new text from topics, bullets, PDFs, abstracts, or source notes | User says the draft is AI-generated; OR draft displays clustered AI markers (formulaic transitions, symmetric recaps, marketing/jargon clusters, synthetic polish, no grounded human idiosyncrasy) | User says the draft was written by themselves or their team; OR text carries authentic internal project voice / specific operational phrasing |
| **Voice Preservation (`Human Signals`)** | N/A (no author sentences; never fabricate casual voice) | **OFF** (do not preserve a prior model's buzzwords, coined terms, parenthetical filler, or synthetic warmth) | **ON** (preserve calibrated to Context Register: Internal / Moderate / Strict) |
| **Edit Scope** | Draft cleanly + internal self-audit before delivery | Remove AI bloat/redundancy, merge repetitive sentences, break uniform sentence lengths and cookie-cutter paragraph frames | Default **Polish** (minimal edits; keep clear sentences untouched; do not reorder paragraphs or compress length) |
| **Promotional Terms, Jargon & Coinages** | Avoid while drafting; verify before output | Replace line by line (overrides "leave clear sentences alone") | Replace line by line (in Internal register only, preserve confirmed team-standard terms and flag them) |
| **AI Overreach Audit** | Mark missing facts `[To verify: missing X]` | **Mandatory**: flag unsupported claims, causal creep, missing denominators/absolute effects, unguarded `significant`, internal inconsistencies | Flag evidentiary overreach, `must`/`should` errors, or controlled-term conflicts for author decision |
| **Change Log** | Omit; include **Information Gaps / To-Verify List** if data are missing | **Tiered**: line-by-line table for evidence/regulatory/statistical fixes + grouped summary for style/jargon cleanup | Line-by-line table for any edit touching numbers, endpoints, populations, dates, citations, qualifiers, modals, or regulatory terms |

**When draft origin is ambiguous**:
- Clustered AI filler, promotional adjectives, competitive jargon, or coined terms with no authentic internal phrasing → default to **Mode B (AI-Draft Polish)**.
- Clear internal operational facts with natural direct human phrasing and unspecified audience → default to **Mode C (Human-Draft Polish)**, keep plain wording intact, and note that origin/register were unspecified (offer a Strict FDA pass if destined for submission).

---

## 2. Two-Axis Register (Voice × Context)

### Voice Axis
- **Sponsor-to-FDA**: Third-person formal (`the Sponsor` / `the Applicant` / `the Agency`), respectful, direct, non-defensive, non-deferential.
- **FDA Official / Reviewer**: Third-person analytical (`FDA recommends...`, `the review team noted...`), issue-driven, strict `should` vs. `must` separation. Always mark simulated reviewer text as a simulation.
- **Medical / Scientific Executive**: Direct clinical/scientific prose for internal governance, congress decks, advisory prep, or evidence summaries.

### Context Register Axis (for Mode C preservation & overall formality)

| Register | Document Contexts | Permitted Signals | Disallowed |
| --- | --- | --- | --- |
| **Strict** | FDA briefing packages, IR/DRL responses, eCTD Modules 2.5/2.7, labeling (USPI), IND/NDA/BLA cover letters, CRL responses, ODAC docs, FDA-voice reviews | Uneven paragraph lengths driven by evidence; repeating exact technical terms; ending on facts; explicit statements of uncertainty | Contractions (`don't`, `isn't`), colloquialisms, first-person `I`/`we` (except narrow signed cover-letter conventions), casual parentheticals, slang, emojis, exclamation marks |
| **Moderate** | Site/investigator letters, CRO correspondence, executive clinical updates, slide speaker notes, internal governance memos | All Strict items + `we` as an explicit actor where natural + concise clarifying parentheticals | Slang, emotional commentary, marketing adjectives, telegraphic fragments in body prose |
| **Internal** *(Mode C only)* | Internal study-team status updates, working meeting minutes, review trackers | All Moderate items + author's plain operational wording (`mismatch`, `still pending from site`, `unclear whether`) + candid uncertainty | Jokes, sarcasm, unsupported speculation disguised as clinical conclusion, undisclosed AI hype |

*(Note: Contractions are never permitted in Strict FDA submissions.)*

---

## 3. Mode A Rules: Macro Anti-AI Structure for Direct Drafting

Avoiding banned words is not enough when drafting from scratch. Prevent **document-level AI templates**:

1. **Lead every section with its conclusion or answer** (bottom line up front). Do not open sections with `"In recent years, the treatment landscape of [disease] has evolved rapidly..."` or `"This section provides an overview of..."`.
2. **Ban symmetric mini-conclusions**: Do not end every subsection with `"In summary..."`, `"Overall, these findings highlight..."`, or `"Collectively, this underscores..."`. Stop on the last factual point unless a concrete next step, uncertainty, or regulatory implication follows.
3. **Allow asymmetric length**: High-stakes evidence or major review issues merit multiple paragraphs; minor points take one or two sentences. Do not force equal word counts across sections or pad lists to three items.
4. **Separate tables from prose**: Put dense numerical matrices (arm-by-arm baseline, efficacy, safety frequencies) into compact tables. Use prose to explain design context, primary findings, key differences, limitations, and regulatory relevance—do **not** narrate every cell in the table sequentially.
5. **Avoid bold-lead bullet waterfalls**: Do not turn analytical sections (e.g., Benefit-Risk assessment, IR rationales) into endless `- **Topic:** One-sentence takeaway.` lists. Use cohesive paragraphs for reasoning and trade-offs; reserve bullets for true enumerations, criteria, endpoints, or checklists.
6. **Synthesize multi-source inputs transparently**:
   - Cite source and data cutoff date for every key metric.
   - Never blend readouts from different cutoffs of the same trial without explicitly separating them (e.g., `IA1 [2025 ASCO] vs. final analysis [2026 NEJM]`).
   - When two sources disagree, report **both** values and flag the discrepancy—never silently pick one.
7. **Flag gaps instead of inventing**: Insert `[To verify: missing X]` inline and collect all gaps in a short end-of-document list. Never estimate p-values, CIs, medians, denominators, or cutoff dates.
8. **Run an internal self-audit** against `lexicon-jargon.md` and Patterns 1–12 before returning the draft.

---

## 4. Mode B Rules: Polishing AI-Generated Drafts

### 4.1 Remove AI Bloat & Structural Sameness
- **Eliminate tautological restatements**: When sentence 2 merely paraphrases sentence 1 without adding data (`"...improved PFS (HR 0.68). In other words, the regimen demonstrated meaningful delay in disease progression."`), delete the echo.
- **Collapse cross-section repetition**: AI drafts often copy the same claim into the intro, body, and conclusion nearly verbatim. Keep the structured answer up front and the detailed evidence in the body; cut empty echoing.
- **Break uniform cadence**: Vary sentence length organically (short sentences for main findings or decisions; longer sentences only where conditions, covariates, or caveats belong). Dismantle robotic "background → 3 parallel bullets → upbeat wrap-up" blocks.
- **Do not protect prior AI prose**: Replace a previous model's colloquialisms, invented framework names, promotional adjectives, and ungrounded parentheticals without hesitation.

### 4.2 Mandatory AI Overreach Audit (Never Polish Doubtful Claims Into Credibility)
AI drafts routinely smooth over evidentiary flaws. Whenever encountered, **downgrade the claim to match the evidence or insert `[To verify: ...]`** rather than making it sound slicker:

1. **Phantom or vague citations**: `"Multiple studies demonstrate..."`, `"Clinical consensus holds..."`, `"Guidelines recommend..."` without trial name, year, citation, or edition.
2. **Causal creep**: Turning correlation, retrospective observations, or temporal sequence into `"caused"`, `"drove"`, `"proved mechanism"`.
3. **Missing qualifiers, denominators, or absolute effects**: Single-arm/exploratory/subgroup/MAIC results lacking design caveats; `"35% risk reduction"` without control baseline or median difference; percentages without `n/N`.
4. **Unguarded `significant` or `p > α` spin**: Claiming statistical significance without multiplicity control, or calling `p = 0.06` `"borderline significant"` / `"a favorable trend"`.
5. **Guidance-as-law inflation**: Writing `"FDA guidance requires/mandates..."` when citing a non-binding guidance (`should` / `recommends` per 21 CFR 10.115) rather than a statute or 21 CFR regulation.
6. **Internal numeric or naming drift**: Earlier text gives `median PFS 11.2 months`, summary says `"nearly 1 year"`; mixed US/UK spelling; inconsistent phase notation (`Phase 3` vs. `Phase III`).

---

## 5. Edit Depth (Mode C vs. Mode B)

| Depth | Actions Included | Actions Excluded |
| --- | --- | --- |
| **Proofread** | Typos, punctuation, US English spelling, symbols (`≥`, `–`), number/abbreviation consistency | Rewriting sentences, rewording, reordering |
| **Polish** *(Mode C default)* | Fix sentences hitting Patterns 1–12; **replace promotional terms, 5-category jargon, coinages, and modal-verb errors**; expand over-compressed text; split unreadable run-ons | Reordering paragraphs; rewriting already-clear, compliant sentences; shrinking length arbitrarily |
| **AI-Draft Refine** *(Mode B default)* | All **Polish** items + delete tautologies/bloat; merge repetitive passages; break uniform sentence rhythm and template frames; turn OFF `Human Signals`; flag AI overreach | Altering facts, controlled terms, regulatory meaning, or dropping denominators/qualifiers |
| **Rewrite** | Restructure sections, rewrite headings, reorganize to fit a target word/page limit or FDA template | Altering underlying evidence, regulatory positions, or factual integrity |

---

## 6. Six Hard Rules

1. Delete filler, never delete information.
2. Replace posture words with actors, objects, numbers, and actions.
3. Never frame routine trial operations or descriptive findings as historic declarations.
4. Never write regulatory or clinical text like a webinar script, press release, or investor deck.
5. Naturalness never overrides evidentiary grade, statistical caveats, modal precision (`must` vs. `should`), or controlled regulatory terminology.
6. Never compress prose until the reader must infer missing subjects, logic, denominators, or abbreviation meanings.

---

## 7. English Pattern Library (1–12)

### Pattern 1. Throat-Clearing & Significance Inflation
High-risk cues: `In recent years, the landscape has evolved...`, `marks a pivotal milestone`, `underscores the importance of`, `represents a paradigm shift`, `paves the way for`, `poised to transform`.
- **Fix**: Start directly with the clinical fact, trial result, or regulatory issue.

### Pattern 2. Scripted Narration & Metadiscourse
High-risk cues: `Let us examine...`, `It is worth noting that`, `It is important to emphasize that`, `Notably,`, `Crucially,`, `Importantly,`, `Clearly,`, `Obviously,`, `In conclusion,`, `Taken together,`.
- **Fix**: Delete the stage direction; let the sentence begin with the noun/data. Keep genuine logical connectors (`However,`, `Therefore,`, `Because`, `Although`, `Conversely,`) when they express real relationships.

### Pattern 3. Corporate / Consulting Buzzwords & Nominalization Bloat
High-risk cues: `leverage`, `utilize` (when `use` works), `synergize`, `holistic`, `actionable insights`, `ecosystem`, `end-to-end`, `streamline`, `empower`, `deliver value`, `robust framework`, `conduct an evaluation of` (→ `evaluate`).
- **Fix**: Use concrete clinical/regulatory verbs and specific processes.

### Pattern 4. Rhetorical Antithesis & Forced Rule-of-Three
High-risk cues: `not only X, but also Y`, `not merely X—rather, Y`, padding two real factors into a triplet for cadence.
- **Fix**: State the actual point directly. Match list count to the facts.
- **Boundary**: Retain `not X, but Y` when correcting a genuine misconception or defining a distinction (`This comparison is not a head-to-head randomized assessment, but a descriptive cross-trial overview.`).

### Pattern 5. Vague Attribution & Phantom Authority
High-risk cues: `Studies have shown`, `Experts agree`, `Growing evidence suggests`, `It is widely recognized`, `Guidelines generally support`.
- **Fix**: Name the exact study, citation, guideline version, or FDA document; otherwise mark `[To verify: missing citation]`.

### Pattern 6. Hedging Pile-Ups (Empty Cushioning)
High-risk cues: `may potentially appear to somewhat suggest`, `to some extent it is possible that`, `in a certain sense`.
- **Fix**: Collapse stacked synonyms into **one** precise epistemic qualifier tied to the actual boundary (`in this Phase 2 cohort`, `at current follow-up`, `in an exploratory analysis`).
- **Boundary**: Never strip a *single* meaningful qualifier (`may`, `suggests`, `exploratory`, `preliminary`, `immature`, `warrants confirmation`).

### Pattern 7. Upbeat Press-Release Endings
High-risk cues: `holds great promise`, `bright outlook`, `exciting advancement for patients`, `further research is eagerly awaited`, `well positioned for approval`.
- **Fix**: Stop on the final fact, next milestone, or concrete uncertainty.

### Pattern 8. Generic Template Headings
High-risk cues: `Key Highlights`, `Core Takeaways`, `Strategic Implications`, `Future Outlook`, `Exciting Findings`.
- **Fix**: Write informative, regulatory headings (`Primary Efficacy Endpoint: BICR-Assessed PFS`, `Key Review Issue: OS Immaturity and Crossover`, `Proposed Confirmatory Trial Design`).

### Pattern 9. Elegant Variation & Agentless Passive Drift
High-risk cues: Rotating `OS`, `overall survival`, `survival benefit`, and `longevity advantage` to avoid repetition; hiding responsibility behind passive fog (`It was decided that monitoring would be performed`).
- **Fix**: Repeat exact terms consistently. Name the actor (`The Sponsor will monitor...`, `The Independent Data Monitoring Committee reviewed...`). *(Note: Standard scientific passive—e.g., `Patients were randomized 1:1`—is completely acceptable when the patient/data are the topic.)*

### Pattern 10. Theatrical Em-Dashes & Visual Shouting
High-risk cues: Frequent em-dash pivots for dramatic flair, **bolded buzzwords** sprinkled mid-sentence, ALL CAPS emphasis, emojis, exclamation marks, inline prompter labels (`Regulatory Impact: ...`) scattered through formal prose.
- **Fix**: Use periods, semicolons, commas, colons, or parentheses cleanly. Reserve bolding for structured headings, labeling conventions (per PLR rules), or table headers.

### Pattern 11. Over-Compression, Telegraph Style, & Dropped Medical Context
High-risk cues:
- **Stacked nouns without status**: `Key uncertainties include OS maturity, durability, and subgroup consistency.` (Does not state the *current status* of each item.)
- **Choppy orphan fragments**: `PFS met. OS immature. Follow-up pending.` (Missing predicates and logical links.)
- **Symbols replacing logic or merging distinct entities**: `OS immature → no claim`; `FDA/EMA accelerated/conditional approval` (conflating separate agencies and statutory pathways).
- **Missing denominators, baselines, or absolute effects**: `nearly half of patients` instead of `28/60 (46.7%)`; `38% risk reduction` without medians/landmark rates.
- **Flattened endpoints/populations/methods**: `death risk` instead of `risk of disease progression or death`; `patients` instead of `ITT population` or `PD-L1 TPS ≥50% subgroup`; omitting `BICR` vs. `investigator-assessed`.
- **Unexpanded rare abbreviations or invented abbreviations**.
- **Collapsed caveats**: Merging `single-center`, `retrospective`, and `unadjusted` into a single `preliminary`.
- **Fix & Boundary**: Expand using *only* facts present in the source or known context. Never invent causal connectors (`therefore`) when two notes are merely adjacent. Slide titles, table cells, and figure labels may remain compact, while still preserving denominators, qualifiers, and replacing `→` with words.

### Pattern 12. AI Coinages, Pseudo-Regulatory Terms, & Non-Native Phrasing
**Source-Check Test**: Any composite buzzword, quoted framework label, or abbreviation not found in FD&C Act / 21 CFR, FDA/ICH guidances, MedDRA/CTCAE, AMA style, standard biostatistics, or the Sponsor's established source documents is **disallowed**—unpack it into plain subject-verb-object English.

4 common subtypes (detailed replacements in [lexicon-jargon.md](lexicon-jargon.md)):
1. **Synthetic compound nouns / buzz-suffixes**: `evidence-penetration`, `efficacy durability runway`, `safety cleanliness`, `data granularity`, `regulatory optionality`, `de-risking inflection`, `trial-readout velocity`.
2. **Invented quoted labels**: `"sandwich" strategy`, `"dual-engine" platform`, `"moat-building" dataset`, `"gold-standard" backbone`.
3. **Harsh or non-standard abbreviations**: `chemo` in formal submissions (write `chemotherapy`), `IO` without definition, `combo` (write `combination`), `mets` (write `metastases`), `ppx` (write `prophylaxis`), `stats`, `tox`, `subQ` (write `subcutaneous`), `double-hit endpoints`.
4. **Non-native / overly deferential or confrontational Sponsor-to-FDA phrasing**: `We kindly request FDA to approve`, `We earnestly hope the Agency agrees`, `We strongly believe`, `As FDA well knows`, `As obviously shown`, `reach the FDA standard`, `prove effective`, `double endpoints met`, `drug-free survival`.

---

## 8. False-Positive Guardrails (Do Not Misclassify)

- Formal regulatory terms (`adequate and well-controlled`, `substantial evidence`, `reasonably likely to predict clinical benefit`, `treatment-emergent adverse event`, `serious and life-threatening`) are **not** AI bloat—keep them intact.
- Standard transitions (`However,`, `In addition,`, `Furthermore,`) occurring occasionally are fine.
- Exact quotations from FDA correspondence, CRLs, guidance titles, or labeling stay verbatim.
- Polysemous terms in the whitelist (`visit window`, `therapeutic window`, `Breakthrough Therapy designation`, `robust` sensitivity analyses, `statistically significant`, `clinically significant adverse reaction`) must **not** be removed.
- Structured tables, bullet lists serving genuine enumeration, and mandatory PLR labeling imperatives must not be converted to narrative prose.

---

## 9. Pre-Delivery Checklist

### Universal Checks (All Modes)
- [ ] Facts, numbers, `n/N` denominators, decimal places, absolute + relative effect sizes, endpoints, populations, assessment methods (`BICR` vs. `INV`), dates, and citations preserved verbatim?
- [ ] `significant` / `statistically significant` used *only* for prespecified, multiplicity-controlled endpoints? Nominal p-values labeled? No `borderline/marginally significant` or `trend toward significance` for `p > α`?
- [ ] Safety prose reports specific frequencies by arm + exposure duration, distinguishes AE vs. AR (for labeling), and avoids `well tolerated`, `safe`, `manageable`, `clean safety profile`?
- [ ] Modal verbs accurate (`must`/`required` for statutes/21 CFR; `should`/`recommends` for non-binding guidance per 21 CFR 10.115)?
- [ ] Study-design caveats complete (NI margin, IA maturity/alpha, crossover, single-arm, RWE, MAIC/ESS, subgroup power/interaction, Accelerated Approval contingency, Project Optimus dosage rationale, OS safety evaluation)?
- [ ] Promotional 21 CFR 201.56/201.57 adjectives, 5-category jargon, AI coinages, harsh abbreviations, and non-native/deferential sponsor phrasing removed (without hitting whitelist terms)?
- [ ] Over-compression checked (noun stacks unpacked, `→` replaced, agency/pathway slashes split, low-frequency abbreviations expanded at first use) with **zero fabricated details**?
- [ ] **US English spelling** (`tumor`, `randomized`, `hematologic`, `favorable`, `center`), consistent phase style (`Phase 3`), `≥`/`≤`, en-dash (`–`), leading zeros, unambiguous dates, and zero contractions in Strict register?
- [ ] Figure captions, table footnotes, source lines, and speaker notes held to the same standard? Internal commentary stripped?

### Mode-Specific Checks
- [ ] **Mode A (Drafting)**: Bottom-line-up-front section openings? No symmetric recap endings, no table narration, no bold-bullet waterfalls? Missing data flagged `[To verify: ...]` and summarized at end? Multi-source discrepancies shown explicitly?
- [ ] **Mode B (AI-Draft Polish)**: Tautologies and cross-section echoes removed? Uniform sentence cadence broken? `Human Signals` turned OFF? AI overreach flagged explicitly? Tiered Change Log attached?
- [ ] **Mode C (Human-Draft Polish)**: Compliant, clear sentences left intact? Register (Internal / Moderate / Strict) matched to audience? Line-by-line Change Log attached for any factual, statistical, qualifier, modal, or controlled-term edits?
- [ ] **Voice check**: If simulating FDA official voice, clearly labeled as a simulation (not official Agency correspondence)?
