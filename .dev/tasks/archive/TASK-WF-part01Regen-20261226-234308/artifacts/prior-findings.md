review: 3 of 4

## Evidence block

### BEFORE (baseline)

```text
slug: TASK-WF-part01Regen-20261226-225414

[line 24, only an added sentence follows this one] It is never a comparison with a clean checkout.

`.dev/tasks/` is always staged (`git add .dev/tasks`): this package and its `./artifacts/` included.

applies to `*.tsv` under `.dev/` by line 62); a week that would pass it continues in `<week>-2.index.tsv`.

[line 49, only an added passage follows this sentence] In every other case the item is skipped with the reason "already indexed with other content".

The module also holds a constant `EXTRA_KEEP`, a list of item paths with the file and line that needs each, for paths that a test builds from pieces; it starts empty and is filled only by Task 6 and Task 10 when their before-and-after test runs show a need.

The Evidence guard's classifier accepts an archive and a per-week index of fewer than 1,000 lines in the archive folder.

bring the item back with `superclaude dev-archive restore <item> --write`, add its path with the test's file and line to `EXTRA_KEEP`

and the packed items are no longer in the working tree.

shows a lower tracked file count and fewer bytes on disk after than before, with the commands, the after values taken after staging.

shows no file as newly added other than the parts, the index files and files of this package.

and every tracked file under a folder named `frozen`, anywhere under `.dev/`.

both hold when the archive is not committed.

using the commit of its summary row, add a line under its summary row that says the file was restored
```

### AFTER (candidate)

```text
slug: TASK-WF-part01Regen-20261226-233406

The output itself is saved in the spool folder too, and a check for newly added files compares the output at the end with that saved output (N6).

`.dev/tasks/` is always staged: this package and its `./artifacts/` are staged with this package's folder path, and what a real run changes elsewhere under `.dev/tasks/` is staged by exact path under the Exact-staging rule, which also holds for a file put back (N2).

and at or under 200,000 bytes (`BYTE_LIMIT`, line 18) (N4); a week that would pass either continues in `<week>-2.index.tsv`.

An item with no index row that has members under its path in a `.zip` part of the archive folder (a run stopped between naming the part and writing its rows) is not packed again: when those members are exactly its files and read back equal to the originals, the missing row is appended for that part and read back, and the item counts as already packed; otherwise it is skipped with the reason "in a part without an index row" (N5).

The module also holds a constant `EXTRA_KEEP`, a list of paths or wildcard patterns, each with the file and line that needs it, for paths built from pieces and folders scanned by wildcard; an item is kept when an entry matches the item or a path inside it.

This task fills it, before any dry run, from every line of those same files that writes `.dev` as a separate quoted piece, following the value to the paths it reads and the folders it scans in this repository (paths under a temporary folder do not count); Task 6 and Task 10 add what their before-and-after test runs still show is missing (N1).

A test whose index rows would pass 200,000 bytes before 1,000 lines shows the next rows in `<week>-2.index.tsv` (N4).

A test stops the run after a part has its final name and before its rows are appended; the rerun writes no second part, appends the missing rows and, when removal is asked, removes the originals (N5).

A wildcard pattern in `EXTRA_KEEP` keeps the items it matches, and a test over the real `EXTRA_KEEP` shows kept every folder of `RECORDED_SHADOW_RUNS` (built from pieces, `tests/review/test_review_manifest.py:175-176`) and the `pre-*` records that `scripts/reflect_verdict_replay.py:92` scans (N1).

The Evidence guard's classifier accepts an archive and a per-week index of fewer than 1,000 lines and at most 200,000 bytes (N4) in the archive folder.

Before any packing, record the baseline of the Constraints (N6).

cancel its staged deletions with `git restore --staged -- <the restored paths>` (N2)

and the packed items are no longer in the working tree, except an item brought back for a failing test (N2).

The after count is lower when the run removed more tracked files than were added, and the after bytes are lower when the bytes removed are more than the bytes added under `.dev`; otherwise the file says why that comparison does not hold (N7).

compared with the output saved at the start of this task (N6).

Every item brought back for a failing test is in the working tree, and `git diff --cached --name-status -- <its folder>` shows no deletion (N2).

and every member of a `.zip` part or `.tgz` file in `.dev/tasks/done-archive/` whose member path is one of these, read as bytes whether or not it is text (N3).

A file named by bare file name only in a frozen record that is a member of a `.zip` part, or of a `.tgz` file, is kept with the frozen-record reason (N3).

Before any delete, record the baseline of the Constraints (N6).

cancel its staged deletion with `git restore --staged -- <path>` (N2)

Every file brought back for a failing test is in the working tree, and `git diff --cached --name-status -- <its path>` shows no deletion (N2).
```

