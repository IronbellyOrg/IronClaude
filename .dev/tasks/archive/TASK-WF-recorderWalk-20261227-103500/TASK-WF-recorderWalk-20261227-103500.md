---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-recorderWalk-20261227-103500
version: "1"
priority: High
created_date: "2026-12-27"
---

# Prove the recorder on 12 finished packages

Source: ./source.md

Goal: 12 finished packages chosen without looking at any gap, everything frozen, then one verdict on the recorder: PASS or FAIL.

## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- The files frozen by pull request 1985 are not changed: `expcost/sessions.py`, `expcost/record.py`, `expcost/recorderrule.py`, `expcost/savedsum.py`, their two tests and the pass rule. A fault found in one of them stops the work before the freeze and is reported.
- Saved session files are read where they are and copied only to the private folder `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After the first scored row there is no second freeze, no swap of a package and no change to the rule or the code; a FAIL is reported as it is.

## Phase 1: Code

## Task 1: Walk the finished packages and copy the first 12 eligible ones

New module `.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py` (tests first, shown failing, built with `tests/builders.py` and `tests/packages.py`). It takes a `done` folder, a projects folder, a private folder and a list of package names to leave out. It reuses `realcheck.packages` (newest first by the timestamp in the name), `realcheck.candidates` and `realcheck._writes_record` to find each package's sessions. A package is rejected, with one reason word, when: it has no session; a candidate file cannot be read (it may be a writer); any selected session or helper file was written in the last hour or has a recorded folder equal to, inside or around the folder of a running `claude` process; any selected session has no running total, has a total that falls (`explore._falls`), or is not up to date (a main-file reply on a later line than the last total, or a helper reply later than the last main reply); or `record.rows` raises `MissingHelper`, `UnmatchedRecord`, `OpenTask`, `OverlappingTasks` or `UsageError`. It stops at the 12th accepted package and copies each selected session file, with its `subagents` folder, to `<private>/<package>/`, keeping the layout, then checks each copy's sha256 against its source. With fewer than 12 it copies nothing and reports the count. Output: package names, session ids, file hashes and reason words only.

Acceptance criteria:
- A made-up package each for: a stale total, a falling total, an unmatched record line, a count error, a missing helper file, a session written in the last hour; each is rejected with its own reason word.
- Fewer than 12 eligible packages stops the run with no copy made; with 13 eligible ones the 12 newest are taken.
- A test gives two packages whose sums differ greatly from their totals and both are accepted.
- No message or command text of a made-up session appears in the output.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:79

## Task 2: Freeze and score

Depends on: Task 1

New module `.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py`, two commands. `freeze <private folder> <freeze file> <named files...>` writes the sha256 of every named file and of every file under the private folder; it refuses when the private folder does not hold exactly 12 package folders, or a verdict file already exists beside the freeze file. `score <freeze file> <verdict file>` first checks every hash in the freeze file and refuses on any changed, missing or extra file in the private folder, and refuses when the verdict file exists; then runs `recorderrule.judge` on every copied session and writes one row per package and session with F, R, T per model and token kind, the result and the reasons. The recorder verdict is PASS only when every session of all 12 packages is `pass`; a `fail` or a `not-checked` makes it FAIL.

Acceptance criteria:
- A test each for: all pass gives PASS; one failing session gives FAIL; a `not-checked` session gives FAIL; a changed frozen file is refused; an added or removed private file is refused; a second freeze after a verdict is refused; a second score is refused; fewer than 12 folders is refused.
- One test removes from a copied made-up session a reply worth more than 3% of its total before the freeze, and the verdict is FAIL.
- `recorderrule.judge` is unchanged and its tests pass.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t2-tests.md`), and `./artifacts/t2-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:60

## Phase 2: Rules and walk

## Task 3: Write the six pass rules in one file

Write `./artifacts/pass-rules.md`: rule 1 is the recorder rule, by reference to the frozen `pass-rule.md` of `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/` with its hash; rules 2 to 6 are the pass rule of each of the five savings, copied word for word from the pass rule sections of parts 05 to 09 (`.dev/issues/1666/parts/`) and the issue text they cite (`.dev/issues/1666/issue-body.md`), each with its source file and line. Where a part and the issue text differ, both are quoted and the work stops for the coordinator.

Acceptance criteria:
- `./artifacts/pass-rules.md` holds six rules, each with its source, and every quoted sentence is found in that source.

## Task 4: Run the walk once

Depends on: Task 1, Task 3

Run the walk on `.dev/tasks/done/` of this branch, leaving out the packages of issue 1666's own work, and write `./artifacts/walk.md`: the branch commit, the accepted 12 with session ids and main-file hashes, every rejected package up to the 12th with its reason word, and the names left out. If fewer than 12 are accepted, stop and report; Task 5 is not run.

Acceptance criteria:
- `./artifacts/walk.md` lists 12 accepted packages newest first, and each rejected one with a reason, or states the count and that the work stopped.
- Every copy under the private folder has the hash of its source, and no file of it is in git.

## Phase 3: Freeze and verdict

## Task 5: Freeze, then score once

Depends on: Task 2, Task 4

After a fresh test run passes, run `freeze` over the copies and these files: this plan, `./artifacts/pass-rules.md`, `pass-rule.md`, `sessions.py`, `record.py`, `recorderrule.py`, `savedsum.py`, `explore.py`, `realcheck.py`, `eligibility.py`, `verdict.py`, writing `./artifacts/freeze.md`. Then run `score` once, writing `./artifacts/verdict.md`, and check the hashes again. The verdict file lists all 12 packages, every session, every number and every rejected package with its reason, states PASS or FAIL, and states what a PASS does not show: a reply missing from the saved files is caught only above 3%.

Acceptance criteria:
- `./artifacts/t5-tests.md` shows the tests passing on the frozen files before the freeze.
- `./artifacts/freeze.md` was written before `./artifacts/verdict.md`, and its hashes still match after the run.
- `./artifacts/verdict.md` names PASS or FAIL, all 12 packages and every session with its numbers, and the rejected packages with reasons.
