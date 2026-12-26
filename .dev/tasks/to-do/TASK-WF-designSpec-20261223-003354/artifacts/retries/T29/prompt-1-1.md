be40ec34c01707f0b47d4877f923d44dce57ddd3
Review one task for spec compliance.

Task brief: Task 29 "Add the eight per-model agent files" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 29:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T29.AC1 (tests/skills/test_handoff_agents.py passes: exactly one agent file per roles-file model and no other handoff-*.md; name, model and tools as stated), T29.AC2 (tests/skills/test_model_alias_policy.py passes with the agent files present), T29.AC3 (`make verify-sync` passes and nothing under the generated dot-claude folder is staged), T29.AC4 (start state: src/superclaude/agents/reuse-auditor.md:6). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md. The roles file is /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/data/handoff-roles.default.json and the skill that dispatches these agents is /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/skills/sc-handoff-protocol/SKILL.md. The parent observed: tests/skills/test_handoff_agents.py and tests/skills/test_model_alias_policy.py pass; `make lint`, `make sync-dev` and `make verify-sync` pass.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: be40ec34c01707f0b47d4877f923d44dce57ddd3
Diff against the start snapshot: /tmp/review-issue1402/T29-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code or a recipe this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Number new findings from F29.1. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/brainstorms/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
