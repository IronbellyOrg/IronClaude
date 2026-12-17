# Round 2 (rebuttal) - advocate for card 2 (qa)

Plan lines are "plan N" (tasklist `TASK-WF-designReport-20261201-114648.md`), spec lines "spec N" (`source.md`). Re-read this round: plan 31-132 (all line numbers below checked against that read), spec 133, 135, 203, 221, 349, `audit.py:112` (`REASONS = frozenset(REASON_TABLE)`), and a grep of `unknown_reason` under `issue_watch/` (no match). I ran nothing.

## 1. Answers to the criticisms of card 2

| # | Criticism (quoted) | Position | Evidence I checked |
|---|---|---|---|
| 1 | Round 1-1 and 1-3: card 2's F4 (matrix omits spans) is "over-graded ... Note, not Medium"; "nothing in the plan rests on the matrix". | ACCEPT | Nothing in plan 31-132 cites the matrix JSON; the plan cites `merged-requirements.md` (plan 56, 86) instead. A reviewer-input weakness the plan does not rest on is a Note. I did not re-open the matrix JSON; the concession rests on the plan side, which I read. |
| 2 | Round 1-1: card 2 "missed the `exhausted` value and ... the false E15 cross-reference"; it "explicitly declined to count it". | ACCEPT | Plan 56 says E6, E7, E15, E21, E23 "are covered by Task 1 and Task 4". Plan 36-43 has no rotation-between-opens bullet (plan 38 tests when `.1` opens, not a rotation between the two opens) and Task 4 plan 82-89 has none. `exhausted` is only defined at plan 33 and used at plan 51 and 57 (reducer side); no Task 1 bullet asserts the reader's `exhausted` (spec 133 gives five cases). Grade Medium (spec 148 calls rotation residual; `exhausted` only picks `limited` vs `short`). Card 2 should have counted plan 56. |
| 3 | Round 1-1 and 1-3: card 2 has "no finding on Tasks 5, 6 and 7's documentation", missing `issue-watcher-setup.md:332`, `:434-446`, `issue-watcher.md:752`. | ACCEPT | Plan 124 lists edits at 434, 546-558, 672, 186, 554 and never 332; plan 112 and 117 put the shared-reader sentence in section 10.3 while plan 33 says `.2` to `.4` are never opened. Real Medium findings. They change no Blocking result. |
| 4 | Round 1-1 and 1-3: card 2 tags every finding "Drift", a post-execution label (S-006); self-report "ChatGPT" with `identity_mismatch_suspected` (S-007). | ACCEPT | Process and formatting. Note. My verification of F1-F3 below does not depend on the card's provenance. |
| 5 | Round 1-3: C-007 "Blocking at about 65%"; Round 2-1: "weakest of the three: plan 51 names the token, so only the acceptance-check arm carries it". | QUALIFY | Plan 51 says "else the fixed token `unknown_reason`" (spec 203 says the same); plan 58 says `last_bad_reason` "never carries text that is not a key of `audit.REASONS`". `REASONS` is `frozenset(REASON_TABLE)` (`audit.py:112`) and `unknown_reason` appears nowhere under `issue_watch/`, so the token is not a key and a build that follows plan 51 and spec 203 fails plan 58 as written. Plan 54 tests an unknown exit-0 reason, never a bad line with an unknown reason, so the token branch has no test. Blocking by the "acceptance check" arm; I give 70%, not higher, because the prose carries the token and an executor would likely implement it. |
| 6 | Round 1-3: combined budget is "Medium: plan 33 and 36 carry 'remaining budget' and 'in total' in prose; adding a case adds a check rather than changing a named one". Round 2-1: "a fair reading of the rule". | QUALIFY | The prose is there: plan 33 "with the remaining budget", plan 36 "at most `STATUS_TAIL_BYTES` bytes in total". But plan 36 uses a 10 MiB file that spends the whole budget before `.1` is considered, and plan 38 never tests a combined bound, so a reader that hands `.1` a fresh budget passes every bullet at plan 36-43. Spec 349 lists "budget counted across both handles" as a required reader test, and spec 135 says total bytes are bounded "across both files". A required test row absent in substance is the "required deliverable" arm. I hold Blocking at 70%; a grader who reads "deliverable" as a whole task, not a spec-named test row, would land on card 3's Medium. |
| 7 | Round 1-3: C-002 / C-008 `complete` is "Blocking, or at least on the line"; counter: "the snippet is documentation, not shipped code". | QUALIFY | Plan 97: "No production code reads the cron log; the runbook snippet of Task 7 does", and plan 97 defaults `complete=True`. Plan 124 describes the snippet as reading the cron log and calling `cycle.shadow_acceptance`; plan 126-131 (the snippet bullet is 129) never mention `complete`. Spec 221: "the caller derives it as `not tail.exhausted and tail.read_error is None` for each source". The snippet is the only caller, so the guard Task 5 builds (plan 101) is dead unless Task 7 says how it is fed. That the snippet is documentation does not matter: it is the deliverable that makes W6 usable. Blocking, 85%. |
| 8 | The calibrator note on card 2: F2 and F3 "read Blocking but are untested gaps ... Medium would also fit". | REJECT | An untested gap is exactly what plan 36-43 and 126-131 let through: a wrong implementation passes. The rule's "acceptance check" and "required deliverable" arms cover that. |
| 9 | Round 1-3: card 2 raised neither the false docstring (C-016) nor the FR-021 test restructuring (C-017). | ACCEPT | Both Note. Plan 67 rewrites the docstring; plan 80 says the FR-021 test is extended. No Blocking effect. |
| 10 | Round 1-1: card 2's "Calibration" and "I ran nothing". | ACCEPT | Honest statement; my own checks above are reads and one grep, so nothing here was run either. |

