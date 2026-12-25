f23ccfb96779b993928c89b615d08d5b6774e94f
Review one task for spec compliance.

Task brief: Task 27 "Add the skill that dispatches the agents" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 27:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T27.AC1 (`uv run pytest tests/skills/test_handoff_protocol_skill.py -v` passes: no `src/superclaude/` path in the skill; neither eval-only switch string nor `--eval-run`; the skill names no verb outside the list of section 5.3; the five result-line cases are asserted against `publish.result_line`), T27.AC2 (the task result states the outcome of design checks DC-1 and DC-11; the result file is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t27-design-checks.md), T27.AC3 (`make verify-sync` passes). The task body is part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (5.1, 5.2, 5.3, 5.5, 7.1). The parent observed after the fix: the skill tests 8 passed, `make sync-dev` and `make verify-sync` clean.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: f23ccfb96779b993928c89b615d08d5b6774e94f
Diff against the start snapshot: /tmp/review-issue1402/T27-diff-r2-1.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/skills/sc-handoff-protocol/SKILL.md, tests/skills/test_handoff_protocol_skill.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T27-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F27.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-handoff-protocol/SKILL.md:74 anchor=src/superclaude/cli/review/handoff_cmd.py:1024 chk=n,y,n,n family=repair-failure-detail fix=pass the detail of fixmap_invalid and unexpected_text first=A1 origin=new: the skill says every other detail quotes the draft, which is false for those two.
F27.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-handoff-protocol/SKILL.md:109 anchor="on any verb failure it cannot map to the failure table it calls `publish --abort --code 2 --reason internal_usage`" chk=n,n,n,y family=publish-no-line fix=after a second run with no line use the last table row covers="on any verb failure it cannot map to the failure table it calls `publish --abort --code 2 --reason internal_usage`" first=A1 origin=new: step 6 forbids --abort without exception, so a publish that prints nothing twice gives no result line.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-handoff-protocol/SKILL.md lines 74 and 109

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
Number new findings from F27.4. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
