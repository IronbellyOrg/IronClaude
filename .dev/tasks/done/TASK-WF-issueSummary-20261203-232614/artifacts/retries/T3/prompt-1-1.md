252778fb0b6d2c71d60269a77ac98cc4970e74bc
Review one task for spec compliance.

Task brief: T3 = "Task 3: Add the contextual deny list to the command check" (depends on Task 2, already complete). Body: In `tests/skills/test_coordinator_protocol.py` add `check_orca_deny(skill_dir)` and call it from `check_orca_commands`. It fails, naming the file and command, in these cases only: any found command with the word `worker-stop`; any found command that starts with `terminal send`; a found `run-create` unless its table row has `Run by` equal to `coordinator` and a `Condition` cell containing the words "owner's line"; a found `task-create` or `worker-start` whose own line says a worker runs it (a module constant `WORKER_ACTOR_RE` matching forms such as "a worker runs", "the worker calls", "worker's session" before the command on that line), or whose table row has a `Run by` other than `coordinator`; and any table row whose command is on this deny list without its condition. A coordinator-side `orca orchestration worker-start` with `Run by` of `coordinator` and no worker wording on its line passes. Both binary names are normalised first, so `orca-ide worker-stop` is denied and `orca-ide orchestration worker-start` is judged like the `orca` form. Add a comment that a worker-run command is recognised only by the line wording and the table's `Run by` cell, not by runtime identity.
AC ids and text:
T3.AC1: `check_orca_deny(SKILL_DIR)` passes on the real skill, whose start-worker line and Wave 2 table row are coordinator-side `worker-start` uses.
T3.AC2: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its refs are unchanged by this task (the deny list lives only in the test file, per the table rule written in Task 1).
T3.AC3: `uv run ruff check tests/skills/test_coordinator_protocol.py` passes.
Global constraints: ## Constraints of the plan: (1) Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built. (2) The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards. (3) Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module. (4) `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row. (5) Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`. (6) Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.
Start sha: 252778fb0b6d2c71d60269a77ac98cc4970e74bc
Diff against the start snapshot:
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
@@ -47,6 +47,13 @@ (after MAX_ALLOWED_ROWS = 12)
+# A worker-run command is recognised only by this wording before it on its line and by
+# the table's Run by cell, not by runtime identity (that stays with the worker contract).
+WORKER_ACTOR_RE = re.compile(
+    r"\bworker(?:'s)?\s+(?:session\b|(?:runs?|calls?|starts?|creates?|launch(?:es)?|issues?)\b)",
+    re.I,
+)
+OWNER_LINE = "owner's line"
@@ -270,6 +277,49 @@ def check_orca_commands(skill_dir: Path) -> None:
             f"{rel}: orca command not in the allowed table: "
             f"{' '.join(words) or '(no words)'}"
         )
+    check_orca_deny(skill_dir)
+
+
+def _allowed_row_for(
+    words: tuple[str, ...], allowed: dict[tuple[str, ...], dict[str, str]]
+) -> dict[str, str] | None:
+    return next((row for key, row in allowed.items() if words[: len(key)] == key), None)
+
+
+def _deny_reason(
+    words: tuple[str, ...], row: dict[str, str] | None, before: str
+) -> str | None:
+    """Why a command with these words is denied, or None. `row` is its table row."""
+    if "worker-stop" in words:
+        return "stops a worker"
+    if words[:2] == ("terminal", "send"):
+        return "types into a terminal"
+    if "run-create" in words and not (
+        row is not None
+        and row["run_by"] == "coordinator"
+        and OWNER_LINE in row["condition"]
+    ):
+        return "creates a Run without the owner's line"
+    if {"task-create", "worker-start"} & set(words):
+        if WORKER_ACTOR_RE.search(before):
+            return "is run by a worker"
+        if row is not None and row["run_by"] != "coordinator":
+            return "has a table row that is not run by the coordinator"
+    return None
+
+
+# shortcut: a line with several commands is judged by the text before its first command,
+# revisit if a skill file ever puts a coordinator and a worker command on one line
+def check_orca_deny(skill_dir: Path) -> None:
+    allowed = _allowed_commands(skill_dir)
+    for key, row in allowed.items():
+        reason = _deny_reason(key, row, "")
+        assert reason is None, f"SKILL.md: allowed-table row '{' '.join(key)}' {reason}"
+    for rel, words, line in _orca_commands(skill_dir):
+        first = ORCA_START_RE.search(line)
+        before = line[: first.start()] if first else ""
+        reason = _deny_reason(words, _allowed_row_for(words, allowed), before)
+        assert reason is None, f"{rel}: orca command '{' '.join(words)}' {reason}"
(no other file changed since the start snapshot; the live files are in the working tree, read them for line numbers; the module's existing helpers `_orca_commands`, `_allowed_commands`, `ORCA_START_RE` come from Task 2 and are not part of this diff)
Codegraph context: index_state: fresh; checked_at: 2026-12-03T23:48:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-787; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-787. Call codegraph only when index_state is fresh, never to widen scope. Dependents not in the diff (Grep/Read floor, Q2b): the only caller of `check_orca_commands` is `test_every_orca_command_of_the_skill_is_in_the_allowed_table` in the same file; `check_orca_deny` has no other caller; no other file imports these names.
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
