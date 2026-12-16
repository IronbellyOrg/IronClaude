6ac2f3b49bf262ad43016f6b42ad8d369fb09e03
Review one task for spec compliance.

Task brief: ## Task 9: Register the verb group on the CLI and update the command roster test

Depends on: Task 7

In `src/superclaude/cli/main.py` add the deferred registration for `coordinator_standing_group` after the `asks_group` block (:593-595), in the same style (import with the `noqa` comment used there, then `main.add_command(coordinator_standing_group, name="coordinator-standing")`). In `tests/cli/test_cli_registration.py` add `"coordinator-standing"` to `EXPECTED_TOP_LEVEL_COMMANDS` (:34) and update the count in the comment above it (currently 20). Check that no other test enumerates the top-level roster by running the whole `tests/cli/` folder.

Acceptance criteria:
- `uv run superclaude coordinator-standing --help` lists `decide`, `begin-create`, `record` and `clear` (the `owned` command is added in Task 10, which extends this check and runs it).
- `uv run pytest tests/cli/ -v` passes, including `test_top_level_commands_equal_expected_roster` in `tests/cli/test_cli_registration.py`.
- `uv run pytest tests/engine/ -v` still passes (the import-boundary and zero-invocation tests in `tests/engine/` do not see the new group as a violation).

AC ids (source order): T9.AC1, T9.AC2, T9.AC3
Global constraints: ## Constraints

- All IronClaude fixes for this issue go in this one branch: the verb group with its tests, the ask-net change with its migration, the temporary `/sc:handoff` command with its tests, and the coordinator-rule changes in `src/superclaude/core/WORKER-CONTRACT.md` with its contract test. No task edits the Coder repository or the Coder script `coordinator-ensure`; that edit belongs to the Coder coordinator under Coder 531 and 552.
- Edit `src/superclaude/`, `tests/` and the documents named in Task 14 and Task 17 only. The `.claude/` copies are made by `make sync-dev` and are never staged. Nothing in this plan stages, commits or pushes.
- Use `uv run` for every Python command; tests run with `uv run pytest`.
- The owner decided the restart rule on 2026-12-15: the coordinator restarts agents, as new agents inside its Run through `worker-start`, only for the worktrees it needs to interface with; an inactive worktree, or one it has no reason to interact with, gets no new agent; every respawn gets a handoff document made from the prior work agent's session log (the most relevant log when there were several); a temporary v0 `/sc:handoff` command is part of this branch. The owner then decided (2026-12-15, quoted): "yes the coordinator close a still-running old agent itself, after saving its session log into the handoff document, and then start the new agent inside its Run": for a worktree with a still-running old agent the coordinator generates the handoff document from that agent's session log first, then closes the old agent itself, then starts the new agent inside its Run, and Task 15 widens the closing rule of the worker contract for exactly that case. No task attaches an existing agent or terminal to a Run, no task asks Orca for such a verb, and no task adds an owner decision of its own. The full `/sc:handoff` (v2) is a separate issue and has no task here.
- Owner decisions already given: a failed launch keeps the creation marker spent and a person clears it; the alert bound while waiting is 24 hours by default (`COORD_WAIT_ALERT_SECS=86400`).
- The verb never launches a session, never resumes a session by id and never closes a tab. `decide` never reads `worker-list` and never depends on the ownership report.
- The names `coordinator-standing` (verb group) and `coordinator-standing/1` (output schema) are provisional but frozen for interface version 1. Every task that mentions an exit code uses this table: 0 an answer was printed, 2 usage error or refused argument, 3 internal error or state directory not writable, 4 `begin-create` found the marker already spent, 5 person-run command found the lock busy.
- A primitive that is installed to `~/.claude/` (a command, a skill, an agent, a core document) never names a `src/superclaude/...` path; Task 13, Task 15 and Task 16 text uses installed names only.
Start sha: 6ac2f3b49bf262ad43016f6b42ad8d369fb09e03
Diff against the start snapshot: --- a/src/superclaude/cli/main.py
+++ b/src/superclaude/cli/main.py
@@ -594,6 +594,10 @@
 
 main.add_command(asks_group, name="asks")
 
+from superclaude.cli.coord_standing import coordinator_standing_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
+
+main.add_command(coordinator_standing_group, name="coordinator-standing")
+
 from superclaude.cli.engine.cli import engine_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
 
 main.add_command(engine_group, name="engine")

--- a/tests/cli/test_cli_registration.py
+++ b/tests/cli/test_cli_registration.py
@@ -28,13 +28,14 @@
 
 from superclaude.cli.main import main
 
-# Every top-level command registered on `main` (20). The set is intentionally a
+# Every top-level command registered on `main` (21). The set is intentionally a
 # frozen snapshot: adding, removing or renaming a top-level command must force
 # a deliberate test update, so the roster test asserts equality, not a subset.
 EXPECTED_TOP_LEVEL_COMMANDS: frozenset[str] = frozenset(
     {
         "asks",
         "contract",
+        "coordinator-standing",
         "doctor",
         "engine",
         "estimate",

Delta diff from the previous reviewed tree (empty on the first review): 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T9.AC2 at=.dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-cli.log:8 anchor="`uv run pytest tests/cli/ -v` passes" chk=y,n,n,n family=cli-suite-red fix=Show that the 5 failures also fail at the start sha, or fix their cause, then rerun the whole folder until it passes. first=A1 origin=new: the saved run ends with 5 failed, so the AC's "passes" is not shown; no baseline row either way.
F2.1 sev=blocking trigger=B1 ac=T9.AC3 at=.dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-test.log:7 anchor="`uv run pytest tests/engine/ -v` still passes" chk=y,n,n,n family=engine-suite-red fix=Rerun tests/engine/ to show whether the failure is a timing flake or predates this change, then record a passing run. first=A1 origin=new: the saved run ends with 1 failed, 448 passed; the log does not show a pass and has no baseline row.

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
