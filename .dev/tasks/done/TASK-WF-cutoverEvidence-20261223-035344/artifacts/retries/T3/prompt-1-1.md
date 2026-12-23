8daf5e5414368ff5766bf404ca876cd9171cbf73
Review one task for spec compliance.

Task brief: Task 3: Correct what the contract and the runbook say about rows that are gone. The task text is in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/TASK-WF-cutoverEvidence-20261223-035344.md lines 63 to 78 (read them); its acceptance criteria, in source order, are T3.AC1 = "`uv run pytest tests/skills/test_worker_contract.py -q` passes, and the new pin fails against the contract before the edit; `./artifacts/t3-red-green.md` records both runs.", T3.AC2 = "`rg -n "appeared or is gone from the sweep" src docs tests` prints no line.", T3.AC3 = "The seed-input record paragraph of the runbook says that `pr:` and `inbox:` rows are dropped without a wake.", T3.AC4 = "`uv run pytest tests/engine/test_runbook.py tests/skills/test_worker_contract.py -q`, `make lint` and `make verify-sync` pass.", T3.AC5 = "Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:175". The files under ./artifacts/ are in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/artifacts/ (read t3-red-green.md, t3-red.log, t3-green.log, t3-rg.log, t3-lint.log, t3-clean-sync.log and the last lines of t3-sync.log).
Global constraints: the plan's `## Constraints` section, lines 17 to 23 of the plan file named above (read them).
Start sha: 8daf5e5414368ff5766bf404ca876cd9171cbf73
Diff against the start snapshot: the diff is saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-cutoverEvidence-20261223-035344/artifacts/review-inputs/T3-diff-1-1.txt (`git diff` of src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py and docs/developer-guide/sweep-engine-runbook.md against the start snapshot; read it in full). Untracked files in the touched set: the t3 files under ./artifacts/ named in the task brief (read them). Codegraph context: index_state: fresh, checked_at: 2026-12-23T04:05:40Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no code was changed (a contract document, a runbook and a test), so no dependents are listed.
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
