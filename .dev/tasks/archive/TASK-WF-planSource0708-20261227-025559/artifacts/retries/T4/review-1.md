dd5819cfc424ad0d71c94c70f680e48de046dc40 7e323736a425819a11e87ce603d3f2b03f2d3cbd
# Task 4 spec-compliance review

Earlier blocking findings: none (first review).

## Acceptance criteria

(T4.AC1 to T4.AC9 are the nine acceptance bullets of the task brief, in order.)

- T4.AC1 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:85
- T4.AC2 unmet (F1.1): .dev/eval-workspaces/exp-finding-followups/collect.py:107
- T4.AC3 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:178
- T4.AC4 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:195
- T4.AC5 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:206
- T4.AC6 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:96
- T4.AC7 met: .dev/eval-workspaces/exp-finding-followups/test_steps.py:235
- T4.AC8 met: .dev/eval-workspaces/exp-finding-followups/collect.py:88
- T4.AC9 met: .dev/tasks/to-do/TASK-WF-planSource0708-20261227-025559/artifacts/t4-green.md:10

## Findings

F1.1 ac=T4.AC2 at=.dev/eval-workspaces/exp-finding-followups/collect.py:107 anchor="A step interrupted by an injected error leaves no part file" chk=y,n,n,n family=part-file-left fix=in collect.collect_call, remove `<call id>.json.part` when the write or rename fails, and add the reply-file rename as an injected case in test_steps.py: A `collect` interrupted at the rename of its reply file leaves `local/replies/answer-answer-pA.json.part` behind (reproduced in a temporary probe: the injected error was raised and that part file was the one `*.part` left). The interruption test injects only at `usage-1.json` (test_steps.py:154-155), so it does not see this. covers="A step interrupted by an injected error leaves no part file"

F1.2 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:163 anchor="A file that still looks set to pass its aim falls under the stop rule of this line: the work stops and the coordinator is told before anything more is built (M10)." chk=n,n,n,y family=size-stop-rule fix=tell the coordinator before anything more is built (the size stop rule) and record that in the package; do not start Task 5 on the current figures: `steps.py` has 163 lines against its aim of 160 with only the answering half written, and the counted total is 1,987 of 2,000, leaving 13 lines for the reader half, the scoring step and any review fix. The green evidence records the overrun (t4-green.md:10), but I found no record in progress.md that the work stopped or the coordinator was told. The only fall-back that needs no coordinator word (the hand-order export rebuild) saves about 3 lines, which does not cover Task 5. covers="If the total looks set to pass 2,000, the work stops and the coordinator is told before anything more is built"

F1.3 ac=scope at=.dev/eval-workspaces/exp-finding-followups/steps.py:92 anchor="Tests are written before the code they test and must fail first." chk=n,n,n,y family=untested-step fix=add a call of `steps.export()` to the test (first call builds the export, second prints `skipped`), or remove "and_export" from the test name: `export()` was written with no test. `test_cases_snapshot_and_export` (test_steps.py:245-252) calls only `cases` and the skip path of `snapshot`, despite its name. A temporary probe of `export()` built the folder and printed `skipped` on the second call, so no wrong behaviour was found; the gap is the missing test.

## What was checked

- Full test folder: 358 passed. Lint: all checks passed. No bytecode or pytest cache written into the repository.
- Read steps.py, collect.py, freeze.py, drafts.py, answer.py and issues.py against the task text; traced the freeze guard, skip rules, row files, stage 2 joining, record paths and the `none` record.
- Temporary probes outside the repository (removed afterwards): reply-file rename interruption, `export()` twice, and `collect` with a reader role (stops with an error today; the reader roles belong to Task 5, so it is not a finding).

