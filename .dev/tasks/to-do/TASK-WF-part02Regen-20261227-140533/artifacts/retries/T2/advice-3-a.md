model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready

The review finding holds. In the live file, `/home/coder/workspaces/worktrees/IronClaude/issue-1442/scripts/worktree_cleanup.py:1913` drops the `.dev` entry whether the change is staged or not.

In the table, `R` is `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md` and `X` is `extras-2.md` in the same folder.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | met: keep (R:4) | Re-apply the failed diff as it is. |
| T2.AC2 | met: keep (R:5) | Re-apply as it is. |
| T2.AC3 | A staged `.dev` change was treated like an unstaged one. The script deleted the `.dev` checkout and its git folder, then git refused to remove the worktree (R:6, R:12). | When a `.dev` change is staged in this repository, keep the worktree with a `.dev` reason before anything is deleted, and add a test. |
| T2.AC4 | met: keep (R:7) | Re-apply as it is. |
| T2.AC5 | met: keep (R:8) | Re-apply as it is. |
| T2.AC6 | met: keep (R:9) | Re-apply as it is. |
| T2.AC7 | met: keep (R:10, X:8) | Re-apply, then re-run the tests. |
| T2.AC8 | met: keep (R:11) | Keep the earlier quotes and add the one for the staged case. |

differs-by: whether the `.dev` change is staged now decides the outcome. A staged change keeps the worktree. Before, the entry was always dropped and removal relied on clearing the `.dev` checkout.

steps:

1. Re-apply the failed diff unchanged, including its tests and the added throwaway-repository case. It is in `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-2-20261227T213806Z-7ba562da.log`.

2. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/scripts/worktree_cleanup.py`, add a field to `LocalState` (the parsed `git status` result): `staged_dev: bool = False`.

3. In `classify_status` (the function that parses that output), right after `xy, path` are read and the rename field is skipped, add:
   ```python
   if path == ".dev" and xy[0] != " ":
       state.staged_dev = True
   ```
   The first status column is the staged one. This covers a staged new commit id, a staged removal and a conflict. A plain `.dev` folder lists paths under `.dev/`, so it is unaffected.

4. At the top of `apply_dev_state` (the function that puts the `.dev` state into a worktree's facts), before `facts.dev = dev`, add:
   ```python
   state = facts.state
   if state and state.staged_dev and (dev.declared or dev.module) and not dev.blocked:
       dev = dataclasses.replace(
           dev,
           blocked="a .dev change is staged here; run `git restore --staged .dev`, then run again",
       )
   ```
   The existing keep rule already checks `blocked` first, even when the person gave a reason to save and remove (`--as`). The second read just before removal calls the same function, so it is covered too. No new git command and no new allowed command shape is needed.

5. Add one test in `/home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/worktree_cleanup/test_removal.py`, using `dev_setup`:
   - Commit a file inside `.dev` and push it to `main`.
   - Run `git add .dev` in the worktree, then call `dev_setup.remove()`.
   - Assert the status is `kept`, the reason starts with `.dev: ` and contains `staged`.
   - Assert the new file still exists and no `git submodule` command ran.

6. In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md`:
   - Quote the observed line from case 14 in `t1-git-behaviour.md`: "a staged pointer shows as `M  .dev`".
   - Keep the earlier quotes: cases 9 and 12, and the third Orca removal observation.
   - State the limit: a worktree with a staged `.dev` change is kept until someone unstages it.
   - If the revert also removed the added case 20 from `t1-git-behaviour.md`, restore it.

7. Run `uv run pytest tests/worktree_cleanup tests/unit/test_dev_submodule_probe.py -v`.

The smaller choice is the one above: keep the worktree. The alternative, which the review also allows, is to unstage `.dev` automatically. That changes the person's staged work and relies on git behaviour nobody has recorded.

Not checked: I ran nothing. I also did not check whether a repository setting that hides submodule changes (`ignore=all`) would hide a staged one from `git status`; if it does, this check would miss it.
