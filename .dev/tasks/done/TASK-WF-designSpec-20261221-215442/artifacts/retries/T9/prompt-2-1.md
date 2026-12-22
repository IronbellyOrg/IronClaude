84562d967369bbb34c0a95604fe32808d7a7e7f0
Review one task for spec compliance.

Task brief: Task 9: Add engine status --workspace with one block per project. The full task text is in /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/TASK-WF-designSpec-20261221-215442.md lines 191 to 204. Its acceptance criteria, in source order, are: T9.AC1 = "New tests in `tests/engine/test_cli.py` for one project, many projects and zero projects (zero exits nonzero with a fault line), and `test_status_workspace_never_runs_a_planted_orca` (a fake `orca` placed in the working folder and in the workspace is never run; model it on the existing tick tests `tests/engine/test_workspace.py` lines 297, 332 and 356, which already pin that discovery never runs an `orca` found in the controller's own folder). `./artifacts/t9-red-green.md` records the failing and the passing run of each. The planted-executable safety point was read, not run, when this plan was written." T9.AC2 = "`status --root` output and JSON are byte-identical to the output after Task 8 for the same state (a test pins this against the Task 8 output)." T9.AC3 = "`tests/engine/test_discover.py` and `tests/engine/test_workspace.py` still pass; `uv run pytest tests/engine -q` passes." T9.AC4 = "Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:173" Task text, verbatim:

## Task 9: Add engine status --workspace with one block per project

Depends on: Task 8

Covers: REQ-1347002

