b93d7b087fa4660e54d46b8c70a03d89e026b6cc
Review one task for spec compliance.

Task brief: Task 2: Hand the single paid run to the coordinator and collect its evidence. Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/TASK-WF-issue1332RunTheE-20261222-190926.md (Task 2 section, lines 43 to 63; read it). Covers REQ-1332001. The executing session starts no paid run; it writes ./artifacts/t2-run-command.md for the coordinator, who runs it once; when ./artifacts/t2-paid-run.log ends with pytest's summary line and an `exit status: <n>` line, the task checks the log and records `git status --short -- src tests` in ./artifacts/t2-git-status.txt.
Acceptance criteria (AC ids):
T2.AC1: When Task 1 recorded `ready`, `./artifacts/t2-run-command.md` exists, holds the pre-run checks and the command above with both absolute paths filled in, and the command removes all seven variables of Constraints; when Task 1 recorded `blocked`, it holds only `not run: <reason from Task 1>`. Criteria 2 to 5 apply only when Task 1 recorded `ready`.
T2.AC2: A finished run is present before the plan goes on: the log ends with pytest's own summary line and the line `exit status: <n>`, and its first lines hold the starting-state checks, all of which passed.
T2.AC3: A run whose suite fixture errored (for example the launcher is missing) counts as finished when the log shows every case as `error`: no `<case>.json` and no `overlay-hashes.json` is then required, and the failure text stays in the log for Task 5.
T2.AC4: The paid suite was started once, by the coordinator, and not by the executing session; the evidence folder was empty when it started.
T2.AC5: `./artifacts/t2-git-status.txt` shows no changed or new file under `src/` or `tests/`.
T2.AC6: When the evidence is missing the task is reported as blocked and never as passed.
(`./artifacts/` means the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/.)

Global constraints: Plan "## Constraints" (read the plan file above, lines 17 to 25). Items: no product code, harness, sweep or assertion is edited; the paid suite is started exactly once, by the coordinator, not by the executing session (the coordinator told the executing session in its message that it ran step A and step B once; the file system cannot show who typed the command); after a harness error, a failed case, an errored case, a stop rule or a skip no second paid run is made and nothing is fixed, the result is recorded; a default-cap run means none of seven inherited variables reaches it; raw run evidence goes to the git-ignored folder `.dev/eval-runs/issue-1332-paid-run/` and is never staged; skipped or errored cases are never reported as a pass.
Start sha: b93d7b087fa4660e54d46b8c70a03d89e026b6cc
Diff against the start snapshot: Files this task produced or received, all new and untracked, read each in full: (1) /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-run-command.md (written by the executing session); (2) /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-paid-run.log (written by the coordinator's run: 227 lines, starting-state checks on lines 1 to 8, pytest summary near line 226, last line `exit status: 1`); (3) /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t2-git-status.txt (written by the executing session: the output of `git status --short -- src tests`, empty); and the git-ignored evidence folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/eval-runs/issue-1332-paid-run/ (C0.json to C4.json, overlay-hashes.json, relay-messages.txt, screens/, transcripts/; look with the file tools, do not copy secrets into your answer). The task's outcome is the state of the run (two cases failed, one of them at budget admission, two skipped); judge only the criteria above, which ask for a finished run and its checks, not for a passing suite. `git diff b93d7b087fa4660e54d46b8c70a03d89e026b6cc -- src tests` is empty. The executor also appended ledger lines to progress.md (ledger, not a task file).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T19:12:54Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332. call codegraph only when index_state: fresh, never to widen scope. Q2b: this task changed no symbol, so no dependents were listed (Grep/Read floor).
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
