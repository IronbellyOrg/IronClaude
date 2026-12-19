# Diff Analysis: reviewer-card Comparison (three read-only reviews of one plan)

## Metadata
- Generated: 2026-12-17T23:42:33Z
- Variants compared: 3 (V1 = reviewer 1 card, analyzer/sonnet; V2 = reviewer 2 card, qa/haiku; V3 = reviewer 3 card, refactorer/opus)
- Mode: A (--compare), depth standard, focus correctness, coverage, deviation-classification
- Total differences found: 24 (plus 4 promoted shared assumptions)
- Categories: structural (4), content (9), contradictions (3), unique (8), shared assumptions (5, of which 4 promoted)
- Variant files: variant-1-original.md, variant-2-original.md, variant-3-original.md (this folder; trailing whitespace stripped)
- Plan under review: .dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437/TASK-WF-remediationSourc-20261217-232437.md ("plan"); spec: source.md ("spec")

## Structural Differences

| # | Area | V1 (analyzer/sonnet) | V2 (qa/haiku) | V3 (refactorer/opus) | Severity |
|---|------|----------------------|---------------|----------------------|----------|
| S-001 | Finding count and grade profile | 4 findings: A1 Blocking(Missing), A2-A4 Note (variant-1-original.md:6-71) | 3 findings: Q1 Blocking(Missing), Q2-Q3 Note (variant-2-original.md:5-26) | 5 findings: R1 Blocking(Missing), R2 Blocking(Decision), R3 Medium, R4-R5 Note (variant-3-original.md:5-40) | Medium |
| S-002 | verified_ok breadth | 15 items (variant-1-original.md:72-88) | 4 items (variant-2-original.md:27-31) | 10 items (variant-3-original.md:41-51) | Low |
| S-003 | Verdict-line commentary and self-confidence | Header says A1 "can be argued down"; self_confidence 0.8, with 0.55 on A1's grade (variant-1-original.md:4, :96) | No commentary; self_confidence 0.96 against a calibrated 0.73 (variant-2-original.md:33) | Closing note says R2 "is a one-line rewording" and names the unchecked fixture question; 0.75 (variant-3-original.md:53-54) | Low |
| S-004 | Declared unchecked areas | test_classify.py line numbers; whether the positive replay prints as expected (variant-1-original.md:89-95) | Whether the lint target checks types (variant-2-original.md:32) | Whether the sweep test world can make a settled Orca row through to_json without a non-allowed file (variant-3-original.md:54) | Medium |

## Content Differences

| # | Topic | V1 approach | V2 approach | V3 approach | Severity |
|---|-------|-------------|-------------|-------------|----------|
| C-001 | Spec line 30 producer pin (settled Orca row through to_json carries lifecycle settled) vs plan Task 3 fallback clause (plan line 66) | A1 Blocking(Missing); fix: classify with run/orca/sweep_input/make_ctx, pass through to_json, assert; delete fallback or require owner go; downgrade to Medium if the fallback is accepted as a recorded deviation | Q1 Blocking(Missing), labelled "Drift"; fix: mandatory test through the real JSON producer, replace the fallback bullet; no mechanism named | R1 Blocking(Missing); fix: override the world fixture's worker-list answer with one succeeded worker, assert dimensions.lifecycle; change fallback to "stop and ask"; feasibility inside allowed files marked [INFERRED] | High |
| C-002 | Task 4 acceptance "a grep of the diff shows no startswith, in or regular expression added for an exemption" (plan line 85) vs the plan's own code (lines 79, 106) | A4 Note: wording only, intent clear from Constraints line 20 | Silent | R2 Blocking(Decision): check fails on code Task 4 tells the executor to write | High |
| C-003 | Task 2 scan() helper has no per-row rule argument (plan line 49) while cases need rule terminal_ask (line 51) and fallback (line 96) | A2 Note: executor can add a mapping or edit the row dict after the call | Silent | R3 Medium: executor cannot build the cases from the helper as described | Medium |
| C-004 | Task 5 pointer to existing direct Row(...) construction (plan line 94) | A3 Note: real sites are test_changes.py:38 and test_pending.py:41 | Q2 Note: not at the cited location | R4 Note: also notes test_observation.py does not import Row | Low |
| C-005 | Requirement-id traceability: plan carries no REQ-1443001..005 tokens | Silent | Q3 Note (deterministic coverage 0 of 5; content covered) | Silent | Medium |
| C-006 | Task 4 "unread count ... 0 of 23" and Task 5 candidate-drop pin via diff_fields (plan lines 84, 96) | Silent on the wording; verified the live payload goes 13 unread to 0 and that diff_fields [] pops the candidate in detect (variant-1-original.md:80-81) | Silent | R5 Note: replay prints only complete and tick outcome; drop happens in changes.detect, not diff_fields | Low |
| C-007 | Spec line 33 "No new lint or type errors": does `make lint` check types | Silent | Q checked-line: type verification unconfirmed | Silent (not mentioned in the card) | Medium |
| C-008 | Hysteresis arithmetic: plan scans 300 s apart vs HYSTERESIS_S | verified_ok: HYSTERESIS_S is 240, so 300 s confirms (variant-1-original.md:84) | Silent | Silent | Low |
| C-009 | Part B (cleaned guard) is required scope and keeps changes.py unedited; all edited files are inside the issue's allowed set | verified_ok: interaction with detect, new_decision runs before diff_fields (variant-1-original.md:81) | verified_ok: cleaned tests distinguish finished from working baseline (variant-2-original.md:30) | verified_ok: Part B required by source.md:10, :28; allowed-file check (variant-3-original.md:42, :44) | Low |

