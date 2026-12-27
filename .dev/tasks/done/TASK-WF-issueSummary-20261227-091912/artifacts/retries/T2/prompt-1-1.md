89d009bd6aee7145253fc1ce7fd655c1b95a29b7
Review one task for spec compliance.

Task brief: T2 "Remove plugin-copy cases from the review, issue and policy skill tests". Same rule as T1 (remove every case, parameter and assertion that reads `plugins/superclaude`, while the tree still exists) for these files in `tests/skills/`: test_codegraph_adoption.py, test_issue_protocol.py, test_issue_worker_agents.py, test_mcp_proxy_names.py, test_model_alias_policy.py, test_release_prep_ends_at_open_pr.py, test_review_brief_placement.py (including its read of the build script), test_review_loop_extension.py, test_review_old_rule_scan.py, test_review_prompt_overrides.py, test_review_severity_mapping.py, test_review_severity_rule.py, test_spec_panel_diffgate_fold.py, test_spec_panel_review_loop.py, test_spec_panel_stoprule_unattended.py, test_release_testing_build_template.py (remove only GUIDE_COPY and the byte comparison against it; keep the source guide checks). Where a hash or allow list holds a row for a plugin path, drop that row too. T2.AC1: a search for `plugins` in those files finds only synthetic fixture strings, each of which the task evidence names (parent evidence: a case-insensitive search for `plugin` in the 16 files now prints nothing). T2.AC2: `uv run pytest` on exactly those files passes (parent run: 1284 passed). T2.AC3: the diff removes no assertion about a `src/superclaude/` file.
Global constraints: Remove plugin-only cases and mirror assertions only. Every check of a file under `src/superclaude/` stays as strong as it was.
Start sha: 89d009bd6aee7145253fc1ce7fd655c1b95a29b7
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/artifacts/t2-diff.md. Codegraph context: index_state: fresh; checked_at: 2026-12-27T09:11:00Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1786. call codegraph only when index_state: fresh, never to widen scope. Q2b: only test files changed; no dependents.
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
