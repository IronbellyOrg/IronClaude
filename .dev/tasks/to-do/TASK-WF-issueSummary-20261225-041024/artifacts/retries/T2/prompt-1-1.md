989df9dbc0809afe8ba2b47cd06b8f7a8aa8a48d
Review one task for spec compliance.

Task brief: Task 2 (T2) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-775/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/TASK-WF-issueSummary-20261225-041024.md: read the whole section under the heading '## Task 2: State in the guide and the issue forms what cancels an approval and how to approve again'. Its AC ids are T2.AC1 to T2.AC5: the five bullets under 'Acceptance criteria:' of that section, in source order. Paths in the task that start with ./ are relative to the plan's folder. The answers to Q3 and Q4 that the task depends on are recorded in ./artifacts/t1-owner-decisions.md (Q4 takes the wording, on all three issue forms).
Global constraints: the section '## Constraints' of the same plan file; read it in full.
Start sha: 989df9dbc0809afe8ba2b47cd06b8f7a8aa8a48d
Diff against the start snapshot: the output of git diff against the start snapshot for the four changed tracked files is saved at /home/coder/workspaces/worktrees/IronClaude/issue-775/.dev/tasks/to-do/TASK-WF-issueSummary-20261225-041024/artifacts/t2-diff.patch; read it in full, and read the changed files themselves in the checkout /home/coder/workspaces/worktrees/IronClaude/issue-775 (docs/designs/issue-watcher-setup.md and the three files under .github/ISSUE_TEMPLATE/). The task also created these new untracked files in the same artifacts folder; read their full contents: t2-check-forms.py (the check script for the forms), t2-forms.log (its output), t2-tests.log (output of the test file the task names), t2-diffstat.log (output of git diff --stat). No file under src/ or tests/ was changed.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
