7813b3a63360169b7e530889dbecca8b80bebe43
Review one task for spec compliance.

Task brief: Task 1: Capture the read-only evidence file. Run `git fetch origin`, then write ./artifacts/t1-evidence.md (the package folder is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/) holding, each under its own heading with the exact command and its output: the output of `git rev-parse origin/integration`; `git log --oneline origin/integration..origin/ironbelly/shadow-runs`; `gh issue view 549 --repo IronbellyOrg/IronClaude --json state,closedAt`; `gh issue view 1010 --repo IronbellyOrg/IronClaude --json state`; `gh pr view N --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName` for N in 1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064, 953 and 951; `orca worktree list`; `git branch -a`; `git ls-tree -r --name-only origin/integration -- .dev/research/review-panel-unify`; and a listing of `.dev/archive/worktree-leftovers-20261202/` inside the Coordinator worktree (find that worktree's path in the `orca worktree list` output). Take the card answers from issue 992 with `gh issue view 992 --repo IronbellyOrg/IronClaude --json body,comments` and copy into the file only the owner's D9 and D11 answer lines with their date and words ("D9-A Close it now" and "D11-A"; settled rows S10 and S13). Leave out tokens and personal data.
Acceptance criteria:
T1.AC1: ./artifacts/t1-evidence.md exists, is non-empty and states the integration commit hash and a UTC timestamp at the top.
T1.AC2: The shadow-runs range output is present and its hash count is stated; if it differs from the 13 hashes 9874d63fb through 8994079e8, the file says which hashes are new or gone.
T1.AC3: The four removed worktrees (issue-549-rpanel, issue-997, issue-695, issue-998) are shown absent from the `orca worktree list` output, or the file says which one is still listed.
T1.AC4: Each of the eleven pull requests has its state shown, so later tasks can write "waiting for pull request N" from fact.
T1.AC5: No worktree or branch was changed by the capture: after `git fetch origin`, `git branch -a` and `orca worktree list` are taken once at the start and once at the end of Task 1. The file lists every command run, none a delete, move or worktree command, and explains any difference between the two snapshots (a remote ref moved by another session is explained, not failed).
Global constraints: Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags. No secrets, tokens or personal data in the record or in the artifacts. The record `.dev/research/review-panel-unify/rp-14-closeout-record.md` is the only product file this plan adds or changes.
Start sha: 7813b3a63360169b7e530889dbecca8b80bebe43
Diff against the start snapshot: new untracked file /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/artifacts/t1-evidence.md (read the real current file; it is the whole delivery of this task; `git status --short` shows no other change by this task).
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
