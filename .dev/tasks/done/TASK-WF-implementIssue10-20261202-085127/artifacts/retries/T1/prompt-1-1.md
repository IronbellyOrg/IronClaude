4128862a4c5fff4dd76e0e892b1e5de7900b12e3
Review one task for spec compliance.

Task brief: Task 1 (T1): Run the stoprule tests and confirm review cap 3. Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1004/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-085127/TASK-WF-implementIssue10-20261202-085127.md, section "## Task 1" (read it; its Acceptance criteria are T1.AC1 to T1.AC3 in source order):
T1.AC1: `./artifacts/g2-stoprule-tests.log` holds the full pytest output of both files and the exit code, and shows zero failures; any failing test id is listed at the top and the plan stops there.
T1.AC2: The same file quotes the script's default cap (3) and the command's cap sentence, each with its repo-relative path and line number read in this run.
T1.AC3: `git status --short` shows no change under `src/`, `plugins/` or `tests/`.
The task body also requires the log header to hold the baseline checks (git fetch, origin/integration hash, HEAD hash, the three exit codes or outputs) and a recorded verdict (current or stale).
Global constraints: Plan "## Constraints": Change no file under `src/`, `plugins/` or `tests/`; the outputs of this plan are evidence files under `./artifacts/` only. If a stoprule test fails, stop the plan, record the failing test ids, and change no product file. Post nothing on any GitHub issue; touch nothing on issues 550, 877, 733, 734 or 890.
Start sha: 4128862a4c5fff4dd76e0e892b1e5de7900b12e3
Diff against the start snapshot: The only change since the start snapshot is one new untracked file, `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-085127/artifacts/g2-stoprule-tests.log` (read its full contents), plus an append-only ledger and `artifacts/` bookkeeping under the same package. `git diff 4128862a4c5fff4dd76e0e892b1e5de7900b12e3 -- src plugins tests` is empty. Codegraph context: index_state=fresh, checked_at=2026-12-02T13:10Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1004, projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1004; call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol changed, no dependents.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
