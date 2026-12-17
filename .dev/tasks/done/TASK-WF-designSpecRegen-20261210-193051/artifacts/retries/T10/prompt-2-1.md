6972cb8d7ab1ccfff24b6c8d655b8384fa627ba2
Review one task for spec compliance.

Task brief: Task 10 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 161-173 (heading "## Task 10: File each high or medium finding and each code gap", its body and its three Acceptance criteria bullets, numbered T10.AC1 to T10.AC3 in source order; Covers: REQ-1172003, REQ-1172004). Read those lines, and merged-requirements FR-017 and FR-018 in .dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/merged-requirements.md.
Global constraints: the "## Constraints" section of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md, lines 17-33. Read those lines.
Start sha: 6972cb8d7ab1ccfff24b6c8d655b8384fa627ba2
Diff against the start snapshot: the task edited one file in the touched set, /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md: the section "## Findings" (read it in full; read the rest of the record to check that every finding of Tasks 2 to 9 is collected). Outside the repository it filed https://github.com/IronbellyOrg/IronClaude/issues/1278 and https://github.com/IronbellyOrg/IronClaude/issues/1279 (read them read-only with gh issue view <n> --repo IronbellyOrg/IronClaude --json title,body,createdAt). Drafts: /tmp/t1172.UfQSBbyD/drafts/bug-1.md and bug-2.md; log /tmp/t1172.UfQSBbyD/actions.log. No tracked file changed. Codegraph context: index_state fresh, checked_at 2026-12-10T19:33:09Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1172; call codegraph only when index_state: fresh, never to widen scope. Q2b: no product code symbol changed; no dependents.
Delta diff from the previous reviewed tree (empty on the first review): the record is unchanged since the previous review; the fix edited /tmp/t1172.UfQSBbyD/drafts/bug-2.md (one added bullet starting 'Requirement affected:') and replaced the body of https://github.com/IronbellyOrg/IronClaude/issues/1279 from that draft with gh issue edit --body-file after a leak-gate pass (see the last lines of /tmp/t1172.UfQSBbyD/actions.log)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=/tmp/t1172.UfQSBbyD/drafts/bug-2.md:1 anchor="the revision, UTC time, safe reproduction commands, expected and observed result, the affected requirement, text-free evidence (counts and ids), a regression expectation and whether it was seen once or repeated" chk=n,n,n,y family=bug-body-fields fix=Add a line naming the affected requirement to the #1279 draft, rerun the leak gate, edit the issue body from the draft. first=A1 origin=new: #1279 has no line naming the requirement it affects.
Saved-probe re-check hit locations (may be empty): grep -n -i requirement over drafts/bug-1.md and drafts/bug-2.md: one hit in each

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
