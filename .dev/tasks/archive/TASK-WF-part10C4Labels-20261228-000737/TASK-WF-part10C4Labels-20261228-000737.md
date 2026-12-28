---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10C4Labels-20261228-000737
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Part 10, change 4: the label sheet and the list of large files

Source: ./source.md
Goal: after a scored run, one command writes the sheet the second reader answers, one turns the answers into the label records the scorer reads, and one lists the study's files over 1,000 lines and keeps them out of git.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged. No change under `src/`.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`; the estimate is about 500 (code 170, tests 290, documents 40). At 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No model call and no network connection. No model name in code, tests or documents.
- `F/SPEC.md` wins over `F/DESIGN.md`. No existing module under `F/ftd/` changes: the scorer, its inputs and its rules stay as they are. The only new modules are `F/ftd/labels.py` and `F/label_study.py`, with tests in `F/tests/test_labels.py`.
- Not in this piece: the analysis plan, the pass-rule file, the arms file, markers, the freeze, real cases, and naming the second reader.

Plan decisions, for the coordinator to confirm or change:

- L1, which findings need a label: the scorer's own `robustness._summary` is run for each scored case with an answer table that records every key it asks for and answers "no" (FR-34, FR-36, `E`). The rule is not written a second time, so the sheet holds exactly what the scorer will ask for. Rows are grouped by case; a study that does not hold every repeat row of a scored case is refused.
- L2, entries: one entry per key (case, question, claim and place hash), so the same claim and place get one label (FR-34). Two questions exist, copied from the specification: "Does this describe the frozen wrong result or its cause?" (catch and dismissed security, one question as `catch.answers` treats them) and "Is this a real defect that should block this change?" (clean case). An entry holds an opaque id, the question, the claim, place and proposed fix, the task text and diff, and for the first question the frozen wrong result. It holds no arm, repeat, finding id, grade, safety tag, disprove outcome or raw reply. Order: sorted by a hash of the root hash and the entry id, so it is the same on every run and unrelated to the arm.
- L3, texts: claim, place and fix come from `private/<study>/findings/`; a text whose hash differs from the row's `claim_sha256` is refused. A case whose task or diff differs from its record's hash is refused (`casecheck.hash_rule`), and so is an entry without task, diff or, where needed, wrong result.
- L4, where: the sheet is written to `private/<study>/label-sheet.json`, never tracked, because it holds task texts and diffs.
- L5, answers: a JSON lines file with `entry`, `answer` (`yes`, `no`, `unsure`), `reader` and `date`. Every entry is answered exactly once; a missing, extra, repeated or unknown value is refused with nothing written. So is a run when `labels.jsonl` or `label-entries.jsonl` already exists (F1.2). The command writes `results/<study>/labels.jsonl` (`ftd-label/1`, one record per entry, naming one finding that carries that claim; question `catch` or `clean-block`, or `dismissed-security` when the scorer asks the catch question of no finding behind the key and at least one is a dismissed security finding, a kind the sheet does not show; F1.3) and `results/<study>/label-entries.jsonl` (entry id, claim, place, fix; deliverable 12). If `casecheck.secret_lines` matches a line of an entry, that entry's line goes to `private/<study>/label-entries-held.jsonl`, `label-entries.jsonl` holds only its id and that line's sha256, and the id is printed; `labels.jsonl`, which holds no text, is written as usual (F1.1).
- L6, large files: `label_study.py large --study <name>` lists every file under `results/<study>/` with more than 1,000 lines, writes `results/<study>/large-files.sha256` (hash and name) and names them in `results/<study>/.gitignore`. A listed file that git already tracks is refused (NFR-04).
- L7, exit codes as in the other commands: 0 done, 1 refused, 2 wrong usage or another error.

## Phase 1: The sheet

## Task 1: Make the label sheet from a study's saved rows

Add `F/ftd/labels.py` with the functions for L1 to L4 and `F/label_study.py` with the `sheet --study <name>` subcommand. It uses `robustness._summary` and `_largest_calls`, `catch.answer_key`, `run.load_cases`, `rows.private_text`'s saved form and `casecheck.hash_rule`.

Acceptance criteria:
- On a made-up study run with the fake model, the keys of the sheet equal the keys the scorer asks for, and answering every entry gives a result, not "no verdict".
- The same claim and place from two arms or repeats give one entry; no entry text or key names an arm, repeat, grade, safety tag or disprove outcome; the order is the same on two runs.
- A catch entry holds the wrong result and a clean-block entry does not; a missing diff, a changed case file, a missing wrong result, a missing or changed private text and a missing repeat row are each refused with nothing written.
- `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: Answers and large files

## Task 2: Turn the answers into label records

Depends on: Task 1

Add the `labels --study <name> --answers <file>` subcommand (L5).

Acceptance criteria:
- `score_study.py`'s function `score.main` accepts the written labels unchanged, and a made-up study goes from freeze through sheet and answers to `PASS`, and another to `FAIL` (deliverable 10).
- A missing, extra or repeated entry, an unknown answer and an empty reader or date are refused with nothing written.
- A second `labels` run, with either output file already there, is refused and both files stay unchanged (F1.2).
- A key with a dismissed security finding and none asked the catch question is written as `dismissed-security`, which the sheet does not show (F1.3).
- A secret pattern in an entry keeps its text in `private/`, lists its id and sha256 in `label-entries.jsonl`, still writes `labels.jsonl` and prints the id, never the text (F1.1).
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Task 3: List the files over 1,000 lines

Depends on: Task 2

Add the `large --study <name>` subcommand (L6).

Acceptance criteria:
- A file of 1,001 lines is listed with its sha256 and ignored by git; a file of 1,000 lines is not; running it again writes the same bytes.
- A large file git already tracks is refused, and nothing is written.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 3: Records

## Task 4: Describe the commands and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for the new files and to `F/LEFT-OUT-RULES.md` a section with L1 to L7; add the new files to the model-name test of `F/tests/test_run_step.py`. Each decision in the new section names, in `./artifacts/t4-decisions.md`, the test that asserts it. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `uv run ruff check F`. `make verify-sync` is run and saved; its known failure on two local-only files (`finding-profile.md`, `entry.md`) is recorded, not fixed. `make test` is left to the hosted checks.

Acceptance criteria:
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md` and `./artifacts/t4-ruff.md` exit 0; `./artifacts/t4-verify-sync.md` holds the run.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- Each of L1 to L7 is paired with a named test in `./artifacts/t4-decisions.md`.
