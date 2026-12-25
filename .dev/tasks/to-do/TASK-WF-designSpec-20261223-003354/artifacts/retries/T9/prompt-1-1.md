8f1a4ba8b4966a9e34bd85f5ea1a711a27fded0c
Review one task for spec compliance.

Task brief: Task 9 "Add the document header, fallback document, status rules and result line" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md, plan lines 153 to 167 (body and "Acceptance criteria:"). Read those lines in full; they hold build_header(run) (exactly 14 lines, fields in order), resume_checks(facts), gaps(run), fallback_document(run), status(run) with its DEGRADED and PARTIAL rules, and result_line(result) with the success and failure line formats. Its four acceptance-criteria bullets are, in order, T9.AC1 (the pytest file passes: 4 of 16 stand-ins is PARTIAL and 5 of 16 is DEGRADED; a 31-greedy-chunk log with a skeleton and 0 stand-ins is PARTIAL; the newest chunk unread is DEGRADED; a plan with n_max() == 0 is DEGRADED; each other DEGRADED reason is covered by one test), T9.AC2 (the fallback document passes mode `final` of contract.check; the header has exactly 14 lines and its first line starts with `status:`; it holds the strings `models: requested only, served not verified` and `reviewer independence: not verified`; the `## Resume checks` text holds the three git commands and no `-C`; `gaps` lists the stand-in and skeleton ranges and the type histogram), T9.AC3 (a canary token placed in a human prompt, a command and a chunk file is absent from the fallback document, the header and the gaps text, `degraded-handoff.md` included), T9.AC4 (a failure line never equals a bare path and always carries `output_unchanged`; a success result prints the absolute path as the last line, tested with Path(last_line).is_absolute()). The design text (section 5.4 C9, sections 6.6 and 6.7, MR sections 2.5, 5.2 and INV-009, and the section "Departures from the design text") is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md. Known and intended: publish.py is "first half" only, Task 11 adds the rest; the `redactions:` header line prints the counts it is given; the critical list from facts.py (Task 5) may be shorter than the design wants.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: 8f1a4ba8b4966a9e34bd85f5ea1a711a27fded0c
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T9-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/publish.py, tests/review/test_review_handoff_status.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; the module reads contract.py, facts.py, chunking.py, runstate.py, safety.py and roles.py from earlier tasks (read-only); no other dependents.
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
