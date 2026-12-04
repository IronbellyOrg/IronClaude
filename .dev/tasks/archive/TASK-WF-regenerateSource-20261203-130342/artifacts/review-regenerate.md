# Review of TASK-WF-regenerateSource-20261203-130342 (after the regenerate)

Verdict: FAIL. Two reviewers (opus slot and haiku slot), merged. All eight blockers of the previous package (NB1 to NB8) are fixed, and none of its high-impact or medium findings came back. Counts after merging: blocking 6, label_high 4, medium 12.

## Blocking findings

- B1 (Task 7, Safety): the added-line scan skips lines that start with `+++`. Inside a hunk, an added line whose own text starts with `++` shows as `+++...`, so a token on it reaches `tracked-changes.patch` unscanned. Fix: skip `+++ ` and `--- ` only in the file header before the first `@@`; scan every line that starts with `+` inside a hunk; test with an added line `++<token>`.
- B2 (Task 7, Safety): binary content is scanned by reading the working file, or index blob ids from a separate `git diff --raw` call, after the patch bytes were captured. A change between the two reads stores an unscanned binary in the patch (the same race as the bundle). Fix: take the new blob ids from the `index <old>..<new>` lines of the patch itself and compare them with the hash of the bytes scanned, or re-read both patches after all scans and refuse unless identical; test with a binary file changed between the reads.
- B3 (Task 5, Decision): a failed count or fetch is meant to exit 69, but `decide` marks a fact unread only when `after` is unknown (`scripts/worktree_cleanup.py` lines 1812 to 1817), and `assess` computes `after` for a branch with a merged pull request (lines 2868 to 2870). For `landed-pr<N>` the verb exits 64. Fix: give the failed-lookup reason a fixed prefix in `UNREAD_PREFIXES` (lines 1614 to 1625) and add an acceptance case with a merged pull request and a failed count that expects exit 69.
- R1 (Task 8, Decision): the plan lets `archive --as --apply` save while a process is inside the worktree when an Orca terminal is live; the source line "refuses a running process inside the worktree" has no such exception. The source itself carried both wordings (the older Revision 4 said "same test as rule 6"). Fix: the owner or the next source states one rule; the safe reading is to refuse a process inside whether or not a terminal is live.
- R2 (Task 5, Missing): no task bypasses the save-state gate of `assess` (`scripts/worktree_cleanup.py` lines 2876 to 2877) under a reason, though the source requires it; a worktree with only tracked edits or local commits keeps the old "save not needed" state. Fix: add the bypass to Task 5 and a test with no `.dev` file and only tracked edits.
- R3 (Task 10, Decision): the docs check says only `archive` writes without `--apply`; `prune` without `--apply` also writes its local reports (lines 3063 to 3065, 3087 to 3094). Fix: say plain `archive` writes to the evidence repository, `archive --as` does not, and `prune` without `--apply` writes only local reports.

## High-impact findings (not blocking)

- M1: `register_worktree` is called after `assess` runs, but the fetch and count shapes need it; call it in `_one_worktree` right after `resolve_selector`.
- M2: test origins cannot be both "ours" and fetchable; say how each test gets a working fetch (`use_local_bare_origin` for direct tests; canned `git fetch` plus remote-tracking refs for tests through `main`).
- M3: a failed `git clean` after the restore leaves the edits reverted; re-apply after any failure that follows the restore.
- The haiku review also labelled R1 high.

## Medium findings

M4 `git diff --raw` prints short ids (use `--full-index`). M5 the test named for "every allowlist shape" does not exist. M6 `test_facts.py` lines 669 to 676 expect `ok is False` for an own-user denial and must change. M7 `_PartWriter` part names are fixed (`ignored.tar.gz.part-NNN`) and need a name parameter. M8 `save_unshared_work` needs a read-and-scan step apart from the write step because reuse is decided before a partial folder exists. M9 `_folder_digests` must switch to `digest_of`. M10 a deleted binary path must not go to `first_secret`. M11 `_execute` captures all output before the cap check. M12 patch reads must override `color.ui` and `diff.noprefix`. M13 the `assess` fetch must run only after rule 1 and say how it authenticates.

## Route

`remediate.py route --blocking 6 --label-high 4 --medium 12 --regenerated-already` is `escalate`: a regenerate already ran in this run. The package is marked FAIL with the blockers above. The owner order was "if it still fails after this revise, stop and report the open blockers".
