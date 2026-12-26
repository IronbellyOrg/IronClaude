0e9be9c8464e14224af8001b77531a42e1af130f
Review one task for spec compliance.

Task brief: Task 1 of the plan, lines 35 to 50 of /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/TASK-WF-issue1673Part02O-20261226-003555.md (read them: the task text and its nine acceptance criteria, ids T1.AC1 to T1.AC9 in the order written). The two test logs the criteria name are /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t1-red.log and t1-green.log in the same folder.
Global constraints: the `## Constraints` section of the plan, lines 17 to 31 of /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/TASK-WF-issue1673Part02O-20261226-003555.md (read them)
Start sha: 0e9be9c8464e14224af8001b77531a42e1af130f
Diff against the start snapshot: saved as /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t1-diff.patch (read it; both delivery files are new in this task, so it holds their full text). For line numbers read the files themselves: /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/collect.py and test_collect.py in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): saved as /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/tasks/to-do/TASK-WF-issue1673Part02O-20261226-003555/artifacts/t1-delta-3.patch (read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:184 anchor="each field name is read in one place" chk=n,n,n,y family=field-read-twice fix=add one small helper that raises when the GraphQL reply has `errors` and otherwise returns `data`, and call it from both `_page_items` and `_single_value` covers="each field name is read in one place" first=A1 origin=new: The GitHub reply fields `errors` and `data` are each read in two places (lines 165 and 167, then 184 and 186). If the first real run shows a different field name, it has to be changed twice.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:282 anchor="a reply that lacks a field the parser needs counts as a failed read" chk=n,n,n,y family=readback-shown-complete fix=in the `except` branch of `load_read`, when the stored state is `complete`, set the result's state to `failed` with a fixed reason word before the `break`, and add one test that damages a saved page covers="a reply that lacks a field the parser needs counts as a failed read" first=A1 origin=late: When the function that reads a saved folder back (`load_read`) cannot parse a saved page, or the page lacks a needed field, it stops silently and keeps the stored state `complete`, so it returns a shorter or empty list marked complete. I reproduced this: after damaging the one saved page, the result was `complete`, reason `ok`, items `[]`. This can happen if the parser's field names change after the first real run and older saved replies are read again. The task text also says such a list is returned "never as a shorter or empty complete list".
Saved-probe re-check hit locations (may be empty): .dev/eval-workspaces/exp-claim-preflight/collect.py:161 and :163 (the only two reads of the reply fields errors and data); .dev/eval-workspaces/exp-claim-preflight/collect.py:242, :248, :270 and :285 (every place that sets or keeps the state of a read; :285 is the break after a saved page could not be parsed)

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
