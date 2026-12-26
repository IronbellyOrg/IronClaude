f23ccfb96779b993928c89b615d08d5b6774e94f
Review one task for spec compliance.

Task brief: Task 27 "Add the skill that dispatches the agents" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 27:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T27.AC1 (`uv run pytest tests/skills/test_handoff_protocol_skill.py -v` passes: no `src/superclaude/` path in the skill; neither eval-only switch string nor `--eval-run`; the skill names no verb outside the list of section 5.3; the five result-line cases are asserted against `publish.result_line`), T27.AC2 (the task result states the outcome of design checks DC-1 and DC-11; the result file is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t27-design-checks.md), T27.AC3 (`make verify-sync` passes). The task body is part of the task: SKILL.md at most 250 lines, its sections and its dispatch rules and failure table. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (5.1, 5.2, 5.3, 5.5, 7.1). The briefs under refs/ are Task 28's and do not exist yet; the eight agent files are Task 29's. The parent observed: new tests 6 passed, all-skill scans 201 passed, `make sync-dev` and `make verify-sync` clean. Check every instruction in the skill against the real verbs in src/superclaude/cli/review/handoff_cmd.py: the exact options, the JSON fields it tells the agent to read, and every path the code can take (degraded at any step, a round with no reviewers, reuse, abort). An instruction that, followed as written, does not do what it says is a false claim.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: f23ccfb96779b993928c89b615d08d5b6774e94f
Diff against the start snapshot: /tmp/review-issue1402/T27-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/skills/sc-handoff-protocol/SKILL.md, tests/skills/test_handoff_protocol_skill.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
