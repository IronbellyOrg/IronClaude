# Observed git and pre-commit behaviour with a .dev submodule (Task 1)

Run: 2026-12-27, `uv run python scripts/dev_submodule_probe.py`, git version 2.47.3. Throwaway repositories with git's global and system configuration replaced.

## One line per case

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
- C17 After `deinit`, commits, the reflog and stashes are all readable from `modules/.dev`; a bundle made there with `-c core.worktree=.` restores the other-branch, detached and stash commits.
- C18 Without `deinit`: deleting `modules/.dev` and the emptied `modules` folder while the checkout stays breaks the worktree (exit 128); deleting the `.dev` folder too leaves ` D .dev` and removal is refused; emptying the folder, keeping it, and deleting `modules/.dev` and then the emptied `modules` folder makes removal succeed with the shared configuration untouched.
- C19 After one worktree's `deinit` the other worktrees show `.dev` as not registered (`-`), while their files and ` M .dev` status stay; `git submodule init .dev` registers it again.

## Large-file hook (quoted from part 01)

Source: `.dev/tasks/done/TASK-WF-part01Regen-20261226-235026/artifacts/t4-hook-run.md`

```
command: uvx --offline pre-commit run check-added-large-files   (pre-commit pre-commit 4.7.0)
[WARNING] top-level `default_stages` uses deprecated stage names (commit) which will be removed in a future version.  run: `pre-commit migrate-config` to automatically fix this.
check for added large files..............................................Failed
- hook id: check-added-large-files
- exit code: 1

.dev/tasks/done-archive/2026-W01.zip (1075 KB) exceeds 1000 KB.

hook exit=1
```

## `orca worktree rm` (run by the coordinator or a person)

Run by the coordinator on 2026-12-27 on the throwaway repository built with `--keep`; its message: "fetched exit 1 and deinited exit 1 (both: submodule repositories, Git refuses without force), cleared exit 0 (removed: true)".

- O1 `orca worktree rm` without force refuses a worktree with a fetched `.dev` (exit 1).
- O2 It also refuses one whose `.dev` checkout was only dropped with `deinit -f` (exit 1).
- O3 It removes one whose checkout was dropped and whose `modules/.dev` folder and emptied `modules` folder were deleted (exit 0, `removed: true`). Orca's own version was not recorded.

The saved output ends with the removal of the throwaway repository from Orca: a first `orca project setup-delete` failed (exit 1, asks for `--force`), and a second one with `--force` succeeded (exit 0).

```
$ orca repo add --path /tmp/r1442/impl/orca-fixture/main
id: 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
path: /tmp/r1442/impl/orca-fixture/main
displayName: main
badgeColor: #737373
addedAt: 1798404412382
kind: git
externalWorktreeVisibilityLegacy: false
gitUsername: 
hookSettings: {"mode":"auto","setupRunPolicy":"run-by-default","setupAgentStartupPolicy":"start-immediately","scripts":{"setup":"","archive":""}}
externalWorktreeVisibility: hide
exit=0
$ orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/fetched
Failed to delete worktree at /tmp/r1442/impl/orca-fixture/fetched. This checkout contains submodule repositories, and Git refuses to remove it without force (working trees containing submodules cannot be moved or removed). Force also deletes anything in those submodules that was never pushed: commits, local branches and stashes.
exit=1
$ orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/deinited
Failed to delete worktree at /tmp/r1442/impl/orca-fixture/deinited. This checkout contains submodule repositories, and Git refuses to remove it without force (working trees containing submodules cannot be moved or removed). Force also deletes anything in those submodules that was never pushed: commits, local branches and stashes.
exit=1
$ orca worktree rm --worktree path:/tmp/r1442/impl/orca-fixture/cleared
removed: true
exit=0
$ orca project setup-delete --setup 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
This project has saved details for 3 workspaces. Removing it detaches those terminals from Orca and deletes the saved workspace details. Re-run with --force to remove it anyway.
exit=1
$ orca project setup-delete --setup 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e --force
deleted: 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
projectId: repo:1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
project: main
setupId: 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
hostId: local
path: /tmp/r1442/impl/orca-fixture/main
state: ready
method: legacy-repo
repoId: 1ec6e8a0-8179-4f4d-bc93-9e8a96756b6e
exit=0
```

