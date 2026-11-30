# Merge Execution Log

## Metadata
- Base: Variant 3 (variant-3-original; reviewer-3, refactorer; requested class opus, backend unverified)
- Plan: refactor-plan.md (8 changes; auto-approved 2026-11-30T05:27:47Z), followed as written on disk
- Merged output: ../merged-review-card.md (merge/merged-review-card.md)
- Executor: merge-executor agent
- Changes applied: 8 of 8
- Status: success
- Timestamp: 2026-11-30T05:28:40Z

## Changes Applied

### Change 1: Merged header and provenance (orchestration)
- **Status**: Applied
- **Source**: debate-transcript.md Metadata line 10 (C1 = 0.79, C2 = 0.60, C3 = 0.83 from artifacts/calibration-{1,2,3}.md; calibrator diversity degraded); requested classes sonnet/haiku/opus as stated in the plan and in the three variants' verdict lines (V1:8, V2:8, V3:9)
- **Target**: Base, title and header lines V3:1-5; merged card lines 5-11
- **Before**: H1 "Reflect Reviewer: Deviation Findings"; persona "refactorer"; grounding-root and diff-scope lines.
- **After**: H1 with " (merged)"; persona "merged (analyzer, qa, refactorer)"; grounding-root and diff-scope lines unchanged; new "Source cards" line after the three header lines, copied word for word from the plan.
- **Provenance tag**: `<!-- Source: Base (original, modified) — " (merged)" appended to the H1, persona line replaced, Source cards line added ... per Change #1; grounding-root and diff-scope lines unchanged -->` (card line 7)
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS

### Change 2: Binary verdict line (from Variant 1)
- **Status**: Applied
- **Source**: Variant 1 (variant-1-original), line 8 (binary "**Verdict: PASS.**" form)
- **Target**: Base, Deviations verdict line V3:9; merged card line 16
- **Before**: "**Verdict: PASS (with notes).** Four deviations: zero Blocking, three Medium, one Note. Requested class opus; backend identity unverified."
- **After**: The plan's line, word for word: "**Verdict: PASS.** Zero Blocking, four Medium (one source deviation, M-01; one plan ambiguity, M-02; two invariant-probe risks, M-03 and M-04), eight Notes (M-05 to M-12). Requested classes sonnet/haiku/opus; backend identities unverified."
- **Provenance tag**: `<!-- Source: Variant 1 (variant-1-original), line 8 — merged per Change #2 (binary verdict form; counts from the Change #3 and Change #4 register) -->` (card line 15)
- **Validation**: Structural integrity PASS | References PASS (M-01 to M-12 all defined) | Contradictions PASS (counts equal the Grade cells)

### Change 3: Deviations table keeps only the source deviation and adds a Grade column
- **Status**: Applied
- **Source**: Base V3:15; invariant-probe.md INV-011; Grade text from the plan (MF-03, round1-advocate-3.md:124)
- **Target**: Base, Deviations table V3:11-16; merged card lines 18-22
- **Before**: Six-column table with four rows, all categorised Drift (V3:13-16): three labelled Medium, one Note.
- **After**: Seven-column table (`| # | Category | Location | What diverged | Evidence | Label | Grade |`) with one row, M-01 (Drift; Plan line 49, AC3 line 56). The V3:15 text and citations are kept word for word; the plan's INV-011 sentence is appended to What diverged; "invariant-probe.md INV-011 (defaults.sh:61-67,104-112 as read by the fault-finder; retry.md:162)" is added to Evidence; Label "MEDIUM (reviewer-3); MEDIUM (INV-011)"; Grade copied from the plan. V3:13 and V3:14 moved to Change 4 (M-05, M-02); V3:16 moved to Change 8(a).
- **Provenance tag**: `<!-- Source: Base (original, modified) — table reduced to the V3:15 deviation as M-01 ... per Change #3 ... -->` and `<!-- Source: Invariant probe (invariant-probe.md INV-011) — merged per Change #3 ... -->` (card lines 18-19)
- **Validation**: Structural integrity PASS (7 cells on every row) | References PASS | Contradictions PASS. Observation: the kept base sentence "Not Blocking: PR/Coder issue author reads source.md:53 after the executor." sits beside the Grade cell's debate reason (R-04). Both reach the same outcome (not Blocking), so this is not a contradiction; it stays because the plan keeps the base text.

