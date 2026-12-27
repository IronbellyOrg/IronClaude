c844244f39199b4db4a0294369b4c8e45046dbda
Review one task for spec compliance.

Task brief: T1 of /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part04PlanSource-20261227-093200/TASK-WF-part04PlanSource-20261227-093200.md (section "## Task 1"; read it there). Criteria: T1.AC1 with and without --dry-run, choosing the gateway ends with exit code 1, prints the message, runs no program except the existing `claude --version` readiness check and leaves the temporary HOME unchanged, also when Docker and curl are missing, with ./artifacts/t1-red.md showing these tests failing before the source change and ./artifacts/t1-tests.md showing both test files passing after it; T1.AC2 choosing the gateway together with context7 still registers context7 and names the gateway as the failed server; T1.AC3 the --list output and the menu choices hold no "Recommended" for the gateway (the coordinator noted the menu wrote it in lowercase, so the test must ignore case), and an empty answer at the server prompt starts no gateway step; T1.AC4 the other callers of the changed code keep working: install_mcp_servers (the use_gateway argument included) and the mcp command; T1.AC5 start state: none, launch path unchanged (install_mcp_servers calls install_airis_gateway). Coordinator note: in tests/cli/test_mcp_honest_results.py also remove GATEWAY, GOOD_ENTRY, ALREADY and add_commands if unused, keep write_user_settings.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: c844244f39199b4db4a0294369b4c8e45046dbda
Diff against the start snapshot: run is not available to you; the changed files are src/superclaude/cli/install_mcp.py, tests/cli/test_install_mcp_cli.py and tests/cli/test_mcp_honest_results.py. Read their current contents (search install_mcp.py for airis, gateway, check_prerequisites, list_available_servers, _show_mcp_install_choices, install_mcp_servers). The change removed: the gateway download, config, .env, compose, health and registration code, check_docker_available, the gateway branch of check_prerequisites, the other AIRIS_GATEWAY keys, the menu default "g". Evidence files are in the plan folder's artifacts/.
Codegraph context: index_state=stale; checked_at=2026-12-27T09:48:39Z; worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1766; projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1766; call codegraph only when index_state: fresh, never to widen scope.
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
