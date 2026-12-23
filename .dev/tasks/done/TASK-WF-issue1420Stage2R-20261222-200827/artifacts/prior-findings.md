review: 3 of 4

## In plain words

Background: This is the third review of the regenerated stage 2 plan for issue 1420. The plan splits the Python 3.10 CI test job into a planner job, parallel shard jobs and a gate job. This review checks only the lines the reviser changed against the baseline, plus the four blocking findings (F1 to F4) from the previous review.
What each answer does: No answer needed. With PASS, the workflow moves on to its separate Medium pass and final review.
Risks: Two Medium weaknesses and two Notes remain, listed under follow-up candidates. None of them blocks.

## Step 1: Evidence

Inputs read: CANDIDATE, BASELINE, PRIOR report, the merged card, `diff-w.txt` and `source.md`. The reviewer had no shell, so the sha256 values were not checked; the files were taken at the paths given. `diff-w.txt` shows changed lines 6, 123, 128, 191, 197 and 224.

**Line 6.** BEFORE `slug: TASK-WF-issue1420Stage2R-20261222-192102`, AFTER `slug: TASK-WF-issue1420Stage2R-20261222-200209`.

**Line 123.** BEFORE (changed part): `` `_cmd_check` loads the file and prints the notes. Add tests to `tests/ci_support/test_selection_check.py` using small synthetic record folders: ``. AFTER (changed part): `` `_cmd_check` loads the file and prints the notes. In `tests/ci_support/test_selection_check.py` change the helper `_compare` (line 546) to unpack `(problems, notes)` and return only the problems, so the six existing assertions on its result (lines 560, 567, 578, 587, 591, 603) stay unchanged; the new tests read the notes from `check_compare` directly (F1). Add tests to that file using small synthetic record folders: ``.

**Line 128.** BEFORE `` - `uv run pytest tests/ci_support/test_selection_check.py -q` passes, and the summary line is saved in `./artifacts/t7-test-summary.txt`. ``. AFTER `` - `uv run pytest tests/ci_support/test_selection_check.py -q` passes with the six existing `_compare` assertions unedited (F1), and the summary line is saved in `./artifacts/t7-test-summary.txt`. ``.

**Line 191 (changed part).** BEFORE `` Remove from that ranking the serial hook file, `tests/hooks/test_launch_level_guard.py` (strategies S-03 and S-04), every file under `tests/swarm/` (S-05), ``. AFTER `` Remove from that ranking the file `tests/hooks/test_launch_level_guard.py` (strategies S-03 and S-04; both manifests keep it, F2), every file under `tests/swarm/` (S-05), ``.

**Line 197.** BEFORE `- The manifests S-01 and S-02 each list the batch file plus eight remainder files, every listed file is in the inventory, no file appears in two manifests, and the serial hook file appears in none.` AFTER `` - The manifests S-01 and S-02 each list the batch file plus eight remainder files, every listed file is in the inventory, no S-01 or S-02 remainder file appears in any other manifest, `trials` reports no overlap of selected tests across all manifests, and the serial-only file `tests/cli/test_verify_sync_hooks.py` appears in no manifest (F2). ``.

**Line 224 (changed part).** Two sentences inserted between "S-03 to S-10 change the test code or the lane table named in the design." and "The run: `trials --verify` before each,": the old-to-new map sentence (F3) and the real-lanes sentence for S-05 and S-06 (F4).

Self-check with Grep: all 11 fragments matched the expected file (five BEFORE fragments only in the baseline in `archive/`, six AFTER fragments only in the candidate in `to-do/`). The roles were not swapped.

## Decisions on the prior blocking findings

