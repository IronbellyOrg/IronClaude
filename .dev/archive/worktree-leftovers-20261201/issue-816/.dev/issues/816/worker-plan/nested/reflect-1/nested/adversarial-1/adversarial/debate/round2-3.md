# Round 2 (rebuttal) - advocate for card 3 (refactorer, opus)

Plan lines are "plan N" (tasklist `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md`), spec lines "spec N" (`.../source.md`). Re-read this round: plan 30-132 (every plan line below was checked in that read), spec 131-135, 200-226, 346-351, `audit.py:112`, `issue-watcher.md:367`, `issue-watcher-setup.md:332, 434, 554, 558`, `cycle.py:1536-1594`. Grep of `unknown_reason` under `issue_watch/`: no match. I ran no tests and changed nothing else.

## 1. Answers to the criticisms of card 3

Does the PASS verdict still hold? No. I concede it in full. Card 3's "What I checked" never covers spec 119-155 or 219-238. Plan 51 against plan 58 and plan 124-131 against spec 221 are acceptance-check defects that card 3 did not see. Its sentence "The plan's claims about the code are correct" is not supported for Tasks 1, 2 and 7. The correct card 3 verdict would be FAIL, caused by findings it did not raise. Its own eight findings stay Medium or Note and do not by themselves fail the plan.

| # | Criticism (quoted) | Position | Evidence I checked |
|---|---|---|---|
| 1 | R1-1, R1-2, R1-3, R2-1: "Card 3's PASS is wrong ... it never read spec 119-155 or 219-238." | ACCEPT | Spec 133 (five `exhausted` cases), 135 (budget "across both files") and 221 (caller derives `complete`) are in those spans. Plan 36-43, 51/58 and 124-131 are where the defects are. |
| 2 | R1-1, R1-2: "Card 3 marks INF-024 'Covered' although plan 124-131 has no `complete`." | ACCEPT | Plan 124 names the call `cycle.shadow_acceptance` and no derivation. Plan 97 gives `complete=True` as default and says "the runbook snippet of Task 7 does" read the cron log. "Covered" holds for the call, not for the derivation. |
| 3 | R1-1, R1-2: "Card 3 contradicts itself: 'Nothing the plan names rests on any of them' against F4 'the new sentence is false'." | ACCEPT | Plan 117 makes the section 10.3 shared-reader sentence an acceptance item. `issue-watcher.md:752` says `slo_numbers` reduces `.4` to the current file (grep output truncated, the line is long). The verdict sentence overreaches. F4 stays Medium. Grade effect: none. |
| 4 | R1-1, R1-2, R1-3: "Card 3's F3 over-reaches: the `:406` half is 'no change' and `:367` stays true." | ACCEPT | `issue-watcher.md:367` reads "so `status` need not read the audit tail". It is still true for the `healthy` rule; it is a stale rationale. Line 406 is "no change" in `merged-requirements.md:441`. Both halves Note. Card 3's Medium was one grade high. |
| 5 | R1-1, R1-3: "F5 (Task 5 depends only on Task 1) is Medium at the top of its range." | ACCEPT as Note | Plan 95 "Depends on: Task 1"; Task 5 edits `cycle.py` beside Tasks 2 and 3 (plan 97, 51, 67) but uses only `audit.REASONS` (`audit.py:112`), which exists. A sequential executor is unaffected. Note unless parallel execution is planned. |
| 6 | R1-1, R1-2: "Card 3 cites brief lines, not plan lines (S-005)." | ACCEPT | Note. Card 1 had wrong plan lines. Same class. |
| 7 | R1-1, R1-2, R1-3: "Card 3 has zero findings on Tasks 1, 2 and 5 acceptance; no L3 analysis." | ACCEPT | Its L3 content is F7 (FR-021 test) and F8 only. This is the cause of the wrong verdict. |
| 8 | R1-2: "Card 3 never read the spec sections holding the Blocking items; PASS rests on a partial read." | ACCEPT | See row 1. Provenance of the read is a process defect (Medium or Note by the rubric: nothing in the plan rests on it), but it is why the verdict fails. |
| 9 | R2-1, R2-2: "S-002 (scope read) is a Medium process weakness; nothing in the plan rests on it." | ACCEPT | Under the rubric a reviewer's reading scope is not something a plan decision rests on. I grade it Medium as the others did. |
| 10 | R1-1: "Card 3's F1, F2, F4 (docs) are real; Medium." | ACCEPT (not a criticism, confirmed) | `issue-watcher-setup.md:332` still says exit 1 is "more than 900 seconds old, or there is none yet"; plan 124 lists lines 546, 558, 434, 672, 186, 554 and not 332. `:434-446` field table: plan 124 edits the paragraph only; plan 112 adds `cycle_streak` to the design doc only. Both remain Medium: nothing named rests on them, but the goal at plan 15 says the runbook describes the new behaviour. |
| 11 | R1-1, R1-2, R1-3: "F6 / F7 / F8 are true Notes." | ACCEPT | `cycle.py:1578` says "Reads ``dispatch.json`` and the ``DISABLED`` mtime and nothing else" while `cycle.py:1594` calls `_read_prompts` (defined at `:1536`). `issue-watcher-setup.md:558` carries "so that rule is not built" as a clause inside a longer sentence, and plan 127 greps only for the phrase. |
| 12 | R1-3 (my own concession, challenged by R2-1 and R2-2): combined budget "Medium: plan 33 and 36 carry 'remaining budget' and 'in total' in prose; adding a case adds a check rather than changing a named one". | QUALIFY | Plan 33 says ".1 with the remaining budget" and plan 36 says "at most `STATUS_TAIL_BYTES` bytes in total", so the requirement is in the text. But plan 36's fixture is one 10 MiB file: the first read uses the whole budget, `reached_start` is false (spec 131), `.1` is never opened, and a reader that gave `.1` a fresh budget would never be exercised. Plan 38 tests when `.1` opens, not a combined bound. Spec 349 lists "budget counted across both handles" as a required reader test. The opposing advocates are right that correcting this changes bullet 36's fixture, not only adds a line. I still grade Medium, at 50%, because bullet 36 is true as far as it goes and no named decision or number changes. This is the one contested Blocking item; see section 3. |
| 13 | R1-1 and R2-1: "Card 3's C-007 (`unknown_reason`) miss is Blocking." | ACCEPT at 65% | Plan 51: "else the fixed token `unknown_reason`"; plan 58: "`last_bad_reason` never carries text that is not a key of `audit.REASONS`". `REASONS = frozenset(REASON_TABLE)` (`audit.py:112`) and the token is nowhere in `issue_watch/`. Plan 54 tests an unknown exit-0 reason only, never a bad line with an unknown reason. Counter-argument I keep in view: spec 203 itself says "a key of `audit.REASONS`, else the fixed token", so plan 58 is a short paraphrase of a spec sentence, and "text" could be read as free text. But bullet 58 is a gate that a correct build fails when read literally; it is an acceptance check that must change. |
| 14 | R1-2 and R2-2: "C-002 / C-008 (`complete`) is Blocking." | ACCEPT at 85% | Plan 97 says the snippet is the only reader. Plan 124 and plan 126-131 never mention `complete`. Spec 221: "the caller derives it as `not tail.exhausted and tail.read_error is None`". A snippet that takes the default passes every Task 7 bullet and turns `truncated_coverage` off. I raised my R1-3 figure from 60% to 85% because plan 97 makes the snippet the sole caller, which defeats my R1-3 "the snippet is documentation" counter: the snippet is the deliverable that makes Task 5 usable. |
| 15 | R1-1 and R1-3: "Card 3's verdict that the plan's 'line numbers' are correct vs its F3 (plan 26's 364 is 367)." | ACCEPT | Minor wording slip, Note. |