## 2. Final position on the Highest-severity list of diff-analysis.md

| Point | Superior card (1/2/3/hybrid) | Final grade | Confidence % | Evidence |
|---|---|---|---|---|
| X-001 (grade of missing `complete` in Task 7 snippet) | 2 | Blocking | 85 | Plan 97 (snippet only cron-log reader, default `complete=True`), plan 124-131 silent, spec 221 puts derivation on the caller |
| X-002 (can a wrong reader pass Task 1) | hybrid 1/2 | Blocking (combined budget); Medium (`exhausted`, rotation) | 75 | Plan 36-43 vs spec 135, 349; `exhausted` only at plan 33, 51, 57; card 3 never read spec 119-155 |
| X-006 (overall verdict) | 2 on count; 1 also right on FAIL | Blocking (FAIL stands) | 88 | Plan 58 vs 51; plan 124-131 vs spec 221; plan 36-43 vs spec 349; card 3 PASS rests on unread spans |
| C-001 (Task 1 `exhausted`, budget, E15) | 1 for the discovery; 2 for the Blocking element | Blocking for the budget element; Medium for `exhausted` and E15 | 75 | Plan 36-43, 56, 82-89; spec 133, 148, 349 |
| C-002 (W6 `complete`, card 1 F2) | 2 | Blocking | 85 | As X-001; card 1 under-graded |
| C-007 (`unknown_reason` vs plan 58) | 2 | Blocking | 70 | Plan 51 vs 58; spec 203; `audit.py:112`; grep finds the token nowhere in `issue_watch/` |
| C-008 (W6 `complete`, card 2 F2) | 2 | Blocking | 85 | As X-001 |
| C-009 (combined-handle budget test) | 2 | Blocking | 70 | Spec 135, 349; plan 36 (single 10 MiB file), 38; plan 33 and 36 prose is the counter |
| C-019 (overlap 1) | hybrid 1/2 | Blocking (budget); Medium (`exhausted`, rotation) | 75 | As C-001 and C-009 |
| C-020 (overlap 2) | 2 | Blocking | 85 | As X-001 |
| C-021 (overlap 3) | 2 | Blocking | 70 | As C-007 |
| S-001 (verdict) | 2 | Blocking (FAIL) | 88 | As X-006 |
| S-002 (scope read) | 2 (card 1 close) | Medium | 85 | Card 3 read spec 156-217 and 286-399 only; every Blocking item sits in spec 119-155 or 219-238. A process weakness nothing in the plan rests on |
| S-003 (where findings sit) | hybrid (2 and 1 on Tasks 1, 2, 7; 3 on doc Tasks 6, 7) | Medium | 78 | Plan 36-43, 51/58, 124-131 vs plan 112-124 documentation defects |
| U-001 (`exhausted` unchecked; E15 claim false) | 1 | Medium | 78 | Spec 133; plan 33, 51, 56, 57; no reader-level `exhausted` bullet in plan 36-43; no rotation bullet in plan 36-43 or 82-89 |
| U-005 (`unknown_reason`) | 2 | Blocking | 70 | As C-007 |
| U-006 (concrete budget test case) | 2 | Blocking (as C-009) | 72 | Spec 349; plan 36; small non-empty current file plus a large `.1`, assert the combined bound |

