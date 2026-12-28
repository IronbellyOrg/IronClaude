pick: advice-4-c.md; runner-up: none; reason: critique adviser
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
1. Reapply the whole last failed change. Read it from `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-3-20261227T214950Z-7b77827e.log`. The only additions to it are in step 3.
2. Open `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t1-git-behaviour.md`, the record of observed git behaviour. It must still hold observations C20 (reads from a `.dev` git folder after its checkout was dropped) and C21 (a staged `.dev` change blocks removal). If the revert removed them, run `uv run python scripts/dev_submodule_probe.py` and append those two cases again from the real output.
3. The script also reads the `.dev` default branch from `origin/HEAD`, and runs `bundle verify` (a check that a saved commit file is usable) on the `.dev` git folder. Neither is recorded.
   - In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/scripts/dev_submodule_probe.py`, add this function:
     ```python
     def dev_default_branch_and_verify(lab: Lab) -> None:
         """The cleanup script reads origin/HEAD inside .dev and verifies its bundle in modules/.dev."""
         wt = lab.worktree("wt")
         dev = wt / ".dev"
         lab.run(dev, "git", "rev-parse", "--abbrev-ref", "origin/HEAD")
         lab.write(dev / "tasks/v.md", "v\n")
         lab.commit(dev, "unpushed")
         lab.git(wt, "submodule", "deinit", "-q", "-f", ".dev")
         module = lab.modules("wt")
         prefix = ("git", f"--git-dir={module}", "-c", "core.worktree=.")
         file = str(lab.root / "c22.bundle")
         lab.run(module, *prefix, "bundle", "create", file, "--all", "--reflog", "HEAD", "--not", "--remotes=origin")
         lab.run(module, *prefix, "bundle", "verify", file)
     ```
   - Add `("C22", "the .dev default branch, and bundle verify in modules/.dev", dev_default_branch_and_verify),` to the end of `CASES`.
   - In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/unit/test_dev_submodule_probe.py`, change `range(1, 22)` to `range(1, 23)`.
4. Run the probe. Append only the C22 output block to the observations file, plus one summary line starting `- C22 ` that says what you saw. If either read fails, or `origin/HEAD` prints no `origin/<branch>` name, stop and report it.
5. Write `t2-result.md` in the same `artifacts/` folder. Start with one section headed as quotes from `./t1-git-behaviour.md`, holding a single fenced `text` block.
   - Fill it from `grep -E '^- (C[0-9]{2}|O[0-9]) ' t1-git-behaviour.md`. That is 25 lines: C01 to C22 and the three Orca removal observations O1 to O3. Include all of them, with no added quotation marks, ellipses or trailing comments.
   - In the same block, copy these unindented excerpts from the full output, because the summary lines do not say them outright:
     - The command `git -C .dev rev-parse --git-dir`, its exit line and the `modules/.dev` path under C03.
     - The command `git ls-tree HEAD .dev`, its exit line and the `160000 commit` line under C06.
     - The line under C09 that lists `.git` inside `wt/.dev`.
6. Below the block, keep the last attempt's design choices and its list of worktrees that are kept rather than removed. Add a short "what the script uses each case for" list that refers to case numbers. Include C06 (how the script tells `.dev` is a submodule). Make no new or reworded claim about how git behaves, and use no quotation marks around your own words.
7. Check the result file from the `artifacts/` folder. Both commands must print nothing:
   - `sed -n '/^```text$/,/^```$/p' t2-result.md | sed '1d;$d' | grep -Fxv -f t1-git-behaviour.md`
   - `diff <(grep -E '^- (C[0-9]{2}|O[0-9]) ' t1-git-behaviour.md) <(grep -E '^- (C[0-9]{2}|O[0-9]) ' t2-result.md)`
8. Run `uv run pytest tests/worktree_cleanup tests/unit/test_dev_submodule_probe.py -v`, then `uv run ruff check` on the changed Python files.
9. Not checked: I ran nothing, so the C22 output is unknown. The smaller option is to skip steps 3 and 4, but the task says to halt on unrecorded submodule behaviour, so a reviewer could flag those two reads.
differs-by: nobody selects, shortens or rewords quotes. The result file carries every recorded observation line, and commands prove that none is missing or changed.
