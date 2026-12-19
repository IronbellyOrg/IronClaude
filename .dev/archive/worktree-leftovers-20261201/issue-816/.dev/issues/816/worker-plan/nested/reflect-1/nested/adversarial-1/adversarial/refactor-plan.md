# Refactoring Plan: Merge into Base (Variant 2, card 2)

"plan N" = line N of `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md`, read in full by the orchestrator for this step. "spec N" = line N of `source.md` in the same folder. The merged output is one verdict (FAIL) with a finding list, not a rewrite of the plan.

## Overview
- Base: card 2 (three Blocking findings, all re-checked and standing). Card 1 adds M-1 and notes; card 3 adds the documentation findings M-2 to M-4 and Notes N-6 to N-8.
- Merged verdict: FAIL, three Blocking, four Medium, eight Note.
- Verdict reading: card 3's PASS is not carried; its own advocate withdrew it in round 2 (round2-3, "Does the PASS verdict still hold? No").

## Decision on the dissent: the combined byte-budget test (B-3)
Card 3 says Medium at 50%; cards 1 and 2 say Blocking at 70 to 75%. Decided by the grading rule: **Blocking**.
- The rule's second arm reads "a required deliverable is absent in substance". Spec 349 lists "budget counted across both handles" as a required reader test, and spec 135 bounds the total "across both files". Plan 36-43 holds no case in which the current file is under budget and `.1` could take a fresh budget: bullet plan 36 uses one 10 MiB file, which spends the whole budget before `.1` is considered, and bullet plan 38 tests whether `.1` opens, not a combined bound. A reader that gives `.1` a fresh budget passes every Task 1 bullet.
- The quoted number the plan rests on is `STATUS_TAIL_BYTES` = 256 KiB "in total" (plan 36, plan 33 "with the remaining budget"); the bound across both handles is the one named invariant of the reader, and no bullet checks it.
- The same structure holds for B-1: a wrong build passes the acceptance list. Card 3 conceded B-1 as Blocking at 85% on exactly that ground; grading B-3 Medium would be inconsistent with it.
- Card 3's counter ("adding a case adds a check rather than changing a named one") is a fair reading of the rule's first arm, and the reason the dissent is kept on record. It does not answer the second arm. Risk to the grade: if "deliverable" is read as a whole missing task, B-3 falls to Medium. The FAIL verdict stands either way (B-1 and B-2 are settled).
- Record: B-3 Blocking, debate position "contested, card 3 dissents at 50% Medium", orchestrator confidence 70%.

## Planned changes (findings carried into the merged verdict)

### Blocking
**B-1 (from card 2 F2; card 1 F2 graded it Medium; debate settled Blocking, 85-88%).** Task 7, plan 124, acceptance plan 129. The section 7 snippet is required to read the cron log and call `cycle.shadow_acceptance` (plan 124) and nothing says how it obtains the audit lines or derives `complete`. Plan 97 gives `complete=True` as the default and says the runbook snippet of Task 7 is the only reader of the cron log; plan 101 tests the reducer only with `complete=False` passed in. Spec 221: the caller derives `complete` as `not tail.exhausted and tail.read_error is None` for each source. A snippet using the default passes every Task 7 bullet (plan 127-131) and disables `truncated_coverage`. Repair: require the snippet to read audit lines with `AuditLog.read_tail` per source, derive and pass `complete=`, and add an acceptance bullet that the added text shows the derivation. Optional (card 1): say whether a larger budget is passed for a whole shadow run (spec silent).

**B-2 (from card 2 F1; debate settled Blocking, 65-72%).** Task 2, plan 51 against plan 58, test bullet plan 54. Plan 51 (and spec 203) say `last_bad_reason` is a key of `audit.REASONS`, "else the fixed token `unknown_reason`", and null at count 0; plan 58 says it "never carries text that is not a key of `audit.REASONS`". `audit.py:112` is `REASONS = frozenset(REASON_TABLE)` and `unknown_reason` appears in no module under `issue_watch/` (grep count 0 in each), so a correct build fails plan 58 as written. Plan 54 tests an unknown exit-0 reason, never a bad line with an unknown reason. Weakest Blocking item: plan 51 names the token, so only the acceptance-check arm carries it. Repair: reword plan 58 to allow a key, the token, and null at count 0; add a bad-line case with a reason outside `audit.REASONS`.

**B-3 (from card 2 F3 and card 1 F1, budget part; contested, see above).** Task 1, plan 36-43 (add after plan 38). Repair: a parametrized case with a small non-empty current file under budget and a large `.1`, `open` wrapped as in plan 36, asserting the bytes read across both opens are at most `STATUS_TAIL_BYTES` and the returned lines are the last complete lines of the combined stream (spec 135, 349).

### Medium
**M-1 (card 1 F1, `exhausted` and E15 parts; all advocates Medium).** Task 1 and Task 2, plan 56 and plan 33. No Task 1 bullet asserts the reader's `exhausted` (five cases, spec 133) and plan 56 says rows E6, E7, E15, E21 and E23 "are covered by Task 1 and Task 4"; no bullet in plan 36-43 or plan 82-89 tests a rotation between the two opens (E15). `exhausted` feeds `limited` against `short` (plan 51, 57). Rotation is residual under the owner default (plan 21, spec 148), so no decision changes. Repair: add a reader-level `exhausted` bullet and a rotation case, or drop E15 from plan 56.

