---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-recorderWalk-20261227-103651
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
- Saved session files are read where they are and copied only under `~/.local/share/exp-cost-recording/recorder-12/` (folder mode 700). Keep no message text and no command text; no session file or copy of one enters the repository.
- No paid model call.
- The walk and its output never compare a session's token sums with its running total. Nothing is scored before the freeze.
- After scoring has started there is no second freeze, no second score, no swap of a package and no change to the rule or the code; a FAIL or a crash is reported as it is.

## Phase 1: Code

## Task 1: Walk the finished packages and copy the first 12 eligible ones

New module `.dev/eval-workspaces/exp-cost-recording/expcost/eligibility.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_eligibility.py` (tests first, shown failing, built with `tests/builders.py` and `tests/packages.py`). It takes a `done` folder, a projects folder, a private folder, a list of package names to leave out and a list of session ids to leave out. It refuses a private folder that is not empty. It reuses `realcheck.packages` (newest first by the timestamp in the name), `realcheck.candidates` and `realcheck._writes_record` to find each package's sessions. A package is rejected, with one reason word, when: it has no `progress.md`; it has no session; a candidate file cannot be read (it may be a writer); any selected session or helper file was written in the last hour; a selected session id is on the leave-out list; any running total of a selected session has a count that is not a whole number of 0 or more; a selected session has no running total, has a total that falls (`explore._falls`, run only after the count check), or is not up to date (a main-file reply on a later line than the last total, or a helper reply later than the last main reply); or `record.rows` raises `MissingHelper`, `UnmatchedRecord`, `OpenTask`, `OverlappingTasks` or `UsageError`.

Each selected session file and its `subagents` folder is copied, as soon as its package is accepted, to `<private>/copies/<package>/<project folder>/<session id>.jsonl` and `<private>/copies/<package>/<project folder>/<session id>/subagents/`; the eligibility checks above (all but the one-hour one) are run again on the copies, and a package whose copies fail them is rejected and its copies removed. The walk stops at the 12th accepted package and writes `<private>/walk.json`: the accepted packages newest first with their session ids and the sha256 of every copied file, each rejected package with its reason word, and the names and ids left out. With fewer than 12 it removes the copies and reports the count. It prints package names, session ids, hashes and reason words only.

Acceptance criteria:
- A made-up package each for: a stale total, a falling total, an unmatched record line, a count error in a reply, a non-whole running-total count, a missing helper file, a missing record file, a session written in the last hour; each is rejected with its own reason word.
- Fewer than 12 eligible packages stops the run with no copy left; with 13 eligible ones the 12 newest are taken.
- A private folder that already holds a file is refused.
- A test gives two packages whose sums differ greatly from their totals and both are accepted.
- No message or command text of a made-up session appears in the output or in `walk.json`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:79

## Task 2: Freeze and score

Depends on: Task 1

New module `.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_verdict.py`, two commands. The marker is the fixed path `~/.local/share/exp-cost-recording/scoring-started`, whatever the arguments; tests set `HOME` to a temporary folder (R2).

`freeze <private> <freeze file> <named files...>` refuses when the marker exists, when `<private>/walk.json` does not list exactly 12 packages with at least one session each, or when the files under `<private>/copies/` are not exactly those `walk.json` lists, with the same hashes. It writes the sha256 of every named file, of `walk.json` and of every copy.

`score <private> <freeze file> <verdict file>` refuses when the marker exists, or when any frozen hash differs, or a file under `copies/` is missing or extra. It then creates the marker with an exclusive create, before the first row. It runs `recorderrule.judge` on exactly the sessions `walk.json` lists; a helper file is never judged as a session. Any error raised for a session becomes a `fail` row naming the error's type, and a refused row is written with its `refused` text. The verdict is PASS only when 12 packages were scored, each with at least one session, and every session is `pass`; otherwise FAIL. It then checks every frozen hash again; if that check fails the verdict is FAIL (R3). It writes the verdict file: the verdict, one row per package and session with F, R, T per model and token kind, the result and the reasons, every rejected package with its reason from `walk.json`, the result of the second hash check, and that a reply missing from the saved files is caught only above 3%.

