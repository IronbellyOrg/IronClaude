2137dd561658530869c755bf7e71de6ff3b8e541
Review one task for spec compliance.

Task brief: Task 7: Add the G-A section and close out the record. Append to `.dev/research/review-panel-unify/rp-14-closeout-record.md` the section "G-A baseline gate": the five commands, their results from ./artifacts/t6-ga.log, the integration commit hash, and one sentence saying how this result relates to RP-1's historical 1325 passed, 1 skipped (a fresh result, not a copy of it). End with a short "Status" line that says which of AC4, AC5, AC6 and AC8 are fully recorded now and which parts wait for pull requests, quoting the "waiting for pull request N" rows. Then check the whole record for secrets and personal data and for any sentence that calls unmerged work done. (The package folder is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/.)
Acceptance criteria:
T7.AC1: The record has the sections AC4 and Gate C, AC5 and AC8, AC6, Waiting for pull requests, G-A baseline gate, and a final Status line.
T7.AC2: After the Task 6 rebase, `git add` of the record and of `.dev/tasks` (staging is not committing), then `git diff --cached --name-only` lists `.dev/research/review-panel-unify/rp-14-closeout-record.md` and, apart from paths under `.dev/tasks/`, nothing else; and `git status --short` shows no unstaged change to a tracked file and no untracked path, except paths under `.dev/tasks/` and `.dev/issues/1011/` (the issue's own working folder, not part of the change).
T7.AC3: The record is within about 150 changed lines, or the source of the extra length is stated in one line.
T7.AC4: The Status line names each of the four items with "recorded" or "waiting for pull request N", never "complete" for an item that depends on an open pull request.
Global constraints: - The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.

Start sha: 2137dd561658530869c755bf7e71de6ff3b8e541
Diff against the start snapshot: the sections "G-A baseline gate" and "Status" appended to /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/research/review-panel-unify/rp-14-closeout-record.md (the file is new; the text before the line "## G-A baseline gate" was written and reviewed by earlier tasks; read the real current file, the new sections are the last two; the whole record is about 814 lines because Task 4 pasted the two inventory blocks, lines 51-324 and 330-763). Results come from /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/artifacts/t6-ga.log. The orchestrator already ran `git add` of the record and of `.dev/tasks` (staging is not committing; nothing is committed yet), so check AC2 yourself with the read-only `git diff --cached --name-only` and `git status --short`. About the "Task 6 rebase" wording: HEAD already holds `origin/integration` through the coordinator's merge commit on the branch, so no rebase was run (the branch is published as pull request 1076 and the coordinator forbade a force push). Also check the whole record for secrets and personal data, and for any sentence that calls unmerged work done, as the task says.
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
