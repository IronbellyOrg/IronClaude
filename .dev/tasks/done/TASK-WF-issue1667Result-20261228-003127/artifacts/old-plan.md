---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-issue1667Result-20261228-002246
version: "1"
priority: High
created_date: "2026-12-28"
---

# Issue 1667: the records and the result file of the scored runs

Source: ./source.md
Goal: After the scored runs, one script turns the run records into the committed records, a raw-file index and `result.md`, whose last line is the word `score.py` prints.

## Constraints

- The frozen suite does not change: no file named in `FILES` or under a folder in `FOLDERS` of `.dev/eval-workspaces/exp-autonomy-suite/freeze.py`, nothing under `src/`, and not `uv.lock`. The freeze is at commit `75c74a76414fd40b8c6c2ece0d33cf266f8df243`, manifest sha256 `ea759974442c3f86e5f6b54b0725f51c9d2112b3c77687661c6c0a606515c13a`.
- While any run is going, no existing file of the suite folder is edited and the checkout does not move; only new files are added (`judge.py` marks a run void when a protected file changes).
- The worker starts no paid run. Nothing is rescored or judged again for the result.
- Only the suite folder, `.dev/tasks/` and this issue's own notes change. No follow-up issue is filed.
- No generated file over 1,000 lines enters git.
- Hand-written code lines of the suite stay at or under 3,406 (owner limit 3,500; 3,256 today), counted as `wc -l` over `*.py`, `standin/*`, `jobs/common.py`, `jobs/*/hidden_check.py`.

## Phase 1: The report script

## Task 1: Write the report script and its test

Add `.dev/eval-workspaces/exp-autonomy-suite/report.py` and `.dev/eval-workspaces/exp-autonomy-suite/tests/test_report.py`, the test first and seen failing. `uv run python report.py` reads `runs/results.jsonl` and the run folders under `runs/`, calls `freeze.verify`, and takes the six lines and the last word from `score.load` and `score.judge`. It refuses, writing nothing, when the freeze does not verify or a cell has no verdict and fewer than 6 broken attempts (`score.judge` returns it as missing). It writes: `results.jsonl` in the suite folder (every record of this freeze that `score.counts` accepts, broken and void ones included, one a run id); `runs/raw-index.csv` (every file of every one of those runs: path, bytes, lines, sha256); and `result.md`. `result.md` opens with a plain summary and holds, in this order: the six lines, each met or not with its numbers; per job and per arm the outcome of each run and the lowest, median and highest of wall seconds, USD and each of the four token kinds; per run the four token kinds kept apart (`input`, `output`, `cache_read`, `cache_write`) and wall seconds; every run that was broken, void, failed or left out, with its reasons; every closing text the judge flagged as a question (the record's `questions` field); the baseline rows of arm A and the known-right rows of arm C2; the differences from live use and what the numbers can and cannot show, both copied from the sections of `PLAN.md` with those headings so they cannot drift; how many jobs ran at once (`parallel`); the departures recorded in the Calibration section of `PLAN.md` (the empty package cache, job J4's text changed after seeing results, fault F3 moved to the build skill, the J5 and J6 passes confirmed by the coordinator and not by the owner); the path, line count and sha256 of `runs/raw-index.csv`, which stays out of git; and as the last line `PASS` or `FAIL`. A value a record does not hold is written `not recorded`, never 0.

Covers: REQ-1667002, REQ-1667004, REQ-1667005

Acceptance criteria:
- A stopped set resumes without repeating a finished cell: part 8's named test already exists (`tests/test_schedule.py`, `test_an_ended_unjudged_run_is_judged_and_not_run_again` and `test_a_run_whose_runner_and_session_are_gone_is_judged_and_not_paid_again`) and passes.
- With made-up records of a finished set, the last line of `result.md` equals the last line `score.py` prints for the same records.
- All six lines of the pass rule are in `result.md` with their numbers, also when one is not met.
- Every number per job and per arm is there with its lowest, median and highest; tokens of the four kinds and wall time are there per run; every broken, void, failed or left-out run is listed with its reason; a missing number reads `not recorded`.
- An unfinished set or a changed frozen file writes none of the three files and exits non-zero.
- `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_report.py -q` passes; `./artifacts/t1-test.md` holds the summary and `./artifacts/t1-red.md` the failing run.

## Phase 2: The result

## Task 2: Write the result from the real records

Depends on: Task 1

Starts only after the coordinator says the scored runs, the known-right answers (arm C2) and the baseline (arm A) are all on record. With the checkout still at the freeze commit, run `freeze.py verify`, then `report.py`. Then move to branch `ironbelly/issue-1667-p08` (from `origin/integration`), carrying the new files, and commit them there. `freeze.py verify` is run at the freeze commit, because the merged branch holds newer code under `src/`; `result.md` says so and names the commit. The commit is then given to the coordinator to publish and to open the pull request. If `.dev/eval-workspaces/exp-autonomy-suite/results.jsonl` passes 1,000 lines it stays out of git and `result.md` gives its sha256.

Covers: REQ-1667001, REQ-1667003

Acceptance criteria:
- `.dev/eval-workspaces/exp-autonomy-suite/results.jsonl` holds one arm A record per fault (four), each with `clean_test_exit` 0, `clean_lint_exit` 0 and `clean_timed_out` empty (B1), and the 6 known-right runs, all made while no job was running (R1:F1).
- `freeze.py verify` exits 0 at the freeze commit after the last scored run; `./artifacts/t2-verify.md` holds it.
- The last line of `.dev/eval-workspaces/exp-autonomy-suite/result.md` is the word `score.py` printed at the freeze commit; `./artifacts/t2-score.md` holds that output.
- `git diff --name-only origin/integration...HEAD` lists only the suite folder, `.dev/tasks/` and this issue's own notes; `uv run superclaude evidence check --range origin/integration...HEAD` passes.
- `uv run pytest .dev/eval-workspaces/exp-autonomy-suite/ -q`, `make lint` and `make verify-sync` pass on the branch. `make test` has no new failure against `origin/integration`; it is run only after the coordinator's word, because a full run needs it.
