# Additions to the build that the plan text does not name

## In plain words

Background: the plan for sub-issue 1886 was approved as written. During the build a few small things were added without changing the plan text. This file lists them so that a reader of the plan knows why the code holds them.
What each answer does: No answer needed.
Risks: items 1 and 2 are tests only. Items 3 and 5 change what a command writes or prints (`prepare` always writes the key `left_out`; `save` prints a `not saved:` line and exits non-zero for an unknown `--case` id). Item 4 changes how `census` asks for object types, not its result. No other risk is known.

## The additions

1. Task 4, test of a lost archive. The coordinator's approval of the plan (message msg_aecd160a28a1, 2026-12-25) said: "The medium follow-up of the final review (no test that save drops an old entry whose archive is lost): add that one test in the build if it fits in Task 4 without changing the plan text, and record it as an addition in the artifacts folder". It fits: the last three lines of `test_save_command_writes_keeps_and_drops_entries` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` delete one archive of the reserve case, run `save` again and find the reserve's entry gone from `snapshots.json`.
2. Task 4, two extra checks in Task 3's tests. The Task 3 review noted (finding F1.1 in `./artifacts/retries/T3/notes.md`) that the tests did not check that a refused archive is removed. `test_damaged_archive_is_refused` and `test_archive_lacking_one_file_is_refused` now each end with `assert not pack.exists()`.
3. Task 2, key `left_out`. The same approval said: "The missing key left_out in the key list: write it as an empty list when nothing is left out and say so in the pull request text." `prepare` always writes `left_out`, as an empty list when nothing is left out.
4. Task 2, one call for all object types. `census` asks for the type of every snapshot id in one call (`kinds` in `cases.py`) instead of one call per id. The results are the same; the same function serves the archive proof of Task 3.
5. Task 4, an unknown `--case` id. `save --case <id>` with an id that is not in `cases.json` prints a `not saved:` line for it and exits non-zero, like a missing snapshot.
6. Task 5, `export` refuses a folder that is not empty. The Task 3 review noted (finding F1.2 in `./artifacts/retries/T3/notes.md`) that `export` would reset an existing repository if given one. It now raises before it touches such a folder; `test_save_and_export_round_trip` checks it.
7. Task 5, `inputs` also raises, naming the case, when the package has no plan file or the plan has no `## Task <n>:` section, instead of returning an empty task text.
8. Task 5, a read-only check on the real cases. `./artifacts/t5-real.log` shows `inputs` returning without error for all 22 cases of `frozen/cases.json`.
9. Task 4, a test from its first review. `test_save_command_keeps_an_entry_whose_snapshot_left_the_repository` checks that a case that cannot be saved again keeps its old entry while its archives are on disk (finding F1.1 in `./artifacts/retries/T4/review-1.md`).
