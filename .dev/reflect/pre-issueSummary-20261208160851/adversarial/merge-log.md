# Merge Log

## Metadata
- Base: Variant 1 (`reviewer-1-card.md`, sonnet analyzer), `.dev/reflect/pre-issueSummary-20261208160851/adversarial/variant-1-original.md`
- Plan: `.dev/reflect/pre-issueSummary-20261208160851/adversarial/refactor-plan.md` (auto-approved 2026-12-08T16:45:00Z)
- Non-base sources: `variant-2-original.md`, `variant-3-original.md`; evidence from `debate-transcript.md`, `invariant-probe.md`, `base-selection.md`
- Output: `.dev/reflect/pre-issueSummary-20261208160851/merged-reviewer-verdict.md`
- Executor: merge-executor
- Timestamp: 2026-12-08T16:50:00Z
- Changes planned: 14. Changes applied: 14. Changes skipped or escalated: 0.

## Changes Applied

### Change 1: Merged verdict header and overall verdict
- **Status**: Applied
- **Source**: Variant 2 header ("Verdict FAIL"), Variant 3 header ("Verdict FAIL on two blocking findings"); calibration and convergence figures from `debate-transcript.md` and `base-selection.md`
- **Target**: Top of the merged file
- **Before**: The base header named the reviewer, model class, grade 3/5 and self-confidence 0.82, with no explicit verdict.
- **After**: Provenance comments, the required H1, and a header block listing merge method adversarial, the three source cards, calibrated confidences 0.80 / 0.82 / 0.77 with the opus calibrator note for reviewer 3, convergence 1.00 on 18 diff points with status BLOCKED_BY_INVARIANTS on INV-001, base variant reviewer-1, "Verdict: FAIL, 3 blocking findings (MF-1, MF-2, MF-3)", best-practice grade 3/5 and the grading rule sentence.
- **Provenance tag**: `<!-- Source: Base (original, modified) — header restructured into a merged header; verdict wording from Variant 3 and Variant 2 headers — merged per Change #1 -->`
- **Validation**: The verdict count (3 blocking) matches the findings section.

### Change 2: MF-1 free-gate grep, blocking
- **Status**: Applied
- **Source**: Base F1; Variant 3 F1; Variant 2 F1
- **Target**: Base F1, now MF-1
- **Before**: Base F1 with hits `test_harness.py:1606,1686,1769,1770,1786,1962,2003,2120` and `test_terminal_asks_real.py:152`, and a two-part fix.
- **After**: Full hit list (adds `test_harness.py:2097`, `test_confirmation_channels.py:125` (`relay_counts`) and `:240` (`relay_count`), binary `__pycache__` matches); three fix options in the plan's order; INV-010 caveat on the pin tests; the warning not to "fix" `:152`; source ids R1-F1, R2-F1, R3-F1; citations `plan:31`, `plan:36`.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F1 kept; full hit list and fix options from Variant 3 F1 and Variant 2 F1 — merged per Change #2 -->`
- **Validation**: `:240` is worded as `relay_count`, per the C-001 correction.

### Change 3: MF-2 unconditional Task 1 evidence, blocking
- **Status**: Applied
- **Source**: Base F2; Variant 2 F2; Variant 3 F2; INV-011; fault-finder dissent from `invariant-probe.md`
- **Target**: Base F2, now MF-2
- **Before**: Base F2 covered the legitimate C4 FAIL path only, with a fix that made evidence conditional and moved the completeness test to Task 4.
- **After**: The `plan:37` file list, the write sites `:164, 508-510, 544` after assertions `:504` and `:522-537`, the free-gate-stop branch (`plan:36`, `plan:46`, `plan:62`), the forbidden-rerun reason (`plan:23`, `design-spec.md:464`), the INV-011 context sentence on `plan:38`, the recorded fault-finder dissent, source ids R1-F2, R2-F2, R3-F2, and the plan's fix (conditional `plan:37` and `plan:38`, plus "if halted at the free gate, Tasks 2-5 record not reached").
- **Provenance tag**: `<!-- Source: Base (original, modified) — F2 kept; free-gate-stop branch from Variant 2 F2, forbidden-rerun reason from Variant 3 F2, INV-011 context and fault-finder dissent from the invariant probe — merged per Change #3 -->`
- **Validation**: Grade stays blocking; dissent recorded as text only.

### Change 4: MF-3 attempt-2 captures, raised to blocking
- **Status**: Applied
- **Source**: Base F4; Variant 2 F3; Variant 3 F4; Round 2 evidence; INV-003
- **Target**: Base F4, now MF-3
- **Before**: "F4 MAJOR, not blocking", citing plan lines 46, 59, 70, with the fix "name `attempt-2/` as a source and say which governs".
- **After**: Grade blocking (Decision); the C0-C3 halt path (`test_terminal_asks_real.py:84-85, 92`), the new Run id (`harness.py:368-375, 671-672, 707-708`), `plan:70` naming no Run id, the "deferred" closes U3 reasoning (`design-spec.md:367, 376`; `plan:20`), the INV-003 caveat, source ids R1-F4, R2-F3, R3-F4, and the fix to read the attempt that ran C4 and name its Run id from `sweeps/run/result.json`'s command.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F4 grade raised from MAJOR (not blocking) to blocking; evidence from Variant 2 F3, Variant 3 F4 and Round 2 — merged per Change #4 -->`
- **Validation**: Medium-risk grade change; the base advocate conceded it (debate C-003, X-001).

