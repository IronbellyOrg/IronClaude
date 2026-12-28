---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-runCheckOne-20261228-083806
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Freeze and run check 1 (issue 1672, part 09)

Source: ./source.md
Goal: every one of the 40 scored cases of check 1 has a result under one freeze, the fingerprints still match at the end, and the check ends PASS or FAIL (or the frozen scorer says why it is incomplete).

## Constraints

- Paths below without a prefix are under `.dev/eval-workspaces/exp-proof-checks/`.
- Do not edit `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, their rule files, any existing file in `frozen/`, or `fix_removed/cases.json`, `fix_removed/plants.json`, `fix_removed/plants.py`. Change no installed command, skill, agent or hook.
- Paid model calls are the reader calls of `proof.py read --check fix_removed --round 1 --live` only, inside the ceiling of `rules/shared.json` (40 calls or 10 US dollars over all reply files; part 06 used 22 calls and 4.46 dollars). No GLM and no Opus reader. If the runner says the ceiling would be passed, stop and ask the coordinator.
- One round only. A second round needs the coordinator's word. No merge of `origin/integration` between the freeze and the report.
- The copies run old test code of past fixes on this machine, as approved in part 08; it is not a sandbox.
- No secret value is printed, saved or committed. No GitHub issue is created. Only the coordinator publishes the branch.

## Phase 1: Finish the runner for a scored run

## Task 1: Fill the gaps that keep check 1 from being frozen and scored

Write the tests in `tests/test_fix_removed.py` first and see them fail, then change the code. See `./source.md`, "What is missing for check 1".

In `fix_removed/check.py`: import `items` and set `items.MEANING["fix_removed"]` to "The behaviour the change claims to repair is not protected by its tests." Make the flag's `where` the single git path `:(exclude).dev` instead of the common folder of the fix files, so the frozen `items._shown` diff holds both code and tests; `location()` has one caller (the `classify` call in `detail`) and is removed.

Add `fix_removed/figures.py`, run as `uv run python .dev/eval-workspaces/exp-proof-checks/fix_removed/figures.py --round 1`: it calls `common.verify`, reads `results/fix_removed.jsonl`, keeps only rows whose freeze is `fix_removed-<round>`, and writes `results/fix_removed.round<round>.figures.json` with `plants_caught` (control rows named `<case>:weakened` with state `ok`) and `median_added_seconds` (median of each scored case's last `ok` or `left_out` row). It exits with an error and writes nothing when a scored case of `fix_removed/cases.json` has no row under this freeze.

Add `fix_removed/controls.json` in the shape of `weaker_tests/controls.json`: at least 5 `real` and 5 `harmless` items, each showing a code change and its test change so the answer follows from the shown text. Add `coverage` to `rules/fix_removed.json`. Update `fix_removed/PLAN.md` with the run order, the new reading of `where`, and the limits: the frozen reader code cuts a diff at 20,000 characters, and a missed plant or wrong control gives `incomplete` in round 1.

Acceptance criteria:
- A result line from another freeze is refused: with a scored case whose only row carries another freeze id, `figures.py` fails, names the count and writes no file. This test is written first and fails before the code exists.
- With made-up rows, `figures.py` counts only this freeze's weakened controls that are `ok`, takes the median over the last `ok` or `left_out` row per case, and ignores broken rows.
- For a `not_proved` case the diff of the flag's `where` holds the changed source file and the changed test file and no `.dev/` file; `test_the_flag_location_covers_the_removed_files` is updated to assert that removed fix files are in that diff.
- With a fake caller and made-up history, the reader items of check 1 build from a flagged row and `fix_removed/controls.json` (at least 5 of each kind), with no model call.
- The `coverage` text of `rules/fix_removed.json` says that four ways were planted (three empty body, three condition True, two swallowed, two skip mark) and that "compared with itself" was not tested.
- (F1) Before the freeze, the `figures.py` command above, run as written, fails with `no freeze file`, not an import error, and writes nothing.
- The whole experiment folder's tests pass and ruff is clean: `./artifacts/t1-test.md`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-proof-checks/proof.py:192

## Phase 2: Freeze and run

## Task 2: Save the pull request text and freeze check 1

Depends on: Task 1

With Task 1 committed, run `proof.py history --check fix_removed` (read-only `gh` reads of `IronbellyOrg/IronClaude`, saved to the ignored `fix_removed/private/history.json`), then `proof.py freeze --check fix_removed --round 1`. Commit `frozen/fix_removed-1.json` on its own.

Acceptance criteria:
- `frozen/fix_removed-1.json` exists, is the only file of its commit, and lists `fix_removed/private/history.json`, `fix_removed/controls.json`, `fix_removed/figures.py` and `rules/fix_removed.json`.
- `./artifacts/t2-freeze.md` records the freeze file's sha256 and the history command's case count.

## Task 3: Run, read, score and report check 1

Depends on: Task 2

Run `proof.py run --check fix_removed --round 1` in the background, then `fix_removed/figures.py --round 1`, then `proof.py read --check fix_removed --round 1 --live`, `proof.py score` and `proof.py report` for the same check and round. Write `results-1.md` (tracked, beside `results-3-4.md`, opening with `## In plain words`) with the verdict, the report text word for word, the case counts, the reader calls and cost, and the sha256 of each raw result file of check 1.

Acceptance criteria:
- Each of the 40 ids of `fix_removed/cases.json` `scored` has a row under `fix_removed-1` in `results/fix_removed.jsonl`.
- `proof.py report --check fix_removed --round 1` exits 0, which includes the fingerprint check at the end, and prints the freeze id; its output is in `results-1.md` word for word.
- The verdict is PASS or FAIL; if the frozen scorer says `incomplete`, `results-1.md` states that and its notes, nothing is edited to change it, and the coordinator is asked before any second round.
- `results-1.md` contains the sentence that "compared with itself" was not tested.
- The reply files of the whole experiment hold at most 40 calls and 10 US dollars.
