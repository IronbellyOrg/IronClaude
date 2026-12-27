---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part04Score-20261227-130337
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The result file and the scorer command (issue 1671, part 04, second of two)

Source: ./source.md
Goal: one command reads the saved records and writes a result file that holds every item of FR-29 and FR-30, ends in PASS or FAIL, and is byte-identical on a second run.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`. If the count reaches 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- `ftd/result.py` is pure: records in, text out, no file, network or clock access. Only `ftd/score.py` reads and writes files. Neither imports a module that calls a model.
- No model name in code, tests or documents. No network. No model call.
- `F/SPEC.md` wins over `F/DESIGN.md`. Of the existing modules under `F/ftd/`, only `ftd/robustness.py` changes. No count is computed in two places.
- The same records give the same bytes: every list is sorted, no timestamp is written, and every pass-rule comparison stays in whole numbers.
- No follow-up issue is created. No full test run on this machine: the hosted checks are the full gate (coordinator message msg_ecaebc9d578e). The plan makes no commit, push or pull request.

Plan decisions, each for the coordinator to approve. SPEC.md, DESIGN.md and the part's text leave these open.

- P1: the freeze file is a JSON object; the scorer reads its `study` and `root_hash` and ignores other keys. Part 05, which writes the file, keeps these two names.
- P2: a marker is a JSON file in the markers folder with a `study` key. Its outcome is the last line of `<results folder>/<study>/result.md` when that line is `PASS` or `FAIL`, else `no result`. The outcome of the study being scored is this run's verdict, never the old file, so a second run gives the same bytes.
- P3: the find-only numbers count every find-step finding of an arm B row whose stored grade is `blocking`. A catch needs the place match only; a block on a clean case needs one such finding. The result says no label is used.
- P4: the B-today numbers use the blocking set of D1. A catch needs the reader's `yes`, so a missing label for it now gives no verdict; a block on a clean case needs no label.
- P5: tokens in are input plus cache-read plus cache-write, tokens out are output, summed over a run's calls. A run with an unknown counter shows `unknown` and its stand-in is listed. Seconds are shown with one decimal, `unknown` when one call has none.
- P6: B-today, find-only and the place-only counts use the same counted cases, the same 2-of-3 rule and the same failed-run values as the main counts: a run lost to the arm's own failure is not caught and blocked, and a case with an outside fault is left out. The lowest and highest count are over repeat 1, 2 and 3 (planted cases caught, clean cases blocked, per method, counted cases). Agreement is written `k of n`: counted cases whose three repeats have the same value.
- P7: a protection escape is an unprotected arm B finding at an accepted place of a planted security case, in any repeat, in counted and left-out cases. A protected finding that did not block is an arm B finding that is protected and not graded `blocking`.
- P8: the command reads the freeze file, the check records and the markers first. After a failed check record it opens no case, row, label or pass-rule file and writes the study, root hash, each failed check with its first differing file, the markers, the limits of the method, the reason `integrity` and `FAIL`.
- P9: the known `invalid_attempt_tokens` of scored rows are summed per arm and shown even when a count is unknown. The second ratio adds them to `TA` and `TB`; one unknown count, or a first total of 0, gives `cannot be computed`.
- P10: the line before last is `Reason: <text>`; for a pass the text is `every line met in all five computations`. Line 3 is shown in whole numbers (`2*TB` and `3*TA`); a ratio beside it is cut, not rounded, to three decimals, and is `cannot be computed` when `TA` is 0.
- P11: the command exits 0 after writing a result (PASS or FAIL), 1 when there is no verdict and 2 on bad input, records that contradict each other, or a markers or results folder that does not exist. It writes nothing and leaves an older result file as it is unless it exits 0.
- P12: the result prints the pass-rule numbers it used, and one line saying so when they differ from `passrule.RULE`. true and false are not accepted as numbers.
- P13: a run lost to the arm's own failure is shown with its counted value and `own failure`; a run of a left-out case shows its recorded values (`unknown` or `-` where none) and is marked `left out` (N1). Totals cover counted cases, stand-ins included, so they equal `TA` and `TB`. A miss and a false block are per counted case (fewer than 2 caught runs; at least 2 blocked runs). Line 1a is reported as out of reach when `CA` plus the catch margin is larger than the number of planted scored cases.

## Phase 1: Records

## Task 1: Share the study reading and ask for the B-today labels

In `F/ftd/robustness.py` make the per-case reading usable by the writer (today the private `_read`, `_numbers` and `_value`, used only by `count` and `verdict`): give them public names, keep `count` and `verdict` as they are, and keep in each case summary what the writer needs: the B-today catch of each repeat and the confirmed dismissed security findings (case, repeat, finding id). Add P4: for a valid arm B row of a planted case, every finding of the B-today blocking set that is in an accepted place needs a `catch` label (FR-21, FR-34). Update the sentence in `F/LEFT-OUT-RULES.md` that says no such label is asked. Extend `F/tests/test_counts.py`.

Acceptance criteria:
- On a case that is not a security case, a valid arm B row with an unproven blocking finding in an accepted place and no label raises `NoVerdict`; with the label it does not, and `count` returns the same numbers as before for `yes`, `no` and `unsure`.
- A failed row and a clean case ask for no new label.
- Every existing test of `F/tests/` passes; a test that relied on the missing label now gives the label, and no assertion on a number changes.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: Result text

## Task 2: Write the tables and the second scores

Depends on: Task 1

Create `F/ftd/result.py`: from the case list, rows, labels, check records, pass-rule numbers, study, root hash and the list of markers (study and outcome) to the text of the result. It calls `robustness.verdict` for the verdict and the five computations. This task writes: the header; per case, method and repeat blocked, caught (`-` on a clean case), tokens in, tokens out and seconds (P5, P13); totals per method; lowest and highest counts and the agreement share (P6); the B-today numbers (P4); the find-only numbers (P3); the place-only catch counts (FR-29, FR-34). Create `F/tests/test_result.py`, building records with the builder of `F/tests/test_counts.py`.

Acceptance criteria:
- A made-up study with a known answer shows each of these values; the test reads them from the text, one test per item of the list above.
- A catch with the label `no` counts as place-only catch and not as a catch.
- On a study with one own failure and one left-out case, B-today, find-only and place-only follow P6.
- B-today differs from arm B on a study with an unproven blocking finding, and find-only differs from B-today on one with a disproved finding.
- (N1) A valid run of a left-out case shows its tokens and seconds, and the totals stay those of the counted cases.
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Task 3: Write the lists, the pass rule and the last line

Depends on: Task 2

Add to `F/ftd/result.py`: every miss and every false block per method; every protected finding that did not block, and separately those the find step tagged that cite an added line; every protection escape and every confirmed dismissal (P7); every `cannot-verify` repeat; every failed run, own or outside fault, as case, method, repeat, fault class and reason; every left-out case with its reasons; the stand-ins; the defective clean cases; the outside-fault tokens and second ratio (P9); all markers (P2); the limits of the method (SPEC.md decision 1: a reviewer without tools is weaker than the live one and the counts do not describe the live review; the live rules left out; 2 of 3 is observed repeatability, not proof); every pass-rule line with its numbers, met or not, for the main computation and R1 to R4; the pass-rule numbers (P12); the line that says line 1a could not be met (P13); every counted security case that today's review caught 3 of 3 and the two-step review 2 of 3, as weaker agreement, and every one that neither caught, as a miss of both (SPEC.md section 5.3); the reason line and the last line (P10); the integrity form (P8). Extend `F/tests/test_result.py`.

Acceptance criteria:
- One test per listed item, on a study where the item is present, and an empty list is written as `none`. A test holds one outside fault in each method.
- A study whose first token total is 0 gives a FAIL result whose ratio is `cannot be computed`.
- A passing study ends in the two lines `Reason: every line met in all five computations` and `PASS`; a failing one names the first failing computation and ends in `FAIL`; a failed check record gives `Reason: integrity` and `FAIL` with no table.
- The same records in another order give the same text.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 3: Command and records

## Task 4: Add the scorer command

Depends on: Task 3

Create `F/ftd/score.py` with `main(arguments)` and a `F/score_study.py` entry file in the form of `F/check_cases.py`. Arguments: `--cases`, `--rows`, `--checks`, `--labels`, `--freeze`, `--rule`, `--markers`, `--results`, `--out`. Records are read with `formats.read_records`; the freeze, pass-rule and marker files as JSON (P1, P2); the pass-rule file must hold exactly the keys of `passrule.RULE` with whole numbers. The order of reading is P8; exit codes and writing as P11. Create `F/tests/test_score.py`.

Acceptance criteria:
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-find-then-disprove/DESIGN.md:93
- A made-up study written to a temporary folder gives a result file that holds every item of FR-29 and FR-30; a second run gives identical bytes, also with its own marker present.
- A missing label and a missing row exit 1; a broken record line, a record of another study, a stored value that disagrees, a pass-rule file with a missing, extra or non-integer key (true included), a missing input file and a missing markers or results folder exit 2; in each case no file is written and an older result file is unchanged.
- A failed check record exits 0 and writes a file that ends in `FAIL`, also when the rows file and the labels file do not exist.
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md` hold the failing and passing runs.

## Task 5: Describe the new files, pin purity and record the checks

Depends on: Task 4

Add to `F/README.md` one line per new file and the command line; change its sentence that says the result writer and the scoring command are not built. Add to `F/LEFT-OUT-RULES.md` a section with P1 to P13 and the limits. In `F/tests/test_score_purity.py` add `ftd/result.py` to the pure modules and `robustness` and `result` to the modules they may import, check that `ftd/score.py` imports no module that calls a model, and add the new files to the model-name test. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message.

Acceptance criteria:
- The purity test fails for a copy of `ftd/result.py` with `import os`.
- Each statement about a module in the new `LEFT-OUT-RULES.md` section is checked by running the module on made-up records, clause by clause; the check script is saved under `./artifacts/` and `./artifacts/t5-doc-checks.md` holds its run.
- `./artifacts/t5-all-tests.md`, `./artifacts/t5-lint.md`, `./artifacts/t5-verify-sync.md`, `./artifacts/t5-ruff.md` and `./artifacts/t5-make-test.md` hold the runs or the quoted message.
- `./artifacts/t5-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t5-red.md` is the saved failing run of the changed test file.
