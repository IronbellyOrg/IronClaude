model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path: none verified
outcome: dispute

**Finding disputed: F2.1 (T7.AC5).** No change to this task's work can make T7.AC5 pass. Two of the three test failures and the whole format-check failure come from one cause: the venv does not have the pinned `ruff`. The third failure is a test that drives a real `claude` CLI. None of these touches anything this plan edits.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T7.AC5 | **Only one file is edited, and the gates cannot see it.** The task edits only `docs/designs/issue-watcher-setup.md`. Ruff skips `docs/` (`/home/coder/workspaces/worktrees/IronClaude/issue-816/pyproject.toml:177`), and no failing test reads that file. The review marks T7.AC1 to T7.AC4 met (review-2.md:2-5); only T7.AC5 is unmet (review-2.md:6). | None inside the task's file. Fixing this is an environment or owner decision, below. |
| T7.AC5 | **Root cause of two test failures and the format failure: the venv has no ruff.** The two failing Ruff tests run `sys.executable -m ruff` (`/home/coder/workspaces/worktrees/IronClaude/issue-816/tests/cli/eval/test_claude_process_adapter.py:437-439` and `:468-470`). The venv has no ruff package (extras-2.log:28). A Glob for `.venv/lib/python*/site-packages/ruff*` finds nothing, while pytest is installed there. So `uv run ruff` fell back to a ruff 0.17.3 on PATH (extras-2.log:28). The project pins `ruff==0.15.20` and says newer versions reformat differently and turn the format check red (`/home/coder/workspaces/worktrees/IronClaude/issue-816/pyproject.toml:50-54`). The 6 flagged files are all Markdown under `src/` (extras-2.log:35-40), and none was touched (extras-2.log:41-42). That fits version drift, not this plan. | Environment only: install the pinned dev dependencies with `make install` (`uv pip install -e ".[dev]"`, `/home/coder/workspaces/worktrees/IronClaude/issue-816/Makefile:5-7`). This changes no tracked file. |
| T7.AC5 | **Third failure: a real-CLI test that depends on the machine.** The test runs only when `claude` is on PATH (`/home/coder/workspaces/worktrees/IronClaude/issue-816/tests/skills/test_api_error_recovery_run.py:388`). It starts that CLI against a scripted local server and says its wording "varies by version" (`:392-407`). Here it failed with 0 requests (extras-2.log:29). Nothing in issue 816's scope affects it (plan Constraints, line 19). | Out of scope. The owner either accepts it as a known exception or it gets its own issue. |

The review's own fix line offers the same choice: owner acceptance, or an environment fix without editing the 6 files (review-2.md:9).

differs-by: treat T7.AC5 as an environment problem, not a code problem. Reinstall the pinned ruff in the venv, and send the one remaining real-CLI failure to the owner. Neither earlier attempt changed the environment or edited any source file.

steps:
1. Do not edit `docs/designs/issue-watcher-setup.md` again, and do not edit the 6 Markdown files listed at extras-2.log:35-40.
2. Run `make install`. Check that `uv run ruff --version` prints 0.15.20 and that `.venv/bin/python -m ruff --version` works.
3. Rerun `uv run ruff format --check src/ tests/`, `make lint` and the two tests in `tests/cli/eval/test_claude_process_adapter.py`. Then rerun `make test` and write a new gate log under the task's `artifacts/` folder.
4. If the format check still lists files under pinned 0.15.20, that drift is already in the tree and outside this plan. Do not reformat; report it.
5. Send T7.AC5 to the orchestrator or owner as a scoped exception. Name the real-CLI test (`tests/skills/test_api_error_recovery_run.py:389`) and any leftover format drift, and give the new log as evidence.

I did not run anything, because I can only read files. "Version 0.15.20 would not flag those Markdown files" is my inference from the pin comment and the file types; I have not tested it. The real-CLI failure has an unknown cause, and reinstalling ruff will not fix it.
