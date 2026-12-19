---
reviewer: 1
persona: analyzer
model_class: sonnet
reviewer_model_self_report: "claude-gw-tier1b (Claude, tier1b gateway model)"
---

# Reviewer card (analyzer, sonnet)
## Verdict
FAIL. The tasklist builds nearly all of the spec: reader, classifier, streak reducer, `status_report` wiring, exit rule, text line, W6 reducer and both documents. Its Constraints also keep the owner's answers of 2026-12-01 correctly. One Blocking gap remains. Task 1's acceptance criteria never check the reader's `exhausted` computation, the budget counted across both handles, or the rotation-between-opens race. A wrong reader could pass every Task 1 check, and Task 2 wrongly says matrix row E15 is covered by Tasks 1 and 4. The other findings are Medium or Note.

## Findings
| ID | Grade | Finding | Evidence (file:line, or "[INFERRED]" first when you could not cite) |
|---|---|---|---|
| F1 | Blocking (Missing): affected task is Task 1 (acceptance), and Task 2's coverage claim is false | The spec gives `exhausted` three true cases and two false cases (step 9). That includes the conservative case "current file read from its start but no budget left for `.1`". `exhausted` feeds `limited` versus `short`, which Tasks 2 and 4 display. Task 1 only names the `exhausted` field and points at "steps 1 to 9". None of its seven acceptance bullets checks the value of `exhausted`. None checks "budget counted across both handles", which the spec's reader test row lists. None checks a rotation between the two opens. A reader that returns `exhausted` as always false, or that lets `.1` use a fresh budget, passes every bullet. Task 2 says rows E6, E7, E15, E21 and E23 are "covered by Task 1 and Task 4". E15 appears in no acceptance bullet of Task 1 or Task 4. The `short` versus `limited` split (E14) is also unchecked end to end. | Task file (read at lines 51-59, 71-77, 82-89): Task 1 bullets 1-7 contain no `exhausted` check; Task 2 line 74 claims E15 is covered. Spec `source.md:133` (step 9), `:146-147` (race rows), `:349` (reader test row, "budget counted across both handles"). Matrix row E15 at `.dev/issues/816/worker-spec/merged-requirements.md:418`; row E14 at `:417`. |
| F2 | Medium: Task 7 (W6 snippet) | The W6 snippet is required to read the cron log and call `cycle.shadow_acceptance`. Task 7 does not say how the snippet gets the audit lines. It does not say the snippet must derive `complete` as `not tail.exhausted and tail.read_error is None` for each source (spec 7.1). It does not say the snippet must use `AuditLog.read_tail`. A snippet that passes the default `complete=True` would satisfy the Task 7 bullets while defeating the `truncated_coverage` guard that Task 5 builds. The 256 KiB default budget may also not hold a whole shadow run, and nothing says to pass a larger budget. | Task file Task 7 (read lines 124 and 127-131). Spec `source.md:221` (caller derives `complete`) and `:242`. |
| F3 | Medium: Task 4 / spec test layer | The spec puts the `status_report` tests (`None` and a real `AuditLog`) in `test_cycle.py`, and the tasks scatter them. Task 3's acceptance bullets do not say which file holds the real-`AuditLog` test. That is not harmful by itself. Task 3 also has no test for an `AuditLog` over a state directory with no audit file giving evidence `missing` and no `read_error` key. It states that default but only lists acceptance for `None`. | Task file lines 67 and 70-74 (Task 3). Spec `source.md:350`. |
| F4 | Note: Task 6 | `docs/designs/issue-watcher.md` line 367 says `last_completed_cycle_at` was added "so `status` need not read the audit tail". After this change `status` does read the tail, for the streak. The sentence is still true for the health rule but now misleading, and no task touches it. Task 6's edit list does not include it. | `docs/designs/issue-watcher.md:367` (read). Task 6 text (lines 112-118) does not mention it. |
| F5 | Note | Tasks 2, 4 and 7 cite `.dev/issues/816/worker-spec/merged-requirements.md` for E1 to E28 and FR numbers. The file is untracked, so it is unreadable from another checkout. It exists in this worktree. | Brief line 7; the file was read here. |
| F6 | Note | Spec step 1 says an `OSError` on the current file "ends the call with no lines". Task 1 says "keeps the lines already read". Both give the same result, because nothing is read yet and `.1` is gated on "read from its start". The Task 1 wording does not state the gate for this case. | `source.md:125`; Task 1 text. |

## Coverage audit
- `INF-002` (three reducers, `source.md:22`): matcher miss. Task 2 builds `classify_cycle` and `cycle_streak`, and Task 5 builds `shadow_acceptance`.
- `INF-009` (never join `.1` to a current file not read from its start, `source.md:131`): matcher miss. Task 1 states the condition, and its bullet "never opened when the current file was not read from its start" tests it. The related `exhausted` result is the real gap (F1).
- `INF-030` (the three exit-6 tests stay unchanged): matcher miss. Task 3 acceptance bullet 3 names all three tests, which exist at `tests/issue_watch/test_cli.py:1104`, `:1111` and `:1120`.
- `R-1` (cycles the rule cannot see): covered in substance by Task 7's list of unseen cycles. It is a cross-reference, not a requirement of this design.
- `INF-018` (rewrite the `status_report` docstring): the real owner is Task 3, as the brief says. The docstring sentences at `cycle.py:1578-1580` match the quoted text.

## What I checked
- The brief at `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-plan/nested/reflect-1/reviewer-briefs/reviewer-1.md`, lines 1-160.
- The tasklist, Tasks 1-7 and Constraints, at `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md` (lines 60-132 directly, the rest through the brief's hunks).
- The spec `source.md`, lines 98-402 in full (sections 4.3 to 14), plus its heading list.
- `src/superclaude/cli/issue_watch/cli.py:148-202` (the exit line, `_print_status`, the `status_command` call site).
- `src/superclaude/cli/issue_watch/cycle.py:1560-1629` (the `status_report` docstring and the `healthy` key).
- `tests/issue_watch/test_cli.py:150-179` and `:1138-1177`. The test names, `NOT_ROOT` at `:1223`, `LockHolder` at `:1250` and `holder` at `:1269` resolve by Grep, at the plan's line numbers.
- `docs/designs/issue-watcher.md` at lines 364-367 and 731-750, plus Grep hits for the stale sentences at lines 121, 127, 230-231, 367, 404-406 and 733.
- The E1 to E28 matrix rows in `.dev/issues/816/worker-spec/merged-requirements.md:404-431`.

## Self-reported confidence
0.78

reviewer_model_self_report: claude-gw-tier1b (Claude, tier1b gateway model)

## Calibration (blind, calibrator class opus, calibrator_diversity degraded)
C: 0.77. dims: citation 0.75, coverage 0.80, classification 0.80, risk 0.85, actionability 0.65. Calibrator note: the task-file line numbers behind Blocking F1 are wrong (Task 1 acceptance bullets are plan lines 36-43; the false E15 claim is at plan line 56); the substance of F1 was not disputed.
