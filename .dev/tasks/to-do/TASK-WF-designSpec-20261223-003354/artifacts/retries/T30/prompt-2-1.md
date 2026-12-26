f6ae4baba94b29b41638989b41d1aa44835f94fb
Review one task for spec compliance.

Task brief: Task 30 "Add the command smoke suite" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 30:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T30.AC1 (`uv run superclaude eval describe --suite handoff_command_smoke` exits 0 and the new test, the suite validates against the suite schema, passes), T30.AC2 (the suite file holds no secret literal, covered by the repository guard of Task 18, and no model name). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md and the refined suite design is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/eval-workspaces/cli-eval/design/merged-design.md. The command under test is /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/commands/handoff.md with the skill /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/skills/sc-handoff-protocol/SKILL.md and the verbs in /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff_cmd.py. The owner approved a user-docs edit in this pull request (/home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/owner-od12.md). The parent observed: tests/cli/eval and the secret guard 1359 passed, 4 skipped; describe exits 0; `make lint` and `make verify-sync` pass.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: f6ae4baba94b29b41638989b41d1aa44835f94fb
Diff against the start snapshot: /tmp/review-issue1402/T30-diff-r2-1.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T30-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F30.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/eval/suites/handoff_command_smoke.yaml:22 anchor=src/superclaude/cli/review/handoff/roles.py:213 chk=n,y,n,n family=precondition-overstated fix=say the probe has passed for at least the release minimum of the handoff roles file (first assembler model, 1 summarizer, 1 reviewer_ra, 2 reviewer_rb) first=A1 origin=new: The header says every case fails unless the probe has passed for the models in the roles file. The gate needs only the release minimum, and one listed model is never probed, so read literally the precondition can never be met.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/eval/suites/handoff_command_smoke.yaml:22-23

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
Number new findings from F30.3. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/brainstorms/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