## Full output

```
git version 2.47.3
TMPDIR /tmp/dev-submodule-probe-p7xzy7yh

=== C01: new worktree: is the submodule fetched
ls wt/.dev: (empty)
$ (cd wt && git submodule status)
exit 0
-a29a4812dbeaa7e7e016fc6b7da993184a21f60a .dev
=== C01 done

=== C02: plain files in an unfetched .dev: status, clean, remove
$ (cd wt && git status --porcelain)
exit 0
$ (cd wt && git status --porcelain --ignored)
exit 0
$ (cd wt && git clean -ndx)
exit 0
$ (cd wt && git worktree remove <tmp>/wt)
exit 0
ls wt/.dev/tasks: does not exist
=== C02 done

=== C03: unforced worktree remove, unfetched and fetched
$ (cd main && git worktree remove <tmp>/empty)
exit 0
$ (cd full && git -C .dev rev-parse --git-dir)
exit 0
<tmp>/main/.git/worktrees/full/modules/.dev
$ (cd main && git worktree remove <tmp>/full)
exit 128
fatal: working trees containing submodules cannot be moved or removed
=== C03 done

=== C04: check-ignore on a path inside .dev
$ (cd fetched && git check-ignore -v .dev/y.log)
exit 128
fatal: Pathspec '.dev/y.log' is in submodule '.dev'
$ (cd fetched && git check-ignore -v .dev/tasks/a.md)
exit 128
fatal: Pathspec '.dev/tasks/a.md' is in submodule '.dev'
$ (cd unfetched && git check-ignore -v .dev/y.log)
exit 128
fatal: Pathspec '.dev/y.log' is in submodule '.dev'
$ (cd unfetched && git check-ignore -v .dev/tasks/a.md)
exit 128
fatal: Pathspec '.dev/tasks/a.md' is in submodule '.dev'
$ (cd fetched/.dev && git check-ignore -v y.log)
exit 0
.gitignore:1:*.log	y.log
=== C04 done

=== C05: submodule update when .dev already holds plain files
$ (cd newfile && git submodule update --init .dev)
exit 1
fatal: destination path '<tmp>/newfile/.dev' already exists and is not an empty directory.
fatal: clone of '<tmp>/dev.git' into submodule path '<tmp>/newfile/.dev' failed
Failed to clone '.dev'. Retry scheduled
fatal: destination path '<tmp>/newfile/.dev' already exists and is not an empty directory.
fatal: clone of '<tmp>/dev.git' into submodule path '<tmp>/newfile/.dev' failed
Failed to clone '.dev' a second time, aborting
ls newfile/.dev/tasks: new.md
$ (cd samename && git submodule update --init .dev)
exit 1
fatal: destination path '<tmp>/samename/.dev' already exists and is not an empty directory.
fatal: clone of '<tmp>/dev.git' into submodule path '<tmp>/samename/.dev' failed
Failed to clone '.dev'. Retry scheduled
fatal: destination path '<tmp>/samename/.dev' already exists and is not an empty directory.
fatal: clone of '<tmp>/dev.git' into submodule path '<tmp>/samename/.dev' failed
Failed to clone '.dev' a second time, aborting
ls samename/.dev/tasks: a.md
=== C05 done

=== C06: git show HEAD:.dev/<file> in the parent
$ (cd main && git show HEAD:.dev/tasks/a.md)
exit 128
fatal: path '.dev/tasks/a.md' exists on disk, but not in 'HEAD'
$ (cd main && git ls-tree HEAD .dev)
exit 0
160000 commit 622ca1718b9949794190d4337ff9db07e7daa43c	.dev
=== C06 done

=== C07: merge: plain-folder change against the submodule commit
$ (cd old && git merge --no-edit integration)
exit 1
CONFLICT (modify/delete): .dev/tasks/a.md deleted in integration and modified in HEAD.  Version HEAD of .dev/tasks/a.md left in tree.
CONFLICT (file/directory): directory in the way of .dev from integration; moving it to .dev~integration instead.
Automatic merge failed; fix conflicts and then commit the result.
$ (cd old && git status --porcelain)
exit 0
UD .dev/tasks/a.md
UA .dev~integration
A  .gitmodules
ls old/.dev: tasks
=== C07 done

=== C08: commands that drop one worktree's checkout, then remove
-- candidate: deinit
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.url <tmp>/dev.git
submodule..dev.active true
$ (cd deinit && git submodule deinit .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
$ (cd main && git config --get-regexp ^submodule)
exit 1
ls deinit/.dev: (empty)
ls main/.git/worktrees/deinit/modules/.dev: HEAD branches config description hooks index info logs objects packed-refs refs
$ (cd main && git worktree remove <tmp>/deinit)
exit 128
fatal: working trees containing submodules cannot be moved or removed
$ (cd keeper && git submodule status)
exit 0
-622ca1718b9949794190d4337ff9db07e7daa43c .dev
-- candidate: deinit-f
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.active true
submodule..dev.url <tmp>/dev.git
$ (cd deinit-f && git submodule deinit -f .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
$ (cd main && git config --get-regexp ^submodule)
exit 1
ls deinit-f/.dev: (empty)
ls main/.git/worktrees/deinit-f/modules/.dev: HEAD branches config description hooks index info logs objects packed-refs refs
$ (cd main && git worktree remove <tmp>/deinit-f)
exit 128
fatal: working trees containing submodules cannot be moved or removed
$ (cd keeper && git submodule status)
exit 0
-622ca1718b9949794190d4337ff9db07e7daa43c .dev
-- candidate: rm-folder
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.active true
submodule..dev.url <tmp>/dev.git
$ (cd rm-folder && rm -rf .dev)
exit 0
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.active true
submodule..dev.url <tmp>/dev.git
ls rm-folder/.dev: does not exist
ls main/.git/worktrees/rm-folder/modules/.dev: HEAD branches config description hooks index info logs objects packed-refs refs
$ (cd main && git worktree remove <tmp>/rm-folder)
exit 128
fatal: working trees containing submodules cannot be moved or removed
$ (cd keeper && git submodule status)
exit 0
 622ca1718b9949794190d4337ff9db07e7daa43c .dev (heads/integration)
=== C08 done

=== C09: git clean with files inside a fetched submodule
$ (cd wt && git clean -ndx)
exit 0
ls wt/.dev: .git .gitignore decide tasks z.log
ls wt/.dev/tasks: a.md new.md
$ (cd wt && git clean -fdx)
exit 0
ls wt/.dev: .git .gitignore decide tasks z.log
ls wt/.dev/tasks: a.md new.md
$ (cd wt && git clean -ffdx)
exit 0
ls wt/.dev: .git .gitignore decide tasks z.log
ls wt/.dev/tasks: a.md new.md
=== C09 done

=== C10: modified or staged .dev files take the submodule commit
$ (cd modified && git merge --ff-only integration)
exit 1
error: Your local changes to the following files would be overwritten by merge:
	.dev/tasks/a.md
Please commit your changes or stash them before you merge.
Aborting
Updating 1dcda7b..f11122f
$ (cd modified && git status --porcelain)
exit 0
 M .dev/tasks/a.md
$ (cd staged && git merge --ff-only integration)
exit 1
error: Your local changes to the following files would be overwritten by merge:
	.dev/tasks/a.md
Please commit your changes or stash them before you merge.
Aborting
Updating 1dcda7b..f11122f
$ (cd staged && git status --porcelain)
exit 0
M  .dev/tasks/a.md
=== C10 done

=== C11: rev-parse --show-toplevel inside .dev
$ (cd fetched && git -C .dev rev-parse --show-toplevel)
exit 0
<tmp>/fetched/.dev
$ (cd unfetched && git -C .dev rev-parse --show-toplevel)
exit 0
<tmp>/unfetched
=== C11 done

=== C12: ls-files, log, grep, add from the parent and from inside
$ (cd wt && git ls-files -- .dev/tasks)
exit 0
$ (cd wt && git log --oneline -- .dev/tasks)
exit 0
c6229a3 .dev becomes a submodule
6bb6363 plain .dev folder
$ (cd wt && git grep task a -- .dev/tasks)
exit 1
$ (cd wt && git add -- .dev/tasks)
exit 128
fatal: Pathspec '.dev/tasks' is in submodule '.dev'
$ (cd wt && git status --porcelain)
exit 0
 M .dev
$ (cd wt/.dev && git ls-files -- tasks)
exit 0
tasks/a.md
$ (cd wt/.dev && git log --oneline -- tasks)
exit 0
b0d5bd3 dev content
$ (cd wt/.dev && git grep task a -- tasks)
exit 0
tasks/a.md:task a
$ (cd wt/.dev && git add -- tasks)
exit 0
$ (cd wt/.dev && git status --porcelain)
exit 0
A  tasks/new.md
=== C12 done

=== C13: staging exact paths inside .dev only
$ (cd wt/.dev && git add -- tasks/new.md)
exit 0
$ (cd wt/.dev && git status --porcelain)
exit 0
A  tasks/new.md
$ (cd wt && git diff --cached --name-only)
exit 0
$ (cd wt && git status --porcelain)
exit 0
 M .dev
=== C13 done

=== C14: status for another commit, moved pointer, untracked
-- .dev at another commit than recorded, everything pushed
$ (cd elsewhere && git status --porcelain)
exit 0
 M .dev
$ (cd elsewhere && git submodule status)
exit 0
+5269ac27ad1b2cfefd6e428e7c1c10ed0272d3bc .dev (remotes/origin/other)
-- the moved pointer staged
$ (cd elsewhere && git status --porcelain)
exit 0
M  .dev
-- untracked file inside a fetched .dev
$ (cd untracked && git status --porcelain)
exit 0
 M .dev
$ (cd untracked && git status --porcelain --ignore-submodules=all)
exit 0
=== C14 done

=== C15: read the commit recorded at the merge base
$ (cd wt && git rev-parse 0229e41d8a4d8655b2ba4be6ff62d28a68c458dc:.dev)
exit 0
a53caf09fb578718e5b19e95580f2eb54dce11d9
$ (cd wt/.dev && git show a53caf09fb578718e5b19e95580f2eb54dce11d9:tasks/a.md)
exit 0
task a
-- a recorded commit this checkout has never fetched
$ (cd wt/.dev && git cat-file -e 0000000000000000000000000000000000000001)
exit 1
=== C15 done

=== C16: deinit, drop modules/.dev, remove, per state
-- state: clean
$ (cd clean && git submodule deinit .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
$ (cd main && git worktree remove <tmp>/clean)
exit 128
fatal: working trees containing submodules cannot be moved or removed
remove that worktree's modules/.dev only
$ rm -rf main/.git/worktrees/clean/modules/.dev
$ rmdir main/.git/worktrees/clean/modules
$ (cd main && git worktree remove <tmp>/clean)
exit 0
$ (cd keeper && git submodule status)
exit 0
-a53caf09fb578718e5b19e95580f2eb54dce11d9 .dev
-- state: pushed-elsewhere
$ (cd pushed-elsewhere && git submodule deinit .dev)
exit 128
error: the following file has local modifications:
    .dev
(use --cached to keep the file, or -f to force removal)
fatal: Submodule work tree '.dev' contains local modifications; use '-f' to discard them
$ (cd pushed-elsewhere && git submodule deinit -f .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
$ (cd main && git worktree remove <tmp>/pushed-elsewhere)
exit 128
fatal: working trees containing submodules cannot be moved or removed
remove that worktree's modules/.dev only
$ rm -rf main/.git/worktrees/pushed-elsewhere/modules/.dev
$ rmdir main/.git/worktrees/pushed-elsewhere/modules
$ (cd main && git worktree remove <tmp>/pushed-elsewhere)
exit 0
$ (cd keeper && git submodule status)
exit 0
-a53caf09fb578718e5b19e95580f2eb54dce11d9 .dev
-- state: unpushed
$ (cd unpushed && git submodule deinit .dev)
exit 128
error: the following file has local modifications:
    .dev
(use --cached to keep the file, or -f to force removal)
fatal: Submodule work tree '.dev' contains local modifications; use '-f' to discard them
$ (cd unpushed && git submodule deinit -f .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
$ (cd main && git worktree remove <tmp>/unpushed)
exit 128
fatal: working trees containing submodules cannot be moved or removed
remove that worktree's modules/.dev only
$ rm -rf main/.git/worktrees/unpushed/modules/.dev
$ rmdir main/.git/worktrees/unpushed/modules
$ (cd main && git worktree remove <tmp>/unpushed)
exit 0
$ (cd keeper && git submodule status)
exit 0
-a53caf09fb578718e5b19e95580f2eb54dce11d9 .dev
=== C16 done

=== C17: bundle unpushed work from modules/.dev after deinit
$ (cd wt && git submodule deinit -f .dev)
exit 0
Cleared directory '.dev'
Submodule '.dev' (<tmp>/dev.git) unregistered for path '.dev'
ls wt/.dev: (empty)
$ (cd . && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev log --all --oneline)
exit 0
1b6ac54 dev content
ffba40b only-on-side
e0f01df On (no branch): only-stash
55508ec only-detached
85b1dfc index on (no branch): 55508ec only-detached
$ (cd . && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev log -g --all --format=%h %gs %s)
exit 0
1b6ac54 clone: from <tmp>/dev.git dev content
ffba40b commit: only-on-side only-on-side
1b6ac54 branch: Created from HEAD dev content
1b6ac54 clone: from <tmp>/dev.git dev content
e0f01df On (no branch): only-stash On (no branch): only-stash
55508ec commit: only-detached only-detached
1b6ac54 checkout: moving from side to origin/integration dev content
ffba40b commit: only-on-side only-on-side
1b6ac54 checkout: moving from 1b6ac54f839a98795609e1068d2eb9f2ac094772 to side dev content
1b6ac54 checkout: moving from integration to 1b6ac54f839a98795609e1068d2eb9f2ac094772 dev content
1b6ac54 clone: from <tmp>/dev.git dev content
$ (cd . && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev stash list)
exit 0
stash@{0}: On (no branch): only-stash
-- the same reads with the gone work tree overridden
$ (cd main/.git/worktrees/wt/modules/.dev && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev -c core.worktree=. log --all --oneline)
exit 0
1b6ac54 dev content
ffba40b only-on-side
e0f01df On (no branch): only-stash
55508ec only-detached
85b1dfc index on (no branch): 55508ec only-detached
$ (cd main/.git/worktrees/wt/modules/.dev && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev -c core.worktree=. stash list)
exit 0
stash@{0}: On (no branch): only-stash
$ (cd main/.git/worktrees/wt/modules/.dev && git --git-dir=<tmp>/main/.git/worktrees/wt/modules/.dev -c core.worktree=. bundle create <tmp>/b.bundle --all --reflog HEAD --not --remotes)
exit 0
$ (cd . && git bundle list-heads <tmp>/b.bundle)
exit 0
ffba40bd86b405379da43bacd6c3350c094a53b4 refs/heads/side
e0f01dfa4014d490abaa4220eb2494e779cf41c0 refs/stash
55508ec907621f6da094ae09b055dedab521fb0b HEAD
$ (cd . && git clone -q dev.git restored)
exit 0
$ (cd restored && git fetch -q <tmp>/b.bundle refs/*:refs/saved/*)
exit 0
$ (cd restored && git log --all --format=%s)
exit 0
dev content
only-on-side
On (no branch): only-stash
only-detached
index on (no branch): 55508ec only-detached
=== C17 done

=== C18: drop modules/.dev without deinit, then remove
-- drop: gitdir-only
$ rm -rf main/.git/worktrees/gitdir-only/modules/.dev
$ rmdir main/.git/worktrees/gitdir-only/modules
$ (cd gitdir-only && git status --porcelain)
exit 128
fatal: not a git repository: .dev/../../main/.git/worktrees/gitdir-only/modules/.dev
$ (cd main && git worktree remove <tmp>/gitdir-only)
exit 128
fatal: not a git repository: .dev/../../main/.git/worktrees/gitdir-only/modules/.dev
fatal: failed to run 'git status' on '<tmp>/gitdir-only', code 128: Success
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.url <tmp>/dev.git
submodule..dev.active true
$ (cd keeper && git submodule status)
exit 0
 057bef7b130663db0cb2dadbb0e4fd127caea52a .dev (heads/integration)
-- drop: folder-and-gitdir
$ rm -rf folder-and-gitdir/.dev
$ rm -rf main/.git/worktrees/folder-and-gitdir/modules/.dev
$ rmdir main/.git/worktrees/folder-and-gitdir/modules
$ (cd folder-and-gitdir && git status --porcelain)
exit 0
 D .dev
$ (cd main && git worktree remove <tmp>/folder-and-gitdir)
exit 128
fatal: '<tmp>/folder-and-gitdir' contains modified or untracked files, use --force to delete it
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.url <tmp>/dev.git
submodule..dev.active true
$ (cd keeper && git submodule status)
exit 0
 057bef7b130663db0cb2dadbb0e4fd127caea52a .dev (heads/integration)
-- drop: emptied-folder-and-gitdir
$ rm -rf emptied-folder-and-gitdir/.dev
$ mkdir emptied-folder-and-gitdir/.dev
$ rm -rf main/.git/worktrees/emptied-folder-and-gitdir/modules/.dev
$ rmdir main/.git/worktrees/emptied-folder-and-gitdir/modules
$ (cd emptied-folder-and-gitdir && git status --porcelain)
exit 0
$ (cd main && git worktree remove <tmp>/emptied-folder-and-gitdir)
exit 0
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.url <tmp>/dev.git
submodule..dev.active true
$ (cd keeper && git submodule status)
exit 0
 057bef7b130663db0cb2dadbb0e4fd127caea52a .dev (heads/integration)
=== C18 done

=== C19: what one worktree's deinit does to the others
-- another worktree after that deinit
$ (cd keeper && git submodule status)
exit 0
-057bef7b130663db0cb2dadbb0e4fd127caea52a .dev
$ (cd keeper && git status --porcelain)
exit 0
 M .dev
$ (cd keeper && git -C .dev status --porcelain)
exit 0
?? tasks/k.md
-- registering again
$ (cd main && git submodule init .dev)
exit 0
Submodule '.dev' (<tmp>/dev.git) registered for path '.dev'
$ (cd main && git config --get-regexp ^submodule)
exit 0
submodule..dev.active true
submodule..dev.url <tmp>/dev.git
$ (cd keeper && git submodule status)
exit 0
 057bef7b130663db0cb2dadbb0e4fd127caea52a .dev (heads/integration)
=== C19 done
```