Self-check: Grep found each quoted AFTER sentence or passage in the candidate and each quoted BEFORE one in the baseline. The roles are not swapped.

## Prior blocking findings

- **N1 (the keep list misses folders that tests and scripts read): resolved.** The list now takes "paths or wildcard patterns", is filled "before any dry run", and a new test covers both named cases. The new fill rule keeps too much, which is F1.
- **N2 (a put-back file stays staged as deleted): resolved.** Both real runs now say `git restore --staged`, both have a "shows no deletion" check, the working-tree check excepts put-back items, and the staging rule for `.dev/tasks/` now matches the exact-path rule.
- **N3 (a log named only by a record inside an archive can be deleted): resolved.** Frozen records now include "every member of a `.zip` part or `.tgz` file" with a matching path, read as bytes, and the archive test covers a bare file name in both archive types.
- **N4 (the weekly index ignores the size limit): resolved.** The index now stays "at or under 200,000 bytes", which matches the commit check (`vcs_evidence.py:193`). The new test and the classifier line agree with it.
- **N5 (a stopped run can pack items twice): resolved.** Such an item "is not packed again" and its missing row is appended. The new recovery path has a staging hole, which is F2.
- **N6 (no usable starting state for "nothing newly added"): resolved.** The status output itself is now saved, and both real-run tasks record it before their first run. The unchanged check in the clean-up task (line 265) now has that output to compare with.
- **N7 (the lower-count check fails on a very small run): resolved.** A run that adds more than it removes now passes with a stated reason. The requirement in `source.md:75` still binds whenever more is removed than added. The weakness left is F3.

## New findings

**Blocking (Decision): F1, the new keep rule keeps every finished package, so the first packing run packs nothing.** origin=changed, line 53.

- The rule says to follow every `.dev` value in the tests "to the paths it reads and the folders it scans in this repository".
- `tests/audit/test_invariant_preservation_NFR_6_through_10.py:105` sets `REPO_ROOT / ".dev" / "tasks"`. Lines 279-288 and 446-455 then scan every `TASK-*` folder under `.dev/tasks/to-do` and `.dev/tasks/done` and list its subfolders.
- An implementer who follows the text as written adds an entry such as `.dev/tasks/done/TASK-*`, the same way line 71 requires for the `pre-*` scan. "An item is kept when an entry matches the item or a path inside it", so every finished package is kept.
- This is wrong because `.dev/tasks/done` is the first packing target (`source.md:50`) and the run must lower the file count and bytes (`source.md:75`).
- Every check still passes, because line 169 allows "When nothing was packed, the file says so".
- The test only needs the five expected subfolder names to appear somewhere (lines 294 and 458), not every package.
- Affected steps: Task 1, the Task 5 dry run and the Task 6 run.
- Correction: say that a scan which needs only some matching folder keeps only enough folders to satisfy it. Add a check that the real keep list leaves finished packages packable.

**Blocking (Safety): F2, recovering a stopped run stages the deletions but not the archive that holds the files.** origin=changed, lines 49 and 84.