### Change 5: MF-4 Task 3 unsaved values, lowered to medium
- **Status**: Applied
- **Source**: Base F3; Variant 3 F5; Rounds 1 and 2 evidence
- **Target**: Base F3, now MF-4
- **Before**: "F3 MAJOR, blocking (Missing)".
- **After**: Grade medium; the base list of missing values kept (ledger `delivery`/`receipt`, V2 push `type` with only `push_seconds` saved at `:523`, V3); transcripts copied at `harness.py:766-771`; `asks.json` in a pytest temp folder (`:72, 111`) that may be rotated away; the reason it is not blocking (`plan:62-64`, `design-spec.md:481-482`); source ids R1-F3, R3-F5; the plan's fix.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F3 grade lowered from blocking (Missing) to medium; evidence from Variant 3 F5 and Rounds 1 and 2 — merged per Change #5 -->`
- **Validation**: Medium-risk grade change; conceded by the base advocate (C-004, X-002). `harness.py:325` deliberately not cited, per "Changes NOT Being Made".

### Change 6: MF-5 cost per attempt
- **Status**: Applied
- **Source**: Base F5; INV-005
- **Target**: Base F5, now MF-5
- **Before**: Base F5 text.
- **After**: Base text plus the sentence that a failed case skips the end-of-case budget check (`test_terminal_asks_real.py:90`) and teardown does no final check (`harness.py:773-782`), so totals undercount. Source id R1-F5.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F5 kept; one sentence added from INV-005 — merged per Change #6 -->`
- **Validation**: Grade unchanged (medium).

### Change 7: MF-6 gate outcome set
- **Status**: Applied
- **Source**: Base F6; Round 1 evidence (design-spec:367 against :376); INV-002
- **Target**: Base F6, now MF-6
- **Before**: Base F6 text.
- **After**: Base text plus the note that `design-spec.md:367` and `:376` differ on a complete capture with no actionable row, and that a C4 assertion FAIL deterministically gives "deferred" (INV-002), the design's own rule, so it stays medium. Source id R1-F6.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F6 kept; design inconsistency from Round 1 and INV-002 context added — merged per Change #7 -->`
- **Validation**: Grade unchanged (medium).

### Change 8: MF-7 design 8.5 one-rerun approver, medium
- **Status**: Applied
- **Source**: Variant 3 F3; Variant 3 Round 2 analysis
- **Target**: New finding after MF-6
- **Before**: Not present in the base.
- **After**: MF-7, medium, citing `design-spec.md:499` and `plan:46, 50` (with `plan:20, 21` and `source.md:11, 15` as scope evidence), source id R3-F3, fix "name the approver and the PR route".
- **Provenance tag**: `<!-- Source: Variant 3 (reviewer-3), Finding F3 — merged per Change #8 -->`
- **Validation**: Variant 3's dual grade "MAJOR, Medium" replaced by the single final grade.

### Change 9: MF-8 sweep side writes, note
- **Status**: Applied
- **Source**: Base F7; Variant 3 F6; INV-009
- **Target**: Base F7, now MF-8
- **Before**: Base F7 text.
- **After**: Base text plus `.gitignore:256` and the INV-009 note that attempt 2 overwrites the same report folders while `result.json` keeps the JSON. Source ids R1-F7, R3-F6.
- **Provenance tag**: `<!-- Source: Base (original, modified) — F7 kept; `.gitignore:256` from Variant 3 F6 and INV-009 context added — merged per Change #9 -->`
- **Validation**: Grade unchanged (note).

### Change 10: MF-9 collect-only count, note
- **Status**: Applied
- **Source**: Variant 3 F7
- **Target**: New note
- **Before**: Not present in the base.
- **After**: MF-9, note, citing `plan:31, 36`, source id R3-F7.
- **Provenance tag**: `<!-- Source: Variant 3 (reviewer-3), Finding F7 — merged per Change #10 -->`
- **Validation**: Variant 3 F7 gives no explicit fix line; the merged fix restates the card's own correction ("the criterion means seven `test_terminal_asks_real.py::test_c*` items") as an instruction. No new content.

### Change 11: MF-10 Task 2 helper callers, note
- **Status**: Applied
- **Source**: Variant 3 F8
- **Target**: New note
- **Before**: Not present in the base.
- **After**: MF-10, note, citing `plan:51`, source id R3-F8.
- **Provenance tag**: `<!-- Source: Variant 3 (reviewer-3), Finding F8 — merged per Change #11 -->`
- **Validation**: Variant 3 F8 gives no fix line (noted in `base-selection.md`). The required fix field is filled with the inverse of the card's claim (word the criterion so it does not presume which callers are touched). Flagged here so the orchestrator can strike it if a fix must come only from a source.

