---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-weakerTests-20261227-103713
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Proof checks runner, part 02: the weakened-test check

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-proof-checks/` can list past merged changes and flag those that skip a test, weaken it, raise a time limit or add an exception, proved by made-up changes and a pilot.

## Constraints

- Change only files under `.dev/eval-workspaces/exp-proof-checks/`. Nothing under `src/`, `tests/`, `plugins/` or `.claude/`; no installed command, skill, agent or hook.
- No model call, no network, no freeze, no scored run. Never `git worktree add`. Every test runs in a temporary folder.
- At most 500 changed lines of hand-written code and tests, generated case files aside. No committed generated file over 1,000 lines.
- Run only this folder's tests (`uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q`), never `make test`.
- Tests come first in each task: run them, see them fail, then write the code.

## Phase 1: Rules and controls

## Task 1: Add the four flag rules with their made-up changes

Create `rules/weaker_tests.json` (source requirement 9), `weaker_tests/check.py` with a function that flags one change given as `{path: (before text or None, after text)}`, returning flags and a list of unsupported syntax, plus `controls(box)`, and `weaker_tests/plants.json` with the ten plants and five look-alikes of source requirement 8. Rules as in source requirements 3, 4, 5 and 7; Python tests are compared with `changed_tests` of `testdiff.py`. Tests go in `tests/test_weaker_tests.py`.

Acceptance criteria:
- Each of the ten plants flags with its expected kind and each of the five look-alikes flags nothing; `controls(box)` returns one result row per plant and look-alike, `ok` only when the answer matches.
- A skip imported under another name (`from pytest import skip as later`, `import pytest as pt`) flags; a larger `timeout` in a `hooks.json` change flags; two edits of one kind in one file give one flag.
- A watched exception list built by a call, and a changed module-level `pytestmark`, appear in the unsupported list and give no flag.
- A file under `.dev/` or a fixtures folder is ignored; flag evidence passes `redact`.

## Phase 2: Past cases

## Task 2: Add the pool, screening, running and the prepare and pilot commands

Depends on: Task 1

Add `pool`, `screen` and `run` to `weaker_tests/check.py` (source requirements 1, 2 and 6), reading history with `git` argument lists, `common.git_env()` and `common.git_show`, no checkout. In `proof.py` wire `prepare` (pool, `common.draw` with the rule values, screening with reserve replacement, write `weaker_tests/cases.json`) and `pilot` (controls, then pilot cases, rows written with `common.write_row` to `results/weaker_tests.pilot.jsonl`) generically for any check module (source requirement 10). Tests go in `tests/test_weaker_tests.py` and build their own small repository in a temporary folder; existing tests in `tests/test_proof.py` keep passing.

Acceptance criteria:
- On a made-up repository `pool` returns only merged pull requests since the date that touch something a rule can flag, and `run` gives a row with exactly the fields of `common.ROW_KEYS`, `outcome` `flagged` or `clean`, and the unsupported list in `reason`.
- A case whose needed file does not parse is screened out, replaced by the next reserve and recorded as replaced; screening never calls a flag rule.
- `prepare` writes scored, pilot and replaced entries; a second `prepare` refuses to overwrite `cases.json`; `pilot` writes one row per control and pilot case, replaces the previous pilot file, and exits non-zero without pilot rows when a control fails.
- A check module without `pool` or `run` still makes `prepare` or `pilot` exit non-zero naming the step.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:18

## Phase 3: Case list and pilot

## Task 3: List the cases, run the pilot and write the plan file

Depends on: Task 2

Run `prepare` and then `pilot` on this repository at the shared `base_commit`, read the flags of the pilot cases only, correct a rule only for what those show, and write `weaker_tests/PLAN.md` (source requirement 11). The generated `weaker_tests/cases.json` is committed.

Acceptance criteria:
- `weaker_tests/cases.json` lists 100 scored and 20 pilot cases, or `PLAN.md` states the counts found and why they are fewer; it is at most 1,000 lines.
- `PLAN.md` gives the pilot's time per case (median and largest), how many cases were flagged by kind, and the share of flags that look false with one line of reason per flag read; it names each rule correction and the pilot case behind it, or says there was none.
- No scored case was run or read: the pilot file holds only pilot and control rows.
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/ -q` passes in under 60 seconds; `uv run ruff check .dev/eval-workspaces/exp-proof-checks --no-force-exclude`, `make lint` and `make verify-sync` pass; `git diff --name-only origin/integration` lists nothing outside the experiment folder and `.dev/`.
