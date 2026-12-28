model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified GPT spawn path; owner rule runs advisers on sonnet
outcome: ready

Only one thing is wrong. If someone ran `git add .dev` in the worktree without committing, the main repository's list of staged changes still holds that change. The script deletes the `.dev` checkout, git then refuses to remove the worktree, and the `.dev` files are already gone.

In the table, `R` stands for `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2`. Write it out in full if the citation check needs literal paths.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | met: keep (R/review-2.md:4) | Reapply as is. |
| T2.AC2 | met: keep (R/review-2.md:5) | Reapply as is. |
| T2.AC3 | The removal steps never reset a staged `.dev` change before deleting the checkout (R/review-2.md:6, R/review-2.md:12, R/attempt-2.md:114-119) | When HEAD records `.dev` as a submodule, run `git restore --staged -- .dev` in that worktree before the checkout is dropped. Add the staged test. |
| T2.AC4 | met: keep (R/review-2.md:7) | Reapply as is. |
| T2.AC5 | met: keep (R/review-2.md:8) | Reapply as is. |
| T2.AC6 | met: keep (R/review-2.md:9) | Reapply as is. |
| T2.AC7 | met: keep (R/review-2.md:10, R/extras-2.md:8) | Rerun the same tests after the change. |
| T2.AC8 | met: keep (R/review-2.md:11) | Also record and quote the new git observation (C21 below). |

differs-by: the script resets the worktree's own staged `.dev` entry back to the last commit before removing anything. It does this every time for a submodule `.dev`, with no new detection and no new state.

steps:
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

The smaller option the review also allows is to keep the worktree with a `.dev` reason. I did not pick it, because the third acceptance criterion says such a worktree is removed. The cost of my choice is that the staged commit id is discarded. Removing the worktree discards it anyway, and unpushed `.dev` commits are still bundled first. I ran no git commands or tests, so the step 2 results are expectations until observed.