### Change 12: MF-11 INF-007 preservation coverage, note
- **Status**: Applied
- **Source**: Variant 2 coverage verdicts
- **Target**: New note
- **Before**: Not present in the base.
- **After**: MF-11, note, citing `source.md:29` and `plan:51`, with the conceded weakness (the pin tests run under `uv run pytest tests/paid -q`), source id R2-COV-INF-007.
- **Provenance tag**: `<!-- Source: Variant 2 (reviewer-2), coverage verdict INF-007 — merged per Change #12 -->`
- **Validation**: Variant 2 gives no explicit fix; the fix line restates the card's named gap (the four preservation obligations) as an instruction. Same flag as Change 11.

### Change 13: Merged coverage verdicts and best-practice grade
- **Status**: Applied
- **Source**: Base coverage (INF-001..004); Variant 2 (INF-001, 005..008); Variant 3 (INF-002, 004, 008)
- **Target**: "## Coverage verdicts"
- **Before**: One base paragraph with verdicts for INF-001..004.
- **After**: A table with one row per INF-001..INF-008 in the form INF id | merged verdict | sources | resting findings, with the plan's verdicts; the union line "5 mapped, 2 partial, 1 constraint-only"; best-practice grade 3/5 with the plan's reason.
- **Provenance tag**: `<!-- Source: Base (original, modified) — restructured into a table; INF-001..004 from the base, INF-001 and INF-005..008 from Variant 2, INF-002, INF-004 and INF-008 from Variant 3 — merged per Change #13 -->`
- **Validation**: Row verdicts tally to 5 mapped (003, 004, 005, 006, 008), 2 partial (002, 007), 1 constraint-only (001).

### Change 14: Section for the item the debate did not settle (INV-001)
- **Status**: Applied
- **Source**: `invariant-probe.md`, INV-001
- **Target**: New section "## Not settled by the debate", after the findings and coverage sections
- **Before**: Not present.
- **After**: INV-001 described (run length against the 600-second foreground limit, teardown skipped when pytest is killed at `test_terminal_asks_real.py:77-78` and `harness.py:773-782`, the "Loop forever" coordinator at `harness.py:91`); proposed grade blocking by the fault-finder, not tested by the advocates, flagged for review; stated as not counted among surviving findings; the plan's suggested fix.
- **Provenance tag**: `<!-- Source: Invariant probe, INV-001 (not from any card) — merged per Change #14 -->`
- **Validation**: No MF id assigned; no grade counted.

## Additional section (from the executor brief)
- "## Changes not made": six bullets mirroring the plan's "Changes NOT Being Made" table. Provenance tag `<!-- Source: Refactoring plan, "Changes NOT Being Made" table -->`.
- "## Checked and found sound": kept verbatim from the base. Provenance tag `<!-- Source: Base (original) -->`.

## Post-Merge Validation

### Structural integrity
- Heading hierarchy: PASS. One H1, then H2 sections in order: Findings, Checked and found sound, Coverage verdicts, Not settled by the debate, Changes not made. No skipped levels; findings are bullets under the Findings H2.
- Section ordering: PASS. Header, findings, sound list, coverage, unsettled item, changes not made.

### Internal references
- Every MF id referenced resolves: PASS. MF-1 to MF-11 are each defined once; references in the header (MF-1, MF-2, MF-3), the coverage table (MF-1, MF-2, MF-3, MF-4, MF-11) and "Changes not made" (MF-1, MF-6) all point to defined findings.
- Every INF id referenced resolves: PASS. INF-001 to INF-008 each have exactly one row in the coverage table; MF-11 refers to INF-007 through its source id.
- INV references (INV-001, 002, 003, 005, 009, 010, 011 in text; 004, 006, 008 in "Changes not made") all exist in `invariant-probe.md`: PASS.

### Contradiction re-scan
- No finding graded twice: PASS. Each MF id carries exactly one grade word; Variant 3's dual scales were not carried over.
- Verdict count matches: PASS. 3 blocking (MF-1, MF-2, MF-3), 4 medium (MF-4, MF-5, MF-6, MF-7), 4 note (MF-8, MF-9, MF-10, MF-11), matching the header "Verdict: FAIL, 3 blocking findings" and the Round 2 consensus (3 BLOCKING, 4 MEDIUM, 4 NOTE).
- INV-001 is described as blocking-proposed but kept outside the counted findings, consistent with the header status BLOCKED_BY_INVARIANTS: PASS.
- MF-6 stays medium while INV-002 is cited as context, consistent with "Changes not made": PASS.

### Overall: PASS (no failures)

## Summary
- Planned changes: 14; applied: 14; failed: 0; skipped: 0.
- Final findings: 11 (3 blocking, 4 medium, 4 note), plus one unsettled item (INV-001) reported separately.
- Open flag for the orchestrator: the fix lines for MF-9, MF-10 and MF-11 are restatements of each source's claim, because those sources give no explicit fix; they add no new facts.
