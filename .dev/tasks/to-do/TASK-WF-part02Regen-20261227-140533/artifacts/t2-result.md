# Task 2 result

## Git behaviours, quoted from `./t1-git-behaviour.md`

Every recorded observation line, copied whole by command, then three output excerpts.

```text
- C01 A new worktree (`git worktree add`) does not fetch the submodule: `.dev` is an empty folder and `git submodule status` shows `-`.
- C02 Plain files written into an unfetched `.dev` appear in neither `git status --porcelain` nor `--ignored` nor `git clean -ndx`, and an unforced `git worktree remove` succeeds and deletes them.
- C03 Unforced `git worktree remove` succeeds with the submodule unfetched and is refused (exit 128, "working trees containing submodules cannot be moved or removed") once it is fetched.
- C04 `git check-ignore` run from the parent on any path inside `.dev` exits 128 ("is in submodule"), fetched or not; run inside a fetched `.dev` it answers normally.
- C05 `git submodule update --init .dev` refuses (exit 1) when `.dev` holds any plain file, and leaves the files as they were.
- C06 `git show HEAD:.dev/<file>` fails in the parent (exit 128); the parent holds only one entry, mode 160000, for `.dev`.
- C07 Merging the submodule commit into a branch that changed a tracked `.dev` file conflicts (modify/delete and file/directory); the submodule side is moved to `.dev~integration`.
- C08 No candidate alone makes unforced removal work: after `deinit`, `deinit -f` or `rm -rf .dev` it is still refused. `deinit` also removes the `submodule..dev` entries from the shared configuration; `rm -rf` leaves them.
- C09 `git clean -fdx` and `-ffdx` in the parent leave files inside a fetched submodule untouched.
- C10 A checkout with modified or staged tracked `.dev` files refuses to take the commit that replaces `.dev` with a submodule, and keeps the change.
- C11 `git -C .dev rev-parse --show-toplevel` answers the `.dev` folder when fetched and the parent worktree when not.
- C12 From the parent, `ls-files` and `grep` find nothing under `.dev/tasks`, `log` shows the old plain-folder commits, `add` fails (exit 128); inside `.dev` all four work.
- C13 Staging exact paths inside `.dev` stages nothing in the parent; the parent shows only ` M .dev`.
- C14 A `.dev` at another commit than recorded, or holding an untracked file, shows as ` M .dev`; a staged pointer shows as `M  .dev`; `--ignore-submodules=all` hides it.
- C15 `git rev-parse <merge base>:.dev` gives the recorded commit and `git show <commit>:<file>` reads it inside `.dev`; a commit that checkout does not have fails `cat-file -e`.
- C16 `deinit` (needs `-f` when `.dev` is at another commit, pushed or not), then deleting that worktree's `modules/.dev` and the empty `modules` folder, lets the unforced removal succeed.
- C17 After `deinit`, commits, the reflog and stashes are all readable from `modules/.dev`. A bundle made there with `-c core.worktree=.` and `--all --reflog HEAD --not --remotes` brings back into a fresh clone the other-branch commit, the detached commit and the newest stash, and loses both commits that only the reflog reaches and the older stash. After `update-ref refs/probe-saved/<sha>` in `modules/.dev` for every commit listed by `rev-list --all --reflog --not --remotes`, the same bundle command brings back all six.
- C18 Without `deinit`: deleting `modules/.dev` and the emptied `modules` folder while the checkout stays breaks the worktree (exit 128); deleting the `.dev` folder too leaves ` D .dev` and removal is refused; emptying the folder, keeping it, and deleting `modules/.dev` and then the emptied `modules` folder makes removal succeed with the shared configuration untouched.
- C19 After one worktree's `deinit` the other worktrees show `.dev` as not registered (`-`), while their files and ` M .dev` status stay; `git submodule init .dev` registers it again.
- O1 `orca worktree rm` without force refuses a worktree with a fetched `.dev` (exit 1).
- O2 It also refuses one whose `.dev` checkout was only dropped with `deinit -f` (exit 1).
- O3 It removes one whose checkout was dropped and whose `modules/.dev` folder and emptied `modules` folder were deleted (exit 0, `removed: true`). Orca's own version was not recorded.
- C20 In a deinited `modules/.dev`, `diff-index --cached --quiet HEAD` exits 0 with a clean index and 1 with a staged change; a commit whose remote branch was deleted counts as unpushed only after `fetch --prune origin`; `git diff HEAD -- . :(exclude).dev` leaves `.dev` out.
- C21 After a `.dev` commit is pushed and staged with `git add .dev` in the parent, unforced removal is refused (exit 128) even with the checkout and `modules/.dev` gone; with `git restore --staged -- .dev` first it succeeds.
- C22 Inside a fetched `.dev`, `rev-parse --abbrev-ref origin/HEAD` prints `origin/integration` (the dev repository's default branch); `bundle create` and `bundle verify` work in a deinited `modules/.dev`.

$ (cd full && git -C .dev rev-parse --git-dir)
exit 0
<tmp>/main/.git/worktrees/full/modules/.dev
$ (cd main && git ls-tree HEAD .dev)
exit 0
160000 commit 941f7d09199dc475b9dec1d7dcab8c4ddd89e03b	.dev
ls wt/.dev: .git .gitignore decide tasks z.log
```

## What the script uses each case for

- C02, C03, C08, C16, C18, C19, C21, O1, O2, O3: the removal order (unstage, deinit, register again, delete `modules/.dev`, remove without force).
- C06, C11: telling whether `.dev` is a submodule and whether it is fetched.
- C09, C12, C14: listing and saving the files and Decide results from inside `.dev`, and dropping the `.dev` entry from the changed files.
- C17, C20, C22: reading, checking and bundling unpushed work from `modules/.dev`, and the default branch.

## Choices a reader should know

- `tests/worktree_cleanup/test_runner.py` forbids every deletion call. It now also allows exactly `shutil.rmtree(dev.module)` and `os.rmdir(modules)` inside `_drop_dev_checkout`, which the task text authorizes.
- A staged `.dev` change is unstaged before removal, so the staged commit id is discarded.
- The listing prints one `.dev: <repo>/<folder>: <state>` line per worktree under the table. The table columns are unchanged.
- Tests: `./t2-test-4.md`.

## Kept rather than removed (fail closed)

- Files left out of a save (over the 200-file limit, `--skip`, gate logs) inside a `.dev` submodule keep the worktree: the committed-record check reads only this repository.
- Uncommitted deletions, conflicts, or different staged and unstaged versions inside `.dev`; nested submodules or linked worktrees in `modules/.dev`.
- Known, not handled: a decision ledger that is committed and clean inside `.dev` is not in the saved copy, so the ledger guard keeps that worktree.