**M-2 (card 3 F1; Medium).** Task 7, plan 124. `docs/designs/issue-watcher-setup.md:332` still reads "**1 from `status`.** The last completed cycle is more than 900 seconds old, or there is none yet." Plan 124 edits lines 546-558, 434, 672, 186, 554 and never 332; spec 298 has the same gap. After Task 4, exit 1 also means three bad cycles with `healthy: yes`. Repair: add line 332 to plan 124.

**M-3 (card 3 F2; Medium).** Task 7, plan 124 against Task 6, plan 112. The runbook field table at `issue-watcher-setup.md:434-446` gets no `cycle_streak` row; plan 112 adds it to the design document only.

**M-4 (card 3 F4; Medium).** Task 6, plan 112 and acceptance plan 117. The required 10.3 sentence says the SLO helper's input comes from the shared reader `AuditLog.read_tail`; `docs/designs/issue-watcher.md:752` says `slo_numbers` reduces `audit.jsonl.4` to `audit.jsonl`, the reader opens two files (plan 33), and `slo_numbers` has no production caller. As a present-tense claim it is inaccurate, and plan 117 makes it an acceptance item. Repair: future tense ("the W12 caller will use") and say how `.2` to `.4` would be reached.

### Note
- **N-1** (card 1 F4, card 3 F3). `docs/designs/issue-watcher.md:367` ("so `status` need not read the audit tail") is a stale rationale, still true for the `healthy` rule; line 406 is "no change" by requirement (`merged-requirements.md:441`). Plan 26 names lines "364 and 406" as UNVERIFIED; the sentence is at 367. Card 3 graded Medium; the debate re-graded to Note (C-004, C-013, X-004).
- **N-2** (card 1 F3, card 3 F7). Task 3 (plan 67, 70-74) names no file for its real-`AuditLog` test; spec 350 puts it in `test_cycle.py`. The FR-021 test at `test_cli.py:1140` asserts `not (...audit.jsonl).exists()` unconditionally, so "extend" (plan 80) needs it made conditional. Card 1's other half (no default test for a missing audit file) is false: plan 67 updates the whole-dict test that runs with no audit file.
- **N-3** (card 1 F5). Plan 21, 22, 56, 86 rest on the untracked `.dev/issues/816/worker-spec/merged-requirements.md`; readable in this worktree.
- **N-4** (card 1 F6). Spec step 1 ("ends the call with no lines") and plan 33 ("keeps the lines already read") give the same result.
- **N-5** (card 2 F4; Medium on the card, Note by the debate). The coverage matrix omits spans (reader, `exhausted`, caller `complete`); it is a reviewer input and nothing in the plan rests on it (C-010).
- **N-6** (card 3 F5; Medium on the card, Note after the card's own concession). Plan 95 "Depends on: Task 1" lets Task 5 edit `cycle.py` beside Tasks 2 and 3 (plan 51, 67); only a parallel executor is affected. Repair if parallel: depend on Task 3.
- **N-7** (card 3 F6). The `status_report` docstring at `cycle.py:1578-1580` says "Reads ``dispatch.json`` and the ``DISABLED`` mtime and nothing else", already false because `cycle.py:1594` calls `_read_prompts`; the same holds for design 733 and runbook 434. The Task 3 rewrite (plan 67) should name `launch-prompts.json`.
- **N-8** (card 3 F8). `issue-watcher-setup.md:558` carries "so that rule is not built" as a clause; plan 124 and plan 127 name only the phrase, so a literal deletion could leave half a sentence. "State both rules" probably forces a rewrite.

### Not carried as plan findings
- Card 3 S-002 (scope each card read): a reviewer-process weakness, Medium by the advocates, nothing in the plan rests on it. Recorded in the merge log.
- Card 1 line-number errors (plan "51-59, 71-77, 82-89", "line 74"; correct are plan 36-43 and plan 56) and card 3's brief-line citations: Notes on the cards (S-005), not on the plan.
- Card 2's "Drift" labels and identity mismatch (S-006, S-007): Notes on the card.

## Changes NOT being made
- Card 3's verdict PASS and the sentence "Nothing the plan names rests on any of them": contradicted by B-1 to B-3 and by its own F4 (X-007).
- Grading B-3 Medium: rejected above.
- Raising M-2 to M-4 to Blocking: nothing named (a decision, interface, acceptance check or number) rests on them; plan 15 states the runbook goal in general terms only.

## Risk summary
| Risk | Level | Note |
|------|-------|------|
| B-3 grade is contested | Medium | one dissent, 50% Medium; FAIL does not depend on it |
| Card 2 identity mismatch | Low | every B finding re-checked against plan, spec and code |
| Plan lines drift | Low | plan 25 says line numbers were read at HEAD 2ca358630; all lines above read in this worktree on 2026-12-01 |

## Review status
Plan lines 20, 21, 26, 33, 36, 38, 51, 54, 56, 58, 67, 80, 95, 97, 101, 112, 117, 124, 127, 129 were read in the tasklist for this step; code and doc lines (`audit.py:112`, `cycle.py:1578-1580` and `:1594`, `issue-watcher-setup.md:332` and `:558`, `issue-watcher.md:367` and `:752`) were read by `sed -n`; spec 203, 221, 349 were read. Not re-read by the orchestrator: `merged-requirements.md` lines and `test_cli.py:1140` (taken from the cards and the diff analysis).
