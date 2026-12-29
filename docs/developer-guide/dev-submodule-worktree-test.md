# `.dev` as a submodule with Orca worktrees: scratch test (issue 1442)

Observed 2026-12-28 on a scratch copy of this repository.

## In plain words

Background: issue 1442 wants `.dev` in its own repository, mounted here as a submodule. This test checked what Orca worktrees and our tools see when it is.

What each answer does: keep the submodule, and the move is prepared as planned; pick another layout, and the last two phases of the plan are written again.

Risks: a worktree that fetches `.dev` takes about 0.6 GB more than today; a removal forced by hand loses unpushed commits inside `.dev`; two test files fail with the submodule mounted; a real removal by the cleanup script was not exercised.

## Result

The test passes on its stated conditions, with one limit on the sweep.

| Condition | Observed |
|---|---|
| Listing shows "holding files" for the second worktree, "unsaved work" for the third, neither for the first | yes (`not fetched, empty` for the first) |
| Plan gate saw the content inside `.dev` | yes: it refused the unreviewed plan in the second and third worktree and passed the first |
| Evidence guard saw it | yes: it refused the bulky log committed inside `.dev` |
| Sweep saw it | yes: its `.dev` read on the three worktrees, and a full `sweep run` on each of the three states, made again on plain clones (below) |

Is `.dev` present in a worktree made with `orca worktree create`? The folder is there and empty. `git submodule status` shows `-`: not fetched.

## Setup

- `/tmp/r1442-t7/t7scratch`: a clone of this checkout with the uncommitted work of the first six plan tasks, `.dev` mounted as a submodule, branch `integration`.
- `/tmp/r1442-t7/dev.git`: a local bare repository standing in for the `.dev` repository (57,281 tracked files, one old fixture package, the three templates).
- `/tmp/r1442-t7/origin.git`: a local bare origin, so the cleanup script keeps every scratch worktree as "not our repo". That is why a real removal was not exercised here. The removal path is covered by fixture tests in `tests/worktree_cleanup/test_removal.py`: `test_a_clean_dev_submodule_is_dropped_and_the_worktree_removed`, `test_a_pushed_dev_at_another_commit_is_removed`, `test_unsaved_dev_work_is_saved_before_the_removal`, `test_an_unfetched_dev_holding_files_is_removed_after_the_backup` and `test_the_orca_removal_path_drops_the_dev_checkout_too`.
- Nothing went to GitHub. `.gitmodules` of this repository did not change.

The coordinator ran every Orca command and the cleanup script:

```text
orca repo add --path /tmp/r1442-t7/t7scratch
orca worktree create --repo id:deb8c1dc-a03d-4054-9cb7-7d33f7d4ecd5 --name t7-asis --base-branch integration --no-parent --agent claude --prompt "Reply ready and stop. Run no command and write no file."
(the same for t7-holding and t7-unsaved; then orca terminal close --worktree path:<WT> --all)
```

All three were created with no warning under `/home/coder/workspaces/worktrees/t7scratch/`.

## The three states

| Worktree | What was done | `.dev` commit |
|---|---|---|
| `t7-asis` | nothing | not fetched (recorded `2fae9a4`) |
| `t7-holding` | a plan file written into `.dev` without fetching it | not fetched |
| `t7-unsaved` | `git submodule update --init .dev`, then an unpushed commit with a 1,500-line log, an untracked plan file and an ignored file | `42bf194`, one ahead of the recorded one |

## Cleanup script (what `/sc:worktrees` runs)

No `--apply`. Rows and `.dev` lines of the scratch repository only; rows of other repositories are left out.

