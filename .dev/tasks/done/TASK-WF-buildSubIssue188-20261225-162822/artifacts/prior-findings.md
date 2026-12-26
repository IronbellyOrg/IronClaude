review: 2 of 4

## Evidence block

Source: `/tmp/diff-1670-c1.txt`, the coordinator's `diff -w BASELINE CANDIDATE`. For long lines only the changed sentences are quoted.

BEFORE (baseline)

```
< slug: TASK-WF-buildSubIssue188-20261225-153931
< `eligible(census_rows: list[dict]) -> list[dict]` keeps a row only when all of these hold (specification section 5.5): source code changed (`src_code`); the accepted snapshot is a tree and the recorded files include tests; no halt and no ruling; the start and failed snapshots are trees; and the inputs that later parts need exist (`complete`, `review2`, `ac_block`). It reads nothing about how many attempts the task needed.
< - A test with fixture rows shows that `eligible` drops a row whose recorded files are tests only, a halted row, a ruled row, and a row whose start, failed or accepted snapshot is missing, and keeps a complete row.
< [Task 2 paragraph, where text was inserted] then `draw` with the seed `exp-subtract-first` (specification section 5.5). It prints one line with the number of eligible cases before the cap and after the cap
< - A test runs `prepare` through its function on a throwaway repository with too few cases and shows the non-zero exit and that no file was written.
< Each new file is written with `atomic_write` and then proven complete: it is loaded into a new empty repository under a temporary folder, the tree is read into the index and written back, and the id that comes back must equal the recorded id; on failure the file is removed and an error names it.
< - A test builds a throwaway repository under `tmp_path` with a normal file, an executable file, a file in a sub-folder and a file that its own ignore rules would skip (added by force), saves it, exports it and finds: the same tree id, the executable bit kept, the ignored file present, exactly one commit, no remote, and no `objects/info/alternates` file in the export.
< After the coordinator's reply this task checks the result and saves the checks. If the coordinator reports a failed run, the task stays open and the failure text is saved; no entry is written by hand.
```

AFTER (candidate)

