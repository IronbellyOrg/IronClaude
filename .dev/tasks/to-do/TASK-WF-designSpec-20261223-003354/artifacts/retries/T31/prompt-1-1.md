Review one task for spec compliance.

Task brief: Task 31 "Run the route-proof probe and record the result" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (read its section and acceptance criteria; AC1 to AC4 are its four criteria in order). The model calls were made by the coordinator, not the implementer. Proxy logs: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1402/live-probe/ (t31-proxy.log, t31c-proxy.log). Check the recorded values against those log lines.
Coordinator directions that apply: count grok-4.7 by its request line although the log says served model=grok-4.7-build; the full test suite (make test) runs in CI, not locally; leave tests/skills/test_model_alias_policy.py unchanged although it is red.
Also in this diff range: the agent file handoff-claude-haiku-5-5.md was changed before the start snapshot to model: claude-haiku-5-5; review that change too, in the live files (src/superclaude/agents/handoff-claude-haiku-5-5.md, the launch_id method in src/superclaude/cli/review/handoff/roles.py, its use in accept.py, tests/skills/test_handoff_agents.py).
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Diff against the start snapshot: /tmp/review-issue1402/T31-diff.patch; read it, and read the live files under /home/coder/workspaces/worktrees/IronClaude/issue-1402. The two result files are in the package's artifacts folder: t31-route-proof.md and t31-offline-suite.txt.

Do not trust the implementer's report.

For each AC, mark it met or unmet with a `path:line` citation. Do not return a verdict.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Write one line per finding:
F31.<j> ac=<AC1|AC2|AC3|AC4|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read the retry folders (<package>/artifacts/retries/) or .dev/troubleshoot/. Limit searches to src/, tests/, the package artifacts folder and the two log files.
