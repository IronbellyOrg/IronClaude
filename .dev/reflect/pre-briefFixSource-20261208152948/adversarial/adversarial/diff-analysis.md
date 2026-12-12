# Diff Analysis: reviewer-card Comparison

## Metadata

- Generated: 2026-12-08T15:37:00Z
- Variants compared: 2 (variant-1 = analyzer card, haiku class, verdict FAIL; variant-2 = qa card, opus class, verdict PASS)
- Total differences found: 16 (structural 1, content 9, contradictions 3, shared assumptions 3; unique contributions 7 are a view over the content rows)
- Categories: structural (1), content (9), contradictions (3), unique (7), shared assumptions (3)
- Subject of both cards: a 5-task plan (`.dev/tasks/to-do/TASK-WF-briefFixSource-20261208-152701/TASK-WF-briefFixSource-20261208-152701.md`) against its spec (`.../source.md`); both read the live code under `tests/paid/`.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Granularity | 3 findings, all graded Blocking, no Notes | 8 findings graded 5 Medium and 3 Note, plus a long `checked` paragraph that names confirmed points | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Task 4 records `coordinator_tools` after `wait_relay`, which Task 3 makes raise on a menu | F2, Blocking: the failed case is left without the structured tool list; fix in the case-finalization path plus a free test through the real `case` | F1, Medium: same defect, same evidence (`test_terminal_asks_real.py:125-126`); R4 still met in substance because `Suite.save` copies the screen and transcript; fix in the `finally` of `case` or in `Suite.save`, or read the names from the copied transcript | High |
| C-002 | Who opens the pull request the spec requires (source.md:31) | F1, Blocking (Missing): plan says the executor opens none and names no handoff | F4, Medium: add one line saying the PR is opened after Task 5 with `/sc:pr-submit --monitor 3` outside the executor; nothing inside the plan depends on it | Medium |
| C-003 | Task 5 "If a cap is hit or a case fails, stop" | F3, Blocking (Decision): no first-failure stop mechanism; the existing cap is two failed cases (`budget.py:37`) | Not raised; the `checked` paragraph confirms a `HarnessError` in the probe sets `suite.halted` through `case` | Medium |
| C-004 | Third UNVERIFIED item (wrapped terminal text of the menu) | Not raised | F2, Medium: Task 3 relies on exact substrings that may wrap on a narrower terminal; add the item to Constraints and have the report say whether the check matched | Medium |
| C-005 | Task 5 first-time gates table | Not raised | F3, Medium: the report contents do not name the gates table of the earlier rerun report | Medium |
| C-006 | Task 1 acceptance pins | Not raised | F5, Medium: "the only tool you use is Bash" is asked in the body but no acceptance pin checks it | Medium |
| C-007 | Coverage matrix completeness | Not raised | F6, Note: no inferred rows for source.md:28-32 or the later clauses of R3 and R5 | Low |
| C-008 | Task 5 acceptance conditionality | Not raised | F7, Note: the report criterion cannot be met on the blocked-without-go path the first criterion allows | Low |
| C-009 | Task 3 fixture and Task 2 flag spelling | Not raised | F8, Note: trimmed tail of the screen only; no branch if `claude --help` shows another flag spelling | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | Overall verdict | `verdict: FAIL` (three Blocking findings) | `verdict: PASS` ("None of the findings changes a named decision, misses a required deliverable in substance or creates a safety risk") | High |
| X-002 | Grade of the Task 4 recording defect (C-001) | Blocking (Missing, Drift) | Medium, because R4 is satisfied by the saved screen and transcripts | High |
| X-003 | Grade of the missing PR assignment (C-002) | Blocking (Missing, Drift) | Medium, because the PR is opened after `/sc:implement` by standing practice | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | C-003: no first-failure stop for the paid run | Medium |
| U-002 | 2 | C-004: wrapped-text risk of the menu check | Medium |
| U-003 | 2 | C-005: first-time gates table missing from Task 5 | Medium |
| U-004 | 2 | C-006: unpinned "only tool" clause | Medium |
| U-005 | 2 | C-007: coverage matrix omissions | Low |
| U-006 | 2 | C-008: unconditional report criterion | Low |
| U-007 | 2 | C-009: fixture trimmed, flag-spelling branch | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | Requirement R4 asks for the structured `notes["coordinator_tools"]` list in each failed case, not only for the saved screen and transcripts | Both variants find the Task 4 recording gap (C-001) and both say Task 5's per-case list cannot be filled from the notes | High: it decides whether C-001 is a missing deliverable (Blocking) or a weakness (Medium) | UNSTATED (source.md:23 says "saved in the case evidence on failure"; it does not say how) |
| A-002 | The grading rule of the review brief (Blocking only for a changed named decision, a missing required deliverable, or a safety risk; Medium for substance nothing named rests on; Note for form) applies to every finding of both cards | Both cards use the grades; the variants differ in applying them | High | STATED (reviewer brief) |
| A-003 | A deliverable that the standing process performs outside the plan (the pull request after `/sc:implement`) can be left outside the plan text without making the plan incomplete | Both variants say the plan does not assign the PR; they differ in whether that is a defect of the plan | Medium | UNSTATED |

Promoted to [SHARED-ASSUMPTION] diff points: A-001, A-003 (UNSTATED). A-002 is STATED, not promoted.

## Summary

- Total structural differences: 1
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-001, X-001, X-002, A-001
- Diff points counted for convergence: S 1 + C 9 + X 3 + A 2 promoted = 15
- Taxonomy tags: L1 surface: S-001, C-007, C-008, C-009; L2 structural: C-001, C-002, C-005, C-006, X-001, X-002, X-003, A-003; L3 state-mechanics: C-003 (stop guard), C-004 (boundary of the substring guard), A-001 (state recorded on the failing path)