### Change 4: New section "Other findings (not source deviations)" with the merged finding register
- **Status**: Applied
- **Source**: Base V3:13, V3:14, V3:34, V3:40, V3:41; Variant 2 (variant-2-original) line 26; invariant-probe.md INV-001, INV-004, INV-005, INV-006, INV-008, INV-010, INV-012, INV-014; forced L3 round (L3-V1-2, L3-V2-1, L3-V3-1, L3-V2-3); debate grades MF-01, MF-02, MF-09, MF-10, MF-11, MF-13
- **Target**: Base, new H2 directly after "## Deviations" and before "## Adherence summary"; merged card lines 24-42
- **Before**: Section did not exist.
- **After**: One table `| ID | Kind | Location | Finding | Evidence | Label | Grade |` with rows M-02 to M-12 in register order. Kind, Location, Label and Grade cells copied from the plan. Finding cells use the plan's summaries, filled in from the cited source text (V3:13, V3:14, V3:34, V3:41, V2:26 and the INV rows). Evidence cells carry the plan's citations.
- **Provenance tag**: four tags at card lines 26-29: `Base (original, modified)` (V3:13, V3:14, V3:34, V3:40, V3:41); `Variant 2 (variant-2-original), line 26` (M-09); `Invariant probe (invariant-probe.md INV-001, INV-004, INV-005, INV-006, INV-008, INV-010, INV-012, INV-014)`; `Debate transcript (... forced L3 round ...; grades ...)`; each "merged per Change #4"
- **Validation**: Structural integrity PASS (11 rows, 7 cells each) | References PASS | Contradictions PASS
- **Executor notes (presentation only, no fact added or regraded)**: (1) The plan's Evidence pointers "V3:14 citations", "V3:13 citations", "V3:34", "V3:40", "V3:41" are written out as the file:line lists on those base lines. "V2:26" has no file:line, so it is written "reviewer-2 T1 dispositions". The variant line pointers stay in the provenance tags. (2) The base prefix "Medium:" was dropped from the M-02 and M-05 Finding text, and so were the base clauses "Strict AC1 would catch it" (M-02) and "Line 47's separation ... reduces the risk, so not Blocking" (M-05). This shortens the text as the plan allows, the Grade column carries every grade, and M-05 is graded Note. (3) The fourth tag names "Debate transcript", a source form outside the four listed in the brief, because the forced L3 round is neither a variant nor the probe.

### Change 5: Adherence summary rewritten for the merged audit
- **Status**: Applied
- **Source**: Base V3:20-22; Variant 1 (variant-1-original) lines 16-18, 30; Variant 2 (variant-2-original) lines 15-18; bullet text from the plan
- **Target**: Base, "## Adherence summary" V3:18-22; merged card lines 44-52
- **Before**: Three bullets: 28 units audited; 24 fully adherent; "Drift: 4 units (INF-008, INF-012, INF-036/045), in rows 1–3, plus the row 4 Note".
- **After**: The plan's four bullets, word for word: 48 spec units (47 INF rows plus the route instruction), 45 of 47 named per-row; mechanical coverage 20 of 47 with the semantic basis for the rest; 45 adherent + 1 partial (INF-008, M-02) + 2 Drift (INF-036, INF-045, M-01); taxonomy tally with Drift 1 finding (M-01), 3 Medium (M-02 to M-04), 8 Notes (M-05 to M-12).
- **Provenance tag**: three tags at card lines 46-48: `Base (original, modified) — ... per Change #5`; `Variant 1 (variant-1-original), lines 16-18, 30 — merged per Change #5 ...`; `Variant 2 (variant-2-original), lines 15-18 — merged per Change #5 ...`
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS (45 + 1 + 2 = 48; 44 + 1 + 2 = 47 INF rows; agrees with the register and the verdict)

