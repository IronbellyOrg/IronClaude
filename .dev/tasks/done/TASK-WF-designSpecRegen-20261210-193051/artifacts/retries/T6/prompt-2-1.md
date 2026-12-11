18cea67617b1ad9b325529d34b9999a9d1567bf8
Review one task for spec compliance.

Task brief: Task 6 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 102-117 (heading "## Task 6: Run the three burst phases", its body and its four Acceptance criteria bullets, numbered T6.AC1 to T6.AC4 in source order; Covers: REQ-1172001, REQ-1172002). Read those lines. The owner's chat answers are not visible to you; the orchestrator states that after each burst the owner pasted the dashboard screen text (B1: 60 rows, no window-full notice; B2 and B3: notice "window full: older questions may be missing" with the line "questions shown 70 of 100 (oldest first; 30 newer not shown; e exports all)"), and answered "Closed, go" before B2 and before B3.
Global constraints: the "## Constraints" section of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 17-33. Read those lines.
Start sha: 18cea67617b1ad9b325529d34b9999a9d1567bf8
Diff against the start snapshot: the task edited one file in the touched set, /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md: the section "## Bursts" and the criterion (b) rows for register lines :33, :34, :51 and :60 plus the closing count line of that section (read them in full). Raw evidence outside the repository in /tmp/t1172.UfQSBbyD (read-only): b<k>-create.out, b<k>-r0.json, b<k>-r1.json, b<k>-send.out (and its escape-stripped copy b<k>-send.clean), b<k>-chk.out (and b<k>-chk.clean), b<k>-times.txt, b<k>-S.txt, b<k>-R.txt, b<k>-lost.txt, b<k>-sent.txt for k = 1, 2, 3; p2-reply.out; write.log; go-runs.txt; actions.log. The .out and .clean files hold message bodies: use jq on ids, ok, type, created_at, delivered_at and lengths only, never print a subject or body. The bursts ran by /tmp/rf1172/burst.sh and were counted by /tmp/rf1172/bcount.sh (read both). No tracked file changed. Codegraph context: index_state fresh, checked_at 2026-12-10T19:33:09Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1172; call codegraph only when index_state: fresh, never to widen scope. Q2b: no product code symbol changed; no dependents.
Delta diff from the previous reviewed tree (empty on the first review): the orchestrator saved it at /tmp/rf1172/t6-delta.diff (plain diff of the record between the previous reviewed tree and now; read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/observe/parse.py:557-558 anchor="raw.get(\"type\") != QUESTION_TYPE" chk=n,y,n,n family=crit-b-filter-claim fix=Narrow the :34 row: the run showed the 100-row cap on a questions-only Run, not a server-side type filter or cap-after-filter; or take a direct check --all --types question read in the steady Run. first=A1 origin=new: The :34 row claims "confirmed by this run" from the R3 observe read, but the observer itself drops non-question rows, so the server filter is not shown.
Saved-probe re-check hit locations (may be empty): record lines 171, 175, 180, 184, 193 (rows still marked confirmed by this run); src/superclaude/cli/observe/parse.py:557-558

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
