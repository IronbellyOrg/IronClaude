# Re-review of the regenerated plan (Wave 4 after the regenerate route)

Scope: the whole regenerated plan against the six blockers of the first review (M-01 to M-06) and any new defect. Two read-only reviewers (analyzer on the claude-gw-tier1a slot, qa on the claude-gw-tier2 slot). This was a focused two-reviewer pass, not a full tier 2 reflect run with calibration and adversarial merge; the first review of this run was the full tier 2 run (`.dev/reflect/pre-issueSummary-20261203093237/REPORT.md`).

Result: the six first-review blockers are resolved except one clause of M-06 (D3 below). The rewrite leaves 10 blocking findings (deduplicated across the two reviewers), 11 medium and 4 notes. The route rule gives `escalate` because a regenerate already ran, so no further edit is made in this run and the package is marked `review_verdict: FAIL`.

## Open blockers (id, tasks, grade, fix to carry into the next revision)

| Id | Tasks | Grade | Defect and fix |
|---|---|---|---|
| D1 (= R2-05) | 6, 8 | Blocking (safety) | The tracked-edit patches are pushed with no content scan when there are no local commits (the scan sits under "local-only commit count above zero"). Fix: scan the bytes of both patches with `SECRET_CONTENT_RES` every time, before they are written into the partial folder; add a test with a token in a tracked edit |
| D2 (= R2-06) | 7 | Blocking (safety) | The embedded repository's history is scanned with plain `git log -p`, which covers HEAD only, while `.git-embedded` carries every object (other branches, stash, reflog). Fix: scan `--all` plus the reflog and stash, run in the original nested folder, or refuse when unreachable objects exist; test a token on a non-current ref |
| D3 | 2 | Blocking (decision) | Task 2 does not say what happens when `cmdline` itself cannot be read; recording it as empty ignores the entry (fails open). Fix: an unreadable `cmdline` keeps the worktree; add a test |
| D4 | 3, 5, 8, 9 | Blocking (missing) | No task passes `reason` into the `archive` verb's call to `archive_worktree` (only `assess` and `retire` are wired), so `archive <w> --as x --apply` still fails with "no merged pull request"; no check runs `archive --as --apply` through `main`. Fix: wire `_one_worktree`'s archive branch in Task 8 and add the acceptance case |
| D5 (= R2-04) | 9 | Blocking (decision) | The check "the worktree and its branch are gone" for a worktree with a local-only commit cannot pass under `git branch -d` only (it refuses an unmerged branch). Fix: expect the branch kept as "not fully merged" while the bundle holds the commit |
| R2-01 | 6, 8 | Blocking (decision) | An empty patch (only local commits, or no staged change) fails `git apply --check` and so fails the save. Fix: an explicit empty-patch outcome (write no file, record `none`) with acceptance cases |
| R2-02 | 4, 9 | Blocking (decision) | Task 9 rolls back with `git apply --cached`, but Task 4's allowlist permits `--cached` only for the check form. Fix: add the exact `git apply --cached` and `--reverse --cached` write shapes |
| R2-03 (= D11) | 3, 5, 9 | Blocking (decision) | `git fetch --prune origin` runs inside `assess`, so the dry runs write refs and contradict "runs no write command". Fix: fetch only when `--apply` is given (or say the dry run reads the last fetched refs and prints that), and extend the Task 3 command-log check |
| R2-07 | 5, 8, 9 | Blocking (missing) | `archive --as --apply` is not made to refuse a running process inside the worktree (the archive branch refuses only rules below 6). Fix: apply rule 6's process check to the archive branch under a reason and add the test |
| R2-08 | 11 | Blocking (decision) | The handover script prints `archive <worktree> --as <label>` as the replacement, which is a dry run without `--apply`. Fix: print `archive <worktree> --as <label> --apply` |

## Medium and Note findings (follow-up candidates, not repaired)

Medium: D6 bundle bytes are not reproducible so a reused folder check can loop to `-r3` (compare heads and prerequisites); D7 patch and bundle parts collide with the archive part names and the rollback needs a joined file; D8 `git diff --name-only HEAD` misses staged-only paths (use the union with `--cached`); D9 the restore runs before `git clean`, so a failure there leaves the edits reverted with no rollback; D10 the worktree-folder rules for fetch, bundle verify and apply cannot be built because `Runner` knows only the evidence folder; D12 `--remotes` should be `--remotes=origin`; D13 `git log -p` prints nothing for binary files and merge commits; D14 Task 3 depends on Task 5 and Task 8 for its dry-run check; D15 `facts.origin.owner` changes the evidence folder layout; D16 commits reachable only through the reflog are lost; R2-09 Task 11 has no regression test.

Note: D17 a failed fetch exits 64 not 69; D18 Task 1 wording; D19 `saved_copy_cell` shows "none needed" for a patch-only run; D20 two M-20 notes not carried.
