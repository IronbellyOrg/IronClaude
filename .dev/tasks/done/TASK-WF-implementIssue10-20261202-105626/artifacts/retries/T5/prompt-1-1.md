cc78ee49fd662517bbea15481ce1ded5fba0e472
Review one task for spec compliance.

Task brief: Task 5: Add the waiting-for-pull-requests section. Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "Waiting for pull requests". Make a table with one row per pull request, using the state read in ./artifacts/t1-evidence.md: 1075 (issue 1010, RP-13 none-proven retest record), 1074 (1009, RP-12 cross-caller plan package), 1073 (1007, RP-10 opt-in panel-engine plan package), 1072 (1006, RP-9 telemetry plan package), 1071 (1004, RP-7 stoprule-verification plan package), 1070 (1003, RP-6 prose-fold and loop-test plan package), 1068 (1002, RP-5 shared-finding-model plan package), 1067 (1001, RP-4 decision and plan record), 1064 (1000, RP-3 tasklist-experiment inventory). For each still-open pull request write "waiting for pull request N" and what it would change in this record; for any that has merged since, write the merge commit and say it is now in integration. Add one short list of claims this record does not make: that RP-4 or RP-13 evidence is integrated, that plan-only children are implemented, and that the final baseline covers the changes in open pull requests. Add one line that pull requests 951 and 953 move gate inputs and were open at capture time (state from the evidence file), and that the coordinator reruns this step after the merges. (The package folder is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/ and holds ./artifacts/t1-evidence.md.)
Acceptance criteria:
T5.AC1: All nine chain pull request numbers appear, each with its state from ./artifacts/t1-evidence.md and the exact words "waiting for pull request N" for each one that is still open.
T5.AC2: The list of claims the record does not make is present and names RP-4, RP-13 and plan-only children.
T5.AC3: Pull requests 951 and 953 are mentioned with their captured state.
Global constraints: - The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.

Start sha: cc78ee49fd662517bbea15481ce1ded5fba0e472
Diff against the start snapshot: the section "Waiting for pull requests" appended to /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/research/review-panel-unify/rp-14-closeout-record.md (the file is new and untracked; the text before the line "## Waiting for pull requests" was written by earlier tasks and is not under review; read the real current file, the section starts at that heading and ends at the end of the file; the file is long because Task 4 pasted two inventories, so read from the heading on). The captured states are in /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/artifacts/t1-evidence.md (sections "Pull request N").
Codegraph context: index_state: fresh; checked_at: 2026-12-02T13:16:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1011; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1011. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task changes no symbol, so there are no dependents.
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
