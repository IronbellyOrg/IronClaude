---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue1666Part10T-20261227-141834
version: "1"
priority: High
created_date: "2026-12-27"
---

# Build the result file of issue 1666 after the recorder failed

Source: ./source.md

Goal: one `result.md`, written by a script from the two frozen studies, that shows the recorder's FAIL with every number, reports the five savings as "not run", and checks the saved hashes.

## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- No file named in either freeze record is changed (`.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/freeze.md`, `.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651/artifacts/freeze.md`), and nothing in either finished package is edited.
- Nothing is walked, frozen or scored again. `recorderrule.judge`, `verdict.freeze`, `verdict.score` and `eligibility.walk` are not run on the real packages.
- The private copies under `~/.local/share/exp-cost-recording/recorder-12/` are read, never changed. No session file, copy, message text or command text enters git.
- No paid model call. No full local test run; the hosted checks are the gate.

## Phase 1: Script

## Task 1: Write the script that builds the result file

New module `.dev/eval-workspaces/exp-cost-recording/expcost/result.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_result.py` (tests first, shown failing). Command: `python -m expcost.result <repo root> <private folder> <test summary file> <out file>`. A path saved in a freeze record under `.dev/tasks/to-do/` is read under `.dev/tasks/done/`. It exits non-zero and writes no file when: the verdict file is missing or does not list exactly the sessions of `walk.json`; a quoted line of `pass-rules.md` (a `>` block and its `path:line`) has no outcome in the script's table; a "not run" outcome has no reason; any hash of either freeze record differs, a listed file is missing, or a file under `copies/` is missing or extra; the test summary does not say the tests passed.

The result file holds, in this order: a plain-words opening; one outcome per part (recorder FAIL; each of the five savings "not run" with the reason from `.dev/issues/1666/issue-body.md:52`); one row per case (the 12 packages) with R, F and T per token kind, the shortfall in percent and the elapsed and working seconds, then lowest, middle and highest over the 12 for each of these; the per-model rows copied from the verdict file; every rejected package with its reason from `walk.json`; every package and session left out on purpose (`left_out_packages` and `left_out_ids` of `walk.json`, seven in the real study) with its reason from `TASK-WF-recorderWalk-20261227-103651.md:75` (the packages are all work of issue 1666, the sessions are its three exploration sessions), noting that `recorderWalk`, marked false, was never a candidate (B3); and every failing session with its reason from the verdict file; every quoted pass-rule line, the rule lines of `pass-rule.md`, and the issue's replaced 1% recorder line (`issue-body.md:48`, measured from the verdict's numbers as how far R is short of T, two ways, each with how many of the 12 are within 1%: per package summed over all models and kinds, saying that cached tokens dominate that sum, and per package the worst single model and token kind (B1)), each marked measured with its value or "not run" with a reason; the five acceptance criteria of the issue, each met, not met or not applicable with the reason (no cases, arms or scorer were written for the savings); the hash check; the limits in plain sentences, including the four named in the part, each marked as not applying where its saving was not run; and what is kept out of git: the sha256 of `walk.json`, the number of copies, and the sha256 of the walk package's `freeze.md`, which lists every copy's hash.

Seconds are read with `record.rows` from the frozen copies and each package's `progress.md` in `.dev/tasks/done/`. A package's elapsed and working seconds are the sums of `wall_s` and `work_s` over its rows of kind `task`; the file says this is task time only, while the token counts cover the whole session (B2). The file says they were computed when it was built, were not frozen and decide nothing, and lists each `progress.md` hash.

Acceptance criteria:
- A test each, on made-up input, for: a missing verdict file, a session absent from the verdict, a quoted pass-rule line with no outcome, a "not run" with no reason, a changed frozen file, a missing and an extra copy, a failing test summary; each exits non-zero and leaves no output file.
- One test builds a complete made-up study and checks the recorder outcome, the five "not run" outcomes, the spread and both figures of the 1% line (B1), and that each left-out package and session is listed with its reason (B3); no message or command text of the made-up sessions appears in the output. With a round and a review present, its seconds equal the sums over the task rows alone (B2).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- No existing module of `expcost` and no existing test changes.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:1

## Phase 2: Result

## Task 2: Build the real result file

Depends on: Task 1

Run the tests and save the summary as `./artifacts/t2-tests.md` with `superclaude evidence capture`, then run the command of Task 1 on the real studies, writing `./artifacts/result.md`. Add one short section to `.dev/eval-workspaces/exp-cost-recording/README.md` naming the command. If the script stops on a difference, report it and stop; nothing is edited to make it pass.

Acceptance criteria:
- `./artifacts/result.md` exists, is under 1000 lines, names all 12 packages, FAIL for the recorder and "not run" with a reason for each of the five savings, and states that every saved hash still matches.
- Its token numbers equal those of the verdict file, checked by a second saved command (`./artifacts/t2-crosscheck.md`).
- `git diff --name-only origin/integration` lists only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` (`./artifacts/t2-scope.md`).
- No private file is in git.
