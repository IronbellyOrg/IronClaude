aa747c764791a2554f0528614c239ddba942ceda
Review one task for spec compliance.

Task brief: Task 8 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 132-145 (heading "## Task 8: Run V-8 and the session sweep, and post the result on #706", its body and its four Acceptance criteria bullets, numbered T8.AC1 to T8.AC4 in source order; Covers: REQ-1172004). Read those lines. Read merged-requirements FR-014 to FR-016 in .dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/merged-requirements.md for the outcome table.
Global constraints: the "## Constraints" section of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 17-33. Read those lines.
Start sha: aa747c764791a2554f0528614c239ddba942ceda
Diff against the start snapshot: the task edited one file in the touched set, /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md: the section "## V-8 and sweep" (read it in full). Outside the repository it posted one GitHub comment, https://github.com/IronbellyOrg/IronClaude/issues/706#issuecomment-7600659289 (read it with gh api repos/IronbellyOrg/IronClaude/issues/comments/7600659289 --jq .body), from the draft /tmp/t1172.UfQSBbyD/drafts/706.md. Raw evidence in /tmp/t1172.UfQSBbyD (read-only): v8-before.json, v8-after.json, v8-runset-before.txt, v8-runset-after.txt, v8-scope-runs.txt, v8-obs-ids.txt, v8-sweep-ids.txt, sweep-stderr.txt, actions.log. The sweep file is /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/sweeps/latest.json: read it only with jq on named keys (scope, summary, rows[].row_id, rows[].class, rows[].rule, rows[].notes, rows[].safe_to_close, worktrees[].removable, worktrees[].removable_reason); never project asks or waiting. The task also restored 4 tracked files under .dev/sweeps with git checkout after the sweep deleted them (see the finding paragraph). No tracked file is changed now. Codegraph context: index_state fresh, checked_at 2026-12-10T19:33:09Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1172; call codegraph only when index_state: fresh, never to widen scope. Q2b: no product code symbol changed; no dependents.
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
