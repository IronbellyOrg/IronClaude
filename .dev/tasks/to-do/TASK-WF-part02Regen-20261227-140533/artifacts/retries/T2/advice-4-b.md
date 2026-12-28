model: claude-opus-5-6 family: claude rung: top launch: sonnet
outcome: ready

`R` = `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md`
`X` = `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/extras-2.md`

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:4`) | Reapply unchanged. |
| T2.AC2 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:5`) | Reapply unchanged. |
| T2.AC3 | met: keep. Round 2 missed the case of a `.dev` change already staged with `git add` (`R:6`, `R:12`). The latest failed change fixes it by unstaging before removal. | Reapply that fix and its staged test unchanged. |
| T2.AC4 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:7`) | Reapply unchanged. |
| T2.AC5 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:8`) | Reapply unchanged. |
| T2.AC6 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:9`) | Reapply unchanged. |
| T2.AC7 | met: keep (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:10`, `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/extras-2.md:8`) | Reapply, then rerun the tests. |
| T2.AC8 | The quotes were chosen by hand, and round 2 accepted that selection (`/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T2/review-2.md:11`). The method stayed, so it could still leave out or reword a line. | Copy every recorded line in full and check the copy by exact match. |

The latest review (`review-3.md:13` in the same folder as `R`) shows the hand-picking failing: one behaviour was left out and another was reworded. It is outside the table because your citation rule names only the round-2 files.

differs-by: nobody selects, shortens or rewords quotes. The result file carries every recorded one-line behaviour, and a two-way exact-line comparison proves it.

steps:

1. Reapply the whole latest failed diff unchanged. Read it from `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/evidence/TASK-WF-part02Regen-20261227-140533/attempt-3-20261227T214950Z-7b77827e.log`.

2. Record one behaviour the script relies on that the observations file lacks. The script reads `origin/HEAD` inside `.dev` to find that repository's default branch.
   - In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/scripts/dev_submodule_probe.py`, add:
     ```python
     def dev_default_branch(lab: Lab) -> None:
         """The cleanup script takes the .dev default branch from origin/HEAD."""
         wt = lab.worktree("wt")
         lab.run(wt / ".dev", "git", "rev-parse", "--abbrev-ref", "origin/HEAD")
     ```
   - Add `("C22", "the .dev default branch inside a fetched .dev", dev_default_branch),` to the end of `CASES`.
   - In `/home/coder/workspaces/worktrees/IronClaude/issue-1442/tests/unit/test_dev_submodule_probe.py`, change `range(1, 22)` to `range(1, 23)`.

3. Run `uv run python scripts/dev_submodule_probe.py`. Append only the new case to `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t1-git-behaviour.md`: one line starting `- C22 `, plus its output block.
   - Cases C20 and C21 are already in that file, so do not add them again.
   - Write the C22 line from the output you see. If the command fails, stop and report it.

4. Write `/home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/t2-result.md` in this order.
   - **Recorded behaviours:** every line in the observations file starting `- C` or `- O`, copied byte for byte (C01 to C22 and the three Orca lines O1 to O3, 25 lines). No added quotation marks, ellipses or trailing comments.
   - **Recorded output:** two things the one-line summaries do not say, copied in code blocks.
     - The three lines showing where a fetched `.dev` keeps its git folder (`git -C .dev rev-parse --git-dir`, under case C03).
     - The line `ls wt/.dev: .git .gitignore decide tasks z.log` (under case C09), which shows the `.git` entry inside `.dev`.
   - **How the script uses them:** your own notes, referring to cases by number, with no new claim about how git behaves.
   - **Choices and known limits:** what the script deliberately keeps or does not handle, as in the failed attempt.

5. From the `artifacts` folder, run both commands. Each must print nothing.
   ```bash
   grep -E '^- (C[0-9]{2}|O[0-9]) ' t1-git-behaviour.md | grep -Fxv -f t2-result.md
   grep -E '^- (C[0-9]{2}|O[0-9]) ' t2-result.md | grep -Fxv -f t1-git-behaviour.md
   ```

6. Run `uv run pytest tests/worktree_cleanup tests/unit/test_dev_submodule_probe.py -v`, then `uv run ruff check` on the changed Python files.

Not checked: I ran nothing. The smaller option is to skip steps 2 and 3, but a reviewer could then flag the unrecorded `origin/HEAD` read, and the task says to halt on unrecorded behaviour.
