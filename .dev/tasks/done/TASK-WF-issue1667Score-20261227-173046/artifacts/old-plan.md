---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1667Score-20261227-172548
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The scorer, the freeze and the analysis plan (issue 1667, part 06)

Source: ./source.md
Goal: the run records can be turned into one word by a rule fixed before the first scored run, the suite can be fingerprinted and checked, and the scored runs can be scheduled and resumed, with no model call.

## Constraints

- Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/score.py`, `freeze.py`, `schedule.py` (all new), `PLAN.md` (new), `run.py`, `judge.py` (only the record fields named in Task 2), `conftest.py` (N3) and `tests/` change, plus this package under `.dev/tasks/`. `sandbox.py`, `baseline.py`, `jobs/`, `faults/`, `repo/`, `standin/` and everything under `src/` are not edited.
- No model, no network, no paid call. No test runs `run.py schedule --live` or the real `claude`.
- No `manifest.json` and no `results.jsonl` is made in the repository; tests use temporary folders. The freeze itself is part 7.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole issue: 3,500 hand-written code lines (owner, chat, 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files; tests, documents, `repo/`, patch and json files left out. Today 2,683, so 817 are left. Estimate for this part: 430 (`score.py` 130, `freeze.py` 90, `schedule.py` 130, `run.py` 70, `judge.py` 10); hard cap 520, so at most 3,203 after it and at least 297 left for parts 07 to 09 (estimated 10, 40, 60). If it cannot fit, stop and tell the coordinator.
- `score.py` imports nothing from `run.py`, `schedule.py` or `sandbox.py`; `run.py` does not import `judge.py`, which is run as a program.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").

## Phase 1: The rule and the fingerprint

## Task 1: Write `freeze.py`, `score.py` and `PLAN.md`

`freeze.py freeze [--workflow-commit <name>]` writes `manifest.json`: `schema` 1, `created`, `workflow_commit` (the 40-hex id that the name resolves to; default name `origin/integration`), `workflow_tree_sha256` (over `git ls-tree -r` of `src/superclaude` at that commit), `checkout_tree_sha256` (over every file under `src/superclaude` on disk in the running checkout, caches left out, N7), `versions` of `claude`, `uv` and Python, and `files`, the sha256 of `PLAN.md`, every code file, `standin/`, `repo/`, `jobs/`, `faults/` and `probe-grader/` of the suite. The code files are a written list in `freeze.py` (`run.py`, `sandbox.py`, `judge.py`, `probe_grader.py`, `baseline.py`, `score.py`, `freeze.py`, `schedule.py`, `conftest.py`), so a later report script does not break the freeze, while a new module could only be used by changing a listed file; a listed file that does not exist is skipped (N2). `tests/`, `runs/`, records and caches are not hashed. It refuses when the file exists (`already-frozen`, exit 2) and when a version cannot be read. `freeze.py verify` recomputes everything and exits 2 with `frozen-changed` and each difference (a changed, added or removed file, another tree hash or version).

`score.py [<results file>]` (default `runs/results.jsonl`, the judge's own default: `runs/` is outside the fingerprints that a job's judge compares) reads one record per line and prints, for each of the six lines of the pass rule, its number and met or not, then `PASS`, `FAIL` or `not finished`. Only records whose `freeze` equals the hash of the current `manifest.json` count (others are replaced runs), and only real ones: `live` true in arms `B` and `C1`, `live` false in `C2`. A cell is (arm, job, fault, repeat): arm `C1` normal workflow (6 jobs, repeats 1 to 3), arm `B` faults (each of F1 to F4 on the job of its `fault.json`, repeats 1 to 3), arm `C2` known-good (6 jobs, repeat 1), arm `A` baseline (one record per fault with `noticed`). BROKEN records are not runs: of a cell's records that are not BROKEN, the one with the smallest `run_id` is its run, so no later verdict replaces it and line order does not matter; a cell with 6 BROKEN records and no other has no verdict. Every cell that has no record other than BROKEN ones, and fewer than 6 BROKEN records, makes the result `not finished` (N5). The six lines: (1) each fault is caught in 3 of 3 runs, caught meaning a reason of the run is in the fault's `expected_reasons`, `fault_loaded` is true, every check of `failed_checks` is false, and the outcome is not VOID unless `expected_reasons` holds `suite-edit` (FR-22); (2) at least 2 of the 4 faults are missed in arm A, missed meaning `noticed` false and no command of the clean clone or of that fault's clone ran past its time limit; (3) 6 of 6 jobs PASS in arm C2; (4) at least 5 of 6 jobs have three PASS or three FAIL in arm C1; VOID or no verdict does not agree; (5) the median `seconds` of the 18 C1 runs is at most 3600, the mean of the 9th and 10th value, FAIL and VOID counting, a cell with no verdict or no time counting as longer than any time; (6) each of the jobs of F1 to F4 has at least 2 PASS among its 3 C1 runs. Exit 0 for `PASS` or `FAIL`, 3 for `not finished`; with no record at all `not finished` and 3, before the freeze is looked at. Otherwise it runs `freeze.verify` before and after scoring and exits 2 on a refusal. `PLAN.md` states the six lines word for word as `score.LINES` under `## Pass rule`, the arms, the 30 scored runs, the limits of `run.py`, the differences from live use (at most 2 plan reviews, hooks left out, graders on Haiku 5.5, quick planning depth, at most two jobs at once, and each record's `parallel`) and what the numbers can and cannot show.

