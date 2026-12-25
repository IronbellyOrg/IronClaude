e0e445be691c8a5da6aeb2eebc4ae98528bbd3d9
Review one task for spec compliance.

Task brief: Task 25 "Add the layer test and record the whole offline suite" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 25:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T25.AC1 (`uv run pytest tests/review/test_review_handoff_layers.py -v` passes, and a fixture that adds a forbidden import makes it fail), T25.AC2 (the task records the observed results of `make lint`, `make test` and `make verify-sync` over the whole change in `./artifacts/t25-offline-suite.txt`; results are stated as observed). The coordinator changed T25.AC2 on 2026-12-23: `make test` is not run locally, the full suite runs in CI; the authorization is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/coordinator-gate-20261223.md. The record is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t25-offline-suite.txt. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (3.1, 9.3).
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: e0e445be691c8a5da6aeb2eebc4ae98528bbd3d9
Diff against the start snapshot: /tmp/review-issue1402/T25-diff-r2-1.patch; read it, and read the live file tests/review/test_review_handoff_layers.py under /home/coder/workspaces/worktrees/IronClaude/issue-1402 and the source files it checks. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T25-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F25.1 sev=blocking trigger=B4 ac=scope at=tests/review/test_review_handoff_layers.py:62 anchor="with the single exception of the lazy registration of the `eval` group at the end of `handoff_cmd.py`" chk=n,n,n,y family=layer-exception-too-wide fix=exempt only the import inside _LazyEval covers="with the single exception of the lazy registration of the `eval` group at the end of `handoff_cmd.py`" first=A1 origin=new: any function of handoff_cmd.py may import the eval group and the test still passes.
Saved-probe re-check hit locations (may be empty): tests/review/test_review_handoff_layers.py, the exemption lines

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
Number new findings from F25.3. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
