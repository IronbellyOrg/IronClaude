---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-runCheckOne-20261228-093453
version: "1"
priority: Medium
created_date: "2026-12-28"
---

# Freeze and run check 1 (issue 1672, part 09)

Source: ./source.md
Goal: every one of the 40 scored cases of check 1 has a result under one freeze, the fingerprints still match at the end, and the check ends PASS or FAIL.

## Constraints

- Paths below without a prefix are under `.dev/eval-workspaces/exp-proof-checks/`.
- Do not edit `proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json`, `weaker_tests/`, `hook_replay/`, their rule files, any existing file in `frozen/`, or `fix_removed/cases.json`, `fix_removed/plants.json`, `fix_removed/plants.py`. Change no installed command, skill, agent or hook.
- Paid model calls are the reader calls of `proof.py read --check fix_removed --round 1 --live` only, inside the ceiling of `rules/shared.json` (40 calls or 10 US dollars over all reply files; part 06 used 22 calls and 4.46 dollars). No GLM and no Opus reader. If the runner says the ceiling would be passed, stop and ask the coordinator.
- One round only. A second round needs the coordinator's word. (M3) Without a second round, an `incomplete` round 1 is not the end: see Task 3. No merge of `origin/integration` between the freeze and the report.
- The copies run old test code of past fixes on this machine, as approved in part 08; it is not a sandbox.
- No secret value is printed, saved or committed. No GitHub issue is created. Only the coordinator publishes the branch.
- (M1) Build nothing until the coordinator has approved this plan's path and sha256.
- (M3) Known limit: the controls are not tried on the models before the freeze. One unclear control stops all reading, and the check then ends by the `incomplete` route of Task 3.

## Phase 1: Finish the runner for a scored run

## Task 1: Fill the gaps that keep check 1 from being frozen and scored

Write the tests in `tests/test_fix_removed.py` first and see them fail, then change the code. See `./source.md`, "What is missing for check 1".

In `fix_removed/check.py`: import `items` and set `items.MEANING["fix_removed"]` to "The behaviour the change claims to repair is not protected by its tests." (M1) Also replace `items._shown` on import, (F1) for check `fix_removed` only (other checks still get the frozen function); `items.py` is not edited. (F1) Take the code side (the diff of the fix files, `check.fix_files`, followed by the diff of the other changed `.md` files outside `tests/` and `.dev/`; (F4) with no such `.md` file that second `git diff` is not run, as an empty path list would show the whole diff) (M4) and the diff of `tests/` separately, redact each, and give each half of `SHOWN_MAX`; a half one side does not need goes to the other; end a cut part with `[cut here: the rest of this diff was too long to show]` (M5). The fix files, what is removed (M4), the flag's `where`, `location()` and `test_the_flag_location_covers_the_removed_files` stay unchanged. This supersedes item 2 of that `./source.md` list.

