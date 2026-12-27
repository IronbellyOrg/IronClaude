8929c888192c18e69dd31e8fabcf3c90a583bdb9
Review one task for spec compliance.

Task brief: T3 "Remove plugin-copy cases from the command, core, docs and recommend tests". While the tree still exists, remove every case, parameter and assertion that reads `plugins/superclaude` from: tests/commands/test_closeout_command.py, test_help_text_fixes.py, test_impact_command.py, test_routing_plugin_parity.py (keep the file, because release step files name it; keep only a source check that the sc-recommend skill folder holds no routing-guide copy of its own, and drop the check that src/superclaude/commands/README.md names the mirrored commands), test_workflow_command.py, test_worktrees_command.py; tests/recommend/test_routing_refresh.py and tests/recommend/fixtures/routing_refresh_cases.json (entries T69 and T70 must name tests that still exist); tests/core/test_approved_plan_rule_copies.py, test_codegraph_guide.py, test_how_we_work_post_release_route.py, test_how_we_work_routing_table.py, test_how_we_work_worktree_policy.py; tests/docs/test_chrome_devtools_mcp_removed.py, test_retired_docs_absent.py. Guards that only assert a retired file is absent may stay. T3.AC1: a search for `plugins` in those files finds only absence guards (parent search for plugin now finds only the phrase "missing plugin capability" in test_how_we_work_routing_table.py, which is about guide wording, not the folder). T3.AC2: `uv run pytest tests/commands tests/core tests/docs tests/recommend -q` passes (parent run passes).
Global constraints: Remove plugin-only cases and mirror assertions only. Every check of a file under `src/superclaude/` stays as strong as it was.
Start sha: 89d009bd6aee7145253fc1ce7fd655c1b95a29b7
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t3-diff.md. Codegraph context: index_state: fresh; checked_at: 2026-12-27T09:11:00Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1786. call codegraph only when index_state: fresh, never to widen scope. Q2b: only test files changed; no dependents.
Delta diff from the previous reviewed tree: read .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t3-delta.md
Earlier blocking findings of this start: F1.1 ac=scope at=tests/skills/test_issue_precedent.py:2490 chk=n,y,n,n: another test still required the removed closeout plugin-copy test by name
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
