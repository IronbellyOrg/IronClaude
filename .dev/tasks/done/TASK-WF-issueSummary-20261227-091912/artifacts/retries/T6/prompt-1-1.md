cd6f5021cfe9a2cab1343032ace9674174700c9b
Review one task for spec compliance.

Task brief: T6 "Delete the plugin tree together with its packaging lines and baselines". In one change: delete the whole `plugins/superclaude/` folder; in `pyproject.toml` remove `plugins/**`, the `"plugins" = "superclaude/_plugins"` force-include and `plugins/` from the source-archive list; in `tests/unit/test_cli_install.py` remove the `_PLUGIN_RESOURCES` baseline, the plugin root of `_force_include_roots` and the plugin-only tests, and add one test that fails when `pyproject.toml` packages a `plugins` folder again; in `tests/skills/test_release_testing_baselines.py` remove the plugin-copy half and keep the `gh` call scan; delete `docs/testing/release/plugin-drift.md`; change row P1 in `docs/testing/release/XC-cross-cutting.md` (Do block and expected result must stop listing the plugin folder and plugin-drift.md); in `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` keep row id P1, remove the `plugins/**` pattern and rename the row to what it still checks; update any line of `docs/testing/release/G01-routing-help.md` that describes a plugin copy; remove the `plugins/superclaude/core/RESEARCH_CONFIG.md` entry from `.secrets.baseline`. Covers REQ-1786001, REQ-1786007.
T6.AC1: `uv run pytest tests/unit/test_cli_install.py -q` passes, including the new packaging test (parent run: 88 passed).
T6.AC2: `uv build` succeeds and the wheel listing has no `_plugins` folder; the listing summary is in ./artifacts/t6-wheel.md.
T6.AC3: `uv run pytest tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_build_template.py tests/commands/test_release_testing_command.py -q` passes (parent run with test_cli_install and test_routing_plugin_parity: 312 passed).
T6.AC4: the reference search for each removed file or folder is recorded in ./artifacts/t6-refs.md, made before the deletion.
T6.AC5: Start state: none, launch path unchanged: pyproject.toml:82.
Evidence files are under .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/.
Global constraints: one pull request; checks of files under `src/superclaude/` stay as strong; current documents are updated in the next task (Task 7); dated records and design notes stay as history; do not touch `.claude-plugin/plugin.json`; never run any install on this machine; file no follow-up issue.
Start sha: cd6f5021cfe9a2cab1343032ace9674174700c9b
Diff against the start snapshot: the 149 files under plugins/superclaude/ are deleted (verify with a search that the folder is gone); every other change is in .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t6-diff.md. Codegraph context: index_state: fresh; checked_at: 2026-12-27T09:11:00Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1786. call codegraph only when index_state: fresh, never to widen scope.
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