```
> slug: TASK-WF-buildSubIssue188-20261225-162147
> `eligible(census_rows: list[dict]) -> list[dict]` keeps a row only when all of these hold (specification section 5.5): source code changed (`src_code`); the accepted snapshot is a tree and the recorded files include tests; no halt and no ruling; the start and failed snapshots are trees. It reads nothing about how many attempts the task needed. The census rows record `complete`, `review2` and `ac_block`, but these do not decide eligibility (finding M2).
> - A test with fixture rows shows that `eligible` drops a row whose recorded files are tests only, a halted row, a ruled row, and a row whose start, failed or accepted snapshot is missing, and keeps a complete row and a hand-made row without a second review (finding M2).
> So that no case without protected snapshots is drawn (finding M2), it reads the starting list before the draw (option `--snapshot-list`, default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`) and leaves out every eligible case whose `package` and `task` have no row there; it names each one in its output and records it with the reason in `frozen/cases.json` under `left_out`. The count before the cap includes these cases. When the list file is absent it stops with a clear error, a non-zero exit code and no file.
> - A test runs `prepare` through its function on a throwaway repository with too few cases, all on its list file (finding M2), and shows the non-zero exit and that no file was written.
> - Tests on a throwaway repository show that an eligible case missing from the list is named in the output, is not in the draw order and is in `left_out` with its reason, and that an absent list file gives a clear error, a non-zero exit and no file (finding M2).
> Each new file is written with `atomic_write` and then proven complete: it is loaded into a new empty repository under a temporary folder, and the whole tree is walked there (finding M1): a recursive listing of the recorded tree in that new repository, with sub-trees shown, then a presence and type check (`git cat-file --batch-check`) of the tree and of every listed object, submodule links skipped. A failed listing, a `missing` answer (even when the command exits 0) or a wrong type fails the proof. The ids come from this new listing, never from the one that built the pack. On failure the file is removed and an error names it.
> - A test builds a throwaway repository under `tmp_path` with a normal file, an executable file, a file in a sub-folder and a file that its own ignore rules would skip (added by force), plus a symbolic link and a submodule link entry (finding M1), saves it, exports it and finds: the same tree id, the executable bit kept, the ignored file present, exactly one commit, no remote, and no `objects/info/alternates` file in the export.
> - A test puts in the archive folder a pack of that tree that lacks one file object and shows that `save` refuses to keep it; it is seen to fail before the proof is written and passes after (finding M1).
> It also restores at least one of the real archives with `cases.export` into a temporary folder that is removed afterwards, and compares the tree id (finding M1).
> - `./artifacts/t7-save.log` shows at least one real archive restored with `cases.export` and the tree id of its commit equal to the recorded `tree` (finding M1).
```

## In plain words

Background: second review of the repaired plan for sub-issue 1886 (part 1 of the issue 1670 experiment: pick past tasks and save their file snapshots).
What each answer does: No answer needed. Both earlier blocking faults are fixed and no new blocking fault was found.
Risks: the plan now needs a list file that is not yet committed, and it checks that list by case name only, not by snapshot id.

## Prior blocking findings

**M1 (the check that an archive is complete could miss a missing file): resolved.**
- Candidate line 75 now lists the whole tree inside the new repository and checks every listed object. A `missing` answer fails even when the command exits 0, and the ids come from the new listing, not the one that built the pack.
- Line 83 adds a test with one file object removed that must fail first. Line 80 adds a symbolic link and a submodule link. Lines 129 and 134 add one real restore.
- From knowledge of git, not run here: a recursive listing reads only folder objects, so a missing file is still listed and then reported `missing`. The line 83 test settles it.

**M2 (the selection function added conditions the specification does not have): resolved.**
- Line 40 now has only the four conditions of specification lines 175-181. Line 46 tests that a case without a second review stays eligible.
- One effect remains. The starting list was built requiring a second review, a criteria block and a completion record (`enrichment/snapshot-list.py` line 11), so such a case is still not drawn. It is now counted before the cap, named and recorded (line 55). The specification expects a pinned list (line 432), and the first review's recommendation asked for this behaviour (`REPORT.md` line 141).

## Findings

No blocking finding.

**F1. Medium, origin=changed: the list check matches the case name only.**
- Candidate line 55 says "no case without protected snapshots is drawn", but compares only `package` and `task`, not the three snapshot ids.
- A listed case whose live ids differ from the listed ones would be drawn without a protecting ref. An example would be a row listed with accepted snapshot `none` (`snapshot-list.tsv` lines 21 and 26) that now has one. I did not check whether any such case exists today.
- This is the still-open part of the earlier Medium finding that the starting list is never compared with the drawn cases. Neither the specification nor the sub-issue orders an id comparison, so it does not block.

**F2. Medium, origin=changed: `prepare` now depends on a file that no step commits.**
- Candidate line 55 makes `.dev/issues/1670/worker-spec/snapshot-list.tsv` required. The session's git status showed `.dev/issues/1670/` as untracked, and no task adds it (Task 6, lines 116-123, covers only the specification folder).
- On a checkout of the merged change, `prepare` would stop with the absent-list error unless the file gets committed some other way. The acceptance checks in this checkout still pass.

**F3. Note, origin=changed: `left_out` is missing from the list of keys.**
- Line 55 requires `left_out` and then lists the file's keys without it. It also does not say whether the key is written as an empty list when nothing is left out. The test at line 64 still forces the key when something is left out.

## Follow-up candidates

- F1: compare the three snapshot ids with the list and report any difference.
- F2: commit the list with the change, or copy it into the experiment's `frozen/` folder.
- F3 (note): add `left_out` to the list of keys.

## What I covered

- All changed lines in the diff, read against the full candidate, specification sections 5.5 and 5.9, the sub-issue, the starting list, design sections 4 and 5, both census and list scripts and the reused helper functions.
- New tests against new text: the too-few-cases test and the left-out test can both pass as written (the second needs at least 14 listed eligible cases after the cap). Removing unlisted ids does not reorder the others, because `seeded` sorts by hash (`runner_env.py` lines 181-185). The Task 7 text and its criterion agree and do not break the ban on writing packs from this repository.
- Unchanged lines 27, 38, 57 and 105 do not contradict the changed lines.
- Not done: no command was run, so the file hashes, git behaviour and the 26 and 22 case counts are unverified. I did not open the baseline file itself. Earlier Medium findings and the note were not re-checked, except where the list check touches them.
- A copy of this report sent to `team-lead` was blocked by the session's launch guard, so this reply is the only hand-off.

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "leaves out every eligible case whose `package` and `task` have no row there", "refs": ["FR-1", "FR-2"], "claim": "A listed case whose live snapshot ids differ from the listed ones is drawn with no protecting ref, because only package and task are compared."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`", "refs": ["FR-2"], "claim": "prepare on a checkout of the merged change stops with the absent-list error, because no step commits the untracked list file."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The file holds the keys of the design (section 5): `seed`, `eligible_before_cap`, `eligible_after_cap`", "refs": [], "claim": "The list of keys omits left_out, so whether it is written when empty is left open."}
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
```
