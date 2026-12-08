4948911f35049e94d1c8b6988c185260666f00f2
Review one task for spec compliance.

Task brief: T5 = "Task 5: Add negative-copy tests for every deny-list entry and the legitimate worker-start, then run the neighbouring suites" (depends on Task 3 and Task 4, already complete). Body: In `tests/skills/test_coordinator_protocol.py` add tests using the `copy` fixture that assert `check_orca_commands` raises `AssertionError` for: `orca orchestration worker-stop` appended to a ref; `orca terminal send --text x` appended to a ref; `orca orchestration run-create` appended to a ref with no table row; a `run-create` table row added with `Run by` `coordinator` and an empty `Condition`; for the `worker-stop`, `terminal send` and `run-create`-without-row copies the test also asserts that `check_orca_deny(copy)` called directly raises `AssertionError`, because the allowed-table check alone would reject those copies (B3); a line "A worker runs `orca orchestration task-create`" added to a ref (also with a table row for it); a line "The worker calls `orca orchestration worker-start`"; and a table row for `orca orchestration worker-start` with `Run by` `worker`. Add tests that must pass: a `run-create` table row with `Run by` `coordinator` and a `Condition` of "only when the owner's line names it" together with a coordinator-side use; and the unchanged real skill with the coordinator's `orca orchestration worker-start` in SKILL.md and `refs/start-worker.md`. Keep every added fixture text free of `gh` and `git` write verbs so `check_text_rules` is not tripped.
AC ids and text:
T5.AC1: `uv run pytest tests/skills/test_coordinator_protocol.py tests/skills/test_coordinator_guide_load.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_coordinator_return_contract.py tests/commands/test_coordinator_command.py -q` passes.
T5.AC2: `uv run ruff check tests/skills/test_coordinator_protocol.py` and `uv run ruff format --check tests/skills/test_coordinator_protocol.py` pass.
T5.AC3: `make sync-dev` then `make verify-sync` passes, and `git status --short -- . ':(exclude).dev'` (run from the worktree root) lists only `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_protocol.py`, with nothing staged under `.claude` (B2).
Global constraints: ## Constraints of the plan: (1) Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built. (2) The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards. (3) Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module. (4) `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row. (5) Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`. (6) Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.
Start sha: 4948911f35049e94d1c8b6988c185260666f00f2
Diff against the start snapshot:
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
(one hunk, 87 added lines at the end of the file, after test_an_unlisted_command_of_the_ide_binary_fails)
+# -- the deny list: every entry fails, the coordinator's own worker-start passes ------
+
+
+def _add_row(skill: Path, row: str) -> None:
+    _edit_skill(skill, WORKER_START_ROW, WORKER_START_ROW + "\n" + row)
+
+
+@pytest.mark.parametrize("binary", ["orca", "orca-ide"])
+def test_a_worker_stop_command_fails_the_deny_list(copy: Path, binary: str) -> None:
+    _append_to(
+        copy, "refs/chain.md", f"Commands: `{binary} orchestration worker-stop`\n"
+    )
+    with pytest.raises(AssertionError, match="worker-stop"):
+        check_orca_commands(copy)
+    # Called alone, the deny list must still refuse it: the table check would reject
+    # this copy anyway, so the line above cannot show the deny branch exists.
+    with pytest.raises(AssertionError, match="stops a worker"):
+        check_orca_deny(copy)
+
+
+def test_a_terminal_send_command_fails_the_deny_list(copy: Path) -> None:
+    _append_to(copy, "refs/chain.md", "Commands: `orca terminal send --text x`\n")
+    with pytest.raises(AssertionError, match="terminal send"):
+        check_orca_commands(copy)
+    with pytest.raises(AssertionError, match="types into a terminal"):
+        check_orca_deny(copy)
+
+
+def test_a_run_create_command_without_a_row_fails_the_deny_list(copy: Path) -> None:
+    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration run-create`\n")
+    with pytest.raises(AssertionError, match="run-create"):
+        check_orca_commands(copy)
+    with pytest.raises(AssertionError, match="without the owner's line"):
+        check_orca_deny(copy)
+
+
+def test_a_run_create_row_without_the_owners_line_fails(copy: Path) -> None:
+    _add_row(copy, "| `orca orchestration run-create` | coordinator | Wave 2 |  |")
+    with pytest.raises(AssertionError, match="without the owner's line"):
+        check_orca_commands(copy)
+
+
+def test_a_run_create_row_with_the_owners_line_passes(copy: Path) -> None:
+    _add_row(
+        copy,
+        "| `orca orchestration run-create` | coordinator | Wave 2 | "
+        "only when the owner's line names it |",
+    )
+    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration run-create`\n")
+    check_orca_commands(copy)
+
+
+def test_a_task_create_run_by_a_worker_fails_the_deny_list(copy: Path) -> None:
+    # A row for it, so the table check passes and only the worker wording can fail.
+    _add_row(copy, "| `orca orchestration task-create` | coordinator | Wave 2 | none |")
+    _append_to(
+        copy, "refs/chain.md", "A worker runs `orca orchestration task-create`\n"
+    )
+    with pytest.raises(AssertionError, match="is run by a worker"):
+        check_orca_commands(copy)
+
+
+def test_a_worker_start_called_by_a_worker_fails_the_deny_list(copy: Path) -> None:
+    _append_to(
+        copy, "refs/chain.md", "The worker calls `orca orchestration worker-start`\n"
+    )
+    with pytest.raises(AssertionError, match="is run by a worker"):
+        check_orca_commands(copy)
+
+
+def test_a_worker_start_row_run_by_a_worker_fails_the_deny_list(copy: Path) -> None:
+    _edit_skill(
+        copy,
+        WORKER_START_ROW,
+        WORKER_START_ROW.replace("| coordinator |", "| worker |"),
+    )
+    with pytest.raises(AssertionError, match="not run by the coordinator"):
+        check_orca_commands(copy)
+
+
+def test_the_coordinators_own_worker_start_passes_the_deny_list() -> None:
+    check_orca_deny(SKILL_DIR)
+    found = {(rel, words) for rel, words, _line in _orca_commands(SKILL_DIR)}
+    assert ("SKILL.md", ("orchestration", "worker-start")) in found
+    assert ("refs/start-worker.md", ("orchestration", "worker-start")) in found
(no other file changed since the start snapshot; the live files are in the working tree, read them for line numbers; `check_orca_commands`, `check_orca_deny`, `_orca_commands`, `WORKER_START_ROW`, `_append_to`, the `copy` fixture and `_edit_skill` already exist and are not part of this diff)
Codegraph context: index_state: fresh; checked_at: 2026-12-03T23:48:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-787; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-787. Call codegraph only when index_state is fresh, never to widen scope. Dependents not in the diff (Grep/Read floor, Q2b): the new tests only call helpers defined earlier in the same file; no other file imports them.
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