## Contradictions

| # | Point of conflict | V1 position | V2 position | V3 position | Impact |
|---|-------------------|-------------|-------------|-------------|--------|
| X-001 | Grade of the Task 4 grep acceptance line (opposing claims, same subject) | A4: Note, "wording only" (variant-1-original.md:58-71) | none | R2: Blocking, Decision (variant-3-original.md:13-19) | High |
| X-002 | Grade of the missing rule argument in scan() (opposing claims) | A2: Note, "No design change" (variant-1-original.md:35-46) | none | R3: Medium, "cannot build either case" (variant-3-original.md:20-26) | Medium |
| X-003 | Intra-variant tension: A1 is graded Blocking yet its own text says the grade can be argued down to Medium if the explicit fallback is accepted as a recorded deviation (variant-1-original.md:4, :32-34) | A1 Blocking and "Medium if fallback accepted" in one finding | Q1 treats the same fallback as non-acceptable (no downgrade path) | R1 treats the fallback as not choosable without asking | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | Premise chain behind Part A: fenced_evidence is never assigned so every exited row gets the exit note; the exemption cannot hide an unreadable transcript because NOTE_TRANSCRIPT_UNREADABLE stays a trigger; an unscanned contract source forces "could not determine", which is why Part B exists (variant-1-original.md:76-78) | High |
| U-002 | V1 | Interaction with changes.detect: unread_ticks popped for a cleaned row, new_decision before diff_fields, diff_fields [] pops a candidate while unread freezes it; terminal_ask ordering (variant-1-original.md:81-83) | Medium |
| U-003 | V1 | Live payload arithmetic (23 rows; 11 gone, 3 duplicated sources; 2 exit-note; 3 git status; unread 13 to 0) and the Task 7 thirteen-member count (variant-1-original.md:80, :87) | Medium |
| U-004 | V2 | Q3 requirement-id traceability gap with the coverage-matrix cross-reference, and the unconfirmed type-check point (variant-2-original.md:20-26, :32) | Medium |
| U-005 | V3 | R2 (acceptance line unrunnable on correct code), R3 (scan rules), R5 (replay and candidate-drop wording) (variant-3-original.md:13-40) | Medium |
| U-006 | V3 | Dependency-order check, no test pins changed wording (probes.WORKTREE_GONE_REASON at test_probes_allowlist.py), keep-incomplete cases already pass, defaulted cleaned keeps keyword Row helpers valid (variant-3-original.md:43-51) | High |
| U-007 | V3 | Concrete R1 route through the world fixture plus "stop and ask" aligned to the scope guard at source.md:45 (variant-3-original.md:12) | Medium |
| U-008 | V1 | Concrete A1 route through the classify helpers: to_json(run(sweep_input(..., orca_rows=[orca(outcome="succeeded")]), ctx), ctx, "") (variant-1-original.md:29-34) | High |

## Shared Assumptions

Agreement points scanned: C-001 (all three: Blocking Missing on the producer pin), C-004 (all three: Note), C-009 (all three: Part B and scope sound), plus the absence of any Blocking finding in Tasks 1, 2, 5, 6, 7.

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|-------|-----------|------------------|----------------|----------|
| A-001 | Spec line 30 requires a test, not merely classifier behaviour, that runs a settled Orca row through to_json and reads lifecycle == settled | C-001 | STATED (source.md:30 quotes it) | No |
| A-002 | The missing producer pin can be built inside the issue's allowed test files with existing helpers (only V3 says this is unchecked, "[INFERRED]"; V1 and V2 assume it) | C-001 | UNSTATED | Yes |
| A-003 | A plan clause that merely permits dropping a required check (the Task 3 fallback) counts as the deliverable being "absent in substance" under the Missing rule | C-001 | UNSTATED | Yes |
| A-004 | The reviewers' file:line citations and live-payload counts are current and true, although no reviewer ran any test or the replay (V1: "Did not run anything"; V2: "No commands or tests were run"; V3 lists no run) | C-001, C-004, C-009 | UNSTATED | Yes |
| A-005 | The exemption design (lifecycle exactly settled, reason set exactly the gone text, Part B guard keyed on the finished baseline) cannot make a row read that the sweep truly could not read; this is why no Blocking appears in Tasks 4 and 6 | C-009 and absence from X-NNN | UNSTATED | Yes |

Promoted: 4 (A-002 to A-005). STATED, not promoted: 1 (A-001). CONTRADICTED: 0.

## Summary
- Total structural differences: 4 (S-001 to S-004)
- Total content differences: 9 (C-001 to C-009)
- Total contradictions: 3 (X-001 to X-003)
- Total unique contributions: 8 (U-001 to U-008)
- Total shared assumptions surfaced: 5 (UNSTATED: 4, STATED: 1, CONTRADICTED: 0)
- Debate denominator (S + C + X + A promoted) = 4 + 9 + 3 + 4 = 20 diff points
- Highest-severity items: C-001, C-002, X-001
- Taxonomy auto-tags (L1 surface / L2 structural / L3 state mechanics; highest level wins): S-001 L1, S-002 L1, S-003 L1, S-004 L2; C-001 L3 (guard, boundary, lifecycle state), C-002 L2, C-003 L2, C-004 L1, C-005 L2, C-006 L1, C-007 L2, C-008 L3 (hysteresis/transition), C-009 L3 (state, guard, transition); X-001 L2, X-002 L2, X-003 L1; A-002 L2, A-003 L2, A-004 L1, A-005 L3 (guard, invariant)
- Similarity check: variants share a core (C-001, C-004, C-009) and differ materially on grade (X-001, X-002), so the debate is not skipped.
