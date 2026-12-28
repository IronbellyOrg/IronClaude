pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 2: Worktree removal: no unsaved .dev work is lost, and a worktree with .dev can still be removed
Acceptance criteria:
T2.AC1: For each of the states "holding files", "fetched with unsaved work" (one test per kind: untracked file, ignored file, unpushed commit outside `decide/shadow/`, (M2) a commit only on another local branch, only on a detached checkout, only in the reflog and only in a stash, unpushed Decide result) and "unreadable", the decision keeps the worktree with a reason naming `.dev`, or the backup contains the files or the bundle; each new test fails on the code before this change.
T2.AC2: (G1) After a commit in `.dev` that is not pushed and then `git submodule deinit`, the worktree is kept or the bundle holds that commit (test).
T2.AC3: A worktree whose `.dev` is pushed but at another commit than recorded is not kept for a changed file, and is removed without a force flag (test).
T2.AC4: With `.dev` fetched and clean, the worktree is no longer kept as "holds another checkout", and the removal test shows the worktree removed without a force flag; a nested checkout other than `.dev` is still kept.
T2.AC5: The listing output shows the `.dev` state for a worktree that is kept for another reason (test with an origin that is not ours).
T2.AC6: Start state: none, launch path unchanged: scripts/worktree_cleanup.py:4570
T2.AC7: With `.dev` as a plain folder, every existing test in `tests/worktree_cleanup/` still passes; `uv run pytest tests/worktree_cleanup -v` passes.
T2.AC8: Every git behaviour the design uses is quoted from `./artifacts/t1-git-behaviour.md` in the task result.
Steps:
1. Reapply the whole failed diff unchanged. Full paths of the files to edit are under `/home/coder/workspaces/worktrees/IronClaude/issue-1442/`.
2. Observe the behaviour first, because the task forbids relying on git behaviour that has not been recorded. In `scripts/dev_submodule_probe.py` add case C21 with two worktrees, each with a `.dev` commit pushed and then `git add .dev` in the main repository's worktree.
   - First worktree: `deinit -f`, delete `modules/.dev` and the empty `modules` folder, then an unforced `git worktree remove`. Expected to be refused.
   - Second worktree: run `git restore --staged -- .dev` first, then the same sequence. Expected to succeed.
   - In `tests/unit/test_dev_submodule_probe.py` change `range(1, 21)` to `range(1, 22)`.
   - Run the probe and add the observed C21 line and output to `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t1-git-behaviour.md`. That file already has the C20 section, so do not add it twice.
   - If the output differs from what is expected, stop and report it.
3. In `scripts/worktree_cleanup.py`, in the `restore` branch of the allowed-command check, before `need_worktree()`:
   ```python
   if tail == ["--staged", "--", ".dev"] and real in self.dev_drops:
       return True
   ```
4. In `remove_worktree`, just before `if facts.dev.fetched or facts.dev.module:`:
   ```python
   if facts.dev.declared:  # a staged .dev pointer makes git refuse the removal (t1 C21)
       runner.authorize_dev_drop(wt.path, main_checkout)
       unstaged = runner.run(["git", "restore", "--staged", "--", ".dev"], cwd=wt.path)
       if unstaged.returncode != 0:
           return failed_after_restore(f"unstaging .dev failed: {_refusal_text(unstaged.stderr)}")
   ```
   Keep it outside `_drop_dev_checkout`. A worktree whose `.dev` was never fetched can also hold a staged entry, and that function is not called for it.
5. In `tests/worktree_cleanup/test_removal.py`, parametrize `test_a_pushed_dev_at_another_commit_is_removed` over staged and not staged. The staged case runs `git_in(dev_setup.case.path, "add", ".dev")` before `remove()`. Check that the staged case fails without step 4.
6. In `tests/worktree_cleanup/test_rules.py`, add refusals for the new command shape: `git restore --staged -- .dev` without permission, and the same command on another path.
7. Add the C21 quote to `artifacts/t2-result.md`. Run `uv run pytest tests/worktree_cleanup tests/unit/test_dev_submodule_probe.py -v`.
differs-by: the script resets the worktree's own staged `.dev` entry back to the last commit before removing anything. It does this every time for a submodule `.dev`, with no new detection and no new state.
