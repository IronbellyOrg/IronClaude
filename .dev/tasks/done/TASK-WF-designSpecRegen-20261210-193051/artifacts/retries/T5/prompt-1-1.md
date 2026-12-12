6ccb1a6293eb712d3b83464575a0052ddb4eeaff
Review one task for spec compliance.

Task brief: Task 5 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 88-101 (heading "## Task 5: Run the fresh-question check and the consuming-read guard", its body and its four Acceptance criteria bullets, numbered T5.AC1 to T5.AC4 in source order; Covers: REQ-1172001, REQ-1172003). Read those lines. The owner's chat answers are not visible to you; the orchestrator states that for each of the two screen looks the owner pasted the dashboard screen text and then answered "Closed" to a follow-up question, and that the go allowed one reply.
Global constraints: the "## Constraints" section of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 17-33. Read those lines.
Start sha: 6ccb1a6293eb712d3b83464575a0052ddb4eeaff
Diff against the start snapshot: the task edited one file in the touched set, /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md: the section "## Fresh" and the criterion (b) rows for register lines :37 and :47 plus the closing count line of that section (read them in full). Raw evidence outside the repository in /tmp/t1172.UfQSBbyD (read-only): p2-r0.json to p2-r3.json, p2-chk0.out to p2-chk2.out, p2-send.out, p2-reply.out, p2-fresh.txt, p2-screen.txt, write.log, actions.log, go-runs.txt. The .out files hold message bodies: use jq on ids, ok, delivered_at, acknowledged and lengths only, never print a subject or body. Commands were sent by /tmp/rf1172/tsend.sh (read it for the wrapper form). No tracked file changed. Codegraph context: index_state fresh, checked_at 2026-12-10T19:33:09Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1172; call codegraph only when index_state: fresh, never to widen scope. Q2b: no product code symbol changed; no dependents.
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
