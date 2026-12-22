Review of Task 5 (guide wording for the route-aware preview): no blocking findings.

Earlier blocking findings: none were passed in, so there is nothing to mark resolved, open or regressed.

AC marks:
- T5.AC1 met.
  - `docs/guides/reflect-cli-tools-guide.md:164-172`: the `--dry-run` and `--print-command` bullets name the route. For `--depth standard|deep` they describe the Tier-2 reviewer brief plus the conditional scorer (its `claude` argv and `/sc:adversarial` stdin, with symbolic reviewer paths). The Tier-1 `/sc:reflect --mode post` prompt is described as legacy-route only.
  - `docs/guides/reflect-cli-tools-guide.md:246`: the example comment names the route.
  - `docs/guides/reflect-cli-tools-guide.md:491-493`: the no-launch sentence now says the preview prints and exits, and that no output directory is created.
  - `docs/guides/reflect-cli-tools-guide.md:515`: the cheat-sheet comment names the route.
  - `docs/guides/reflect-cli-tools-guide.md:135-136` now reads "Both values take the Tier-2 ensemble route", which agrees with lines 87-91.
  - A grep of the guide for "composed" returns nothing.
- T5.AC2 met. I reran `uv run pytest tests/cli/reflect/test_docs_cli_parity.py -q -p no:cacheprovider` and got 2 passed. `docs/guides/reflect-cli-tools-guide.md:124` and `:136` keep the required `Default: `2`` and `Default: `standard`` strings.
- T5.AC3 met. The task's change is confined to `docs/guides/reflect-cli-tools-guide.md`: 14 lines added, 9 removed. The `+- `--` lines in the diff are only the two reworded `--dry-run` and `--print-command` bullets, so no new `- `--` bullet was added.

Claims checked against live source:
- `src/superclaude/cli/reflect/runner.py:743-744`: `--dry-run` and `--print-command` both print `self._preview_text()`. "Same text as `--print-command`" is true.
- `runner.py:533-534`: the legacy route (`_uses_ensemble_route()` false) prints the argv plus `_build_prompt()`. The ensemble route is taken only when `ClaudeProcess` is the production class (`runner.py:603-605`). "Tests reach it by replacing the process class" is true.
- `runner.py:552-559` and `:587`: the reviewer paths in the scorer stdin are symbolic.
- `runner.py:582-586`: the scorer is conditional and prints its `claude` argv and `/sc:adversarial` stdin.

Findings: none blocking.

Minor, not blocking: `docs/guides/reflect-cli-tools-guide.md:193` still says "A `--depth deep` run fans out N Tier-2 reviewers". This is consistent with line 136 because `standard` also takes that route, and no AC names it.

Files read: `/home/coder/workspaces/worktrees/IronClaude/issue-563/docs/guides/reflect-cli-tools-guide.md`, `/home/coder/workspaces/worktrees/IronClaude/issue-563/src/superclaude/cli/reflect/runner.py`, and the log `/home/coder/workspaces/worktrees/IronClaude/issue-563/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-034024/artifacts/t5-docs-parity.log`.
