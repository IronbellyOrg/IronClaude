eface8b61fbe844d01ca51a0ae15c45e47027e09
Review one task for spec compliance.

Task brief: Task 8 (ledger id T8) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md: read its section '## Task 8' in full (body and 'Acceptance criteria'). The AC ids are T8.AC1 to T8.AC4, the 4 acceptance bullets in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1793. Paths written as ./artifacts/ in the plan are inside the plan's folder.
Global constraints: The section '## Constraints' of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1793/.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/TASK-WF-issue1793Deliver-20261226-010113.md (read it in full; every bullet is a global constraint).
Start sha: eface8b61fbe844d01ca51a0ae15c45e47027e09
Diff against the start snapshot: saved at /tmp/sc-impl-1793-d3/T8-r2-1.diff (read it in full; it holds what this task created or changed: .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md, .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/coordinator-decisions.md). You may read the current files in the repository, and any file the diff names by path, to check line numbers and quoted lines.
Codegraph context
index_state: stale (graph:stale, changes since index unknown)
checked_at: 2026-12-26T01:07:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1793
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1793
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor; dependents not in the diff: none (this task changed no code symbol).
Delta diff from the previous reviewed tree (empty on the first review): saved at /tmp/sc-impl-1793-d3/T8-delta-2-1.diff (read it in full; the changed lines of pr-body.md since the first review, and the new record coordinator-decisions.md).
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md:17 anchor=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t4-full-run.md:7 chk=y,y,n,n family=full-run-passed fix=Say "the state the first full run ran on; one timing test failed under load and passed alone (see Not covered)". covers="The text claims no result that the records of Tasks 1 to 7 do not hold" first=A1 origin=new: The text calls the tested state of the first commit "the state the first full test run passed on". That run did not pass (1 failed, exit code 1). The coordinator accepted it, which is not the same as passing.
F1.2 sev=blocking trigger=B2 ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md:3 anchor=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/t6-after-run.md:131 chk=y,y,n,n family=behaviour-same fix=At line 3 name the one change in behaviour: the report's base and head line no longer notes that the base branch is not the default. At lines 12 and 30 replace "no step carried out" and "nothing carries out" with "no step of the skill's waves spelled out; the run before the cuts did add it". covers="The text claims no result that the records of Tasks 1 to 7 do not hold" first=A1 origin=new: Line 3 says only repeated text is removed and "what the command does stays the same"; lines 12 and 30 say nothing carried out the removed warning. The run before the cuts did carry it out and the run after did not. The removed warning was also not repeated text.
F1.3 sev=blocking trigger=B1 ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md:170 anchor="where a run ended `partial` or a check was not run, it says so" chk=y,n,n,n family=line-check-omitted fix=Add under the table: in the run after the cuts, the cited-line check for 8 of 21 findings (the test file) was not done at its step and was made up after the run. first=A1 origin=new: The table says "none (21 of 21)" and does not say that checking cited lines, one of the behaviours that must not change, was only partly done during that run (t6-after-run.md:160).
F1.4 sev=blocking trigger=B1 ac=T8.AC4 at=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md:196 anchor="The text claims no result that the records of Tasks 1 to 7 do not hold" chk=y,n,n,n family=unrecorded-claims fix=Save the coordinator's acceptance and the three plan-review facts as a record in the package and cite it, or drop the claims. first=A1 origin=new: Line 196 states three facts about the plan review and says itself they are "not from the task records". Line 30 says the coordinator accepted applying list item 4 only in part; no record of Tasks 1 to 7 holds that.
F1.5 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md:128 anchor="It holds, in this order:" chk=n,n,n,y family=section-order fix=Move the "## Line counts" section to after "## Mode checks after the cuts". first=A1 origin=new: The task orders inventory, test results, run comparison and mode checks, then line counts. The text puts line counts before test results.
Saved-probe re-check hit locations (may be empty): families full-run-passed, behaviour-same, line-check-omitted, unrecorded-claims, section-order: file .dev/tasks/to-do/TASK-WF-issue1793Deliver-20261226-010113/artifacts/pr-body.md lines [3,12,17,30,128,144,160,162,164,176,178,192,198,200,207].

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
