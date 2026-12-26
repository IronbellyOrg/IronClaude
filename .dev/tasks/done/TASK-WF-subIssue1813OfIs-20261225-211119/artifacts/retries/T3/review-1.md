54ee152cccf2a1e6f825dd0d07cee258a111d7c9 fcf99446d6dfa930229223f5e8ddf45bf3a42a08
Earlier blocking findings: none, this is the first review.

**AC marks**

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1765/`.

- **T3.AC1: met.**
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-move-swarm.log:57-58` shows 3448 passed after the move, rc=0.
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-fail.log:57-65` shows 8 new or changed tests failing and the 4 accepted-template tests passing by name.
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t3-pass.log:14-15` shows 388 passed, rc=0.
- **T3.AC2: met.**
  - Both callers use the same helper, defined at `/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1665`. The calls are at `preflight.py:1773` and `/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:2501`.
  - The moved code matches the removed code, so it accepts the same templates.
  - The three resume test files are not modified in git status and are in the passing run (`t3-pass.log:1`).
- **T3.AC3: met.** The three lens test files are not modified and are in the passing run (`t3-pass.log:1,14`).
- **T3.AC4: met.** The check reads only fields of the job (`preflight.py:1745-1750`). It is called after the worker count is lowered and directly before `if failures:` (`preflight.py:2083-2085`).

**Findings**

F3.1 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:137 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:134 chk=n,y,n,n family=misplaced-docstring fix=move the new comment and `RULE_FILENAME_TEMPLATE` below the docstring now at line 138, and give the new constant its own docstring: The new constant was inserted between `RULE_INJECTION_GUARD` and its docstring. `RULE_FILENAME_TEMPLATE` is now documented as "§11.5 -- required substring missing on a prompt-input path", which is false, and `RULE_INJECTION_GUARD` has no docstring.

F3.2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1787 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1789 chk=n,y,n,n family=false-shortcut-comment fix=delete "or a job of more than 100 workers" from the comment: The comment says a job of more than 100 workers is not sampled. The loop builds `f"{other:02d}-x"` for every worker, so worker 100 gets `100-x` and is tested like the others.

F3.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1778 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:1171 chk=n,y,n,y family=same-file-after-dotdot fix=compare the resolved targets, `len({confine_path(root / n, root) for n in plain}) != count`, and add this template to the refused-template tests covers="two workers get the same name": The check compares unresolved name strings. With `{lens}-{index:02d}/../{model_slug}.md` the sample names differ, so the template is accepted.
- The run writes the resolved path (`commands.py:1171`, `state.py:114`), so every worker's file is `<folder>/<model>.meta.json`, and two workers with the same model name share one file.
- Resume matches neither pattern against that name, so it calls those workers again.
- This contradicts the check's own docstring at `preflight.py:1738` ("Refuse a file-name template whose worker files resume could not tell apart").
- This comes from reading the code; I did not run it.

I ran no tests (read-only review), relied on the saved logs for the pass and fail results, and did not read the retries folder.

F3.1 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:137 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:134 chk=n,y,n,n family=misplaced-docstring fix=move the new comment and `RULE_FILENAME_TEMPLATE` below the docstring now at line 138, and give the new constant its own docstring first=A1 origin=new: The new constant was inserted between `RULE_INJECTION_GUARD` and its docstring. `RULE_FILENAME_TEMPLATE` is now documented as "§11.5 -- required substring missing on a prompt-input path", which is false, and `RULE_INJECTION_GUARD` has no docstring.
F3.2 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1787 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1789 chk=n,y,n,n family=false-shortcut-comment fix=delete "or a job of more than 100 workers" from the comment first=A1 origin=new: The comment says a job of more than 100 workers is not sampled. The loop builds `f"{other:02d}-x"` for every worker, so worker 100 gets `100-x` and is tested like the others.
F3.3 sev=blocking trigger=B2 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/preflight.py:1778 anchor=/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/swarm/commands.py:1171 chk=n,y,n,y family=same-file-after-dotdot fix=compare the resolved targets, `len({confine_path(root / n, root) for n in plain}) != count`, and add this template to the refused-template tests covers="two workers get the same name" first=A1 origin=new: The check compares unresolved name strings. With `{lens}-{index:02d}/../{model_slug}.md` the sample names differ, so the template is accepted.