## 2. Final positions on the Highest-severity list of diff-analysis.md

"Superior" means which card handled the point best. Card 3 is superior on none of the seventeen points. It is the only card with any content on S-003's documentation side, which is the nearest to a card 3 win.

| Point | Superior card (1/2/3/hybrid) | Final grade | Confidence % | Evidence |
|---|---|---|---|---|
| X-001 (grade of missing `complete` in the Task 7 snippet) | 2 | Blocking | 85 | Plan 97 (sole reader of cron log, default `complete=True`), plan 124-131 silent, spec 221 puts the derivation on the caller. |
| X-002 (can a wrong reader pass Task 1) | hybrid 1/2 | Medium for the combined budget (contested, Blocking by cards 1 and 2); Medium for `exhausted` and rotation | 50 | Plan 36 uses one 10 MiB file; plan 38 tests when `.1` opens; spec 135, 349 (budget "across both handles"); spec 133 (`exhausted`); plan 56 vs plan 36-43 and 82-89. A wrong reader does pass the bullets; the grade dispute is only about the arm. |
| X-006 (overall verdict) | 2 on count, 1 right on FAIL | FAIL (Blocking count: two settled, one contested) | 90 | Plan 58 vs 51 and plan 124-131 vs spec 221 are two settled Blocking items. Card 3's PASS fails. FAIL does not depend on the contested budget item. |
| C-001 (Task 1 `exhausted`, budget, E15) | 1 | Medium (the budget element contested; `exhausted` and E15 Medium) | 55 | Spec 133 five cases; plan 36-43 assert no reader `exhausted`; plan 56 says E15 is covered by Tasks 1 and 4 and plan 36-43, 82-89 have no rotation case; spec 148 calls rotation residual under the owner default (plan 21). |
| C-002 (W6 `complete`, card 1 F2) | 2 | Blocking (card 1 under-graded) | 85 | As X-001. |
| C-007 (`unknown_reason` vs plan 58) | 2 | Blocking | 65 | Plan 51 vs plan 58; `audit.py:112`; spec 203; grep: no `unknown_reason` in `issue_watch/`; plan 54 has no bad-line-with-unknown-reason case. Weakest of the Blocking items. |
| C-008 (W6 `complete`, card 2 F2) | 2 | Blocking | 85 | As X-001. |
| C-009 (combined-handle budget test) | 2 | Medium (contested; Blocking by cards 1 and 2) | 50 | As X-002; card 2's case (small non-empty current file plus large `.1`, assert the combined bound) is the right fix. |
| C-019 (overlap 1: Task 1 acceptance) | hybrid 1/2 | Medium for all three elements, budget element contested | 50 | As C-001 and C-009. |
| C-020 (overlap 2: Task 7 `complete`) | 2 | Blocking | 85 | As X-001. |
| C-021 (overlap 3: `unknown_reason`) | 2 | Blocking | 65 | As C-007. |
| S-001 (verdict) | 2 | FAIL; card 3's PASS not supported | 90 | As X-006. |
| S-002 (scope read) | 2 (card 1 close) | Medium | 85 | Card 3 read spec 156-217 and 286-399 only; every Blocking item sits in spec 119-155 or 219-238. A process weakness nothing in the plan rests on. |
| S-003 (where findings sit) | hybrid (2 and 1 on Tasks 1, 2, 7; 3 on documentation Tasks 6, 7) | Medium | 80 | Acceptance defects in Tasks 1, 2, 7 (plan 36-43, 51/58, 124-131). Documentation defects only card 3 found: `issue-watcher-setup.md:332`, `:434-446`, `issue-watcher.md:752`. |
| U-001 (`exhausted` unchecked; E15 claim false) | 1 | Medium | 78 | Spec 133; `exhausted` appears in the plan only at plan 33, 51, 57; plan 56 false for E15. |
| U-005 (`unknown_reason`) | 2 | Blocking | 65 | As C-007. |
| U-006 (concrete budget test case) | 2 | Medium on grade (contested); the test case itself is correct and should be added | 50 | As C-009. |