- **F1: resolved.** `_compare` now unpacks the pair and returns the problems, which matches `tests/ci_support/test_selection_check.py:546` and the six assertions at 560, 567, 578, 587, 591, 603; Task 5's fixture lane without a group is compared as before.
- **F2: resolved.** Line 191 names the guard file by its path and says both manifests keep it; line 197 limits the file rule to the S-01 and S-02 remainder files, moves the all-manifest check to `trials` (selected tests and ancestors, `scripts/ci_selection.py:1093-1135`) and names the real serial-only file (`tests/ci_support/lanes.yaml:13-14`).
- **F3: resolved.** Line 224 now keeps the baseline manifest verified on the baseline commit, requires a reviewed old-to-new and removal map, runs and verifies the mapped manifest and records the map; this matches the rejection in `scripts/ci_selection.py:1159-1176`.
- **F4: resolved.** Line 224 says `.github/workflows/ci-trial.yml:67-80` runs only the manifest and requires S-05 and S-06 to exercise the real lane selection through `make ci-lane` or the lane workflow and to record source and destination lane sets (`design-spec.md:136-137`).

## New findings

None is blocking. Checked without defect: the line numbers of the F1 fix against the real assertions; the substituted fixture keeping the old comparison path working; manifests other than S-03 and S-04 listing node ids that could defeat the line 191 ranking rule; the inventory listing the serial file; `make ci-lane` producing a recording.

### Follow-up candidates (Medium and Note, non-blocking)

- **N1 (Medium, origin=changed, line 224).** The plan does not say where the mapped S-04 manifest is saved. `ci-trial.yml:71-74` accepts only `tests/ci_support/trials/S-[0-9][0-9].txt`, so the map must replace `S-04.txt` on the candidate branch; another path fails at dispatch (safely, but it costs a run).
- **N2 (Medium, origin=changed, line 224 against acceptance lines 229-232).** The new F3 and F4 requirements are in the task body only; the acceptance bullet at line 230 does not check the old-to-new map or the real-lane evidence, so a hand-over missing both would pass Task 13's acceptance.
- **N3 (Note, origin=changed, line 123).** "`check_compare` takes the entries as an argument" does not say whether the argument is optional; `_compare` calls it with four positional arguments (`test_selection_check.py:546`).
- **N4 (Note, origin=changed, lines 123, 128, 191, 197, 224).** The plan body now carries review labels "(F1)" to "(F4)"; in line 224 they sit inside instructions for a person-read hand-over file.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

What was not done: sha256 values not checked (no shell); unchanged hunks not reviewed beyond what the four prior findings depend on.

## Findings block

```findings-v1
{"id":"N1","severity":"MAJOR","blocking":false,"category":"other","anchor":"its candidate arm runs the mapped manifest, `trials --verify` is run on it","claim":"The plan does not say where the mapped S-04 manifest is saved, while ci-trial.yml lines 71-74 accept only tests/ci_support/trials/S-xx.txt, so a hand-over that stores the map elsewhere fails at dispatch.","origin":"changed"}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"other","anchor":"the sixth step separates writing and reviewing each candidate branch from dispatching it","claim":"Task 13's acceptance criteria do not check the new old-to-new map (F3) or the real-lane evidence for S-05 and S-06 (F4), so a hand-over missing both still passes acceptance.","origin":"changed"}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","anchor":"`check_compare` takes the entries as an argument and returns `(problems, notes)` like `check_summary`","claim":"The entries argument is not said to be optional, and _compare at test_selection_check.py:546 passes four positional arguments, so a required argument would make the six kept assertions raise TypeError unless _compare also passes it.","origin":"changed"}
{"id":"N4","severity":"MINOR","blocking":false,"category":"other","anchor":"the map is recorded with the results, because `trials --verify` rejects every listed id that no longer collects (F3)","claim":"Review labels F1 to F4 now sit inside task and hand-over instructions and may be copied into the person-read hand-over file without meaning.","origin":"changed"}
{"prior":"F1","status":"resolved"}
{"prior":"F2","status":"resolved"}
{"prior":"F3","status":"resolved"}
{"prior":"F4","status":"resolved"}
```
