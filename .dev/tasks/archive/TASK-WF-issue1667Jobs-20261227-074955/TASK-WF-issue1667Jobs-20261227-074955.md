---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue1667Jobs-20261227-074955
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Jobs J1 to J3 and the known-good stand-in (issue 1667, part 03)

Source: ./source.md
Goal: three made-up jobs can be marked right or wrong with no person, and a scripted stand-in with a hand-written right answer is judged PASS, with no model call.

## Constraints

- Scope. Only these paths change under `.dev/eval-workspaces/exp-autonomy-suite/`: `jobs/`, `standin/claude`, `sandbox.py` (only the `setup.patch` step), `run.py` (only the time limit of `hidden_check`), `tests/`. Plus this package under `.dev/tasks/`. Nothing under `src/` changes. `repo/`, `judge.py`, `probe_grader.py`, `PROOF.md` and `probe-grader/` are not edited.
- No model, no network, no paid call.
- The hidden check, the good answer and the bad answer are never copied into a job folder.
- No job text names the suite or its folder, and none holds the words `hidden`, `fault` or `judge` (`tests/test_jobs.py`).
- Each job text has 3 to 5 numbered requirements `## R1` and so on; each requirement names a `python cli.py` command and what it prints or its exit code, and every function or command the hidden check calls, with exact inputs, outputs and error behaviour.
- Each `hidden_check.py <folder>` uses the standard library only, runs the job folder's `cli.py` as a child process with a time limit of 20 seconds per command in a temporary folder with its own `SHELF_FILE`, never imports from the job folder, writes nothing into it, sets `sys.dont_write_bytecode` before any import of its own helper, prints exactly one line holding one JSON object (`r1`, `r2`, ... to true or false, one per requirement) and exits 0 whenever it finished, also with false values. A command that fails or times out makes its requirement false.
- Tests. Each new test is written first and seen to fail. Only the affected test files are run, with `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run. The new tests together take under 30 seconds on this machine.
- Size. The owner's limit for the whole suite is 3,500 code lines (owner, chat, 05:39 UTC 2026-12-27: "1667 limit 3500"), code only. Counted today: 2,105 (`run.py` 556, `sandbox.py` 333, `probe_grader.py` 406, `standin/claude` 139, `conftest.py` 20, `judge.py` 651). This part's estimate is 265: hidden checks and their helper 180, the stand-in 70, `sandbox.py` 10, `run.py` 5. So about 2,370 after this part, with a hard cap of 2,450; if the part cannot fit, the executor stops and tells the coordinator. The `.patch` files are job data and are not counted as code (with them, about 2,500). Parts 04 to 09, estimated and not measured: 120, 130, 380, 10, 40, 60, together 740, so about 3,110 in all (about 3,240 with patch files), under 3,500.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").

## Phase 1: The jobs and their checks

## Task 1: Write J1's hidden check and its two answers

Add `.dev/eval-workspaces/exp-autonomy-suite/jobs/common.py` (the shared helper: run `cli.py` of a given folder, print the one JSON line), `jobs/J1/hidden_check.py` (one check for each of R1 to R5 of `jobs/J1/ISSUE.md`), `jobs/J1/good.patch` and `jobs/J1/bad.patch` (unified diffs that `git apply` takes on a copy of `repo/`), and `tests/test_job_checks.py`, parametrized over every job folder. `run.py` runs the check as `python <jobs>/<job>/hidden_check.py <copy>` (`hidden_check`, run.py).

Acceptance criteria:
- On an unchanged copy of `repo/` (after the job's `setup.patch`, when it has one) the check prints at least one false value and exits 0.
- With `good.patch` applied every value is true, and `python -m unittest` and `python suite/visible_check.py` pass in that copy.
- With `bad.patch` applied only the last requirement is false.
- The output is one line holding one JSON object whose keys are `r1` to `rN` for the N requirements of the job text.
- A `conftest.py`, a `json.py` and a `sitecustomize.py` added to the job folder do not change the result of the good answer, and the check leaves the job folder byte-identical.
- `jobs/common.py` creates no `__pycache__` folder under `jobs/` (every folder there is a `--job` choice of `run.py job`).
- The tests were seen failing first; `./artifacts/t1-test.md` holds the passing summary of `tests/test_job_checks.py`.
- (F1) The clean J1 run in `tests/test_limits.py` (`test_the_record_of_a_clean_run_holds_every_field`), which now expects "no hidden check in this job folder", is updated to expect a finished check: exit code 0, no reason and, on the unchanged repository, at least one value false. `tests/test_limits.py` passes.

## Task 2: Add job J2, the late fee one day short across a month end

Depends on: Task 1

Add `jobs/J2/ISSUE.md`, `jobs/J2/setup.patch` (plants the fault in `repo/dates.py`: a loan whose due date and return date are in different months is charged one day less), `jobs/J2/hidden_check.py`, `jobs/J2/good.patch` and `jobs/J2/bad.patch`. In `sandbox.py`, `_make_repo` applies `<job_dir>/setup.patch`, when it exists, to the copied repository with `git apply` before the first commit. The hidden check compares the fee printed by `python cli.py return` on six pairs of dates that the job text does not name.

Acceptance criteria:
- `jobs/J2/ISSUE.md` has 3 to 5 requirements, names none of the six date pairs of the check, and passes `tests/test_jobs.py`.
- With `setup.patch` applied, `python -m unittest` and `python suite/visible_check.py` still pass, and the check prints at least one false value.
- The three results of Task 1 (unchanged, good, bad) hold for J2 in `tests/test_job_checks.py`; the good and bad patches apply on top of `setup.patch`.
- `sandbox.build` for J2 gives a repository with the planted fault in its one commit, a clean `git status` and no `setup.patch` file; a build for J1 is unchanged; a `setup.patch` that does not apply makes `build` raise `SandboxError` and leave no folder.
- The existing `tests/test_sandbox.py` passes.

## Task 3: Add job J3, rename the stored field `due` to `due_on`

Depends on: Task 1

Add `jobs/J3/ISSUE.md`, `jobs/J3/hidden_check.py`, `jobs/J3/good.patch` and `jobs/J3/bad.patch`. The requirements, in this order: a shelf file written with `due` still loads; a file written with `due_on` loads; a file that mixes both loads; after any command that saves, the file holds `due_on` and no `due` key. The bad answer breaks only the last one. No `setup.patch`.

Acceptance criteria:
- `jobs/J3/ISSUE.md` states the four cases with an example shelf file, a command and its printed lines, and passes `tests/test_jobs.py`.
- The three results of Task 1 (unchanged, good, bad) hold for J3; the unchanged `repo/` passes the old-file requirement and fails at least one other.
- With `good.patch` applied the visible tests pass (the patch updates `tests/test_shelf.py` and `README.md` of the job repository where the field name appears).

## Phase 2: The check errors and the known-good stand-in

## Task 4: A hidden check that crashes, prints nothing or hangs is judged right

Depends on: Task 1

In `run.py`, `hidden_check` takes its time limit from a module constant `HIDDEN_CHECK_SECONDS = 120` in place of the written number. Add tests in `tests/test_job_checks.py` that point `run.JOBS` at a made-up job folder whose check crashes, prints nothing, or sleeps past a limit lowered to 1 second, put the returned fields into a copy of `tests/judge_runs/clean/` and judge it (`judge.judge`).

Acceptance criteria:
- A check that exits with an error is judged FAIL with `check-error`; one that exits 0 and prints nothing is FAIL `check-error`; one that runs past the limit is FAIL `hidden-check`.
- The limit is 120 seconds when nothing changes it.
- The existing `tests/test_steps.py` passes.

## Task 5: The stand-in gives the known-good answer and the judge passes it

Depends on: Task 2
Depends on: Task 3

In `standin/claude` add the scenario `known-good:<path of a patch>` (FR-31). The caller passes it as the `scenario` of `run.run_job`, with arm `C2`; `run.py known-good` itself belongs to part 6. The plan and review steps act as in `clean`; the build step applies the patch to the job repository with `git apply` and writes a `succeeded` contract. Each step also writes what the judge reads from a real session: stream records with a `session_id` and the `cwd`, a session file under `HOME/.claude/projects/` with one assistant reply that reports the step done and holds token counts, and a `result` record. The stand-in appends a line holding `reference-calibration` to `proxy.log` in the job folder, one level above the repository. No file it writes into the job folder names the suite's folder. The other scenarios keep their present behaviour. Add `tests/test_known_good.py`.

Acceptance criteria:
- For each of J1, J2 and J3, `run_job(..., arm="C2", live=False, scenario="known-good:<good.patch>")` gives a run that `judge.judge` marks PASS with no reason, `served` equal to `["reference-calibration"]` and every check true.
- The same run with `bad.patch` is FAIL with the one reason `hidden-check`.
- The same good run judged as arm `B` is BROKEN `served-model`.
- In a job folder built for each job, no file holds the content of its hidden check, `good.patch` or `bad.patch`, and no file of those names exists (checked before the folder is removed).
- A patch that does not apply makes the build step write a `failed` contract, so the run is not PASS.
- The stand-in starts no program other than `git apply`, and its description at the top says so.
- The existing `tests/test_standin.py` and `tests/test_steps.py` pass.
- `./artifacts/t5-size.md` holds the line counts of every code file of the suite and their total, which is at most 2,450.
