review: 3 of 4

# Re-review of TASK-WF-part02Regen-20261227-140227

Prior blockers F1, F2 and F3 are resolved. One new blocker. Full reviewer text: `reviewer.md`.

## Blocking findings

### G1 Blocking (Safety): Task 2, the removal fallback can delete unpushed `.dev` commits when `.dev` is no longer checked out

After a commit in `.dev` that was not pushed and a `git submodule deinit .dev`, the folder reads as "not fetched and empty", which counts as nothing to save, and the fallback deletes `modules/.dev`, which may hold the only copy of the commits. Fix: in Task 2, whenever `modules/.dev` exists the state read inspects that git folder directly for unpushed work, even when `.dev` is not checked out; unpushed work there is bundled and verified or the worktree is kept; an unreadable folder keeps the worktree. Add a test: commit in `.dev` without pushing, run `git submodule deinit`, then the worktree is kept or the bundle holds the commit.

## Medium findings

- M1: Task 4, the hook template needs a secrets baseline file and rewritten path exclusions for the private-key hook, and the test should also accept a clean file.
- M2: Task 2, `.dev` leaves the changed-file list only in the two clean states; include "unsaved work that was saved".
- M3: Task 2, for the other-branch, detached, reflog and stash cases the test should restore the bundle and find the commit.
- M4: Task 2, the wider bundle must get the same secret scan as today's bundle.
- M5: Task 6, `--shared-ref` takes one value; say which repository it applies to and how the other branch is chosen.
- G2: Task 1, also run the removal sequence for a `.dev` pushed but at another commit than recorded, and record whether `deinit` needs `-f`.
- G3: Task 2, the fallback should be allowed after everything the state read found was saved and verified, or when it found nothing.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"id": "G1", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "anchor": "only after the bundle was verified or when the state read shows nothing to save", "refs": ["Task 2"], "claim": "An unpushed .dev commit left in modules/.dev after a deinit reads as nothing to save and is deleted."}
```