## 3. Settled and contested Blocking findings

**Settled (cards 1 and 2 hold Blocking; I concede it):**
- W6 `complete` derivation in Task 7 (X-001, C-002, C-008, C-020). Deciding sentence: spec 221, "the caller derives it as `not tail.exhausted and tail.read_error is None`", with plan 97, "No production code reads the cron log; the runbook snippet of Task 7 does", while plan 124 and plan 126-131 never mention `complete`.
- `unknown_reason` against plan 58 (C-007, C-021, U-005). Deciding sentence: plan 58, "`last_bad_reason` never carries text that is not a key of `audit.REASONS`", against plan 51, "else the fixed token `unknown_reason`", with `REASONS = frozenset(REASON_TABLE)` at `audit.py:112` lacking the token. I concede it at 65%, the lowest of the settled items.

**Contested (card 3 alone holds Medium, at 50%):**
- Combined byte budget (C-009, U-006, the budget element of C-001 and C-019, and with it X-002). Deciding sentence: spec 349, "budget counted across both handles", listed as a required reader test, against plan 36-43, where bullet 36 uses one 10 MiB file and no bullet has a current file under budget plus a `.1`. It reads Blocking if "acceptance check that must change" includes rebuilding the fixture of bullet 36; it reads Medium if bullet 36 is true as far as it goes and the fix only adds a case. The FAIL verdict does not depend on it.

**Not contested:** the reader-level `exhausted` bullet and the false E15 cross-reference at plan 56 are Medium for all four advocates. The documentation findings (`issue-watcher-setup.md:332`, `:434-446`, `issue-watcher.md:752`) are Medium for all.

## 4. Blocking findings the plan must repair

Line numbers checked against the plan file in this round.

1. Task 1, plan 36-43 (add after plan 38; contested, include it anyway): add a parametrized reader case with a small non-empty `audit.jsonl` under budget and a large `audit.jsonl.1`, `open` wrapped in the `audit` namespace as plan 36 does, asserting total bytes read across both opens is at most `STATUS_TAIL_BYTES` and the returned lines are the last complete lines of the combined stream (spec 135, 349). Optional, Medium: one bullet asserting the reader's `exhausted` for the spec 133 cases, and fix plan 56 so E15 is either given a rotation case or removed from the "covered by Task 1 and Task 4" sentence.
2. Task 2, plan 58 (with plan 51 and 54): reword to "`last_bad_reason` is a key of `audit.REASONS`, else the fixed token `unknown_reason`, and null when `count` is 0", and add to plan 54 one case with a bad line whose reason is not in `audit.REASONS`, expecting `unknown_reason` (spec 203).
3. Task 7, plan 124 and acceptance bullet plan 129: require the section 7 snippet to read the audit lines with `AuditLog.read_tail` per source, derive `complete = not tail.exhausted and tail.read_error is None` for each source, pass `complete=` to `cycle.shadow_acceptance`, and add to plan 129 a check that the added text shows that derivation (spec 221).

Medium repairs for the author to fold in (not Blocking): runbook line `issue-watcher-setup.md:332` and the field table at `:434-446` added to plan 124's edit list; the plan 112 and 117 shared-reader sentence reworded against `issue-watcher.md:752`; plan 127 to cover the whole clause at `issue-watcher-setup.md:558`.
