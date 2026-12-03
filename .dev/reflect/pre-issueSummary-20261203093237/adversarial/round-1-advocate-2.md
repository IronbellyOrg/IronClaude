# Round 1, advocate 2 (qa card, variant 2)

## Position summary
Variant 1 is the stronger card overall: it found more real defects, and its code evidence is better. D1, D2, D3, D5 (partly), D6, D7 and D9 hold up. My card is right on QA-02 and partly right on QA-01, but QA-03, QA-04, QA-05 and QA-06 are overgraded. I concede those below.

## Steelman
- D1: the plan never removes the two "nothing to save" exits. archive_worktree returns early at scripts/worktree_cleanup.py:2304-2305, and remove_worktree step 1 runs only if `_has_dev_files` (:2495). A tracked-only edit gets no patch, and Task 8's fixture hides this by adding a `.superclaude` note. Right. This is the best finding on either card.
- D2: Runner decodes stdout with "replace" (:584) and strips only the GIT_EXTERNAL_DIFF env var (:562). The patch can therefore differ from the real edits. The Task 8 guard re-runs the same command, so its digest matches either way and cannot catch the loss. Right, and a stronger mechanism than QA-01.
- D3: the bundle goes to the evidence repo, but `first_secret` reads only named paths (:1971-1976). Task 5 scans patch lines, not the bundle. Right.
- D4: `.git-embedded` carries packed objects and a config that may hold credentials. Right, but conditional on Task 6 being in scope.
- D5: the source summary never mentions symlinks or nested repos. Rule 6 keeps any worktree with nested checkouts (:1767-1768) and the plan leaves rule 6 alone, so `retire` can never reach the nested-git save. Right. The consumer-unknown caveat is honest.
- D6: `parse_args` is called at :3185, outside any handler. Argparse exits 2, and nothing maps that to EXIT_USAGE 64 (:97). My grep found no error override. The plan's Task 3 acceptance cannot pass as written. Right.
- D7: the `rev-list` shape allows only `--count` (:238), so Task 4's `--not --remotes` read is refused until Task 5 adds it. Right (ordering).
- D8: the rules are pure over RuleInputs, so a pull-request lookup does not belong in `_rule2`. Right.
- D9: `folder_name(pr, ...)` dereferences `pr.author`, `pr.merged_at` and `pr.number` (:2100-2113). With `pr=None` it raises. Right.
- D10: a detached worktree has no branch, so `detached` has nothing to name. Plausible; I did not verify the line citations. Medium is fine.
- D11: same point as my QA-02. Right. See below on grade.
- D12: a rename keeps only the new path (:964-965, :982), so a restore limited to that list leaves the old path dirty. `git worktree remove` without force then refuses. Right, but it fails safe.
- D13: abandoned or oneoff passes rule 2 even when the branch's own pull request is open. This is a note; nothing is lost.

## Strengths (my card)
- QA-02: the code says "fails closed" (:1177-1189) and `_rule6` text says "everything is kept" (:1761). Task 2 replaces proof with a guess. A shell or dev server whose cmdline omits the path, but whose cwd is inside, would be ignored and its worktree removed. This is a safety hole, not a decision item. Variant 1 grades it Medium; I hold that Blocking is right.
- QA-01: a staged-only change leaves `git diff HEAD` empty when the working file equals HEAD. The restore then resets the index (Task 8) and drops that staged state unsaved. This is real but a corner case.

## Weaknesses of the other card
- D13 and D10 are noise. D9 and D12 are Medium and should not sit beside Blockers.
- D5 downgrades its own premise. It admits the GitHub issue body was not in the brief.
- It misses QA-01's staged-state loss and the QA-06 wording defect.
- It is overconfident that D2 is Blocking without a git test. Textconv with `--binary` is unverified (the card admits this).

## Concessions
- QA-06 is overgraded. Plan line 22 reads "No command ... may contain ... `rm`", which literally also covers `orca worktree rm`, and Task 8 keeps that command (plan line 140; code :2606). The argument `rm` is therefore forbidden by the wording and used by the plan. The repo's convention reads the program: test_removal.py:210 checks `argv[0]` and test_runner.py:589 checks the start of the list. So this is a wording defect, Medium, not a Blocking decision. A literal test would fail on the Orca path.
- QA-03 is overgraded and mislabeled "safety". The scan only reads link targets and never pushes them, so a hit refuses (fail-safe). The real defect is functional: a dangling link raises in `_sha256` or the scanner, which `archive_worktree` turns into "a file could not be read" (:2314). Medium.
- QA-01 is Medium-High, not Blocking: it is a corner case that loses only an intermediate index state.
- QA-04 is overgraded. The plan states the outside repo cannot be edited here and records a follow-up. This is a decision for the owner, Medium. Variant 1's silence is acceptable.
- QA-05 is Low: source.md:20 is a cheatsheet row, and Task 8 already adds an end-to-end test.

## Point table
| Point | Winner | Conf. | Evidence |
|---|---|---|---|
| C-001 | variant 2 (on grade) | 65% | :1756 "tolerated only while", :1177-1189 fail-closed |
| C-002 | both (D2 stronger) | 70% | :584, :562 vs staged-only case |
| C-003 | variant 1 | 80% | :1971-1976 reads no bundle |
| C-004 | variant 1 | 92% | :2304-2305, :2495 |
| C-005 | variant 1 | 88% | :3185, no error override |
| C-006 | variant 1 | 85% | :238 |
| C-007 | neither | 60% | plan says the outside repo is out of reach |
| C-008 | variant 2 (weak) | 55% | source.md:20 vs plan lines 79 and 142 |
| C-009 | variant 2 (as Medium) | 60% | plan lines 22 and 140 |
| C-010 | variant 1 | 80% | :2100-2113 |
| X-001 | variant 2 | 60% | fail-closed contract |
| X-002 | variant 1 | 70% | source.md:11 has no symlink item |
| X-003 | neither | 60% | plan states the repo cannot be changed |

## A-002
QUALIFY. Capture completeness (staged, renamed, lossless bytes) matters, but the Task 8 guard compares the same command twice and so cannot detect a lossy capture. Safety also needs the pushed copy read back and compared byte for byte (Task 7 acceptance, plan line 131), not only what `git diff --binary HEAD` printed.
