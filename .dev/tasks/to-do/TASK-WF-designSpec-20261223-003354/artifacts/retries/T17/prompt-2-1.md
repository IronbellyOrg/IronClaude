14f75fc66b7688feaac05ca89ad11f6812aa842e
Review one task for spec compliance.

Task brief: Task 17 "Add the round verbs, reviewer accept, the between-round revision and the degraded rules" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 17:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T17.AC1 (the pytest file passes with a fake reviewer: one that always blocks gives exit 5 after round 2, OUT unchanged and `degraded-handoff.md` listing the open findings; a round-1 blocking finding fixed in `draft-2` with a fix map keyed by the ledger row id that `assemble --step revise` printed, then three clean round-2 reviewers, ends `reviewed` and COMPLETE; a variant whose fix map names the finding but no hunk touches it stays open and ends DEGRADED; 1 of 3 reviewers failing after its retry with its lens completed gives PARTIAL and the retry names no unproven fixture model and no model already seated in the round; 2 of 3 failing gives DEGRADED; 3 of 3 failing gives exit 5 with OUT unchanged), T17.AC2 (an omission finding with an `anchor` in the section where the item belongs, fixed by an insertion, moves to `resolved_check`; this settles whether an insertion next to the anchor touches its span; if it does not, the task records that in its result and the PQ-2 answer returns to the owner), T17.AC3 (a muse-written draft gives exit 5 with the recorded exhausted slot), T17.AC4 (every brief path `round open` prints is inside the run folder), T17.AC5 (gateway tests set `SUPERCLAUDE_REVIEW_ENV=gateway` and pass a fixture roles file through the context object, never the committed one), T17.AC6 (start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (4.3, 5.3, 5.5, 6.1, 7.1) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (2.5, 3.3). Known and intended: `accept.py` got one line so reviewer replies get a models.jsonl row; a reviewer slot that needed its fallback gives PARTIAL; the implementer reports that an insertion right after the anchored passage moves the finding to `resolved_check` while one farther down the same section does not; the ledger and the engine's audit.log still name the original model for a slot that used its fallback.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 14f75fc66b7688feaac05ca89ad11f6812aa842e
Diff against the start snapshot: /tmp/review-issue1402/T17-diff-r2-1.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff_cmd.py, src/superclaude/cli/review/handoff/publish.py, src/superclaude/cli/review/handoff/accept.py, tests/review/test_review_handoff_round.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T17-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review): F17.1: round open and the reviewer re-dispatch offer ignore the deadline and token ceiling; anchor source.md:388, covered by the plan constraint "The design in `./source.md` is the authority".
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
