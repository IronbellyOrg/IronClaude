---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-removeFixPilot-20261227-204348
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
- No unit test calls `proof.py prepare` or `pilot` on the real repository.
- Run only this folder's tests locally; the full suite runs on the pull request.

## Phase 1: Cases

## Task 1: List the cases and screen them

First, in `tests/test_fix_removed.py`, replace `test_prepare_still_stops_by_name` (it would run the real preparation once `screen` exists) with a test that `fix_removed.check` has `pool`, `screen` and `run`; the parts not yet written make it fail.

In `.dev/eval-workspaces/exp-proof-checks/fix_removed/check.py`:

- `clone` borrows the source history (`git clone --shared`, replacing `--no-hardlinks`); remotes are still removed.
- `environment` puts a box folder first on `PATH` holding programs `claude`, `gh` and `orca` that exit 1.
- `pool(repo, rule)`: commits on the first-parent line of `rule["base_commit"]` since `rule["since"]` that are a landed pull request (subject `Merge pull request #N` with the title on the first body line, or a subject ending `(#N)`), whose title starts with `fix`, and whose first-parent diff changes a non-deleted `tests/**/test_*.py` and a `.py` or `.sh` path under `src/`.
- `screen(case, box, repo=common.REPO)`: in its own new subfolder of `box`, removed before it returns (`proof.py prepare` gives one box to a case and all its replacements), it clones, probes, selects and runs with the fix once. It returns None, or a reason passed through `redact` (broken probe, no changed test function, no selected test passes, time limit, error). It never calls `remove_fix`.

Add `fix_removed/PLAN.md` (what the check does, its readings and limits). Then run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py prepare --check fix_removed`, which writes `fix_removed/cases.json`; `proof.py` is unchanged.

Write the tests first and see them fail before the code exists.

Acceptance criteria:
- A test on a made-up history shows the pool takes only landed pull requests titled `fix` that change both a test file and `.py` or `.sh` under `src/`, since the date and up to the base commit.
- A test shows `screen` gives None both for a fix with a real test and for one with an always-passing test, gives the same answer when called twice with one box, and runs nothing without the fix.
- A test shows a borrowing copy has `.git/objects/info/alternates` and no remote, leaves the source's HEAD and status unchanged, and that copied code finds the three stand-in programs.
- `fix_removed/cases.json` exists with 40 scored and 5 pilot cases (or fewer, only when the reserve is really used up, with the count in `PLAN.md`), and each replaced case with its reason.

## Phase 2: Controls and pilot

## Task 2: Weaken proving tests and add the controls

Depends on: Task 1

Add `fix_removed/plants.py` with five rewrites of a test file, applied to the named test functions with `ast`:

- empty body;
- compared with itself: each assert that is a single comparison `a <op> b` becomes `(_same := a) == _same`, so `a` runs once (M5);
- condition `True`: each assert condition becomes `True`;
- swallowed: the body wrapped in `try` / `except BaseException: pass`;
- skip mark, adding `import pytest` when the file lacks it, after the docstring and any `from __future__` line (M1).

A rewrite is "not applicable" when it changes nothing. The comparison and condition rewrites are also not applicable unless assert statements are the only checks in the function: no call named `raises`, `warns` or `fail`, or starting with `assert`; for the comparison rewrite every assert is a single comparison. Both rewrites also require that, in the ordinary run without the fix, every proving test's failure message starts with `assert` or `AssertionError` (F1) and the deepest frame of its failure text is an `assert` statement inside that test function, not in a helper or product code (M6); `run` names both with the test.

`check.py`: `run` takes an optional `weaken` argument applied to the selected test files in both copies before any run, and has a way to name the proving tests and the other passing tests' states. A `proved` row's reason is `text_only` when every proving test calls `read_text` in its body.

Run as a script, `plants.py` redraws the reserve with `common.draw` over `pool`, skips every case already in `cases.json` (scored, pilot, replaced), and walks the rest from the end. A candidate is eligible when it comes out `proved` and every non-proving test that passed with the fix also passes in both runs without it or skips in both (M4). It takes the next way still short of two that applies to all its proving tests (the skip mark only when another passing test stays). Eligibility never looks at the weakened answer. It writes `fix_removed/plants.json` (case, way, tests). With fewer than ten plants when the reserve ends, it stops and the worker reports to the coordinator.

`controls(box)` returns rows with role `control`, each made in its own new `common.box()`: each plant weakened (case id `<case>:weakened`, expected `not_proved`), each plant unchanged (case id `<case>`, expected `proved`), and one made-up repository case with a passing test beside a test that fails with and without the fix (expected state `ok`, outcome `not_proved`). A wrong answer makes the row `broken` with what was expected in the reason.

Write the tests first and see them fail before the code exists.

Acceptance criteria:
- A test for each of the five ways shows a proving test on a made-up repository becomes `not_proved` once weakened.
- A test shows the comparison rewrite handles `!=` and `in`, and that the comparison and condition rewrites refuse a test that also uses `pytest.raises`, or a proving test whose failure is not a failed `assert` of its own, such as an `AssertionError` raised by a helper (M7).
- A test shows the unrelated-failure control gives `ok` and `not_proved`.
- A test shows `text_only` is set when the proving test reads a file's text, and not otherwise.
- A test shows `controls` returns `ok` rows that `common.write_row` accepts for a plant and its weakened twin, and a `broken` row when an answer differs.
- `fix_removed/plants.json` holds exactly ten plants, two for each way.

## Task 3: Run the pilot and write down its figures

Depends on: Task 2

Run `uv run python .dev/eval-workspaces/exp-proof-checks/proof.py pilot --check fix_removed`, which runs the controls and the pilot cases. Read each pilot flag by hand. Write in `fix_removed/PLAN.md`: the control results, seconds per pilot case (and the slowest), the share of cases screened out, and the share of pilot flags that look false, with one line of reason for each. No rule is changed because of a scored case.

Acceptance criteria:
- `results/fix_removed.pilot.jsonl` has one row for each control and pilot case, and every control row is `ok`; if one is not, the pilot stops and the failure is reported to the coordinator instead.
- `fix_removed/PLAN.md` holds the four figures.
- `uv run pytest .dev/eval-workspaces/exp-proof-checks/tests -q` and `uv run ruff check .dev/eval-workspaces/exp-proof-checks` pass; `PLAN.md` records the test run's seconds beside the design's 60 second limit, which the folder already exceeded before this part (307 tests took 93 s on 2026-12-27) (M3).