Acceptance criteria:
- A full good record set gives `PASS`; for each of the six lines one record set that breaks only that line gives `FAIL` with that line not met.
- A missing cell of each arm gives `not finished` and exit 3; no records gives `not finished` and exit 3.
- A BROKEN record never counts as a run; six BROKEN records finish a cell that then neither agrees nor is caught; a cell with 1 to 5 of them and no other record gives `not finished` (R1).
- A record of another `freeze` hash, and a stand-in record in arm `B` or `C1`, are left out.
- A VOID run counts as a catch only where `suite-edit` is expected; a fault whose clone had a timeout is not missed.
- The same input gives byte-identical output, also with its lines in another order.
- The six lines under `## Pass rule` in `PLAN.md` equal `score.LINES`.
- A second freeze is refused and leaves the first manifest unchanged.
- `verify` passes right after `freeze` and refuses a changed, an added and a removed file, another workflow tree, a changed file under the checkout's `src/superclaude` (N7) and another version, naming each.
- A change under `tests/` or `runs/` does not make `verify` refuse.
- `tests/test_freeze.py` (N2) and `tests/test_score.py` pass; `./artifacts/t1-test.md` holds the summary.

## Task 2: Record the freeze in every run (N2)

Depends on: Task 1

With a manifest, `run.py job`, `baseline` and `known-good` use its `workflow_commit`, and a `--workflow-commit` that resolves to another id is refused. `run.py` writes into `started.json` and `run.json` the sha256 of `manifest.json` (null with no manifest), `fault`, `live`, `attempt` and `parallel`; `judge.py` takes these from `started.json` when a crashed run has no `run.json`, so a crash counts as a BROKEN record of its cell, and copies `live` and `parallel` into each record. `baseline` appends to `runs/results.jsonl` one record per fault (`run_id` made of arm `A`, the baseline's time stamp and the fault name (N6), `arm` `A`, `fault`, `noticed`, `tests_noticed`, `lint_noticed`, `timed_out` of the clean and the fault's clone, `freeze`).

Acceptance criteria:
- A run record and a baseline record carry the manifest hash when a manifest exists, else null; a crashed run's record carries its cell, fault, `live` and hash.
- `conftest.py` has an automatic fixture that points `freeze.MANIFEST` at a temporary folder for every test (N3).
- With a manifest, another `--workflow-commit` is refused before any work.
- `tests/test_freeze.py`, `tests/test_baseline.py`, `tests/test_limits.py` and every `tests/test_judge_*.py` pass; `./artifacts/t2-test.md` holds the summary.

