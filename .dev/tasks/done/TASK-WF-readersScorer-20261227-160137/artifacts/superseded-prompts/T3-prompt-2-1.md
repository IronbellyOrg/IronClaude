72ae7a235fb5e74f28680b15ff420dfcc2334e3d
Review one task for spec compliance.

Task brief: Task T3 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-readersScorer-20261227-160137/TASK-WF-readersScorer-20261227-160137.md (the section "Task 3" with its acceptance criteria bullets, AC ids T3.AC1 onward in order).
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 72ae7a235fb5e74f28680b15ff420dfcc2334e3d
Diff against the start snapshot: read /tmp/sc1672/p05-t3.diff (proof.py and tests/test_proof.py) under /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/. score.py and readers.py belong to Tasks 1 and 2, already reviewed. 257 folder tests, ruff on the folder and make lint passed in the implementer's run; the new tests failed (6 failures) before the code. Saved run summaries: t3-test-1.md (folder tests, with the time), t3-lint-1.md (ruff on the folder) and t3-lint-2.md (make lint) in the package artifacts folder, one level above the retry folders. Codegraph context: none; use Grep and Read only.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B1 ac=T3.AC4 at=.dev/tasks/to-do/TASK-WF-readersScorer-20261227-160137/TASK-WF-readersScorer-20261227-160137.md:100 anchor="The folder tests pass in under 60 seconds" chk=y,n,n,n family=unrecorded-test-time fix=run the folder tests and record the printed time first=A1 origin=unknown: no run time for the folder tests was recorded.
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed (one status line each). Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
