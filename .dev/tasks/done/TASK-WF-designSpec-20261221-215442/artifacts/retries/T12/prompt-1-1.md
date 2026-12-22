a1d27a14cdcf1236155d548e0e98b525c5e85fa5
Review one task for spec compliance.

Task brief: Task 12: Add the coordinator inbox source, or record it as blocked. The full task text is in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/TASK-WF-designSpec-20261221-215442.md lines 241 to 260. Its acceptance criteria, in source order, are: T12.AC1 = "`./artifacts/t12-peek-scope.md` exists with the quoted command output and the chosen branch." T12.AC2 = "Built branch: tests in `tests/sweep/` and `tests/coord_watch/test_changes.py` cover own-wake exclusion, acknowledgement is not a change, the read never marks a message read, and a failed read never blocks the first seed." T12.AC3 = "Blocked branch: a test in `tests/engine/test_runbook.py` and one in `tests/engine/test_cli.py` assert the blocked row and status line." T12.AC4 = "`./artifacts/t12-red-green.md` records the failing and the passing run of each new test of the chosen branch." T12.AC5 = "`uv run pytest tests/sweep tests/coord_watch tests/engine -q` passes." T12.AC6 = "Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181" Task text, verbatim:

## Task 12: Add the coordinator inbox source, or record it as blocked

Depends on: Task 8, Task 9, Task 10, Task 11

Covers: REQ-1347002

The runbook's X-006 record shows Orca has a non-consuming inbox read (`check --peek --json`, `docs/developer-guide/sweep-engine-runbook.md` row at line 24). First run the read-only commands `orca orchestration check --help` and `orca orchestration run-list --json` (resolve the Orca command as the repository's tests and `src/superclaude/cli/coord_watch/policy.py` do) and write to `./artifacts/t12-peek-scope.md` whether the peek can be scoped to the coordinator Run's mailbox from a process that has no terminal, quoting the command output. Then do exactly one of two things.

If the peek can be scoped: add `src/superclaude/cli/sweep/inbox_source.py` with its own allowlist tuple (peek only, never a consuming read), rows `inbox:<message id>` that are add-only (a message leaving the inbox by acknowledgement is never a change), messages whose sender is `coord-watch` or `ask-relay` excluded (the wake is itself an inbox message), the kind `inbox_new`, which Task 5 already added to `KIND_ORDER` as an urgent kind (do not add it again, F5) (rows with the `inbox:` prefix are exempt from the class rule of Task 5), a one-line body per message, and the same unknown-coverage and no-seed-block rules as Task 11.

If it cannot: do not build the source; record it as `blocked` with the artifact's evidence in the runbook (`docs/developer-guide/sweep-engine-runbook.md`) and show it in `engine status` (`src/superclaude/cli/engine/cli.py`), never built on a consuming read and never reported as complete. `tests/engine/test_cli.py` line 471 pins three module rows: show the blocked line outside the module list, or change that pin and say why in the test.

Acceptance criteria:
- `./artifacts/t12-peek-scope.md` exists with the quoted command output and the chosen branch.
- Built branch: tests in `tests/sweep/` and `tests/coord_watch/test_changes.py` cover own-wake exclusion, acknowledgement is not a change, the read never marks a message read, and a failed read never blocks the first seed.
- Blocked branch: a test in `tests/engine/test_runbook.py` and one in `tests/engine/test_cli.py` assert the blocked row and status line.
- `./artifacts/t12-red-green.md` records the failing and the passing run of each new test of the chosen branch.
- `uv run pytest tests/sweep tests/coord_watch tests/engine -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/engine/cli.py:181

Global constraints: - Plan only for the executor's code work: no task installs or edits a cron line, sends a message to a Run, posts to GitHub or restarts a host. Those host steps (design section 5, steps L0 to L6) belong to the coordinator under the owner's typed go; the runbook rows written here record what the coordinator reports and mark it as reported.
- Edit repo-relative paths under `src/superclaude/`, `tests/` and `docs/` only. The contract lives in `src/superclaude/core/WORKER-CONTRACT.md`: edit that file, never an installed or `.claude/` copy.
- The owner's scope answers are settled (everything in the coordinator's 2026-12-21 comment is in scope, the watcher is on, the in-chat prompt is retired, the seeding block gets a fix and a test). Host facts reported by the coordinator are UNVERIFIED by this plan.
- Defaults the tasks use for the open design questions (design section 9): a new row in a terminal ask stays frozen because the ask relay delivers asks (Q-D1); the live engine line keeps no `--module` flag so the `asks` module keeps running, because it is the live ask safety net, not a retired module (Q-D2); the inbox source is the last source built (Q-D3); the coordinator's start-up health read is one read per session start, not a recurring prompt (Q-D5); the pull-request source compares membership only (Q-D6). A different answer from the coordinator changes only the task named in each default.
- Deferred, with no task here: the four owner additions of 2026-12-03 (a merged-pull-request check, a claim-without-worktree check, terminal-read timeouts, dropping the implement-finished watcher) wait until the coordinator says which of its follow-up items 5, 6 and 7 is which (Q-D4); Coder issue 725 (the boot-time cron line) is another worker's job; removing the ask relay from the module registry belongs to issue 1399.
- Departures from the design text in the source, made on purpose after the first review (the source's final section lists the findings): the pull-request source reads once with one limit constant of 300 and never pages (the design's "3 pages of 100" cannot be met, because `gh pr list` has no page flag); the repository name comes from the sweep's allowed config read, not from `git remote get-url origin`; a held row is stored in both the baseline and the snapshot. The owner-facing design file under `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/` still says 3 pages and is not edited here.
- Reading of the plan gate, clause (a) of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`: a task needs a real Start state bullet when it changes how a tick or a session is launched (Task 2, Task 13); a task that changes only what a running module reads or writes, or only printed output, uses the opt-out that says the launch path is unchanged (Tasks 3 to 8, 11 and 12; F8, because Tasks 3, 4 and 11 change what the cron-run tick reads or writes, and Task 11 adds a gh process inside the sweep module's own call path); Task 9 uses the opt-out that says it reads no runtime id at start, which is true because its discovery runs only the `orca repo list` read (`src/superclaude/cli/engine/discover.py` lines 118 to 134). The wake and fault-notice texts are output of a running module, not an automation's prompt.
- Every new test is shown to fail before the change it pins (or, for a test of behaviour that already exists, to fail under a temporary mutation), and both runs are recorded in `./artifacts/t<N>-red-green.md` of the task that adds the test.
- Test names in this plan are proposals; keep them unless a name clashes. Where a task changes an existing test, it names the test and what changes.
Start sha: a1d27a14cdcf1236155d548e0e98b525c5e85fa5
Diff against the start snapshot: the diff is saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/review-inputs/T12-diff-1-1.txt (read it in full; it holds `git diff` against the start snapshot of the touched paths, and the full text of any new untracked file in them). Package artifacts the task writes are under /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/ (read the ones the AC cite). Codegraph context: index_state: fresh, checked_at: 2026-12-21T22:14:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents of the sweep SPEC allowlist (engine allowlist.py, module.py), of detect (changes.py) and of the sweep row builders (classify.py, report.py) are covered by tests/sweep, tests/coord_watch and tests/engine; the three existing pins edited are listed in the diff.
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
