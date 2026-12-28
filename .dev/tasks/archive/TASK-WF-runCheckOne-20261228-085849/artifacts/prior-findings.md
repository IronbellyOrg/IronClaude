review: 2 of 4

**Verdict: FAIL.** One problem still blocks. The plan now gives the right goal for what readers see, but it tells the implementer to follow a note in `source.md` that was never rewritten and still describes the old design.

## Step 1: changed lines

I had no shell, so I copied these from reading both files and checked them against the saved `artifacts/plan.diff`.

BEFORE (baseline)
```
< slug: TASK-WF-runCheckOne-20261228-083806
< Goal: every one of the 40 scored cases of check 1 has a result under one freeze, the fingerprints still match at the end, and the check ends PASS or FAIL (or the frozen scorer says why it is incomplete).
< - One round only. A second round needs the coordinator's word. No merge of `origin/integration` between the freeze and the report.
< In `fix_removed/check.py`: import `items` and set `items.MEANING["fix_removed"]` to "The behaviour the change claims to repair is not protected by its tests." Make the flag's `where` the single git path `:(exclude).dev` instead of the common folder of the fix files, so the frozen `items._shown` diff holds both code and tests; `location()` has one caller (the `classify` call in `detail`) and is removed.
< Add `fix_removed/controls.json` in the shape of `weaker_tests/controls.json`: at least 5 `real` and 5 `harmless` items, each showing a code change and its test change so the answer follows from the shown text. Add `coverage` to `rules/fix_removed.json`. Update `fix_removed/PLAN.md` with the run order, the new reading of `where`, and the limits: the frozen reader code cuts a diff at 20,000 characters, and a missed plant or wrong control gives `incomplete` in round 1.
< - For a `not_proved` case the diff of the flag's `where` holds the changed source file and the changed test file and no `.dev/` file; `test_the_flag_location_covers_the_removed_files` is updated to assert that removed fix files are in that diff.
< - The verdict is PASS or FAIL; if the frozen scorer says `incomplete`, `results-1.md` states that and its notes, nothing is edited to change it, and the coordinator is asked before any second round.
```

AFTER (candidate)
```
> slug: TASK-WF-runCheckOne-20261228-085443
> Goal: every one of the 40 scored cases of check 1 has a result under one freeze, the fingerprints still match at the end, and the check ends PASS or FAIL.
> - One round only. A second round needs the coordinator's word. (M3) Without a second round, an `incomplete` round 1 is not the end: see Task 3. No merge of `origin/integration` between the freeze and the report.
> In `fix_removed/check.py`: import `items` and set `items.MEANING["fix_removed"]` to "The behaviour the change claims to repair is not protected by its tests." (M1) Also replace `items._shown` on import for check `fix_removed`, as item 2 of that `./source.md` section says; `items.py` is not edited.
> Add `fix_removed/controls.json` in the shape of `weaker_tests/controls.json`: at least 5 `real` and 5 `harmless` items, each showing a code change and its test change so the answer follows from the shown text. Add `coverage` to `rules/fix_removed.json`. Update `fix_removed/PLAN.md` with the run order, the reading of `where`, and the limits: (M1) readers are shown at most 20,000 characters of diff, shared between the fix files and `tests/`, so a cut part is not seen, and a missed plant or wrong control gives `incomplete` in round 1.
> - (M1) For a made-up case whose code diff and test diff are each longer than 20,000 characters, the `shown` field built by `items.locations` holds text of both and stays within `SHOWN_MAX` apart from the cut marks; when one side is short, the other gets the rest; `weaker_tests` and `hook_replay` still get the frozen function's text.
> - (M2) `make test`, `make lint` and `make verify-sync` pass: `./artifacts/t1-make.md`. Ask the coordinator before starting `make test` and wait for the word.
> - The verdict is PASS or FAIL. (M3) If round 1 gives `incomplete`, nothing is edited and the coordinator is asked for a second round; if it is refused or unaffordable, run `proof.py score --rerun` and `proof.py report --rerun` for the same check and round, which gives FAIL (not shown). `results-1.md` holds that report and says the coordinator confirmed (2026-12-28) this use when no second round ran.
```

## The three earlier blocking problems

**M1 (readers may never see the tests): open.**

**The problem (blocking: required behaviour, two texts contradict each other).** Line 32 of the plan says to replace the function that builds the reader's text "as item 2 of that `./source.md` section says". You told me item 2 was rewritten, but the file on disk was not. Line 17 of `/home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runCheckOne-20261228-085443/source.md` still says:

- "Change the flag's `where` to the one git path `:(exclude).dev`"
- "a cut diff stays a stated limit"

It says nothing about replacing the function or sharing the 20,000 characters.

**What goes wrong.** An implementer who follows item 2 changes the flag path. That breaks the existing test `test_the_flag_location_covers_the_removed_files` (`tests/test_fix_removed.py` lines 210-218), which expects the common folder of the fixed files. The plan no longer says to update that test, so "folder tests pass" fails.

**Fix.** Rewrite item 2 to say:

- `check.py` replaces `items._shown` on import.
- For `fix_removed`, it shows the diff of the fixed files and the diff of `tests/`, sharing `SHOWN_MAX` (20,000 characters).
- A short side gives its unused share to the other.
- Other checks still use the original function.
- The flag path is unchanged.

**The design in the plan's own text works against the real code:**

- **It takes effect for `proof.py read`.** `proof.py` imports `fix_removed.check` before reading (lines 212-226). `items.locations` looks up `_shown` when it is called (`items.py` line 97), in the same loaded `items` module.
- **The acceptance test can be passed.** `items.locations` accepts a made-up repository, and `check.fix_files` already lists the code side.
- **Nothing in the run breaks.** `items.py` stays unedited, so no frozen file changes. `check.py` is itself included in the freeze. The other two checks keep their text as long as the replacement passes them to the original function.

**M2 (required repository checks missing): resolved.** Task 1 now requires `make test`, `make lint` and `make verify-sync`, with a saved record.

**M3 (check could end with no PASS or FAIL): resolved.** `--rerun` turns `incomplete` into FAIL (not shown) (`score.py` lines 83-84), and `proof.py` passes the flag through for both `score` and `report`. The wording matches the coordinator's confirmation.

## Follow-up notes

None new.

## Covered

I read the plan, the old plan, `source.md`, the earlier report, `proof.py`, `items.py`, `readers.py`, `common.py`, `score.py`, `fix_removed/check.py` and the relevant tests. I did not run tests, compute file hashes or run the quote self-check, since I had no shell.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "as item 2 of that `./source.md` section says", "refs": ["M1", "Task 1", "source.md item 2"], "claim": "origin=changed: source.md item 2 still orders the flag path change and keeps the plain cut, so following it builds the rejected design and fails the existing flag location test."}
{"prior": "M1", "status": "open"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
```

F1 is the same defect that keeps M1 open, not a second one.
