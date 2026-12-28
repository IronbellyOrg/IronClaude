review: 2 of 4

# Re-review of TASK-WF-part02Regen-20261227-135911

Earlier blockers: A1, A2, A3, B2 and B3 resolved; A4 open (finding F1). Full reviewer text: `reviewer.md`.

## Blocking findings

### F1 Blocking (Decision): Task 2, the "another checkout" rule still keeps a pushed `.dev` at another commit

The sentence "The nested-checkout rule ... no longer counts the `.dev` submodule as \"another checkout\" when its state is \"fetched and clean\" or its unsaved work was saved" leaves out the state "everything pushed, at another commit than recorded". The acceptance check that such a worktree is removed without force then fails. Fix: add that state to the sentence.

### F2 Blocking (Decision): Tasks 1 and 2, the removal fallback cannot work as limited

Git may refuse unforced removal while the worktree's private git folder holds a `modules` folder, even empty; deleting only `modules/.dev` leaves it. A clean `.dev` also has nothing to bundle, so "only after the bundle was verified" can never be met. Fix: in Task 1 add a case that deletes `modules/.dev`, then removes the parent `modules` folder only if it is empty, then removes the worktree unforced; in Task 2 allow exactly those two deletions, after the bundle was verified or when the state read shows nothing to save.

### F3 Blocking (Safety): Task 4, the leading-slash rule also covers the secret folders

`.gitignore:168-169` holds `secrets/` and `private/`, which match at any depth today. Rewritten with a slash they stop ignoring nested folders. Fix: only rules that start with `.dev/` today get the leading slash, all other rules are copied unchanged, and the check asserts that `issues/1/secrets/x` and `issues/1/private/x` are ignored.

## Medium findings

- M1: Task 4, the hook template needs a secrets baseline file and rewritten path exclusions for the private-key hook, and the test should also accept a clean file.
- M2: Task 2, `.dev` leaves the changed-file list only in the two clean states; include "unsaved work that was saved".
- M3: Task 2, for the other-branch, detached, reflog and stash cases the test should restore the bundle and find the commit.
- M4: Task 2, the wider bundle must get the same secret scan as today's bundle.
- M5: Task 6, `--shared-ref` takes one value; say which repository it applies to and how the other branch is chosen.