## 3. Settled and contested Blocking findings

**Settled (all three advocates hold or concede Blocking):**
- W6 `complete` (X-001, C-002, C-008, C-020). Card 1 conceded its grade, card 3 conceded "Blocking, or at least on the line". Deciding sentence: spec 221, "the caller derives it as `not tail.exhausted and tail.read_error is None` for each source", together with plan 97, "No production code reads the cron log; the runbook snippet of Task 7 does", while plan 124-131 never mention `complete`.
- `unknown_reason` (C-007, C-021, U-005). Card 1 conceded it, card 3 conceded it at about 65%. Deciding sentence: plan 58, "`last_bad_reason` never carries text that is not a key of `audit.REASONS`", against plan 51, "else the fixed token `unknown_reason`" (spec 203), with `REASONS = frozenset(REASON_TABLE)` at `audit.py:112` lacking the token.

**Contested (card 3 dissents on the grade, not on the finding):**
- Combined budget (C-009, U-006, the budget element of C-001). Card 1 and card 2 hold Blocking, card 3 holds Medium at about 50%. Deciding sentence: spec 349 lists "budget counted across both handles" as a required reader test, and plan 36-43 has no case in which the current file is under budget and `.1` could take a fresh budget. If the grader counts a spec-named test row absent as "required deliverable absent in substance", Blocking holds; if it needs a whole missing task, Medium. The verdict FAIL does not depend on it.

Not contested in grade: `exhausted` value and the false E15 claim at plan 56 are Medium for all advocates.

## 4. Blocking findings the plan must repair

1. Task 1, plan 36-43 (add after plan 38): add a parametrized reader case with a small non-empty `audit.jsonl` under budget and a large `audit.jsonl.1`, wrapping `open` in the `audit` module namespace as plan 36 does, and assert that total bytes read across both opens are at most `STATUS_TAIL_BYTES` and that the returned lines are the last complete lines of the combined stream (spec 135, 349).
2. Task 2, plan 58 (with plan 54): reword to "`last_bad_reason` is a key of `audit.REASONS`, else the fixed token `unknown_reason`, and null when `count` is 0", and add to plan 54 a case with a bad line whose reason is not in `audit.REASONS` that expects `unknown_reason` (spec 203).
3. Task 7, plan 124 and its acceptance bullet at plan 129: require the snippet to read the audit lines with `AuditLog.read_tail` per source, derive `complete = not tail.exhausted and tail.read_error is None` for each source, pass `complete=` to `cycle.shadow_acceptance`, and add an acceptance bullet that the added text shows that derivation (spec 221).

Medium, for the author to fold in (not Blocking): plan 56 (E15 is not covered by Task 1 or Task 4; add a rotation case or drop E15 from the sentence) and a reader-level `exhausted` bullet in plan 36-43; the runbook lines `issue-watcher-setup.md:332` and `:434-446` that plan 124 never edits; the 10.3 sentence at plan 112 and 117 against `issue-watcher.md:752`.
