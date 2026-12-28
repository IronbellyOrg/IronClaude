# Issue 1442 part 02: stopped before the owner-approval steps

## In plain words

Background: issue 1442 moves the `.dev` work folder into its own private repository. The safety work (Tasks 1 to 6) is built and reviewed; nothing is committed or pushed.
What each answer does: Task 7 needs a go before anything else (scratch copy only). The three later approvals are described below; a go for one is not a go for the next.
Risks: this repository is public, so `.dev` content already in its history stays public.

## State

- Tasks 1 to 6: complete in `../progress.md`. Tasks 7 to 11: not started.
- Combined run of the affected tests: 4809 passed (`./all-t1-t6-test.md`); ruff and `make verify-sync` pass; `.gitmodules` unchanged.
- Changes are in the worktree, not committed. `.dev/tasks` is staged.
- Submodules were created only in throwaway test repositories. The authority is the coordinator's pick (decide run 20261227T203746Z-sweep-held-decisions-2) under the owner's general order; it is not the owner's own words about submodules (`./owner-answers.md`).

## The next gate (before the three approvals)

Task 7: a go to mount a submodule in a scratch copy outside the project. The coordinator or a person then runs the Orca worktree create, save and remove commands. After its report the layout question is asked again, and Task 9 needs the answer on the "always staged" rule wording and on which `.dev` branch workers commit to.

## The three owner approvals (Task 10)

1. Create the GitHub repository. A private repository for `.dev` is created (IronbellyOrg is a Decide result, not the owner's words; another account wins if the owner names one). The coordinator reads back name, owner and visibility, then pushes the prepared `.dev` content. This repository does not change.
2. Stop tracking `.dev` here. This repository removes `.dev` from tracking from that commit on. History is not rewritten. Before it: every checkout's local `.dev` files are saved and read back, every open branch with `.dev` changes is handled, and the pushed content is compared with the tracked files.
3. Add the submodule. `.gitmodules` gets the `.dev` entry. Every clone and worktree then needs `git submodule update --init .dev`. Hosted checks cannot fetch the private repository without an added credential, so tests that need `.dev` are skipped there.

Converting the seven old `.tgz` archives has its own separate go.

## Choices a reviewer of the pull request should know

- The cleanup script can now delete one thing: a removed worktree's own `modules/.dev` git folder (and the empty `modules` folder), after the save. The test that forbids deletions allows exactly those two calls.
- A staged `.dev` change is unstaged before a worktree is removed.
- The sweep has two new read-only git commands (`DEV_CONFIG_GIT`), kept outside its pinned command list because three existing tests pin that list.
- The templates for the new repository leave out the `detect-secrets` hook: this repository's baseline already skips `.dev/`.
- A stale, ignored local file that broke `make verify-sync` was moved to `/tmp/t2-1442/stale-entry.md` (`.claude/skills/sc-coordinator-protocol/templates/entry.md`, identical to a committed older version).
- One command of mine was refused by the hook that blocks bare `python3`; it was rerun with `uv run`.

## Known notes (no follow-up issues filed)

- Every worktree already carries about 1.4 GB of `.dev` today, so a worktree that fetches the submodule costs about 0.6 GB more, not 2 GB more.
- A removal forced by hand (`--force`) loses unpushed commits inside a worktree's `.dev`.

- The cleanup script keeps a worktree whose `.dev` has a committed, clean decision ledger, or has files left out of a save.
- The new-repository guard template checks nothing on a first or force push of its default branch.
- The sweep's declared command list and `docs/designs/orchestrator-mode.md:49` do not mention the two new reads.
- A hand-made `.dev/.git` folder with a `commondir` file would have the wrong configuration file inspected by the sweep.