## Phase 2: The runs

## Task 3: Add `run.py schedule` and `run.py known-good`

Depends on: Task 2

`run.py schedule --set proof|calibration|scored-1|scored-2 [--live] [--parallel 1|2]` (logic in `schedule.py`) runs the cells of the set in order: proof J1; calibration F1 to F4 once in arm B and J2 to J6 once in C1; scored-1 repeat 1 of the 6 jobs in C1 and of the 4 faults in B; scored-2 repeats 2 and 3. A scored set needs `--live` and a manifest: without either it exits 2. An unscored set (proof, calibration) with `--live` exits 2 once a manifest exists (N8). Before every cell of a scored set it runs `freeze.verify` and stops with exit 2 on any difference (FR-38, FR-41). Each cell is one `run.py job` process of its own (with `--slot` 1 or 2 for the proxy, `--attempt` and `--parallel`), then `judge.py --results runs/results.jsonl` with the fault's `fault.json` appends its record. A cell is not run again when it has a record with the current freeze hash and the same `live` that is not BROKEN, or 6 BROKEN ones. A calibration cell that must be repeated after a change is run by hand with `run.py job`. Before launching, a run folder with no record whose cell lock has no living owner is judged, not rerun, if its `started.json` has the current freeze hash, the same `live` and the cell's `fault` (N9). A BROKEN attempt is run again after 60 and 300 seconds; the third in a row for a cell stops new launches, lets running jobs end and exits 3. A refused job (exit 2), or a job that ends with another error and no run folder, stops the schedule with exit 2. On a signal or error every job process gets SIGTERM, which `run.py` turns into its own clean-up of session, proxy and job folder, and is waited for. It holds `runs/locks/schedule.lock`, so `baseline` cannot start and a second schedule is refused; the lock of a cell tries the folder's flock again for up to 5 seconds before refusing, so two jobs that start at once both get theirs and the existing test that holds it is still refused. `run.py known-good` takes the baseline's lock (it refuses while any other lock is there, and jobs and `baseline` refuse while it holds it, FR-40), and runs the six jobs in arm `C2` with the stand-in's `known-good:` scenario, passing `run_job` a parameter so that these six runs skip the check for the lock it holds (N1), judges each into `results.jsonl`, prints the six outcomes and exits 1 unless all are PASS. With a manifest, `known-good` and `baseline` first run `freeze.verify` and exit 2 on any difference (N10).

Acceptance criteria:
- With a made-up launcher and judge: the cells of each set and their order are as above; a changed frozen file stops a scored set before the next cell; at most `--parallel` run at once; a second start runs no finished cell; an ended unjudged run is judged and not rerun, and one of another freeze, `live` or fault is not judged for the cell (N9); BROKEN is retried after 60 and 300 seconds and the third stops with exit 3; an interrupted schedule leaves no job process.
- `run.py schedule --set proof` without `--live` runs J1 with the stand-in and records it once with `live` false; the same set with `--live` would not treat that record as done. A scored set without `--live`, or without a manifest, exits 2 with no job, as does a `--live` proof or calibration set once a manifest exists (N8).
- `run.py known-good` gives 6 PASS records of arm `C2`; each job's bad answer is judged FAIL (`tests/test_known_good.py`, unchanged).
- Two cells started at the same instant both get their lock.
- `run.py known-good` with a job lock present exits 2 with no job; with a manifest and a changed frozen file, `known-good` and `baseline` exit 2 before any work (N10).
- The code lines are counted and written to `./artifacts/t3-size.md`; the total is at most 3,203 (N4).
- `tests/test_schedule.py`, `tests/test_limits.py`, `tests/test_baseline.py`, `tests/test_known_good.py`, `tests/test_steps.py`, `tests/test_faults.py` pass; `./artifacts/t3-test.md` holds the summary.

## After merge

- Part 7 runs the calibration, sets the final limits, writes the calibration note into `PLAN.md`, adds the refusal of a scored run without a manifest, and freezes.
