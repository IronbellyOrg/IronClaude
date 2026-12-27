# Task 1: the command `check-sample`, tests first

Written by the worker session on 2026-12-27 (UTC). Paths are relative to the repository root unless they start with `./`, which means this task package.

## The two files before the first edit

Recorded at 01:33 UTC, before any edit of this task, with `sha256sum`:

| File | sha256 before Task 1 |
|---|---|
| `.dev/eval-workspaces/exp-claim-preflight/collect.py` | `82b078e462904077efa8e3041465b3a4d073d7f8c80399398cf3f8f664afc1b4` |
| `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` | `ac7412685a2f5e62f2402c6bba6afab3e51053fb8e58fd7008f077da798ce104` |

## The new tests failing before the change

The four new tests were added to `test_collect.py` first, and run while `collect.py` was still unchanged.

- Command: `uv run pytest .dev/eval-workspaces/exp-claim-preflight/test_collect.py -q -p no:cacheprovider -k check_sample`
- Result: exit code 1, last line `4 failed, 343 deselected in 64.20s (0:01:04)`.
- Why they failed: two with `AttributeError: module 'collect_under_test' has no attribute 'check_sample_of'`, two because the command line refused `check-sample` as an invalid choice.
- Saved summary of the run: `./artifacts/t1-test-1.md`.

## The whole file passing after the change

- Command: `uv run pytest .dev/eval-workspaces/exp-claim-preflight/test_collect.py -q -p no:cacheprovider`
- Result: exit code 0, last line `347 passed in 11.62s`. Before this task the file held 343 tests; the four new ones make 347.
- After that run the fixture `no_calls` (any start of an outside program fails the test) was added to the two command tests, and the whole file was run again: exit code 0, last line `347 passed in 11.20s`, saved as `./artifacts/t1-test-3.md`. This is the final state of the file.
- `git diff` of `test_collect.py` shows 80 added lines and no removed line, so no earlier test was removed or weakened.
- Saved summary of the first passing run: `./artifacts/t1-test-2.md`.
- Linter (`uv run ruff check .dev/eval-workspaces/exp-claim-preflight/`): `All checks passed!`, saved as `./artifacts/t1-lint-1.md`.

## What was added

In `collect.py`:

- the constant `CHECK_SAMPLE_CLAIMS = 30`, next to `MAX_WASTED_CASES`;
- the function `check_sample_of(cases, seed)`: the first 30 claims of the group "presumed good" in the order of `seeded_order(cases, seed)`, all of them when there are 30 or fewer;
- the function `check_sample(seed, out)`: reads `cases.jsonl` in the `--out` folder, prints `presumed-good claims to read as a check: <count>` and one issue number per line; it stops with an error when the folder holds no `cases.jsonl`, so that a run before round 1 cannot be read as "no claim to check";
- the command `check-sample` in `main`, with `--seed` (default `SEED`, 1673) and the folder options of `_folders`.

`seeded_order`, `draw` and every other command are unchanged.

In `test_collect.py`, at the end of the file:

| Test | What it shows |
|---|---|
| `test_check_sample_takes_the_first_30_presumed_good_claims_of_the_seeded_order` | every picked claim is of the group "presumed good"; at most 30; all when 30 or fewer; same relative order as `seeded_order(cases, 1673)` |
| `test_check_sample_ignores_the_line_order_and_follows_the_seed` | same result for another line order and for two calls with seed 1673; another result for seed 7 |
| `test_check_sample_command_prints_the_count_and_the_numbers` | the command through `main` prints the count line and the numbers; `cases.jsonl` is byte-for-byte unchanged and no other file appears |
| `test_check_sample_command_stops_when_there_is_no_cases_file` | the command stops with an error and prints no pick when there is no `cases.jsonl` |

The two command tests use the test file's fixture `no_calls`, which fails a test when any outside program is started through `subprocess.run`; so the command starts neither the GitHub program nor git.

## After Task 1

| File | sha256 after Task 1 |
|---|---|
| `.dev/eval-workspaces/exp-claim-preflight/collect.py` | `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb` |
| `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` | `18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7` |

## Not part of this task

- `uv run ruff format --check` reports that `collect.py` and `test_collect.py` would be reformatted. The same is true for both files as stored in the last commit, so this task did not reformat them.
