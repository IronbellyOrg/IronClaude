---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10C3Request-20261227-195541
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 10, change 3, first piece: the command of the scored run

Source: ./source.md
Goal: one command runs every repeat of every scored case through both review methods, writes the repeat rows and check records the scorer reads, continues after a stop without repeating a finished call, and treats a model program that does not start as a stop that a second run repairs.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged. No change under `src/`.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`; the estimate is about 950 (code 280, tests 620, documents 50). At 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No real or paid model call and no network connection. Tests use a made-up process, proxy and clock. No model name in code, tests or documents; the model is a required setting with no default. No GLM 5.4.
- `F/SPEC.md` wins over `F/DESIGN.md`. The row functions of `F/ftd/rows.py`, the checks of `F/ftd/freeze.py` and the scorer are used, not written again. The only new modules are `F/ftd/run.py` and `F/run_study.py`; the only existing module under `F/ftd/` that changes is `F/ftd/calls.py`, as P2 says.
- Not in this piece: the pilot command and the forecast of tokens and time (second piece of change 3), the label sheet, the size report, the list of files over 1,000 lines, the arms file, markers, the real freeze, real cases.

Plan decisions, for the coordinator to confirm or change:

- P1, split: change 3 is two pieces. This plan is the first: the scored run. The second is the pilot command (FR-28, FR-38) and the forecast it prints, about 500 lines.
- P2, a program that does not start: today the failed start leaves an empty `stdout.jsonl`, which the runner supervisor reads as an arrived reply, so the step is never launched again. When, after the supervisor's launch error, that file is empty and `proxy.log` holds no request line and names no served model, `F/ftd/calls.py` renames the whole attempt folder to `not-started-<k>` (the lowest free k). The supervisor then launches the step on the next run under the same attempt number, with all its retries. A folder with any reply byte or request line is kept. Separately, a step the supervisor reports as interrupted (a keyboard stop leaves an empty `stdout.jsonl`) is always `reply_not_recorded`, never `program_not_started`: it may have sent a request, so it is not launched again and the run goes on. A kill before the first byte leaves an empty `stdout.jsonl.part`; the supervisor launches that step again as a new attempt, as today, although it may have sent a request (a known limit).
- P3, what a run does about it: the run stops at the first repeat whose reason is `program_not_started`, writes no row for that repeat, says so, and exits 1. No further case is touched. A second run, after the program is fixed, launches that step again and goes on. No request was sent, so nothing of the failed start is counted. FR-35 lists the fault as outside; this decision keeps the case in the study.
- P4, settings: `--study`, `--model` and `--effort` are required; `--upstream` is found as the runner supervisor's own command finds it. Model and effort are written once to `private/<study>/settings.json`, after the study lock is taken; a later run with another value is refused. The frozen arms file that SPEC.md FR-22 names holds no model until part 11 says what it holds; part 11 has to make the run compare the two settings with it.
- P5, order (FR-25, FR-39): cases are sorted by sha256 of the root hash and the case identifier; inside one case the six repeats (method, repeat) are sorted by sha256 of the root hash, the case, the method and the repeat. One call is in flight at a time (one proxy slot).
- P6, resume (FR-27): a run keeps no progress file. It goes through every repeat again in the same order; a finished call is read from its completion record and launches nothing, and the reply identifiers already seen are built up in that same order (P10 of change 2). The rows file is written anew after each repeat.
- P7, checks (FR-24): one record at the start of each run (`start`), one before every launch (`before-call`, through the supervisor's input guard) and one after the last case (`after-last-call`), appended to `results/<study>/checks.jsonl`, which a later run keeps. A failed check ends the run with exit code 1; a run of a study whose check file holds a failed record is refused.
- P8, a refused start: when `check_start` refuses and the study has no launch record yet (no `private/<study>/runs/` folder), nothing is written. When it has one, the run calls `freeze.verify` with the marker's root hash; only when that fails it appends a failed `start` record naming the first differing file, so the scorer ends in FAIL "integrity". Any other refusal exits 1 and writes nothing.
- P9, printed before the first call (NFR-06): the planned calls (cases times 9, 270 for 30 cases) and the worst case (planned calls times 6, 1,620). The token and time forecast comes with the second piece, which adds it to this command too.
- P10, errors: a failed check of the guard raises the run's own named error, which `main` turns into exit code 1. A `DisproveError`, an error of a reader or any other error of the supervisor stops the run with exit code 2. Neither writes an `after-last-call` record.
- P11, where files go: rows and check records under `results/<study>/`; settings, calls and claim texts under `private/<study>/`. Nothing is written there before the study lock is taken.
- P12, line endings: the supervisor writes a prompt as given and reads it back with line endings converted, so a carriage return would make a step impossible to resume. `F/ftd/calls.py` turns `\r\n` and `\r` into `\n` in every prompt before the call.
- P13, one checkout (G1): before any call and before anything is written, the run refuses with exit code 1 when `results/<study>/rows.jsonl` is not empty or `results/<study>/checks.jsonl` holds a `before-call` record, and `private/<study>/runs/` is missing. So that a kill cannot leave such a record without the folder, the guard creates `private/<study>/runs/` before it writes a `before-call` record. A study is run from one checkout only.

## Phase 1: A failed start can be repaired

## Task 1: Let a step whose program did not start be launched again

In `F/ftd/calls.py`: in `run_call`, rename the attempt folder as P2 says when the supervisor raises its launch error (the reply file and `proxy.log` read with the readers `_reason` uses); in `_reason`, make an interrupted step `reply_not_recorded`; convert line endings in the prompt (P12). Change `test_a_program_that_does_not_start_says_so_on_both_runs` in `F/tests/test_run_call.py`, which pins today's behaviour.

Acceptance criteria:
- After a failed start, a second run with a working program launches the step once, as attempt 1, and is valid; `calls` holds that attempt only, and a rate limit on it is still retried twice.
- A second run whose program still does not start gives `program_not_started` again; five such runs in a row each launch once and keep one more `not-started` folder.
- A keyboard stop with an empty reply and an empty `proxy.log` gives `reply_not_recorded` on the next run and launches nothing.
- A launch error after the program wrote at least one byte, or after `proxy.log` got a request line, keeps the folder, and a second run launches nothing and gives `reply_not_recorded`.
- A stop with no reply and a stop with a reply behave as before (the other tests of `F/tests/test_run_call.py` pass unchanged).
- A prompt that holds a carriage return runs, and a second run reads it from its completion record.
- A row built from the second run by `rows.review_row` passes the row check, is valid and has `invalid_attempt_tokens` 0.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: The run

## Task 2: Read the cases, fix the order and record the checks

Create `F/ftd/run.py` with: the loading of the scored cases into `rows.Case` from `cases/case-list.jsonl` (`formats.read_records`) and `cases/scored/<id>/task.md` and `change.diff` (`casecheck.load_case`); the prompts from `prompts/` and the word list; the order of P5; a check writer that calls `freeze.verify` and appends an `ftd-check/1` record to the check file, replacing the file in one step; an input guard (a subclass of `InputGuard` of `runner_env`) whose `check` writes a `before-call` record and raises on a failed one; and the settings file of P4. Create `F/tests/test_run.py`.

Acceptance criteria:
- Only cases whose `use` is `scored` are loaded; a scored case without one of its two files stops with a message that names the case and the file, before any call.
- The order is the same for the same root hash, differs for another one, keeps the six repeats of a case together and holds each (case, method, repeat) once.
- Every check record passes `formats.validate`; a later write keeps the records already in the file.
- The guard writes one `before-call` record per launch and none for a call read from a completion record; on a changed frozen file it writes a failed record naming it, launches nothing and raises the run's own error.
- `private/<study>/runs/` already exists when a `before-call` record is written, and a study whose check file holds only a `start` record, with no `runs/` folder, is not refused (P13, F1).
- A second run with another model or effort is refused and leaves the settings file unchanged.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Task 3: Add the command of the scored run

Depends on: Task 2

Add to `F/ftd/run.py` the run itself and `main`, and create `F/run_study.py` that starts it (as `freeze_study.py` starts `freeze.main`): `check_start` (P8), the failed-check refusal (P7), one `Supervisor` with `calls.call_deps`, one slot, the root hash as its freeze root and the guard of Task 2, whose lock is taken before the `start` record and the settings (P4) are written; the printed numbers (P9); then each repeat in order through `rows.review_row` or `rows.disprove_row` with `seen` grown by each returned set, the rows file written with `formats.write_records` and replaced in one step, the stop of P3, and the last check. Tests build a repository with a freeze and a committed marker as `F/tests/test_freeze.py` does.

Acceptance criteria:
- A made-up study of a few cases goes from freeze to a `PASS` result of `score_study.py` with its labels, and another to `FAIL`, with no network use.
- A run stopped by the keyboard after some calls and started again launches only the missing calls, writes the same rows as a run that was never stopped where no attempt was lost, and counts a reply that arrived but was not recorded as `reply_not_recorded`.
- A program that does not start: exit code 1, no row for that repeat, no call of a later case; the next run with a working program finishes the study, and its row for that repeat is valid.
- No two calls of different cases are in flight together.
- A frozen file changed between two calls gives exit code 1 and a failed record; the scorer ends in FAIL "integrity"; a further run, after the file is put back, is refused with nothing launched.
- Every run that passes `check_start` appends a `start` record before its first call.
- A frozen file changed after a stopped run: the next run exits 1, appends a failed `start` record naming the file and launches nothing, and the scorer still ends in FAIL "integrity" after the file is put back; a further run is then refused with nothing launched.
- After a stopped run that launched at least one call, a start refused for a reason other than a differing frozen file (the package loaded from elsewhere) leaves the check file unchanged, and a later correct run finishes the study.
- A run without a marker is refused with nothing written (P8).
- After a run that launched calls, with `private/<study>/runs/` removed, a further run exits 1, launches nothing and writes nothing, both when only `results/<study>/rows.jsonl` is non-empty and when only `results/<study>/checks.jsonl` holds a `before-call` record (P13, G1).
- The planned calls and the worst case are printed before the first launch.
- A reply identifier used twice across two cases fails the later repeat as `repeated_id`, also when the earlier one came from a completion record.
- Exit codes: 0 done, 1 refused, stopped by P3 or a failed check, 2 wrong usage or any other error (P10).
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 3: Records

## Task 4: Describe the run and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for `run_study.py`, `ftd/run.py` and its tests, and to `F/LEFT-OUT-RULES.md` a section with P2 to P13 and the known limits, among them that a proxy that never starts marks every repeat failed and leaves every case out, as SPEC.md says; correct the statement there or in the earlier sections that a program that does not start is permanent. Both `F/README.md` and that section say to run a study from one checkout only, and the section says that the analysis plan written before the real run (part 11) must say that a program that does not start keeps its case in the study, which departs from `F/SPEC.md:194` (G1). Add the new files to a model-name test as `F/tests/test_run_step.py` does. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message msg_ecaebc9d578e.

Acceptance criteria:
- Each sentence about the code in the new section of `F/LEFT-OUT-RULES.md` is paired with a run of that code in a check script saved under `./artifacts/`, which fails on a sentence without one; `./artifacts/t4-doc-checks.md` holds its run.
- `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
