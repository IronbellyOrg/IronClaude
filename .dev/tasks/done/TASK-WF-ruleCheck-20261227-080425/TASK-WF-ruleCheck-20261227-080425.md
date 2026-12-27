---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-ruleCheck-20261227-080425
version: "1"
priority: High
created_date: "2026-12-27"
---

# Build the recorder pass rule Decide picked, then freeze it

Source: ./source.md

Goal: a check that applies Decide's pick to one saved session, with the saved-reply sum computed by separate code, tested, recorded and then frozen by file hash.

## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/explore.py` are not changed.
- Saved session files are read where they are. Keep no message text and no command text; copy no session file into the repository.
- No eligibility walk, no choice of the 12, no verdict on the recorder and no paid model call.
- Nothing is frozen until Task 1 and Task 2 are complete and their tests pass.

## Phase 1: Separate sum

## Task 1: Compute the saved-reply sum in separate code

New module `.dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py`. It uses the standard library only and imports nothing from `expcost`: it finds the helper files itself (`<session>/subagents/**/agent-*.jsonl`), parses each line itself, and returns, per requested model name and token kind, the sum over every reply id of that reply's counts. Within one file the last line of a reply id counts. A reply id in several files counts once: the copy whose four counts are all at least as large as every other copy's; when no copy is, it raises. Lines whose model is `<synthetic>` are not replies. A line that is not JSON, or a reply line without a requested model or one of the four counts, raises and names file and line only. The tests are written first and shown failing, and build their files with `tests/builders.py`.

Acceptance criteria:
- A test each for: main file only; a helper file, a nested one included; a reply with several lines; one reply id in two files; crossed counts raise; a synthetic line; a broken line raises without printing its text.
- A test reads the module's imports and fails on any import from `expcost`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t1-tests.md`), and `./artifacts/t1-red.md` shows the new tests failing before the module.

## Phase 2: Rule

## Task 2: Apply the rule to a session

Depends on: Task 1

New module `.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py` with tests in `.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py`. For one session file: R is the `main_plus_helpers` figure and T the `total` figure of `record._totals_check` (given `sessions.replies` of the main file and `sessions.merge_replies` of the main and `sessions.helper_files` replies, as `record.rows` does); F comes from `savedsum`. For every requested model in R, F or T and each of the four token kinds the session fails when R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so (F5) a model with a non-zero count only in T, R or F fails. A session with no running total is reported `not-checked`. `python -m expcost.recorderrule <session file> ...` prints one JSON object per session: id, `pass`, `fail` or `not-checked`, and per model and kind F, R, T and the reasons. A file either sum refuses is reported `fail` with the error's file and line.

Acceptance criteria:
- A test each for: equal sums pass; a shortfall of exactly 3% passes and one token more fails; R above T fails; R differing from F fails (with the recorder's figure replaced in the test); a total of 0 with a sum of 0 passes; a model only in T fails; no running total gives `not-checked`; a refused file gives `fail`.
- One test removes from a made-up session a reply worth more than 3% of its total and the session fails; a second removes one worth less and records that the session still passes.
- (F2) One test where one token kind is more than 3% short while all kinds together are under 3%, and one where one model is more than 3% short while all models together are under 3%; the session fails in both.
- No message or command text of a made-up session appears in the output.
- `record._totals_check`, `record.rows` and `explore.compare` are unchanged and their tests still pass.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/tests` passes (`./artifacts/t2-tests.md`), and `./artifacts/t2-red.md` shows the new tests failing before the module.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/explore.py:101

## Phase 3: Record and freeze

## Task 3: Record the rule as Decide's pick and run it on the three explored sessions

Depends on: Task 2

Write `./artifacts/pass-rule.md`: the rule in the words of Task 2 (including the requested model name, the copy rule for a repeated reply id, and `not-checked`), marked as Decide's pick with the run id, decision `d4`, pick `o3` and confidence moderate, and the Decide rationale quoted. It states what the rule does not do: it replaces the issue's 1% with 3%, a figure tied to no named cause and taken from three sessions of one folder; and because both sums read the same saved files, a reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only for a reply that large. Then run the command of Task 2 on the three session ids of the exploration and write their results, with the sha256 of each main file, to `./artifacts/rule-run.md`. A session that is gone or changed since the exploration is said to be so.

Acceptance criteria:
- `./artifacts/pass-rule.md` holds exactly one rule, the Decide run id, decision and pick, and both stated limits.
- `./artifacts/rule-run.md` gives, for each of the three sessions, the result, the largest shortfall per token kind and the file hash, (N1) both sums, the reasons and any refused file, with no message or command text.

## Task 4: Freeze the rule and record the freeze order

Depends on: Task 3

Only when Task 1 and Task 2 are complete and a fresh run of the tests passes, write `./artifacts/freeze.md`: the time, the sha256 of `./artifacts/pass-rule.md`, `savedsum.py`, `recorderrule.py`, `record.py`, `sessions.py`, their two new test files, and of this plan; and the freeze order as proposed and confirmed by the coordinator: the plan and all pass rules are frozen, each saving's own cases and scorer are frozen before that saving's first scored call. It says what this freeze does not cover: the other five pass rules and the 12 packages' session files, which the part freezes after the eligibility walk, (F4) and the experiment's own plan (issue text and part files) and the scorer copies (`.dev/issues/1666/parts/02-recorder-check.md:16`). (F1) Do not freeze, and report to the coordinator instead, if a session unchanged since the exploration is not `pass`, or if on any of the three F differs from R or a file is refused. (F3) If a listed file changes after the freeze and before the first scored call, write `./artifacts/freeze.md` again and report the new hashes.

Acceptance criteria:
- `./artifacts/freeze.md` lists each named file with a sha256 that matches the file on disk.
- `./artifacts/t4-tests.md` shows the tests passing on those files, captured before the freeze file was written.
- The freeze order is stated, with what is not yet frozen.
- (N2) The report to the coordinator, and `freeze.md` when written, give the stop condition's result for each of the three sessions; if none of the three can be read, nothing is frozen.
