---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-removeFixPilot-20261227-203551
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Part 08: cases, controls and pilot for check 1

Source: ./source.md
Goal: check 1 has its case list, its controls all answer correctly, and the pilot figures are written down.

## Constraints

- Change only under `.dev/eval-workspaces/exp-proof-checks/` and this task folder.
- Change no file under a freeze: `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, their rule files and `frozen/`.
- At most 450 hand-written lines; `cases.json` and `plants.json` are generated and counted apart.
- No model call. No freeze, reader step or scored run (part 09).
- The source repository is only read. Result files under `results/` stay out of git.
- Run only this folder's tests locally; the full suite runs on the pull request.

## Phase 1: Cases

## Task 1: List the cases and screen them

In `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py`:

`clone` borrows the source history (`git clone --shared`, replacing `--no-hardlinks`); remotes are still removed. `environment` puts a box folder first on `PATH` holding programs `claude`, `gh` and `orca` that exit 1.

`pool(repo, rule)`: commits on the first-parent line of `rule["base_commit"]` since `rule["since"]` that are a landed pull request (subject `Merge pull request #N` with the title on the first body line, or a subject ending `(#N)`), whose title starts with `fix`, and whose first-parent diff changes a non-deleted `tests/**/test_*.py` and a `.py` or `.sh` path under `src/`.

`screen(case, box, repo=common.REPO)`: clone, probe, selection and one run with the fix; returns a reason string (broken probe, no changed test function, no selected test passes, time limit, error) or None. It never calls `remove_fix`.

Add `fix_removed/PLAN.md` (what the check does, its readings and limits). Then run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py prepare --check fix_removed`, which writes `fix_removed/cases.json`; `proof.py` is unchanged.

Write the tests first in `tests/test_fix_removed.py` and see them fail before the code exists.

Acceptance criteria:
- A test on a made-up history shows the pool takes only landed pull requests titled `fix` that change both a test file and `.py` or `.sh` under `src/`, since the date and up to the base commit.
- A test shows `screen` gives the same answer for a fix with a real test and one with an always-passing test (None for both), and runs nothing without the fix.
- A test shows a borrowing copy has no remote and leaves the source's HEAD and status unchanged, and that copied code finds the three stand-in programs.
- `fix_removed/cases.json` exists with 40 scored and 5 pilot cases (or fewer, with the reserve used up and the count stated in `PLAN.md`), and each replaced case with its reason.

## Phase 2: Controls and pilot

## Task 2: Weaken proving tests and add the controls

Depends on: Task 1

Add `fix_removed/plants.py`: five source rewrites of a test file, applied to the named test functions with `ast`: empty body; each `assert a == b` (or other comparison) made to compare `a` with `a`; each assert condition replaced by `True`; the body wrapped in `try` / `except BaseException: pass`; a skip mark. A rewrite that changes nothing is "not applicable". `check.py` `run` takes an optional `weaken` argument applied to the selected test files in both copies before any run, and has a way to name the tests that proved. A `proved` row's reason is `text_only` when every proving test calls `read_text` in its body.

Run as a script, `plants.py` walks the reserve from its end, in order: a case that comes out `proved` takes the next way still short of two that applies to all its proving tests (the skip mark only when another passing test stays), until ten plants exist. It writes `fix_removed/plants.json` (case, way, tests).

`controls(box)` returns, as rows shaped by `_row` with role `control`: each of the ten weakened (expected `not_proved`), each of the ten unchanged (expected `proved`), and one made-up repository case whose test fails with and without the fix (expected not `proved`). A wrong answer makes the row `broken` with what was expected in the reason.

Acceptance criteria:
- A test for each of the five ways shows a proving test on a made-up repository becomes `not_proved` once weakened.
- A test shows a case with an unrelated failing test does not come out `proved`.
- A test shows `text_only` is set when the proving test reads a file's text, and not otherwise.
- A test shows a control whose answer differs from the expected one gives a `broken` row.
- `fix_removed/plants.json` holds ten plants, two for each way, or fewer with the reason stated in `PLAN.md`.

## Task 3: Run the pilot and write down its figures

Depends on: Task 2

Run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py pilot --check fix_removed`, which runs the controls and the pilot cases. Read each pilot flag by hand. Write in `fix_removed/PLAN.md`: the control results, seconds per pilot case (and the slowest), the share of cases screened out, and the share of pilot flags that look false, with one line of reason for each. No rule is changed because of a scored case.

Acceptance criteria:
- `results/fix_removed.pilot.jsonl` has one row for each control and pilot case, and every control row is `ok`; if one is not, the pilot stops and the failure is reported to the coordinator instead.
- `fix_removed/PLAN.md` holds the four figures.
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/tests -q` and `uv run ruff check .dev/eval-workspaces/exp-proof-checks` pass.
