d9cbaac8c62c23549489259bb5f7c3a023ddd901
Review one task for spec compliance.

Task brief: Task 8 "Add the document contract and its gates" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md, plan lines 137 to 151 (body and "Acceptance criteria:"). Read those lines in full; they hold the ordered SECTIONS (heading, line budget, kind; budgets total 111), check(text, facts, frozen_lines, critical, mode) in modes draft and final, and trim(text). Its four acceptance-criteria bullets are, in order, T8.AC1 (the pytest file passes on a good document and on five bad ones: missing heading, over the cap, a section over its budget, wrong order, a bullet without a status mark; one uncited bullet fails the citation gate; a citation outside the range fails), T8.AC2 (a draft with the nine sections at their maximum budgets, 81 lines, passes mode draft, and the same draft plus a code-built header of 14 lines, `## Resume checks` of 6 and `## Gaps` of 10 passes mode final within 120 lines and 12,000 characters; that document has exactly 111 non-blank lines, headings included), T8.AC3 (a critical fact that cannot fit the caps after trim is reported as a failure, never dropped silently; a test shows trim never touches `## Standing instructions from the person` or `## Gaps`), T8.AC4 (the v0 pinned phrases appear as heading words or section text: "goal and current status", "decisions made", "files and branches", "commands and tests", "open problems", "next steps"; a test asserts each, case-insensitively, in the generated heading list). The design text (section 5.4 C8 and MR section 5, and the section "Departures from the design text") is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md. Known and intended: the `critical` list from facts.py (Task 5, already reviewed) can hold fewer or shorter items than the design wants; judge Task 8 on what check does with the list it is given.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: d9cbaac8c62c23549489259bb5f7c3a023ddd901
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T8-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/contract.py, tests/review/test_review_handoff_contract.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; new files, no dependents.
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
