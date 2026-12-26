# Diff Analysis: reviewer card comparison (reflect, post-execution, issue 1853)

## Metadata
- Generated: 2026-12-25T21:40:00Z
- Variants compared: 3
- Variant 1 = reviewer 1 (analyzer; assigned tasks T4, T5, T6); Variant 2 = reviewer 2 (qa; assigned T1, T2, T3 and the verification logs); Variant 3 = reviewer 3 (refactorer; assigned T7, the unmapped hunk DEV-1 and duplication)
- Total differences found: 24
- Categories: structural (2), content (6), contradictions (4), unique (9), shared assumptions (3)
- Focus areas: correctness, coverage, deviation-classification

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card layout | Fenced yaml; `checked` block with hard-limit reasoning; no overall verdict line | Unfenced yaml; top-level `verdict: FAIL`; `adherence_summary` counts; `verification_review` block | Fenced yaml; `checks_with_no_defect` list; no overall verdict line | Low |
| S-002 | Status given to tasks outside the reviewer's assigned slice | `success` with the evidence text "outside my slice" (T1, T2, T3, T7) | `partial` with "no independent task verdict" (T4 to T7) | `success` for all seven tasks, each with its own evidence lines | Medium |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Verdict on T1 (new tests for the launch guard) | success, none (diff read only, fail-first log not opened) | partial, drift | success, none (cites test_launch_level_guard.py:163-184, 5118 and the worker file 716-808) | High |
| C-002 | Overall result | No blocking, no Medium, four Notes | FAIL, one finding graded "Blocking (Missing)" with severity MEDIUM | No blocking; five Medium, four Notes | High |
| C-003 | Deviation class of T5 (worktree guard edit) | necessary (folder test run instead of the named file; `make sync-dev` run early) | not audited | none | Medium |
| C-004 | Accuracy of the T7 documents and pull request notes | success, outside slice, no document finding | not audited | success, with five Medium accuracy findings (F1 to F5) | Medium |
| C-005 | Hard limit (no command refused before is allowed now) | Holds, by reading lines 584, 600, 628, 645 and worktree guard 145, plus compare log `refused-today-now-allowed=0` | Not analysed in code; confirms the quoted-message test allows the `orca` form and refuses the `orca-ide` form | Holds, by reading the same lines, plus compare figures 680/2040/378/0 | Low (agreement) |
| C-006 | Unmapped hunk `.dev/troubleshoot/diagnosability-rounds.json:14-16` | necessary | silent | necessary (DEV-1; notes the hunk is not in diff.patch) | Low (agreement) |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Does T1 meet its plan? Plan line 44: "A swapped row is asserted refused wherever its `orca` row is refused." | Yes (success) | No: `test_second_name_escape_rows_are_refused` at tests/hooks/test_launch_level_guard.py:5120 runs at launch level "W" only, while the original escape rows run at all four levels (3372-3391) | Yes (success) | High |
| X-002 | T5 deviation class | necessary | n/a | none | Low |
| X-003 | Status of T4 to T7 | success | partial (slice convention, not a defect claim) | success | Low |
| X-004 | Worth of the pair test at tests/hooks/test_launch_level_guard_worker.py:787-808 | It is the safeguard that catches a later merge of the two names into one pattern (F2) | It is the quoted-message distinction the plan requires | It repeats rows 750 and 775; removing it loses no coverage, keeping it is defensible (F9) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 2 | F1: the second-name escape test covers one of four launch levels; plan line 44 says "wherever" | High |
| U-002 | 3 | F1: pr-notes.md:32-34 omits the tenth failure of full run 1 (speed test of the edited launch guard, 3.792 s against 3.5 s) | Medium |
| U-003 | 3 | F2: pr-notes.md:30 lists `bash -c`, `eval`, `xargs` as unhandled without saying this holds only for the worktree guard | Medium |
| U-004 | 3 | F3: the technical reference contradicts itself at lines 363, 1010, 1512, 1979, 2030, 2045; the follow-up list in pr-notes omits five of them | Medium |
| U-005 | 3 | F4: version 7 written in the column "At tag `v6.4.0`" (line 230) | Medium |
| U-006 | 3 | F5: line 2021 says `orca-ide` commands are judged like their `orca` forms; the deliberately stricter quoted-message case is in no document | Medium |
| U-007 | 3 | F6 to F9 Notes: old `to-do` path in pr-notes; "version 7 makes both guards see" although the worktree guard has no version line; name-swap helper written twice (third copy in t5-compare.py); pair test repeats two rows | Low |
| U-008 | 1 | F1 to F4 Notes: stale header comment (worktree guard 29-31); no comment on why the demanded name stays `orca` (584, 628); `orca-ide status() orca-ide worktree create` still allowed as before; task 5 log holds the folder run | Low |
| U-009 | 1 | Time-limit reasoning: an `orca-ide` word runs the same code as an `orca` word, fewer fit in 65,536 bytes (inferred, no run with about 7,200 words) | Medium |

## Shared Assumptions

| # | Agreement point | Precondition | Classification | Level |
|---|-----------------|--------------|----------------|-------|
| A-001 | All three accept the saved logs (5271 passed, compare 2040 runs, fail-first counts) | The saved logs faithfully record the runs; nobody reran anything | STATED (each card lists it under grounding gaps) | L2 |
| A-002 | Variants 1 and 3 conclude the hard limit holds; Variant 2 does not dispute it | The 680-command compare set plus code reading is enough to prove that no refused-before command is allowed now, at every launch level and for both guards [SHARED-ASSUMPTION] | UNSTATED | L3 (guard, boundary) |
| A-003 | All three audit the supplied `artifacts/diff.patch` | The supplied patch holds every changed hunk (Variant 3 notes that DEV-1 is not in it) [SHARED-ASSUMPTION] | UNSTATED | L2 |

## Taxonomy tags
- L1 (surface): S-001, U-007, U-008
- L2 (structural): S-002, C-003, C-004, C-006, X-002, X-003, U-002, U-003, U-004, U-005, U-006, A-001, A-003
- L3 (state mechanics, guard behaviour): C-001, C-002, C-005, X-001, X-004, U-001, U-009, A-002

## Summary
- Total structural differences: 2
- Total content differences: 6
- Total contradictions: 4
- Total unique contributions: 9
- Shared assumptions: 3 (2 UNSTATED, promoted to debate points)
- Highest-severity items: X-001 / C-001 / U-001 (T1 launch-level coverage), C-002 (overall verdict)
