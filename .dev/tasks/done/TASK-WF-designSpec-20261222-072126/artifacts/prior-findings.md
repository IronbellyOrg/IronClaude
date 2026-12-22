review: 2 of 4

## Verdict: PASS

None of the three prior blockers (D-001, D-002, D-003) is still blocking, and the changed hunks add no new blocker. The reviewer found one Medium-style item and one Note, both recorded below; they do not fail the review. (Saved by the orchestrator from the returned text of the `reflect-reviewer` agent; the reviewer has no Write tool. The reviewer labelled F1 and F2 MINOR and non-blocking; its prose calls F1 "Medium" in its own words.)

## What I covered

- I read the diff-w output in full and the whole candidate plan.
- I read the prior report's text for D-001 to D-003 only.
- I read the archived owner file, which gives the OD-2 words: `yes`, `no` ("the issue stops") and `split` (land the reflect and wording parts; move the launch prompt and scan test to a new issue). Its default is "stop: no exception row, no dated allowlist entry".
- I read the executor (`/home/coder/.claude/skills/sc-implement-protocol/SKILL.md` and `refs/retry.md`) and the issue's own regression gate at `.dev/issues/1392/issue-body.md` lines 119-127.

## The three prior blockers

**D-001: resolved.** The constraint at plan line 21 now states three separate behaviours:
- `no` or unanswered (default `stop`): the run is not started and no repository file changes.
- `split`: Tasks 1 to 7 and Task 11 land, and Tasks 8 to 10 record `not done`.
- `yes`: all tasks land.

The clause that folded `split` into `no` is gone. The Task 8, 9 and 11 text no longer says "split and no both mean stop". Task 8 ("runs on yes only and records `not done` on split") and Task 11 ("OD-1 no, OD-2 split") now agree with the constraint.

**D-002: resolved.** Task 11 now has an acceptance bullet for the regression gate:
- It runs the named pytest set, `make lint`, `git diff --check` and `make test`.
- A `make test` failure is allowed only if it also fails on a clean `origin/integration` and is named in `pr-notes.md`.
- The staged-path check now allows paths under `.dev/tasks/`, as issue-body line 127 requires.
- The pytest list is not the issue's exact command. That is finding F1.

**D-003: resolved.** The executor ignores `depends-on` and runs tasks in source order. It needs a `complete` line for every task, and it halts a blocked task. That means a held task has to be one the executor can finish, and each gated task now has a second branch for that:
- Tasks 4, 7, 8 and 9 each have a "Gate branch" bullet. When the owner did not say yes, the task changes no repository file and writes one `not done: ...` line into `./artifacts/owner-decisions.md`. The bullet says it "is the whole acceptance".
- Tasks 5, 6 and 10 each have a "Gate branch" bullet keyed to the earlier task's `not done` line.
- No held task says stop or blocked anymore. The only remaining stop is Task 10's "stop and report" when the real-tree scan fails on text outside the allowlist. It does not apply to a held task, and the issue asks for that stop (issue-body line 104).
- The executor can finish these tasks. The write goes to `.dev/tasks/` and shows in the Q2 diff, and the Q3 reviewer can grade it against the gate bullet.
- One residual risk, not a finding: the other acceptance bullets stay unconditional above the gate bullet. A strict reviewer could mark them unmet on a `not done` run. The explicit "whole acceptance" wording should prevent that.

## New findings

- **F1 (Medium in the reviewer's words, origin=changed).** The Task 11 bullet calls itself "The regression gate of the issue", but the pytest list is not the issue's command (issue-body line 120):
  - It leaves out the whole `tests/cli/reflect/` directory and `tests/issue_pipeline/test_brief.py`.
  - It adds `test_coordinator_protocol.py` and the explicit `test_base_precedence.py`.
  - The omitted tests are still covered by `make test`, by Task 4's reflect run and by Task 8's `test_brief.py` check. So no wrong outcome can pass the gate, but the label is not accurate.
- **F2 (Note, origin=changed).** Tasks 8 and 9 write `not done: OD-2 <answer or unanswered>`, but the constraint says `no` or unanswered means the run is not started. Those two cases can never reach the executor. This is harmless over-generality and only a wording mismatch.

## Not checked

- I did not re-grade Medium findings D-004 to D-011.
- I did not check the claims about source line numbers or test pins in the plan, since they are unchanged text.
- I did not run anything.

## Findings block

```findings-v1
{"prior": "D-001", "status": "resolved"}
{"prior": "D-002", "status": "resolved"}
{"prior": "D-003", "status": "resolved"}
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The regression gate of the issue passes: `uv run pytest tests/core/test_default_branch_agreement.py", "refs": [".dev/issues/1392/issue-body.md:120"], "claim": "The Task 11 pytest list is labelled as the issue's regression gate but omits tests/cli/reflect/ and tests/issue_pipeline/test_brief.py, which only make test and Tasks 4 and 8 cover.", "origin": "changed"}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "otherwise this task changes no repository file, `./artifacts/owner-decisions.md` gets the line `not done: OD-2 <answer or unanswered>`", "refs": [".dev/tasks/to-do/TASK-WF-designSpec-20261222-071237/TASK-WF-designSpec-20261222-071237.md"], "claim": "The gate branch of Tasks 8 and 9 covers an unanswered OD-2, which the constraint says never starts the run, so that wording can never apply.", "origin": "changed"}
```