- A run stops after a part has its final name and before its rows are written. That part is an untracked file, and nothing has been staged.
- The rerun appends the rows, removes the originals and stages with `--stage`. Line 84 stages only the paths "the run removed and wrote" and says "Untracked files that the run did not write are never staged".
- The earlier run wrote the part, so an implementer following the text stages the deletions and the index without the part.
- A commit then drops the files and records an index that points to a missing archive. The only copy of the archive is an untracked file in this worktree. The originals remain recoverable from git history.
- The Task 6 checks do not catch it: an untracked part is not "newly added", and the read checks read from disk.
- The older path for an item that already has a row has the same hole. The changed line is the new recovery sentence on line 49.
- Affected steps: the Task 2 staging function and the Task 6 run.
- Correction: also stage the part and index named by the row of every item whose originals this run removes, and have the stopped-run test on line 66 check that the part is staged.

**Medium: F3, the reworded lower-count check can no longer fail.** origin=changed, line 169.

- "Lower when the run removed more than were added" is true by arithmetic. A run that did not shrink anything passes with a sentence of explanation, although `source.md:75` requires lower values.
- Correction: require lower values outright when three or more items were packed, and allow the explanation only below that.

**Note: F4, the staging exception is not named in the exact-staging rule.** origin=changed, line 32.

- The package folder is staged "with this package's folder path", while line 23 says "No folder is staged as a whole". Line 23 is about what a real run removed or wrote, so nothing changes in practice. Naming the exception there would remove the doubt.

## Follow-up candidates

- F3 (Medium): the lower-count check cannot fail (line 169).
- F4 (Note): the staging exception is not named in the exact-staging rule (lines 23 and 32).

## Coverage

**Covered:**
- The supplied diff, the whole candidate, the prior report, `source.md` and the revision log.
- The baseline sentences, checked by search.
- `tests/review/test_review_manifest.py` lines 140-209.
- `scripts/reflect_verdict_replay.py` lines 70-119, and the folder scans in the other reflect scripts.
- `vcs_evidence.py` lines 10-209.
- The NFR audit test lines 260-489.
- The lines in tests and scripts that write `.dev` as a separate quoted piece.

**Not checked:**
- Nothing was run.
- The baseline was not read in full.
- No archive was opened.
- I did not check whether the launch guard refuses `git restore --staged`.
- I did not settle whether the `.dev` handling in `scripts/worktree_cleanup.py` also counts as a scan under the new fill rule. If it does, F1 reaches further than finished packages.
- Earlier Medium findings were not rechecked.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "following the value to the paths it reads and the folders it scans in this repository", "anchor2": "an item is kept when an entry matches the item or a path inside it", "refs": ["P01-10"], "claim": "The NFR audit test scans every TASK folder under .dev/tasks/done, so the new fill rule keeps every finished package and the first packing run packs nothing while every check still passes."}
{"id": "F2", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "anchor": "the missing row is appended for that part and read back, and the item counts as already packed", "anchor2": "Untracked files that the run did not write are never staged.", "refs": ["P01-02"], "claim": "A rerun after a stopped run stages the removed originals and the index but not the part written by the earlier run, so a commit drops the files without their archive."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The after count is lower when the run removed more tracked files than were added", "refs": ["P01-10"], "claim": "The reworded check is true by arithmetic, so a run that shrinks nothing passes with an explanation although the source requires lower values."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "this package and its `./artifacts/` are staged with this package's folder path", "refs": [], "claim": "The exact-staging rule says no folder is staged as a whole and does not name the package-folder exception."}
{"prior": "N1", "status": "resolved"}
{"prior": "N2", "status": "resolved"}
{"prior": "N3", "status": "resolved"}
{"prior": "N4", "status": "resolved"}
{"prior": "N5", "status": "resolved"}
{"prior": "N6", "status": "resolved"}
{"prior": "N7", "status": "resolved"}
```

