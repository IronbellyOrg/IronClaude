bf7c5d963cc66af35ea72374194988bbd48e25a4
Review one task for spec compliance.

Task brief: T5 "Remove the plugin build, its version file and the installer fallback". Delete `scripts/build_superclaude_plugin.py` and `VERSION`. In `Makefile` remove `PLUGIN_DIST`, `PLUGIN_REPO`, the `build-plugin` and `sync-plugin-repo` targets, their names on the `.PHONY` line and their two help lines. In `src/superclaude/cli/install_commands.py`, function `_get_commands_source`, remove the fallback to `plugins/superclaude/commands` and its docstring line, keeping the return of the package `commands` folder. Its callers `install_commands` and `list_available_commands` must behave the same in a source checkout. Covers REQ-1786012. T5.AC1: the regenerate check (`make build-plugin` exits 0 and a drift test) does not apply under the retire answer: the target is gone, and the task evidence says so. T5.AC2: before deleting, the evidence `./artifacts/t5-refs.md` records `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'` for both deleted files, and each current hit is updated or explained; unrelated names that only contain the text `VERSION` may be explained as one group. T5.AC3: `uv run pytest tests/unit/test_cli_install.py tests/cli -q` passes (parent run: 3253 passed, 1 xfailed) and `list_available_commands()` still returns the source commands (parent run: 46). T5.AC4: Start state: none, launch path unchanged: src/superclaude/cli/install_commands.py:145. The evidence file is .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t5-refs.md.
Global constraints: One pull request; documents are updated in a later task (Task 7), and plugin test baselines go with the tree in Task 6. Do not edit CLAUDE.md line 84. Never run `make sync-plugin-repo` or any install. File no follow-up issue.
Start sha: bf7c5d963cc66af35ea72374194988bbd48e25a4
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t5-diff.md. Codegraph context: index_state: fresh; checked_at: 2026-12-27T09:11:00Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1786. call codegraph only when index_state: fresh, never to widen scope. Q2b dependents of _get_commands_source not in the diff: none beyond its callers in the same file.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