Acceptance criteria:
- A test each for: all pass gives PASS; one failing session gives FAIL; a `not-checked` session gives FAIL; an error raised while judging gives FAIL; a frozen hash that differs at the second check gives FAIL (R3); a `walk.json` with no sessions is refused; a changed frozen file is refused; an added or removed copy is refused; a second score with another private folder and verdict path is refused (R2); a score after a crash is refused; a freeze after a score is refused.
- One test runs walk, freeze and score together on made-up packages with a helper file, and another removes from one session a reply worth more than 3% of its total before the walk and gets FAIL.
- `recorderrule.judge` is unchanged and its tests pass.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t2-tests.md`), and `./artifacts/t2-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:60

## Phase 2: Rules and walk

## Task 3: Write the six pass rules in one file

Write `./artifacts/pass-rules.md`: rule 1 is the recorder rule, by reference to the frozen `pass-rule.md` of `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/` with its hash; rules 2 to 6 are the rules of the five savings, copied word for word from parts 05 to 09 (`.dev/issues/1666/parts/`) and the issue text they cite (`.dev/issues/1666/issue-body.md`), each sentence with its source file and line. Rules 2 to 4, the three token savings, also carry the pass and bad-run rules of `.dev/issues/1666/parts/03-paired-runner.md` lines 14-15 (R1). Copy the pass rule section and also every condition elsewhere in the part that decides a result (when a pair counts as not cheaper, what counts as "not run", what side A is, raw or price-weighted tokens). Two owner answers on record settle points of rules 3 and 6 and are quoted with them, word for word: "A8 - part 06 -list price decides" and "Part 09 - baseline is too parallel test runs without a limit". Where a part, the issue text and these answers still differ, all are quoted and the work stops for the coordinator.

Acceptance criteria:
- `./artifacts/pass-rules.md` holds six rules, each sentence with its source, and every quoted sentence is found in that source.
- Every line of each of the parts 05 to 09 that decides a result appears in its rule, and lines 14-15 of part 03 appear in rules 2 to 4 (R1).

## Task 4: Run the walk once

Depends on: Task 1, Task 3

Run the walk on `.dev/tasks/done/` of this branch. Leave out the packages `TASK-WF-plan01SessionRea-20261226-145800`, `TASK-WF-exploreRecorderG-20261227-070122`, `TASK-WF-ruleCheck-20261227-080425` and this package (all work of issue 1666), and the three sessions of the exploration. Write `./artifacts/walk.md` from `walk.json`: the branch commit, the accepted 12 with session ids and main-file hashes, every rejected package with its reason word, and what was left out. If fewer than 12 are accepted, stop and report; Task 5 is not run.

Acceptance criteria:
- `./artifacts/walk.md` lists 12 accepted packages newest first, and each rejected one with a reason, or states the count and that the work stopped.
- No file under the private folder is in git.

## Phase 3: Freeze and verdict

## Task 5: Freeze, then score once

Depends on: Task 2, Task 4

First compare the files pull request 1985 froze with the hashes in `.dev/tasks/done/TASK-WF-ruleCheck-20261227-080425/artifacts/freeze.md`; any difference stops the work. After a fresh test run passes, run `freeze` over the copies and these files: this plan, `./artifacts/pass-rules.md`, `./artifacts/walk.md`, `pass-rule.md`, `sessions.py`, `record.py`, `recorderrule.py`, `savedsum.py`, `explore.py`, `realcheck.py`, `eligibility.py`, `verdict.py`, `.dev/issues/1666/issue-body.md`, `.dev/issues/1666/parts/*.md` (B1: hashes only; nothing under `.dev/issues` is changed or staged), writing `./artifacts/freeze.md`. Then run `score` once, writing `./artifacts/verdict.md`.

Acceptance criteria:
- `./artifacts/t5-tests.md` shows the tests passing on the frozen files before the freeze.
- `./artifacts/freeze.md` was written before `./artifacts/verdict.md`, and the verdict states that its hashes still matched after scoring.
- `./artifacts/verdict.md` names PASS or FAIL, all 12 packages and every session with its numbers, and the rejected packages with reasons.
