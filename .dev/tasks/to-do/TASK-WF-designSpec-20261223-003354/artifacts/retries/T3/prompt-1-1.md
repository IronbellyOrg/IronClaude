05a846d8ab4be820e26e14f2ae3656cc67de1c4f
Review one task for spec compliance.

Task brief: Task 3 "Add the time budget and agent naming to the roles module" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md, plan lines 60 to 71 (body and "Acceptance criteria:"). Its three acceptance-criteria bullets are, in order, T3.AC1 (the pytest file passes: with the provisional values R_down is 740 and n_max() is 24; with wall_s=3000 it is 30; a wall_s of 700 gives 0, never negative), T3.AC2 (agent_name("gpt-6.1-sol") is handoff-gpt-6-1-sol, agent_name("muse-wonder-1.0") is handoff-muse-wonder-1-0, and the function is injective over the 8 ids gpt-6.1-sol, gpt-6.1-terra, muse-wonder-1.0, muse-spark-1.3, grok-4.7, claude-haiku-5-5, muse-ember-1.1, gpt-6-luna), T3.AC3 (Budget is immutable, assigning a field raises). The task body also fixes the 13 Budget fields and defaults (wall_s=1800, a_read=120, a_write=120, a_review=120, a_revise=120, a_retry=120, a_local=140, chunk_chars=160000, page_chars=24000, line_cap=8000, summary_chars=4000, assembler_input_chars=200000, token_ceiling=2500000) and n_max() = max(0, min(30, 3 * floor((wall_s - R_down) / a_read))) with R_down = a_write + 2*a_review + a_revise + a_local + a_retry. The design text (section 5.4 C11, DD-8, DD-14, MR section 4.2) is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: 05a846d8ab4be820e26e14f2ae3656cc67de1c4f
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T3-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/roles.py, tests/review/test_review_handoff_roles.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; new files, no dependents.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
