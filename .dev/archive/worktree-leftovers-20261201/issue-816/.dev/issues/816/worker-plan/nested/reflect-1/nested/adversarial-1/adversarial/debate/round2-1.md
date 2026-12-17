# Round 2 (rebuttal) - advocate for card 1 (analyzer)

Plan lines are "plan N" (tasklist TASK-WF-designReport-20261201-114648.md), spec lines "spec N" (source.md). Re-read this round: plan 33-43, 51-58, 76-91, 93-132; spec 133, 135, 203, 221, 349; `audit.py:112` (`REASONS = frozenset(REASON_TABLE)`; `unknown_reason` appears nowhere else under `issue_watch/`). Grep of "exhausted" in the plan: only plan 33, 51, 57.

## 1. Answers to the criticisms of card 1

| # | Criticism (quoted) | Position | Evidence I checked |
|---|---|---|---|
| 1 | Round 1-2: "Card 1 ... grades its own F2 Medium when the diff says Blocking (C-002 under-graded)". Round 1-3 agrees. | ACCEPT | Plan 97: "No production code reads the cron log; the runbook snippet of Task 7 does". Plan 124 and its acceptance bullets (plan 126-131) never mention `complete`; plan 97 gives `complete=True` as the default; spec 221: "the caller derives it as `not tail.exhausted and tail.read_error is None`". A default-`complete` snippet passes every Task 7 bullet and disables `truncated_coverage`. Card 1's own sentence is the Blocking test. |
| 2 | Round 1-2: "[card 1] leaves out the `unknown_reason` contradiction at plan 51 vs 58 entirely". | ACCEPT | Plan 51: `last_bad_reason` is a key of `audit.REASONS`, "else the fixed token `unknown_reason`" (spec 203 says the same). Plan 58: "never carries text that is not a key of `audit.REASONS`". `audit.py:112` shows the token is not a key. A correct build fails bullet 58 as written. Card 1 missed it. |
| 3 | Round 1-2 and 1-3: card 1's F3 "no test for an `AuditLog` over a state dir with no audit file" is "false". | ACCEPT | Plan 67 states the missing-file default and updates the whole-dict `test_status_json_has_exactly_the_design_fields`, which runs with no audit file. Only the unnamed test file is true, and that is a Note. F3 was over-graded as Medium. |
| 4 | Round 1-2 and 1-3: card 1's Task 1 line numbers ("51-59, 71-77, 82-89", "line 74") are wrong. | ACCEPT | The bullets are plan 36-43 (criteria header plan 35); the E15 claim is plan 56. Wrong line number on a true statement: Note. |
| 5 | Round 1-2 and 1-3: card 1's F1 "bundles a Blocking grade with Medium-level parts" (`exhausted` value, E15, rotation). | QUALIFY | Combined budget alone carries Blocking: spec 349 lists "budget counted across both handles" as a required reader test and plan 36-43 has no such case. For `exhausted` I concede Medium: spec 349 has no `exhausted` row, plan 57 tests the reducer side, and the effect is `limited` vs `short`. Rotation between opens is residual under spec 148 / plan 21 (Medium). The false E15 cross-reference at plan 56 stands as true (no rotation bullet in plan 36-43 or 82-89; `exhausted` appears only at plan 33, 51, 57). |
| 6 | Round 1-3: "Card 1's grades are inconsistent: it calls the `complete` omission Medium while calling the weaker combined-budget gap Blocking". | ACCEPT (fix by raising F2) | Both say "a wrong implementation passes the bullets". Consistency is restored by grading both Blocking, not by lowering F1. |
| 7 | Round 1-3: "the combined-budget gap is Medium: plan 33 and 36 carry 'remaining budget' and 'in total' in prose; adding a case adds a check rather than changing a named one". | REJECT | Plan 36's "in total" bullet uses one 10 MiB file, so the whole budget is spent before `.1` opens; plan 38 tests whether `.1` opens (and a missing current file, where `.1` gets the whole budget), not a combined bound. A reader that gives `.1` a fresh budget passes plan 36-43. Prose is not the gate (A-004); spec 349 names the test as required, so a required test is absent. Same logic that makes plan 58 Blocking. I put this at 75%, not higher, because card 3's "adds a check, changes none" reading is a fair reading of the rule. |
| 8 | Round 1-2/1-3: card 1 did not examine the doc defects (runbook `issue-watcher-setup.md:332`, `:434-445`; `issue-watcher.md:752`). | ACCEPT | True and Medium (C-011, C-012, C-014); none changes a Blocking result. |
| 9 | Round 1-2: card 1 did not state it ran nothing (S-009). | ACCEPT | Note. |
| 10 | Round 1-2: F3 label "Task 4 / spec test layer" on a Task 3 finding is loose. | ACCEPT | Note. |

## 2. Final position on the Highest-severity list of diff-analysis.md

