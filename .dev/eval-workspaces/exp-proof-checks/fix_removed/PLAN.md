# Check 1: remove the fix and rerun its tests

## What it does

A past fix is copied twice. In one copy every changed file outside tests, task records and Markdown goes back to its earlier version. The test files the fix added or changed run once with the fix and twice without it; only the added or edited test functions count, or every test of a file that is new or whose other code changed. A case is `proved` when such a test that passed with the fix fails in its own body in both runs without it, `inconclusive` when that cannot be told, and `not_proved` (one flag) when no test fails.

## Not a sandbox

Old test code from past fixes runs on this machine as this user. It can read and write the user's files and read the parent process's tokens under `/proc`. What it gets is narrower than the caller's environment: a short allow list, its own empty `HOME`, `TMPDIR` and `TMUX_TMPDIR` inside a temporary folder, and failing stand-ins for `claude`, `gh` and `orca` first on `PATH`. A test that calls those programs by full path reaches the real ones. The copies have no remote and borrow the source's history (`git clone --shared`); the source repository is only read.

## Readings

- A change is a landed pull request since the date in `rules/fix_removed.json`, up to the base commit of `rules/shared.json`, whose title starts with `fix` (capitals ignored) and which changes a test file and a `.py` or `.sh` file under `src/`.
- A test that fails or skips with the fix is ignored.
- A `TypeError` counts as a missing name only for an unexpected keyword argument.
- Screening runs a case with the fix only, so it says nothing about flags.

## Limits

- State at a fixed path outside `HOME` and `TMPDIR` can carry between runs.
- A test that needs a clean tree fails only without the fix.
- A test that starts Python with its own environment can import today's installed code.
- An inherited proving test is never labelled `text_only`.
- A cut part of a diff is not seen by any reader.
- The known items are not tried on the models before the freeze; one unclear item among the first two can stop all reading.
- A missed plant or a wrong control answer gives `incomplete` in round 1.
- The whole fix is removed at once, so a fix with three repairs and only one of them tested still counts as `proved`.
- Only a run's process group is stopped. A child that starts its own session, a tmux server included, can stay alive.

## The scored run (part 09)

- **Order:** `proof.py history`, `proof.py freeze` (committed on its own), `proof.py run` detached with a log, `fix_removed/figures.py`, then the reader calls, `score` and `report`. Before any paid reader call the coordinator is asked.
- **What a reader sees:** the diff of the fix files and of other changed `.md` files, then the diff of `tests/`, sharing 20,000 characters. The flag's location stays the fix files' common folder.
- **Times:** the log has one `@time <case> <run> <seconds>` line for each test run, with and without the fix, that finishes.

## Departure from the design: four ways of weakening, not five

The way "compared with itself" is dropped, so it is **not tested**. Ten real plants are spread over the other four: three empty body, three condition `True`, two swallowed, two skip mark, taken in the fixed reserve order. The pass line stays ten caught. The coordinator ruled it (not the owner), after the first control run had been seen and before any scored case ran.

- First control run: 20 of 21 right. The weakened case `5df8d8cbab` ("compared with itself") still came out `proved`. It was not really weakened: the rewrite kept the left side of each comparison, and `json.loads` there raises without the fix, so the test still failed on a later line. The answer was right for that test.
- First ruling: use that way only when no compared left side holds a call or an indexing. The second search walked all 64 reserve cases and found 8 plants, none of that way. No control ran.
- Second ruling: drop the way. Records of the earlier runs are in `results/` (not in git): `fix_removed.pilot.run1.jsonl` sha256 `6f0dfa7d3e16cf663acc00b3c1ec93412b89bdb683f1ac41c35f74010e1838c3`, `fix_removed.plants.run1.json` `b8abe67c7cbb76018036465589cf315fc30a83d33595b8af9a82f259b84d5029`, `fix_removed.plants.run2.json` `fba40073cc56c9cb081bdca694eb575433385be7343543633e9dddee2c1b6ba6`.

## Pilot (2026-12-28)

- **Controls:** 21 of 21 right: 10 weakened plants `not_proved`, the same 10 unchanged `proved`, the unrelated failure `not_proved`.
- **Seconds per case:** 57, 184, 53, 119, 137 (median 119, slowest 184; the rule allows a median of 300).
- **Screened out:** 0 of the 45 listed cases.
- **Flags that look false:** 0 of 0. The five pilot cases raised no flag (4 `proved`, 1 `inconclusive`: `1806249ab4`, where without the fix a test errs, misses a name, is absent or changes), so the pilot says nothing about false flags.
- **Folder tests:** 330 tests took 52 s on this run, under the design's 60 s; earlier runs took up to 105 s on this machine, over it.
- Raw results: `results/fix_removed.pilot.jsonl` sha256 `edcdc40f38c8ae9ad651a24e895f703e189bcc3ba6f05ce9bcd1b8544f217afe`.