Add `--workspace <folder>` to `status_command` (`src/superclaude/cli/engine/cli.py` lines 173 to 199), mutually exclusive with `--root`. First read `src/superclaude/cli/engine/discover.py` (the default runner at lines 118 to 123, `discover` at lines 189 to 212) and `src/superclaude/cli/engine/workspace.py` (`_isolated_orca` at lines 117 to 118 and its use at lines 267 to 270, `run_workspace` at line 242) to reuse the same project discovery the tick uses. Call discovery only through `_isolated_orca(workspace)` (a filtered environment and the worker's folder), never through the default runner, so a read-only status command cannot run an `orca` executable found in the caller's path or folder. Output one block per discovered project with the same per-module rows as Task 8; the JSON shape is `{projects: [{root, modules: [...]}]}`, and the existing `--root` JSON shape does not change. A workspace with zero ready projects prints a fault and exits nonzero, never an empty table. A project without a coordinator Run shows `run_mismatch` as the module record says today.

Acceptance criteria:
- New tests in `tests/engine/test_cli.py` for one project, many projects and zero projects (zero exits nonzero with a fault line), and `test_status_workspace_never_runs_a_planted_orca` (a fake `orca` placed in the working folder and in the workspace is never run; model it on the existing tick tests `tests/engine/test_workspace.py` lines 297, 332 and 356, which already pin that discovery never runs an `orca` found in the controller's own folder). `./artifacts/t9-red-green.md` records the failing and the passing run of each. The planted-executable safety point was read, not run, when this plan was written.
- `status --root` output and JSON are byte-identical to the output after Task 8 for the same state (a test pins this against the Task 8 output).
- `tests/engine/test_discover.py` and `tests/engine/test_workspace.py` still pass; `uv run pytest tests/engine -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/engine/cli.py:173

Global constraints: - Plan only for the executor's code work: no task installs or edits a cron line, sends a message to a Run, posts to GitHub or restarts a host. Those host steps (design section 5, steps L0 to L6) belong to the coordinator under the owner's typed go; the runbook rows written here record what the coordinator reports and mark it as reported.
- Edit repo-relative paths under `src/superclaude/`, `tests/` and `docs/` only. The contract lives in `src/superclaude/core/WORKER-CONTRACT.md`: edit that file, never an installed or `.claude/` copy.
- The owner's scope answers are settled (everything in the coordinator's 2026-12-21 comment is in scope, the watcher is on, the in-chat prompt is retired, the seeding block gets a fix and a test). Host facts reported by the coordinator are UNVERIFIED by this plan.
- Defaults the tasks use for the open design questions (design section 9): a new row in a terminal ask stays frozen because the ask relay delivers asks (Q-D1); the live engine line keeps no `--module` flag so the `asks` module keeps running, because it is the live ask safety net, not a retired module (Q-D2); the inbox source is the last source built (Q-D3); the coordinator's start-up health read is one read per session start, not a recurring prompt (Q-D5); the pull-request source compares membership only (Q-D6). A different answer from the coordinator changes only the task named in each default.
- Deferred, with no task here: the four owner additions of 2026-12-03 (a merged-pull-request check, a claim-without-worktree check, terminal-read timeouts, dropping the implement-finished watcher) wait until the coordinator says which of its follow-up items 5, 6 and 7 is which (Q-D4); Coder issue 725 (the boot-time cron line) is another worker's job; removing the ask relay from the module registry belongs to issue 1399.
- Departures from the design text in the source, made on purpose after the first review (the source's final section lists the findings): the pull-request source reads once with one limit constant of 300 and never pages (the design's "3 pages of 100" cannot be met, because `gh pr list` has no page flag); the repository name comes from the sweep's allowed config read, not from `git remote get-url origin`; a held row is stored in both the baseline and the snapshot. The owner-facing design file under `.dev/brainstorms/20261221-183837-sweep-engine-stage-2/` still says 3 pages and is not edited here.
- Reading of the plan gate, clause (a) of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`: a task needs a real Start state bullet when it changes how a tick or a session is launched (Task 2, Task 13); a task that changes only what a running module reads or writes, or only printed output, uses the opt-out that says the launch path is unchanged (Tasks 3 to 8, 11 and 12; F8, because Tasks 3, 4 and 11 change what the cron-run tick reads or writes, and Task 11 adds a gh process inside the sweep module's own call path); Task 9 uses the opt-out that says it reads no runtime id at start, which is true because its discovery runs only the `orca repo list` read (`src/superclaude/cli/engine/discover.py` lines 118 to 134). The wake and fault-notice texts are output of a running module, not an automation's prompt.
- Every new test is shown to fail before the change it pins (or, for a test of behaviour that already exists, to fail under a temporary mutation), and both runs are recorded in `./artifacts/t<N>-red-green.md` of the task that adds the test.
- Test names in this plan are proposals; keep them unless a name clashes. Where a task changes an existing test, it names the test and what changes.
Start sha: 84562d967369bbb34c0a95604fe32808d7a7e7f0
Diff against the start snapshot: the diff is saved in the file /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/review-inputs/T9-diff-2-1.txt (read it in full; it holds `git diff` against the start snapshot of the touched paths, and the full text of any new untracked file in them). Package artifacts the task writes are under /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/ (read the ones the AC cite). Codegraph context: index_state: fresh, checked_at: 2026-12-21T22:14:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2. Call codegraph only when index_state: fresh, never to widen scope. Q2b: unchanged since the first review; only the artifact t9-red-green.md and the new raw log t9-run-fixpass.txt changed.
Delta diff from the previous reviewed tree (empty on the first review): saved in the file .dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/review-inputs/T9-delta-2-1.txt (read it)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/t9-red-green.md:42 anchor=Every new test is shown to fail before the change it pins chk=n,n,n,y family=red-green-record fix=add a mutation run for the byte-identity test first=start origin=new: the new byte-identity test has no recorded failing run
F2.1 sev=blocking trigger=B1 ac=T9.AC3 at=.dev/tasks/to-do/TASK-WF-designSpec-20261221-215442/artifacts/t9-red-green.md:57 anchor=uv run pytest tests/engine -q passes chk=y,n,n,n family=evidence-row fix=append the raw output of the 73-passed and 595-passed runs first=start origin=new: the two pass claims are prose only with no evidence row
Saved-probe re-check hit locations (may be empty): 26:| 8 | `test_status_root_output_is_byte_identical_to_the_task_8_output` | `--root` text equals a literal Task 8 string; `--root` JSON has 
35:| 1 | 1 | `JSONDecodeError` (the command exited 2: `No such option '--workspace'`) / `1 failed` |
36:| 2 | 1 | `JSONDecodeError` / `1 failed` |
37:| 3 | 1 | `assert 2 == 0` / `1 failed` |
38:| 4 | 1 | `assert 2 == 1` / `1 failed` |
39:| 5 | 1 | `assert 2 == 1` / `1 failed` |
40:| 6 | 1 | `'--root' in ... No such option '--workspace'` / `1 failed` |
42:| 8 | 0 | `1 passed` (on purpose: it pins behaviour that already exists, so it must pass on Task 8 code and on Task 9 code) |
53:`uv run pytest tests/engine/test_cli.py -q -p no:cacheprovider -k status`: exit 0, `15 passed, 39 deselected`.
57:- `uv run pytest tests/engine/test_discover.py tests/engine/test_workspace.py -q -p no:cacheprovider`: exit 0, `73 passed`.
58:- `uv run pytest tests/engine -q -p no:cacheprovider`: exit 0, `595 passed` (Task 8 left it at 585; 10 new test cases here: 6 plain tests
64:- Byte-identity test, failing run under a temporary mutation (`_echo_rows`, `cli.py` line 199, ` age=` changed to ` AGE=`): `uv run pytes
65:- Same test after reverting: exit 0, `1 passed in 1.80s`.
66:- `uv run pytest tests/engine/test_discover.py tests/engine/test_workspace.py -q`: `73 passed in 6.78s` (raw output in the log above).
67:- `uv run pytest tests/engine -q`: `595 passed in 104.65s` (raw output in the log above).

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
