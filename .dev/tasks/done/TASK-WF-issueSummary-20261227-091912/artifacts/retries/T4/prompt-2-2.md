a35d0f4769a3ac27301e3012c2f07e4f3a6b8dd3
Review one task for spec compliance.

Task brief: T4 "Remove plugin-copy cases from the CLI, hook, agent, identity and version-control tests". While the tree still exists, remove every case, parameter and assertion that reads `plugins/superclaude` from: tests/agents/test_agent_frontmatter_policy.py, test_workflow_reviser_readonly.py; tests/cli/test_install_hooks.py, test_install_mcp_registry.py, test_issue_body_templates.py, test_coordinator_standing_branch.py; tests/hooks/test_auggie_flag_clear_mcp_prefix.py, test_launch_level_guard.py, test_launch_level_guard_l2_tokens.py, test_launch_level_guard_registration.py; tests/identity/test_roles_file.py; tests/vcs/test_evidence_policy.py. The source copies of the launch guard and hook scripts keep all their tests. T4.AC1: a search for `plugins/superclaude` in those files prints nothing. T4.AC2: `uv run pytest tests/agents tests/cli tests/hooks tests/identity tests/vcs -q` passes (parent run: 11626 passed; after this fix the parent reran only the touched tests: 8 passed, lint and format clean).
Global constraints: Remove plugin-only cases and mirror assertions only. Every check of a file under `src/superclaude/` stays as strong as it was.
Start sha: a35d0f4769a3ac27301e3012c2f07e4f3a6b8dd3
Diff against the start snapshot: read /home/coder/workspaces/worktrees/IronClaude/issue-1786/.dev/evidence/TASK-WF-issueSummary-20261227-091912/t4-redo-diff.md as needed (it also holds later changes to the same files, including those joined in from the development branch). Hosted and local check results are in /home/coder/workspaces/worktrees/IronClaude/issue-1786/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t8-checks.md.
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
