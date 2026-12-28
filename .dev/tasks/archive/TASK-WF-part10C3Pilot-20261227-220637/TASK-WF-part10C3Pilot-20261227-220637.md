---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10C3Pilot-20261227-220637
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 10, change 3, second piece: the pilot command and the forecast

Source: ./source.md
Goal: one command runs the pilot over the saved pilot cases, stops where the specification says it must, and writes a report with a forecast of the scored run; the command of the scored run prints that forecast before its first call.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged. No change under `src/`.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`; the estimate is about 750 (code 250, tests 440, documents 60). At 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No real or paid model call and no network connection. Tests use a made-up process, proxy and clock. No model name in code, tests or documents; the model is a required setting with no default. No GLM 5.4.
- `F/SPEC.md` wins over `F/DESIGN.md`. The row functions, `calls.run_call`, the loaders and the guards of `F/ftd/run.py` are used, not written again. The only new modules are `F/ftd/pilot.py` and `F/run_pilot.py`; the only existing module under `F/ftd/` that changes is `F/ftd/run.py`, as P2 and P9 say.
- Not in this piece: the size report, the label sheet, the list of files over 1,000 lines, the analysis plan, the pass-rule file, the arms file, markers, the freeze, real cases.

Plan decisions, for the coordinator to confirm or change:

- P1, study name: `--study` of the pilot must start with `pilot`, and a name with a marker is refused. A later freeze refuses a name that has a launch record (`freeze._refuse_used`), so a pilot name can never become the scored study.
- P2, cases: the pilot reads the cases with `use` `pilot` (exactly two, one clean and one planted) and `spare-pilot` (exactly one) from `cases/pilot/<id>/`, through `run.load_cases`, which gets the `use` value and folder as parameters. Anything else is refused before any call.
- P3, no freeze: the pilot's rows are unscored, and their root hash is the sha256 of the three prompts, the word list, the texts of the three pilot cases, and the files `F/ftd/*.py` and `F/run_pilot.py` (F3). That hash is also the supervisor's freeze root, so a study whose inputs changed is refused; the pilot is then run again under a new name, as decision 6 and deliverable 11 ask.
- P4, order and calls: for the clean pilot then the planted one, one repeat of today's review and one of find, then disprove; then one near-empty call (the fixed cost) with a fixed one-line prompt, run through `calls.run_call` with arm, case and step `fixed`, repeat 1, ask 1 (F7), and one second repeat of today's review on the clean case (the identical prompt). If no disprove call was made, the spare case runs once per method; if still none was made, the report is `usable: false`, says why and the exit code is 1 (F5). That is 8 planned calls, at most 11; the command prints both numbers and the worst case (11 times 6, 66) before its first call.
- P5, stops: the pilot stops with exit code 1 and no report when the model program does not start (as in the scored run), or when the two replies of the identical prompt do not carry two different identifiers (FR-38).
- P6, other failed calls: a row or call that fails for another reason is kept; the report is written with `usable: false` and names the reason, and the exit code is 1. Its completed calls are never made again; a new try uses a new study name.
- P7, report: `results/<study>/report.json` and `report.md` hold the token ratio (tokens of find, then disprove over tokens of today's review, first repeat of each method on the cases that ran both, listed calls only; failed-attempt tokens are shown apart, F1), whether it is over 1.5, the share of replies read at the first ask and whether it is at least 90 percent, the share of protected findings, the tokens of the near-empty call, the two reply identifiers, the model, effort and input hash (F4), and the forecast. A ratio over 1.5 or a share under 90 percent is reported and does not change the exit code: a person acts on it.
- P8, forecast: for each method, the mean tokens and seconds of the first pilot repeat of each case (listed calls only, F1), times 3 repeats times 30 scored cases (F6). The disprove prompt is forecast through these means. The size report of change 4 does not feed it.
- P9, the scored run: `run_study.py` takes a required `--pilot <study>`; it refuses to start when `results/<pilot>/report.json` is missing, not usable, or was made with another model, effort or input hash (P3, F4), and prints the forecast with the planned and worst-case calls before the first launch.
- P10, settings, resume and guards: `--study`, `--model`, `--effort` required and `--upstream` as in the scored run; `keep_settings` and `refuse_lost_calls` of the first piece are used; one call in flight at a time. A stopped pilot run again makes only the missing calls (FR-27).

## Phase 1: The pilot's calls

## Task 1: Run the pilot cases, the fixed-cost call and the repeated prompt

Give `run.load_cases` the `use` value and folder as parameters (its caller `run.run` and `F/tests/test_run.py` keep working). Create `F/ftd/pilot.py` with the checks of P1 and P2, the input hash of P3, one `Supervisor` with `calls.call_deps` and one slot, `keep_settings` under the lock, the calls of P4 through `rows.review_row`, `rows.disprove_row` and `calls.run_call`, the stops of P5, the rows file written after each repeat with `run.write`, and `main` with the exit codes of the scored run; create `F/run_pilot.py`. Create `F/tests/test_pilot.py` with a made-up study folder.

Acceptance criteria:
- A pilot over made-up cases makes 8 calls when the disprove step ran and at most 11 when it did not (the spare case once per method), and never two at once.
- Every row passes the row check, is unscored and lies under `results/<study>/rows.jsonl`.
- A name that does not start with `pilot`, a name with a marker, a missing or extra pilot case and a missing case file are refused with nothing written.
- A program that does not start: exit 1, no report; the next run with a working program finishes.
- Two equal reply identifiers on the identical prompt, or a missing one: exit 1, no report.
- A run stopped by the keyboard and started again makes only the missing calls.
- Changed inputs, or changed code (F3), under the same study name are refused with no call; a lost call record is refused (`refuse_lost_calls`).
- The planned and worst-case calls are printed before the first launch; exit codes are 0, 1 and 2 as in the scored run.
- `F/tests/test_run.py` passes unchanged.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: The report

## Task 2: Compute and write the pilot report and the forecast

Depends on: Task 1

Add to `F/ftd/pilot.py` a function that takes the rows and the fixed-cost call and returns the numbers of P7 and P8 (token counting with the helper `robustness._tokens`), and the writing of `report.json` and `report.md`.

Acceptance criteria:
- With made-up counters the ratio, the two shares, the fixed cost and the forecast tokens and seconds equal the hand-computed numbers, cache counters included; the second repeat of the clean case changes neither ratio nor forecast, and failed-attempt tokens are shown apart, not added (F1).
- A ratio of exactly 1.5 is not over the limit and one token more is; 90 percent read at the first ask passes and less does not.
- A reply that needed the second ask counts as not read at the first ask.
- An unknown token counter gives no ratio and no token forecast and `usable: false`; a failed row or fixed-cost call gives `usable: false`, names the reason and exits 1.
- A pilot with no finding reports no protected share rather than dividing by zero.
- A second run over the same calls writes the same two files byte for byte.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Phase 3: The scored run

## Task 3: Print the forecast before the scored run's first call

Depends on: Task 2

Add `--pilot` to `run.main` and `run.run` (P9). Change the `command` helper of `F/tests/test_run.py` to write a pilot report only when it is missing (F2), and name it.

Acceptance criteria:
- The forecast, the planned calls and the worst case are printed before the first launch.
- A missing, not usable or unreadable report, or one made with another model, effort or input hash (F4), is refused with nothing written and nothing launched; a missing `--pilot` is exit 2.
- A report written by the pilot command of Task 2 is accepted by the scored run.
- The other tests of `F/tests/test_run.py` pass with only that helper changed and the no-marker test's `results` assertion narrowed to the scored study's own results folder (F2).
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 4: Records

## Task 4: Describe the pilot and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for `run_pilot.py`, `ftd/pilot.py`, their tests and `--pilot`, and to `F/LEFT-OUT-RULES.md` a section with P1 to P10 and the known limits. Add the new files to the model-name test of `F/tests/test_run_step.py`. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message msg_ecaebc9d578e.

Acceptance criteria:
- Each sentence about the code in the new section is paired with a run in a check script under `./artifacts/`, which fails on a sentence without one and asserts what each sentence says; `./artifacts/t4-doc-checks.md` holds its run.
- `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
