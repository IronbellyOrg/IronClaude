72d87a24a8f0847bf4385b13ed3ffc6ae730ca82
Review one task for spec compliance.

Task brief:
## Task 11: Check the dashboard reader for the same row-shape blindness

Read `src/superclaude/cli/observe/parse.py` (the verified-key table that reads `resource.worktreeId`, `projection.workspace.id` and the other `resource` and `projection` keys) and `src/superclaude/cli/observe/adapter.py` (the `WORKER_LIST_TEMPLATE` argv, which has no `--full`), and read the top-level keys of one current worker-list row from the installed Orca with a read-only call (`orca orchestration worker-list --json --limit 1`, then `jq` on the first worker's keys). Change no source file: the dashboard reader is outside the allowed files and the source says this task is a check only.

Acceptance criteria:
- T11.AC1: `./artifacts/t11-dashboard-reader.md` has the first line `dashboard reader result: blind`, `dashboard reader result: not blind` or `dashboard reader result: not run`, then the keys the current Orca row carries, the keys `parse.py` reads, and the `parse.py` and `adapter.py` line ranges read; `not run` names the reason (for example Orca not available) and carries no key list.
- T11.AC2: When the result is `blind`, the file ends with one sentence naming the follow-up for the coordinator to file (the executor files nothing and posts nothing).
- T11.AC3: No file under `src/` or `tests/` changes in this task.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: 72d87a24a8f0847bf4385b13ed3ffc6ae730ca82
Diff against the start snapshot:
diff --git a/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t11-dashboard-reader.md b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t11-dashboard-reader.md
new file mode 100644
index 000000000..6d4b6e03c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t11-dashboard-reader.md
@@ -0,0 +1,9 @@
+dashboard reader result: not run
+
+Reason: the live read of one worker-list row needs a call to the installed Orca (`orca orchestration worker-list --json --limit 1`). This session runs under a launch-level guard (started by the issue claim at level full with submit) that blocks every Orca call except the sanctioned worker messages (ask, send, check): the call was refused with "Blocked: starting or messaging another agent or session (claude, ccsession, orca, ...)". No workaround was tried, so no current worker-list row was read and no key list is given.
+
+What was read in the repository (read only, no file changed):
+- `src/superclaude/cli/observe/parse.py` lines 68 to 89: the verified-key table (`resource.worktreeId` and the `projection.*` keys).
+- `src/superclaude/cli/observe/adapter.py` lines 29, 127, 153 and 177: `WORKER_LIST_TEMPLATE`, the argv `orchestration worker-list --json --limit 100`, which has no `--full`.
+
+Follow-up for the coordinator: run the one read-only call from a session that may call Orca, then compare the top-level keys of the first worker row with the table above; this check has not been done.
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): this is a check-only task; it changes no file under src/ or tests/ (the only file it wrote is the evidence file artifacts/t11-dashboard-reader.md in the plan package). The live Orca call was attempted once from the Bash tool and the launch-level guard of this session refused it ("Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, ...)"), so the result is "not run"; no workaround was tried. Live-source lines for the claims in the file: src/superclaude/cli/observe/adapter.py:29 (WORKER_LIST_TEMPLATE = ("orchestration", "worker-list", "--json", "--limit", "100")), src/superclaude/cli/observe/parse.py:68-89 (the verified-key table).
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