### Change 6: Clean checks extended with Variant 1's verified checks
- **Status**: Applied
- **Source**: Variant 1 (variant-1-original) lines 12, 13, 22, 23, 25, 26, 27, 28, 33; debate grades MF-05, MF-06, MF-08 (Not a defect 3/3); forced L3 round L3-V1-1, L3-V2-2, L3-V3-2, L3-V1-3 (Not a defect 3/3)
- **Target**: Base, "## Clean checks" V3:24-30; merged card lines 54-74
- **Before**: Five base bullets (version/cache, golden, routing, mirror, alias policy).
- **After**: Five base bullets unchanged (card lines 57-61), then nine appended bullets: exact IDs and casing; cache precedence with the MF-08 resolution sentence from the plan; alias policy; golden generation; review seats and gateway note; no cross-repository claim; display labels (MF-05); reflect-profile golden path (MF-06); loader guards (forced L3 round). Variant 1's citations are kept.
- **Provenance tag**: `<!-- Source: Base (original) -->` (line 56); `<!-- Source: Variant 1 (variant-1-original), lines 12-13, 22-23, 25-28, 33 — merged per Change #6 ... -->` (line 63); `<!-- Source: Debate transcript (debate-transcript.md forced L3 round L3-V1-1, L3-V2-2, L3-V3-2, L3-V1-3) — merged per Change #6 -->` (line 73)
- **Validation**: Structural integrity PASS | References PASS | Contradictions PASS
- **Executor notes**: V1:25's heading "Named-request failover and alias policy" is written "Alias policy", the plan's name for that bullet. The plan's "complements the base's frozen-golden bullet, C-010" is recorded in the provenance tag, not as visible text. V1:24 (850K/900K plan-line attribution) and V1:16 ("about 20") are not carried. V1:33's "I did not inspect" wording is not carried, only the MF-08 resolution. Observation: base and appended bullets now overlap on cache precedence and alias policy. This comes from the planned append and is not a contradiction.

### Change 7: Challenges to T1 completed
- **Status**: Applied
- **Source**: Variant 2 (variant-2-original) line 26; debate C-012, MF-03, MF-13 (dispositions as written in the plan)
- **Target**: Base, "## Challenges to T1" V3:32-36; merged card lines 76-84
- **Before**: Three base bullets (F1 should be a Note; F4 is mostly stale; old-metrics risk includes Status cells).
- **After**: Three base bullets unchanged (lines 79-81), plus the plan's appended bullet word for word (line 84): F2 upheld as M-01 (Medium); F3 a Note (M-09); F5 matches reviewer-1's label check; F6 a matcher caveat.
- **Provenance tag**: `<!-- Source: Base (original) -->` (line 78); `<!-- Source: Variant 2 (variant-2-original), line 26 — merged per Change #7 ... -->` (line 83)
- **Validation**: Structural integrity PASS | References PASS (M-01, M-09) | Contradictions PASS. The base "F4 is mostly stale" is kept word for word, as the plan records R-07 as not applied.