```text
$ worktree_cleanup.py list
| t7scratch | t7scratch  | integration      | main checkout  kept |
| t7scratch | t7-asis    | coder/t7-asis    | kept: not our repo  |
| t7scratch | t7-holding | coder/t7-holding | kept: not our repo  |
| t7scratch | t7-unsaved | coder/t7-unsaved | kept: not our repo  |
.dev: t7scratch/t7scratch: unsaved work
.dev: t7scratch/t7-asis: not fetched, empty
.dev: t7scratch/t7-holding: holding files
.dev: t7scratch/t7-unsaved: unsaved work
exit=0

$ worktree_cleanup.py archive <each of the three>
error: cannot archive: not our repo
exit=64

$ worktree_cleanup.py retire <each of the three>
error: not removable: not our repo
exit=64
```

The table rows above are shortened to their last two columns. Nothing was saved or removed, and the stand-in evidence folder was not created. The main scratch copy reads "unsaved work" because the `dev-archive` run below left staged changes in its `.dev`.

## Plan gate, Evidence guard, sweep

```text
$ remediate.py gate --root <t7-asis> --base origin/integration
{"status": "ok", "packages": [], "refusals": []}                          exit 0
$ remediate.py gate --root <t7-holding> --base origin/integration
E-PLAN-CONTRACT: TASK-WF-t7Gate-20260101-000000: return-contract.yaml: missing   exit 1
$ remediate.py gate --root <t7-unsaved> --base origin/integration
E-PLAN-CONTRACT: TASK-WF-t7Gate-20260102-000000: return-contract.yaml: missing   exit 1

$ (cd <t7-unsaved>/.dev) superclaude evidence check --range origin/integration...HEAD --dev-root
EVIDENCE-E1: tasks/t7-bulky.log 1500 lines > 1000 lines; ...              exit 1

sweep .dev read (superclaude.cli.sweep.probes._dev_unsaved), as (blocked, unsaved paths):
t7-asis     (False, ())
t7-holding  (False, ('.dev/tasks/to-do/TASK-WF-t7Gate-20260101-000000/...md',))
t7-unsaved  (False, ('.dev/tasks/to-do/TASK-WF-t7Gate-20260102-000000/...md',))

$ superclaude sweep run --root /tmp/r1442-t7/t7scratch
exit 0; "worktrees": 1 (the main scratch copy only)
```

The sweep read lists unsaved files. It did not list the unpushed commit of `t7-unsaved`.

A sweep run started on the main scratch copy does not list the other worktrees. The full run and the Evidence guard were not run on each worktree before the worktrees were removed. They were run afterwards on three plain clones of `origin.git` (`/tmp/r1442-t7/clone-asis`, `clone-holding`, `clone-unsaved`) put into the same three states. These are clones, not Orca worktrees.

| Clone | `sweep run --root <clone>`: `dev_tasks_unsaved`, `removable` | Evidence guard from inside `.dev` (`--range origin/integration...HEAD --dev-root`) |
|---|---|---|
| as created | `false`, "could not determine" | exit 0. `.dev` is not fetched, so git answers for the parent clone and the guard judges none of `.dev` |
| holding files | `true`, "no": uncommitted changes | exit 0 for the same reason; `--files` on the small plain plan file also exit 0 |
| unsaved work | `true`, "no": uncommitted changes | exit 1: `tasks/t7-bulky.log 1500 lines > 1000 lines` |

So `--range` cannot see files in an unfetched `.dev`, because they are in no commit. `--files` reads them from disk and does judge them: a 1,500-line log written into the unfetched `.dev` of the holding clone was refused (exit 1).

## `dev-archive`, in the main scratch copy

| Command | Result |
|---|---|
| `plan .dev/tasks/done --list-out` | 1 item to pack (the old fixture), 211 not old enough; exit 0 |
| `clean` (dry run) | would delete 0 files, kept 2,138; exit 0 |
| `pack --write --remove-originals --stage` | wrote `2026-W01.zip`, removed 1 original, staged 3 paths in the `.dev` index, nothing in the main index; exit 0 |
| `restore .dev/tasks/done/TASK-WF-t7Fixture-20260101-000000 --write` | restored 1 file; exit 0 |

