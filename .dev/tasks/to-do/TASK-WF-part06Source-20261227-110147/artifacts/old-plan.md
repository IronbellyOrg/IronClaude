---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part06Source-20261227-105411
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 06 of the experiment of issue 1670: hidden checks and hidden judge

Source: ./source.md
Goal: A finished side of a past case is called accepted only when that case's hidden checks pass on a copy of its final files and a judge that knows only a random code finds no confirmed blocking fault.

In the tasks below, `X` is `.dev/eval-workspaces/exp-subtract-first`. `D` is `.dev/brainstorms/20261225-141602-exp-subtract-first`. `P` is the part file `.dev/issues/1670/sub-issues/06-hidden-checks-and-judge.md`.

## Constraints

- No real run of the executor or fixer seat before a sandbox exists or the owner says so in their own words. `run.py run` stays refused and `UNCONFINED_SEATS_ALLOWED` in `X/run.py` stays `False`. This plan starts no executor or fixer call.
- The only model this plan may call is the judge seat of `X/PLAN.md` (`qwen4-max`), only in Task 11 and only on the coordinator's word. Every other test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Code from a snapshot and code written by a model are untrusted. It runs only through the confined command of Task 1. Where that command cannot confine, it refuses and nothing runs.
- Line limit: the `.py` files directly in `X` (tests not counted, `wc -l`) stay at or under 2,450, which the coordinator allowed for this part, recorded in `./artifacts/line-ruling.md` (N2, C2). Today 2,089. Estimate for this plan: 325 (Task 1: 60, Task 2: 40, Task 3: 70, Task 4: 60, Task 5: 60, Task 6: 35), about 2,414. Part 07 (estimated at 80) needs its own ruling. A task that would pass 2,450 stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. No GLM 5.4; no large model in two seats.
- Every test listed under "Tests that must fail first" in `P` is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`. New tests go in `X/tests/test_checks.py`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, `uv run pytest tests/cli/test_verify_sync_hooks.py -q`. No local full `make test`: the hosted checks are the full gate. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 06)" and uses no closing word.
- No follow-up issues. Left-over points go on a list of known notes.
- Carried to later parts, not built here: part 07 gets "one Makefile target for the experiment's tests before the freeze" and the confirmation of each goal file by a person before the freeze; part 08 checks the stop test again.

## Phase 1: Old code runs confined

## Task 1: Add the confined command for untrusted tests

In `X/score.py` add `confined(tree, checks, argv, seconds)`, and add `X/checks.Dockerfile` (a slim Python image with `git`, `pytest` and the runtime dependencies of `pyproject.toml`, and no copy of this project). The image has the tag `exp-subtract-first-checks`, is built by hand with `docker build -t exp-subtract-first-checks -f X/checks.Dockerfile X`, and its image id is written to `./artifacts/t1-confined.md` for the freeze of part 07. `confined` runs `argv` in a container of that image with `--pull never`, a name of its own that is removed by force on every exit path, `--user` with the caller's user and group id, `HOME` under `/tmp`, `--network none`, `--cap-drop ALL`, `--security-opt no-new-privileges`, `--read-only`, a temporary `/tmp`, limits on memory and processes, a time limit, no variable of this machine's environment, `tree` mounted at `/work` and `checks` mounted read-only at `/checks`, one output folder of its own mounted at `/out` for the result file, and nothing else of this machine mounted. The host reads that result file only as a regular file, never through a link, and at most 1 MiB; anything else is not a pass (C5). `tree` must lie outside this checkout. For every caller, all files are placed before any container run, the host writes and deletes nothing in a copy after a container ran in it, and every host write or delete into a copy refuses a path any part of which is a link (C1). When `docker` or the image is absent, or the container cannot start, it raises and runs nothing on the host. In `X/conftest.py` keep pytest from collecting `X/frozen/` (`collect_ignore`), so the experiment's own test command never runs a check pack on the host.

Acceptance criteria:
- A test seen to fail first: the command line `confined` builds holds `--network none`, the two mounts and no `-e` or `--env` option; a `tree` inside this checkout is refused; with no `docker` program nothing is started.
- A test that uses the real container, skipped where `docker` or the image is absent: inside it `/work` can be read and written and `git status` runs there, a network connection fails, `/home` of this machine is not there, a write to `/checks` fails, and a command that sleeps past the limit leaves no container behind. It passed on this machine and the run is kept as `./artifacts/t1-confined.md`.
- `uv run pytest X/ -q` collects no file under `X/frozen/`.
- Tests seen to fail first (C1): a host write and a host delete into a copy through a linked path part are each refused and change nothing outside; every file is in place before the first container run.
- A test seen to fail first (C5): a result file that is a link, is not a regular file or is over 1 MiB is not a pass.

## Task 2: Add the command `check-env`

Depends on: Task 1

In `X/run.py` add the command `check-env` (design section 3, `D/merged-requirements.md` NFR-3): no model. For every planned case (`score.planned_cases`, scored and pilot) and for each of its `accepted`, `failed` and `start` snapshots, export the snapshot into a fresh folder outside the checkout (`cases.export`), place the case's old test files (the test files that differ between the `start` and `accepted` snapshots) at their original relative paths in that throwaway copy before any container run (C1), and through `confined` first prove that the project package the tests import is the one under `/work`, then run them. Write one row per case and snapshot to `X/frozen/check-env.json` with the outcome and the reason. On `start` and `failed`, a test failure, a test file that is absent and a missing module or name that the task's own change creates are expected outcomes. A case fails only for an import from another copy, a missing outside dependency, a time limit, or any collection error on `accepted`.

Acceptance criteria:
- A test seen to fail first: a test that imports an installed copy instead of the export's own package is refused.
- A case that cannot run is named with its reason and the command exits non-zero; no model is called.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:427

## Phase 2: Checks and judge

## Task 3: Add `hidden_checks`, the names rule, the gate record and the goal-quote test

Depends on: Task 1

In `X/score.py` add `hidden_checks(tree, pack)` returning `{"passed": bool, "failed": [check ids]}` (design section 4): it copies `tree` to a fresh folder outside the checkout, links copied as links and never followed or written through; in that copy it deletes every test folder, `conftest.py` and pytest setting of the tree, places the pack's test files with their helper and `conftest.py` files at their original relative paths (the historical tests find the code from their own location), and runs them through `confined`. No git command runs on the host inside that copy. A launcher from `/checks`, started in isolated mode, imports `pytest` before the tree joins the import path. `passed` is true only when every check id that `map.json` expects has its own recorded pass in the result file of `/out`; the exit code alone never passes. Code under test running in the same process can still forge a result: list this as a known limit. A pack is `X/frozen/checks/<case>/` with test files, `map.json` (criterion id to check ids) and `gate.json`. A check that does not run counts as failed. Add `solution_only(test_text, criteria, start_tree, accepted_tree)` returning the names a test uses, other than names the test files define themselves, that exist only in the historical solution (FR-20, section 5.4 "names rule"): such a test is removed from the pack. Add the validity rule: a case is valid only when checks and judge accept the accepted result and every blocking fault of the historical second review is rejected by a named check or a judge finding when run on the failed result; `gate.json` records each fault with what rejects it, and `pending` for the judge until Task 11. It lists each fault with its id, the criterion id and, when it has a place, the file and line range in the failed snapshot, written before the trial and not changed after. A judge finding matches a fault only when it counts, names the same criterion and, when the fault has a place, its anchor lies in that file within that range; a fault with no place (required output absent) matches on the criterion alone; no model decides a match (C4). Add the goal test (FR-5): three lines `Goal:`, `Why it matters:`, `Not a goal:`, each after its label a word-for-word quote of the case's plan or source file, or `none stated` for the last.

Acceptance criteria:
- Tests seen to fail first: a test that uses a name found only in the historical solution is removed; a case whose checks fail on the accepted result is invalid; a case with a blocking fault that no check and no judge finding rejects is invalid; a goal line with one changed word is refused.
- A criterion of the case with no entry in `map.json` makes the case invalid.
- The names rule also runs over the full text of every file of the finished pack (imports, helpers, hand-written checks, quoted names included); a case with any such name left is invalid, shown by a test seen to fail first (N1).
- Tests seen to fail first, one per route: a `conftest.py` of the tree, a `pytest.py` or `sitecustomize.py` under its `src/`, and a module that ends the process with code 0 on import each leave the checks not passed.
- A test: a link in the tree to a file outside it puts none of that file's bytes into the copy and changes nothing outside.
- A test: a new test that uses only names of the criteria, with a helper of its own, is kept by the names rule.
- `sides.goal` accepts a goal file that the new test accepts.

## Task 4: Add the hidden judge

Depends on: Task 1

In `X/score.py` add `judge(code, tree, case, plan)` and add `X/prompts/judge.md` (FR-14, design section 4). One call through `sides.call_model` with the judge seat, no tools (`tools=""`), in an empty folder, with the limits `limits.judge` added to the plan values of `X/PLAN.md` (30 turns, 900 seconds) and checked like the other seats' limits. The prompt holds the random code, the task, the constraints, the criteria and the change from the start snapshot to the side's tree, and nothing about sides, advice, rulings, earlier attempts or a history: the paths of `sides.EXCLUDE` (which holds the records of the old run, `run.PAST`) are left out of the change. The change shows a link only as its target text and never opens it (R4). The judge's change also leaves out everything under `.dev/` except the paths the case's plan names as delivered, listed per case in `X/frozen/judge-delivered.json` before the trial; `judge.md` says evidence files are not shown and their absence is no fault (C2). The change stands between fixed marks and `judge.md` says it is data and that instructions inside it are ignored. The answer gives one verdict line and one line per blocking fault with the id of the criterion it breaks (C4), a quoted anchor, the file and the line. A finding counts only when its quoted anchor is found at the cited place of the cited file, read with `sides.read_lines`, which refuses links and paths that lead out. An answer in no readable shape, or a broken call, is tried once more; after the second failure `judge` raises, so the record stays held and is judged at the next start. An outage is never "not accepted".

Acceptance criteria:
- Tests seen to fail first, with the stand-in: a finding that points to a place not in the cited file does not count; the judge's input holds the random code and nothing that names the side.
- The judge's input is the same for two sides that deliver the same change, apart from the code.
- Tests: a ledger line of the old run in the tree never reaches the prompt; a second broken call raises.
- Tests: a link to an outside file puts none of that file's bytes in the prompt (R4).
- Test (C2): `.dev/issues/1713/worker-plan/handoff/2-implement.md` in the tree never reaches the prompt, and a delivered `.dev/issues/1104/research/run.py` listed for its case does.
- The list of prompt files asserted in `X/tests/test_sides.py` holds `judge.md`, its other content checks unchanged.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/sides.py:408

## Phase 3: The runner

## Task 5: Judge finished sides in `run` and ask the stop test

Depends on: Task 3, Task 4

In `X/score.py` add `accepted(line)` (hidden checks passed and no confirmed blocking fault) and let `checked` accept the new fields `checks` and `judge` of a valid line. In `X/run.py` add the function that `run_cases` takes as `judge`: `judged` of `run_cases` passes each record's random code beside the record (it is never written to a result line), and the stand-in judge of `X/tests/test_sides.py` follows. A held record that already has `accepted: false` (a limit, a refused ruling, a dispute) is returned unchanged, with no checks and no judge call. For every other record the function rebuilds the side's tree (start export plus the saved `final/` files and `deleted.json` of `private/runs/<code>/`, links kept as links; every write and deletion is done before any container run, and one whose path leaves the tree or has any part that is a link is refused (C1)), runs `hidden_checks` and `judge`, and returns the result line with `accepted`; pass it from `main`. In `run_cases`, before starting each side of the scored run, ask `score.reachable` of the judged lines, and start no further side when PASS is out of reach, saying so (review comment 5064163628 on pull request 1960).

Acceptance criteria:
- A test seen to fail first: the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach, also after a restart.
- Tests: a side that broke once is judged from the files of its valid run; a side that ended at a fixer limit stays not accepted and no judge call is made.
- With stand-ins, a held record becomes one valid line with `accepted`, `checks` and `judge`, and `score` and `report` of `run.py` read it.
- `run.py run` is still refused (the two tests of `X/tests/test_sides.py` for the refusal pass unchanged).
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:427

## Task 6: Add the command `judge-trial`

Depends on: Task 2, Task 4

In `X/run.py` add `judge-trial` (`D/merged-requirements.md` section 10): the judge grades the accepted and the failed result of every planned case (28 calls), it must accept every accepted one and reject every failed one, and the record under `./artifacts/` (path given with `--record`) lists each grade and the number of misses. Misses are counted over the 28 grades of the full trial; grades of a replacement case are listed apart and their misses are added to that number. `--pilot` grades only the two pilot cases, for the one allowed prompt fix. It refuses a case that `check-env` did not pass. Before any call it also refuses unless the file given with `--word` (`./artifacts/judge-trial-word.md`) is present and not empty. It saves each grade to the record as it arrives and skips a grade already saved for the same `judge.md` text, case, snapshot and kind of run (pilot or full) (C3). The trial makes at most 152 judge calls, pilot, retries and replacements included (76 grades: two full trials of 28, one pilot run of 4, 16 replacement grades; each at most 2 calls); the command records each call, counts them from the record and refuses a call beyond the cap (C6).

Acceptance criteria:
- With the stand-in: 28 calls for 14 cases, 3 misses reports failure with a non-zero exit, 2 misses passes, and a case without a passing `check-env` row stops it before any call.
- Tests seen to fail first (C3): a missing and an empty word file each stop it before any call; a second run on the same record makes no call for a saved grade.
- A test seen to fail first (C6): with 152 calls on the record the command makes no further call and exits non-zero.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:427

## Phase 4: Check packs and goal files

For each case of Tasks 7 to 10: write `X/frozen/checks/<case>/` (test files from the historical accepted result, the names rule applied, a hand-written check only for a criterion no remaining test covers, `map.json`, `gate.json`) and `X/frozen/goals/<case>.md`, where `<case>` is the case name with `/` written `--`. The criteria and the second review come from `cases.inputs`. A case that `check-env` or the gate rejects is replaced by the next reserve of `X/frozen/cases.json` through its `replaced` list, with the reason, and the reserve gets its pack and goal; its archives are saved first (`run.py save --case <reserve>`), and the `no_product_change` numbers of the plan values in `X/PLAN.md` are updated when the test of `X/tests/test_score.py` that recomputes them says so. With fewer than 12 valid scored cases after the reserves, stop and report the real number.

## Task 7: Packs and goals of the two pilot cases

Depends on: Task 2, Task 3

Cases `TASK-WF-planInputR2-20261223-041523/T7` and `TASK-WF-designSpec-20261223-003354/T16`.

Acceptance criteria:
- Both cases: pack, map, goal file that passes the goal test, `check-env` passing on the three snapshots, and the checks accept the accepted result through `confined`.
- `gate.json` names for every blocking fault of the second review the check that rejects the failed result, or marks it `pending` for the judge.
- The names rule, run over the full text of every file of the finished pack, quoted names included, leaves nothing (N1).

## Task 8: Packs and goals of scored cases 1 to 4

Depends on: Task 7

Cases `TASK-WF-issueSummaryR1-20261224-202257/T2`, `TASK-WF-planInputR2-20261223-041523/T10`, `TASK-WF-designSpec-20261224-005112/T1`, `TASK-WF-issueSummary-20261224-200100/T2`.

Acceptance criteria:
- Each of the four: the same three criteria as Task 7.

## Task 9: Packs and goals of scored cases 5 to 8

Depends on: Task 7

Cases `TASK-WF-issueSummary-20261224-202441/T1`, `TASK-WF-plan2Source-20261223-014047/T8`, `TASK-WF-fixC4C5Brief-20261223-070222/T1`, `TASK-WF-designSpecR1-20261223-034832/T15`.

Acceptance criteria:
- Each of the four: the same three criteria as Task 7.

## Task 10: Packs and goals of scored cases 9 to 12

Depends on: Task 7

Cases `TASK-WF-issueSummary-20261224-063005/T1`, `TASK-WF-designSpecR1-20261223-034832/T14`, `TASK-WF-designSpecRev1-20261217-230307/T20`, `TASK-WF-designSpec-20261223-003354/T5`.

Acceptance criteria:
- Each of the four: the same three criteria as Task 7.
- `./artifacts/t10-cases.md` lists the 14 cases used, every replacement with its reason and the count of valid cases.

## Phase 5: The paid judge trial

## Task 11: Run the judge trial on the coordinator's word

Depends on: Task 6, Task 8, Task 9, Task 10

Starts only when `./artifacts/judge-trial-word.md` holds the coordinator's words. Run `judge-trial` once, with `--word` naming that file and `--record ./artifacts/judge-trial.md` for every run, pilot and replacements included (C3). With more than 2 misses, one change of `X/prompts/judge.md` is allowed, tried with `--pilot` only, then the full trial once more. Still more than 2 misses: stop and report. Fill the `pending` judge entries of every `gate.json` by the match rule of Task 3, from the counted findings that the record keeps with each grade (C4); a case the gate now rejects is replaced as said above and its two grades are made again.

Acceptance criteria:
- `./artifacts/judge-trial.md` holds every grade, the served model of each call and the number of misses, at most 2 in 28, with at most 152 calls in all (C6).
- Every selected case has a `gate.json` without a `pending` entry.