### Change 8: Notes rebuilt
- **Status**: Applied
- **Source**: Base V3:16, V3:42; Variant 1 (variant-1-original) lines 34, 35; Variant 2 (variant-2-original) lines 12, 31
- **Target**: Base, "## Notes" V3:38-42; merged card lines 86-98
- **Before**: Three base Notes: V3:40 (850K versus 900K windows), V3:41 (snapshot relative links), V3:42 (disclosure).
- **After**: Four bullets with the plan's text: (a) executor advice from V3:16, marked not a deviation; (b) executor-judgment boundary from V1:34 with "see M-03", without the hit count; (c) coverage-inventory audit note from V2:12; (d) V3:42 kept word for word with a "Reviewer-3:" prefix, plus the plan's added disclosure sentences (no diff or post-change test assessed by any card; probe's UNADDRESSED MEDIUM items M-01 (INV-011 part), M-03, M-04; identities are requested classes only). V3:40 and V3:41 removed here (now M-06 and M-08).
- **Provenance tag**: four tags at card lines 88, 91, 94, 97: `Base (original, modified)` (V3:16 moved); `Variant 1 (variant-1-original), line 34`; `Variant 2 (variant-2-original), line 12`; `Base (original, modified)` (V3:42 with V1:35 and V2:31 disclosures); each per Change #8
- **Validation**: Structural integrity PASS | References PASS (M-01, M-03, M-04) | Contradictions PASS (no Note repeats a register row)

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: PASS. One H1 (card line 5) and six H2 (lines 13, 24, 44, 54, 76, 86); no H3 or deeper, no level gaps.
- Section ordering: PASS. H1, Deviations, Other findings (not source deviations), Adherence summary, Clean checks, Challenges to T1, Notes, matching the skeleton.
- Document flow: PASS. 0 TODO markers remain. Every row of both tables (header, separator, data) has 7 cells (0 malformed rows). The Deviations table has exactly 1 row (M-01). The Other findings table has 11 rows, M-02 to M-12 in register order. The card has 20 `<!-- Source: ... -->` tags plus the three provenance header comments.

### Internal References
- Total references: 62
  - 20 M-NN references in visible text. That is 32 M-NN occurrences minus the 12 ID cells that define M-01 to M-12. It includes the ranges "M-02 to M-04" and "M-05 to M-12" and the 2 "see M-NN" references (line 51 "see M-02", line 92 "see M-03").
  - 20 M-NN references inside provenance comments.
  - 22 "Change #N" references, all inside provenance comments, naming Changes 1 to 8 of refactor-plan.md (external by template design; all 8 exist). Visible text has 0 "Change #N" references.
  - 0 "row N" references anywhere in the card.
- Resolved: 62
- Broken: 0

### Contradiction Re-Scan
- New contradictions introduced: 0
- Verdict line against the Grade cells: PASS. Medium 4 (M-01, M-02, M-03, M-04), Note 8 (M-05 to M-12), Blocking 0, which equals "Zero Blocking, four Medium ..., eight Notes".
- Adherence counts: PASS. 45 + 1 + 2 = 48 units, and 44 + 1 + 2 = 47 INF rows plus the route instruction. Partial INF-008 maps to M-02, Drift INF-036/045 maps to M-01, and "Drift: 1 finding (M-01)" and "3 Medium (M-02 to M-04), 8 Notes (M-05 to M-12)" agree with the register and the verdict.
- Rejected statements (Changes NOT Being Made): PASS. Visible text has 0 hits for "about 20", "56 old-ID", "Plan lines 20 and 37", "850K/900K as configuration", "Proceed on this reviewer", "Fully adherent audit mappings", "No substantive deviation", "Audit-mapping Drift", "I did not inspect the remote fetch", "PASS (with notes)", "Drift: 4 units", "Fully adherent: 24", "rows 1" and "smallest fix". The rest also holds:
  - The base V3:13 item is graded Note (M-05), not Medium Drift.
  - V3:16 appears only as executor advice.
  - M-02's kind is Plan ambiguity, not Drift.
  - The A-002 smallest fixes and the A-009 UNVERIFIED item are not added.
  - The 850K/900K figures stay as a recorded configuration conflict (M-06), not rejected.
  - MF-08 appears only as a resolved clean check.
  - F4 is not an open finding.
  - "about 20" appears only inside a provenance comment that says it is not carried.
- Observations (not contradictions; reported for the orchestrator):
  1. M-01 holds two not-Blocking reasons: the kept base sentence and the plan's Grade reason (R-04). Both give the same outcome.
  2. Clean checks now hold overlapping base and appended items on cache precedence and alias policy. This comes from the planned append (Change 6).
  3. The base bullet "F4 is mostly stale" is kept word for word although MF-12 ended Not a defect 3/3. This is R-07, which the plan recorded and did not apply.

## Summary
- Total changes planned: 8
- Successfully applied: 8
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
- Executor presentation choices, each recorded under its change and none of them adding a fact or changing a grade:
  - variant-line Evidence pointers written out as file:line citations (Change 4);
  - the "Medium:" prefixes and two base clauses dropped from the M-02 and M-05 Finding cells (Change 4);
  - the V1:25 heading shortened to "Alias policy" (Change 6);
  - the C-010 complement noted only in a provenance tag (Change 6);
  - two provenance tags with the source form "Debate transcript" (Changes 4 and 6).
