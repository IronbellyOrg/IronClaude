# Task 2 result

## Git behaviours the design uses (quoted from `./t1-git-behaviour.md`)

- "C02 Plain files written into an unfetched `.dev` appear in neither `git status --porcelain` nor `--ignored` nor `git clean -ndx`, and an unforced `git worktree remove` succeeds and deletes them." The script lists those files itself and saves them before removal.
- "C03 Unforced `git worktree remove` succeeds with the submodule unfetched and is refused ... once it is fetched."
- "C08 No candidate alone makes unforced removal work". So the script runs `git submodule deinit -f .dev`, then deletes only that worktree's `modules/.dev` and the emptied `modules` folder.
- "C09 `git clean -fdx` and `-ffdx` in the parent leave files inside a fetched submodule untouched." So paths under a `.dev` submodule are never handed to `git clean`.
- "C11 `git -C .dev rev-parse --show-toplevel` answers the `.dev` folder when fetched and the parent worktree when not."
- "C12 From the parent, `ls-files` and `grep` find nothing under `.dev/tasks`, `log` shows the old plain-folder commits, `add` fails (exit 128); inside `.dev` all four work." So the Decide results are read from inside `.dev`.
- "C14 A `.dev` at another commit than recorded, or holding an untracked file, shows as ` M .dev`".
- "C16 `deinit` (needs `-f` when `.dev` is at another commit, pushed or not), then deleting that worktree's `modules/.dev` and the empty `modules` folder, lets the unforced removal succeed."
- "C17 After `deinit`, commits, the reflog and stashes are all readable from `modules/.dev`." and, after naming each commit with `update-ref`, "the same bundle command brings back all six."
- "C19 After one worktree's `deinit` the other worktrees show `.dev` as not registered (`-`) ... `git submodule init .dev` registers it again." The script runs that in the main checkout.
- "C20 In a deinited `modules/.dev`, `diff-index --cached --quiet HEAD` exits 0 with a clean index and 1 with a staged change; a commit whose remote branch was deleted counts as unpushed only after `fetch --prune origin`; `git diff HEAD -- . :(exclude).dev` leaves `.dev` out." C20 was added by this task.
- "O1 `orca worktree rm` without force refuses a worktree with a fetched `.dev` (exit 1)." and "O3 It removes one whose checkout was dropped and whose `modules/.dev` folder and emptied `modules` folder were deleted (exit 0, `removed: true`). Orca's own version was not recorded." The Orca removal path does the same two steps first.
- "C21" (added by this task): after `git add .dev` in the parent, the unforced removal is refused (exit 128, "contains modified or untracked files") even with the checkout and `modules/.dev` gone; after `git restore --staged -- .dev` first, it succeeds. So the script unstages `.dev` before it drops anything; the staged commit id is discarded.

## Choices a reader should know

- `tests/worktree_cleanup/test_runner.py` forbids every deletion call. It now also allows exactly `shutil.rmtree(dev.module)` and `os.rmdir(modules)` inside `_drop_dev_checkout`, which the task text authorizes.
- The listing prints one `.dev: <repo>/<folder>: <state>` line per worktree under the table. The table columns are unchanged.
- Existing tests under `tests/worktree_cleanup/` pass (`./t2-test-3.md`).

## Kept rather than removed (fail closed)

- Files left out of a save (over the 200-file limit, `--skip`, gate logs) inside a `.dev` submodule keep the worktree: the committed-record check reads only this repository.
- Uncommitted deletions, conflicts, or different staged and unstaged versions inside `.dev`; nested submodules or linked worktrees in `modules/.dev`.
- Known, not handled: a decision ledger that is committed and clean inside `.dev` is not in the saved copy, so the ledger guard keeps that worktree.