Add `fix_removed/figures.py`, run as `uv run python .dev/eval-workspaces/exp-proof-checks/fix_removed/figures.py --round 1`: it calls `common.verify`, reads `results/fix_removed.jsonl`, keeps only rows whose freeze is `fix_removed-<round>`, and writes `results/fix_removed.round<round>.figures.json` with `plants_caught` (control rows named `<case>:weakened` with state `ok`) and `median_added_seconds` (median of each scored case's last `ok` or `left_out` row). It exits with an error and writes nothing when a scored case of `fix_removed/cases.json` has no row under this freeze.

Add `fix_removed/controls.json` in the shape of `weaker_tests/controls.json`: at least 5 `real` and 5 `harmless` items, each showing a code change and its test change so the answer is obvious from the shown text alone (M3). Add `coverage` to `rules/fix_removed.json`. Update `fix_removed/PLAN.md` with the run order, the reading of `where`, and the limits: (M1) readers are shown at most 20,000 characters of diff, shared between the code side (M4) and `tests/`, so a cut part is not seen, and a missed plant or wrong control gives `incomplete` in round 1.

Acceptance criteria:
- A result line from another freeze is refused: with a scored case whose only row carries another freeze id, `figures.py` fails, names the count and writes no file. This test is written first and fails before the code exists.
- With made-up rows, `figures.py` counts only this freeze's weakened controls that are `ok`, takes the median over the last `ok` or `left_out` row per case, and ignores broken rows.
- (M1) For a made-up case whose code diff and test diff are each longer than 20,000 characters, the `shown` field built by `items.locations` holds text of both and stays within `SHOWN_MAX` apart from the cut marks, and each cut part ends in `[cut here: the rest of this diff was too long to show]` (M5); when one side is short, the other gets the rest; `weaker_tests` and `hook_replay` still get the frozen function's text. (F4) For a made-up case with no other changed `.md` file, the code side is the fix files' diff only.
- With a fake caller and made-up history, the reader items of check 1 build from a flagged row and `fix_removed/controls.json` (at least 5 of each kind), with no model call.
- The `coverage` text of `rules/fix_removed.json` says that four ways were planted (three empty body, three condition True, two swallowed, two skip mark) and that "compared with itself" was not tested.
- (F1) Before the freeze, the `figures.py` command above, run as written, fails with `no freeze file`, not an import error, and writes nothing.
- The whole experiment folder's tests pass and ruff is clean: `./artifacts/t1-test.md`.
- (M2) `make test`, `make lint` and `make verify-sync` pass: `./artifacts/t1-make.md`. Ask the coordinator before starting `make test` and wait for the word.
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

Run `proof.py run --check fix_removed --round 1` in the background, then `fix_removed/figures.py --round 1`, then `proof.py read --check fix_removed --round 1 --live`, `proof.py score` and `proof.py report` for the same check and round. Write `results-1.md` (tracked, beside `results-3-4.md`, opening with `## In plain words`) with the verdict, the report text word for word, the case counts, the reader calls and cost, and the sha256 of each raw result file of check 1. (M2) It also lists every left-out or broken case with its reason, and the sum of tokens in and out of the reader calls. (M5) Before the paid read, with `fix_removed/check.py` imported, count the flagged items whose `shown` text holds the cut mark of Task 1 (no model call), and state the number in `results-1.md`.

(B1) (F2) Before `proof.py read ... --live`, count the flags n: the flags of the `ok` scored rows of this freeze. With no flag the runner makes no call and no question is needed. With n of at least 1, stop and ask the coordinator before any paid reader call, giving n and what is left of 10 US dollars (10 minus the `usd` sum over `results/*.replies.jsonl`), (F5) the smallest number of calls needed (4 + 2 * ceil(n / 6)) and the calls left of 40 (40 minus the line count of those files); the paid read happens only after the coordinator's word. If the coordinator allows no reading, `read`, `score` and `report` are not run and `results-1.md` says FAIL (not shown): no reading allowed or affordable. (F1) It then also reports, from `results/fix_removed.round1.figures.json`, the weakened tests caught (against at least 10) and the median added seconds (against at most 300), and says real problems and false alarms were not measured.

Acceptance criteria:
- Each of the 40 ids of `fix_removed/cases.json` `scored` has a row under `fix_removed-1` in `results/fix_removed.jsonl`.
- `proof.py report --check fix_removed --round 1` exits 0, which includes the fingerprint check at the end, and prints the freeze id; its output is in `results-1.md` word for word.
- The verdict is PASS or FAIL. (M3) If round 1 gives `incomplete`, nothing is edited and the coordinator is asked for a second round; if it is refused or unaffordable, run `proof.py score --rerun` and `proof.py report --rerun` for the same check and round, which gives FAIL (not shown). `results-1.md` holds that report and says the coordinator confirmed (2026-12-28) this use when no second round ran.
- `results-1.md` contains the sentence that "compared with itself" was not tested.
- The reply files of the whole experiment hold at most 40 calls and 10 US dollars; (F2) a one-call overshoot of the 10 US dollars by the runner's own stop is accepted.
- (B1) (F2) `results-1.md` gives n and, when n is above 0, what was left of the 10 US dollars; the coordinator was then asked before any paid reader call, and a paid read ran only after the coordinator's word. If the coordinator allowed no reading, `results-1.md` says FAIL (not shown): no reading allowed or affordable, and the report text, the `proof.py report` bullet and the `incomplete` rule above do not apply. (F1) On that route it also gives, from `results/fix_removed.round1.figures.json`, the weakened tests caught (against at least 10) and the median added seconds (against at most 300), and says real problems and false alarms were not measured. (F3) On that route `common.verify("fix_removed", 1)` is also run at the end and `results-1.md` states its result.
