699683e3ad55d1cfaa36c8df8465cc9d1dd7ba0b
Review one task for spec compliance.

Task brief: Task T2 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runChecks-20261227-172021/TASK-WF-runChecks-20261227-172021.md (the section "Task 2" with its acceptance criteria bullets, AC ids T2.AC1 onward in order).
Global constraints: The "## Constraints" section of the same plan file.
Start sha: 699683e3ad55d1cfaa36c8df8465cc9d1dd7ba0b
Diff against the start snapshot: read /tmp/sc1672/p06-t2.diff (common.py, readers.py, the two rule files and test_readers.py) and the new files live.py and tests/test_live.py, under /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/. items.py is an empty placeholder that Task 3 fills; the Task 1 hunks are already reviewed. 274 folder tests passed; the new test for this fix failed before it. Saved run summaries: t2-test-2.md (folder tests after the fix), t2-lint-1.md and t2-lint-2.md in /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runChecks-20261227-172021/artifacts/. Codegraph context: none; use Grep and Read only.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-proof-checks/live.py:74 anchor="Text sent to a model or saved passes `superclaude.cli.evidence.secrets.redact`." chk=n,n,n,y family=saved-reply-redaction fix=save the reply text through the evidence redactor in readers.py first=A1 origin=unknown: model reply text is saved without passing the secret filter the plan names.
Saved-probe re-check hit locations (may be empty): 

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