| Point | Superior card | Final grade | Confidence % | Evidence |
|---|---|---|---|---|
| X-001 (grade of missing `complete` in Task 7 snippet) | 2 | Blocking | 88 | Plan 97 (snippet is the only cron-log reader, default `complete=True`), plan 124-131 silent, spec 221 puts the derivation on the caller. |
| X-002 (can a wrong reader pass Task 1) | hybrid 1/2 | Blocking (combined budget); Medium (`exhausted`, rotation) | 80 | Plan 36-43 vs spec 135, 349; `exhausted` only at plan 33, 51, 57; card 3 never read spec 119-155. |
| X-006 (overall verdict) | 2 on the count; 1 right on FAIL | Blocking (FAIL stands, three Blocking) | 90 | Plan 58 vs 51; plan 124-131 vs spec 221; plan 36-43 vs spec 349. Card 3's PASS rests on an unread span. |
| C-001 (Task 1 `exhausted`, budget, E15) | 1 | Blocking for the budget element; Medium for `exhausted` and E15 | 75 | Plan 36-43, 56, 82-89; spec 133, 148, 349. |
| C-002 (W6 `complete`, card 1 F2) | 2 | Blocking (card 1 under-graded) | 88 | As X-001. |
| C-007 (`unknown_reason` vs plan 58) | 2 | Blocking | 72 | Plan 51 vs 58; `audit.py:112`; spec 203. Weakest of the three: plan 51 names the token, so only the acceptance-check arm carries it. |
| C-008 (W6 `complete`, card 2 F2) | 2 | Blocking | 88 | As X-001. |
| C-009 (combined-handle budget test) | 2 | Blocking | 75 | Spec 135, 349; plan 36 (single 10 MiB file), 38. Card 2's case (small non-empty current file plus large `.1`, assert the combined bound) closes it. |
| C-019 (overlap 1) | hybrid 1/2 | Blocking (budget); Medium (`exhausted` value, rotation) | 78 | As C-001. |
| C-020 (overlap 2) | 2 | Blocking | 88 | As X-001. |
| C-021 (overlap 3) | 2 | Blocking | 72 | As C-007. |
| S-001 (verdict) | 2 | Blocking (FAIL) | 88 | As X-006. |
| S-002 (scope read) | 2 | Medium (card 3 process weakness; nothing in the plan rests on it) | 85 | Card 3 read spec 156-217 and 286-399 only; every Blocking item sits in spec 119-155 or 219-238. |
| S-003 (where findings sit) | hybrid (2 and 1 on Tasks 1, 2, 7; 3 on doc tasks) | Medium | 78 | Acceptance defects in Tasks 1, 2, 7 (plan 36-43, 51/58, 124-131); doc defects in Tasks 6, 7 only card 3. |
| U-001 (`exhausted` unchecked; E15 claim false) | 1 | Medium | 75 | Spec 133; plan 33, 51, 56, 57; no reader-level `exhausted` bullet. |
| U-005 (`unknown_reason`) | 2 | Blocking | 72 | As C-007. |
| U-006 (concrete budget test case) | 2 | Blocking (as C-009) | 78 | Spec 349; plan 36. |

## 3. Settled and contested

**Settled Blocking (all three advocates accept Blocking or concede it in round 1):**
- W6 `complete` (X-001, C-002, C-008, C-020). Card 1 conceded its grade, card 2 holds it, card 3 conceded "Blocking, or at least on the line" (about 60%). Deciding sentence: spec 221 "the caller derives it as `not tail.exhausted and tail.read_error is None`" plus plan 97 "the runbook snippet of Task 7 does [read the cron log]", with plan 124-131 silent.
- `unknown_reason` (C-007, C-021, U-005). Card 2 holds it, card 1 conceded it, card 3 conceded at about 65%. Deciding sentence: plan 58 "never carries text that is not a key of `audit.REASONS`" against plan 51 "else the fixed token `unknown_reason`".

**Contested (one advocate dissents):**
- Combined budget (C-009, U-006, the budget element of C-001). Card 3 holds Medium (about 50%). Deciding sentence: spec 349 lists "budget counted across both handles" as a required reader test; plan 36-43 contains no case where the current file is under budget and `.1` could take a fresh one. If the grader reads "required deliverable absent in substance" as needing a whole missing task, card 3 wins; if it counts a spec-required test row missing from the acceptance list, Blocking holds.
- Residual grading of `exhausted` and E15 (Medium by cards 1 and 2 after concession; card 3 agrees Medium). Not contested in grade, only in who found it.

## 4. Blocking findings the plan must repair

1. Task 1, plan 36-43 (add after plan 38): add a parametrized reader case with a small non-empty `audit.jsonl` under budget and a large `audit.jsonl.1`, wrapping `open` in the `audit` module namespace, asserting total bytes read across both opens is at most `STATUS_TAIL_BYTES` and that the returned lines are the last complete lines of the combined stream (spec 135, 349). Optionally add the reader-level `exhausted` assertions of spec 133 (Medium).
2. Task 2, plan 58 (with plan 51): reword to "`last_bad_reason` is a key of `audit.REASONS`, else the fixed token `unknown_reason`, and null when `count` is 0", and add to plan 54 a case with a bad line whose reason is not in `audit.REASONS` expecting `unknown_reason` (spec 203).
3. Task 7, plan 124 and its acceptance at plan 126-131 (the section 7 snippet bullet is plan 129): require the snippet to read the audit lines through `AuditLog.read_tail` per source, compute `complete = not tail.exhausted and tail.read_error is None` for each source, pass `complete=` to `cycle.shadow_acceptance`, and add an acceptance bullet that a Grep of the snippet finds the derivation (spec 221).

Medium, not Blocking, for the plan's author to fold in: plan 56 (E15 cross-reference false; add a rotation case or drop E15 from the sentence), the runbook `issue-watcher-setup.md:332` and `:434-445` edits, and the plan 112-117 sentence on `issue-watcher.md:752`.
