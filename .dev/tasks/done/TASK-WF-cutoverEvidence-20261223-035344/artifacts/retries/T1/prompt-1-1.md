9db47a437ee9b117b6fb972d696ebc24c2349fc0
Review one task for spec compliance.

Task brief: Task 1: Add the live cutover rows to the runbook results table. The task text is in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/TASK-WF-cutoverEvidence-20261223-035344.md lines 27 to 47 (read them); its acceptance criteria, in source order, are T1.AC1 = "`uv run pytest tests/engine/test_runbook.py -q` passes, and the new assertions fail against the runbook before the edit; `./artifacts/t1-red-green.md` records both runs.", T1.AC2 = "Every changed or added row says its date, whether it was read or reported, and its source; no row states a wake from the merged code unless the `events/` folder held one at the time of the reading.", T1.AC3 = "`./artifacts/t1-host-readings.txt` holds the output behind each "read" statement." Explicit task instructions added by the coordinator when starting the run, quoted: "Two authorized additions in Task 1 for your Medium gaps F2 and F3: add the missing sentence about what else stops working while the inbox source is unscanned, and read the fact F3 names before stating it, with its output saved. Facts from me, to be marked as reported by the coordinator: I received and handled wakes from the merged code, events 873423d889fd6e6d, 895248cecdf8001e and d3acbbf8374ce81e, on 2026-12-23 (run notes); the cron line's binary changed on 2026-12-23 at about 03:32Z from the installed release to the Coordinator checkout, on the owner's go, for the Decide trial, planned until 2027-01-06, so say 'today' with its date." The files under ./artifacts/ are in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/artifacts/ (read t1-red-green.md, t1-red.log, t1-green.log and t1-host-readings.txt).
Global constraints: the plan's `## Constraints` section, lines 17 to 23 of the plan file named above (read them).
Start sha: 9db47a437ee9b117b6fb972d696ebc24c2349fc0
Diff against the start snapshot: the diff is saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/artifacts/review-inputs/T1-diff-1-1.txt (106 lines, `git diff` of docs/developer-guide/sweep-engine-runbook.md and tests/engine/test_runbook.py against the start snapshot; read it in full). Untracked files in the touched set: the four files under ./artifacts/ named in the task brief (read them). Codegraph context: index_state: fresh, checked_at: 2026-12-23T04:05:40Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no production code was changed (a document and its test), so no dependents are listed.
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