Only the fixture was old enough: every other item dates from the import into the new repository, which delays packing and clean-up.

## Tests with the submodule mounted

| File | Result |
|---|---|
| `tests/test_precommit_evidence_exclusions.py` | 62 passed |
| `tests/unit/test_shadow_results_rules.py` | 1 failed, 1 passed |
| `tests/dev_archive/test_ignore_rules.py` | 1 failed, 2 passed |

```text
FAILED tests/unit/test_shadow_results_rules.py::test_the_results_file_is_not_ignored
    assert (done.returncode, done.stdout) == (1, "")
    AssertionError: assert (128, '') == (1, '')
FAILED tests/dev_archive/test_ignore_rules.py::test_an_archive_is_not_ignored_and_any_other_zip_is
    AssertionError: git check-ignore failed on .dev/tasks/done-archive/2026-W01.zip
    assert 128 in (0, 1)
```

Both ask git from the main repository whether a path inside `.dev` is ignored; git refuses that for a submodule. The plan's next phase changes these tests.

## Disk, each measured alone

| What | Size |
|---|---|
| `.dev` checkout in one worktree | 1.4 GB (of which `tasks/` 707 MB) |
| its git data (`modules/.dev`) | 608 MB |
| the bare stand-in repository | 600 MB |

A worktree that fetches `.dev` takes about 2.0 GB for it. Every worktree already carries the 1.4 GB of files today, so fetching costs about 0.6 GB more than today, not 2 GB more. A worktree that does not fetch it takes nothing for `.dev`.

## Removing the scratch worktrees

Run by the coordinator after the report was written.

```text
$ orca worktree rm --worktree path:<t7-asis>      ok
$ orca worktree rm --worktree path:<t7-holding>   ok
$ orca worktree rm --worktree path:<t7-unsaved>
Failed to delete worktree ... Worktree has uncommitted or untracked changes, and it contains submodules.  M .dev
$ orca worktree rm --worktree path:<t7-unsaved> --force
A different checkout is now at <t7-unsaved>; Orca left it in place. Delete it again to remove it.
```

After the forced call the checkout was gone and only a `.codegraph` folder was left, which the coordinator removed. A removal forced by hand loses the unpushed commits inside that worktree's `.dev`.

## Found on the way

Registering the scratch repository in Orca made the coordinator's 5-minute `coordinator-ensure` cron add a fourth worktree, `Coordinator`, with a live coordinator session. The coordinator closed that session at once. Any repository added to Orca for a test gets one.

## Evidence

Raw output summaries: `t7-states.md`, `t7-checks.md`, `t7-stepC.md`, `t7-rerun.md` and `t7-coordinator-run.md` in the artifacts folder of the plan package `TASK-WF-part02Regen-20261227-140533` under `.dev/tasks/`.

## After the move (2026-12-29, this repository)

The coordinator repeated the worktree check on `integration` at `57f52e447` (pull request 2080 merged),
with a new worktree `issue-1442-check`, and then removed it. The commands and full output are in
`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t10-wtcheck.log`.

| Step | Observed |
|---|---|
| `orca worktree create` | `.dev` is there and empty; `git submodule status` shows `-1f581b6c…`: not fetched |
| `worktree_cleanup.py list` | `not fetched, empty` |
| `worktree_cleanup.py archive` | refused, exit 64: `cannot archive: no pull request` |
| `worktree_cleanup.py retire` | refused, exit 64: `not removable: no pull request` |
| `git submodule update --init .dev`, then `list` | exit 0; `fetched, clean` |
| `orca worktree rm` | refused, exit 1: the checkout contains submodules |
| `git -C .dev status --porcelain`, then `orca worktree rm --force` | status printed nothing; `removed: true` |

The check worktree had no pull request, so the cleanup script's own removal of a worktree with a
fetched `.dev` was not exercised on this repository. The fixture tests named under Setup cover it.
A forced removal by hand also deletes anything in `.dev` that was never pushed, so check that first.
