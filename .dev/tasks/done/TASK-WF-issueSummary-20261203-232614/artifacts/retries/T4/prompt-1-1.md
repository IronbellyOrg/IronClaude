c3b770881b96a2203e1dcc1cb28ad96464b3ce6b
Review one task for spec compliance.

Task brief: T4 = "Task 4: Add negative-copy tests for unlisted commands, the loader, the missing table and the binary name" (depends on Task 2, already complete). Body: In `tests/skills/test_coordinator_protocol.py`, after the existing negative tests and using the existing `copy` fixture and `_edit_skill` helper, add tests that break one thing in the copy and assert `check_orca_commands` raises `AssertionError`: an unlisted command appended to `refs/chain.md` (for example `orca orchestration task-update`); the loader line in `scripts/load-guide.sh` changed to `orca skills list` under the same `timeout` wrapper; the loader line changed to `orca skills get other-skill`; the whole `## Allowed Orca commands` section deleted from the copy's `SKILL.md`; and a thirteenth table row added. Add tests that must pass: prose containing "Orca's" and the path `refs/orca-guide.md` added to a ref is not counted as a command; `orca-ide orchestration worker-start` added to a ref is accepted because the `orca` row lists it; `orca-ide skills list` added to a ref is rejected.
AC ids and text:
T4.AC1: Each listed negative test fails on the unmodified `check_orca_commands` only when its break is present, and each positive fixture passes.
T4.AC2: `uv run pytest tests/skills/test_coordinator_protocol.py -q` passes, with the existing negative tests still passing.
Global constraints: ## Constraints of the plan: (1) Owner option C only: one table and one scan. No per-step command lists, no `refuse(argv)` function, no change to the runtime launch guard, the observer or the sweep lists, and no wave body is built. (2) The check is static text lint. A pass does not prove that a live worker or owner approval exists; runtime identity stays with the worker contract and the guards. (3) Reuse the readers of `tests/skills/test_coordinator_protocol.py` (`_skill_md`, `_section`, `_files`, the `check_codes` text-reading pattern and the copy-and-break negative tests). Do not add a second scanner module. (4) `src/superclaude/core/WORKER-CONTRACT.md` lets the coordinator type one copy with `orca terminal send` under its idle-prompt rules (A1b, A3). No wave body of the skill uses it today (Wave 5 is scaffolding), so the deny entry rejects every `terminal send` in the skill folder until the wave that builds it adds a narrower form and its table row. (5) Edit only `src/superclaude/` and `tests/`; run `make sync-dev` and stage nothing under `.claude`. (6) Do not add a bullet to `## Will Do` or `## Will Not Do` in the skill: `tests/commands/test_coordinator_command.py` requires them to equal the command's bullets.
Start sha: c3b770881b96a2203e1dcc1cb28ad96464b3ce6b
Diff against the start snapshot:
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
(one hunk, 87 added lines at the end of the file, after test_a_wave_table_without_orders_o2_and_o3_fails_the_agreement_check)
+# -- the allowed Orca command table and the scan of the skill folder (issue 787, C6) ----
+
+WORKER_START_ROW = (
+    "| `orca orchestration worker-start` | coordinator | Wave 2 and "
+    "`refs/start-worker.md` | only after Wave 0 succeeded |"
+)
+
+
+def _edit_file(skill: Path, rel: str, old: str, new: str) -> None:
+    path = skill / rel
+    text = path.read_text(encoding="utf-8")
+    assert old in text, old
+    path.write_text(text.replace(old, new, 1), encoding="utf-8")
+
+
+def _append_to(skill: Path, rel: str, text: str) -> None:
+    path = skill / rel
+    path.write_text(path.read_text(encoding="utf-8") + text, encoding="utf-8")
+
+
+def _extra_row(i: int) -> str:
+    return f"| `orca orchestration verb-{i}` | coordinator | Wave 5 | none |"
+
+
+def _add_rows(skill: Path, anchor_row: str, indexes: range) -> None:
+    rows = "".join(f"\n{_extra_row(i)}" for i in indexes)
+    _edit_skill(skill, anchor_row, anchor_row + rows)
+
+
+def test_an_unlisted_command_in_a_ref_fails_the_command_check(copy: Path) -> None:
+    _append_to(copy, "refs/chain.md", "Commands: `orca orchestration task-update`\n")
+    with pytest.raises(AssertionError, match="refs/chain.md"):
+        check_orca_commands(copy)
+
+
+@pytest.mark.parametrize("changed", ["skills list", "skills get other-skill"])
+def test_a_changed_loader_command_fails_the_command_check(
+    copy: Path, changed: str
+) -> None:
+    _edit_file(
+        copy,
+        "scripts/load-guide.sh",
+        'timeout "$limit" orca skills get orchestration',
+        f'timeout "$limit" orca {changed}',
+    )
+    with pytest.raises(AssertionError, match="load-guide.sh"):
+        check_orca_commands(copy)
+
+
+def test_a_missing_allowed_table_fails_the_command_check(copy: Path) -> None:
+    text = _skill_md(copy)
+    head = text.index(ALLOWED_HEADING)
+    tail = text.index("## Stub-first output files")
+    (copy / "SKILL.md").write_text(text[:head] + text[tail:], encoding="utf-8")
+    with pytest.raises(AssertionError, match="Allowed Orca commands"):
+        check_orca_commands(copy)
+
+
+def test_twelve_allowed_rows_pass_and_a_thirteenth_fails(copy: Path) -> None:
+    # The real table has 2 rows: ten more distinct rows reach the cap of 12.
+    _add_rows(copy, WORKER_START_ROW, range(10))
+    check_orca_commands(copy)
+    _add_rows(copy, _extra_row(9), range(10, 11))
+    with pytest.raises(AssertionError, match="13 rows"):
+        check_orca_commands(copy)
+
+
+def test_prose_and_the_guide_path_are_not_commands(copy: Path) -> None:
+    before = _orca_commands(copy)
+    _append_to(copy, "refs/chain.md", "See refs/orca-guide.md and Orca's own guide.\n")
+    assert _orca_commands(copy) == before
+    check_orca_commands(copy)
+
+
+def test_the_ide_binary_is_read_as_the_same_command(copy: Path) -> None:
+    _append_to(
+        copy, "refs/chain.md", "Commands: `orca-ide orchestration worker-start`\n"
+    )
+    check_orca_commands(copy)
+
+
+def test_an_unlisted_command_of_the_ide_binary_fails(copy: Path) -> None:
+    _append_to(copy, "refs/chain.md", "Commands: `orca-ide skills list`\n")
+    with pytest.raises(AssertionError, match="skills list"):
+        check_orca_commands(copy)
(no other file changed since the start snapshot; the live files are in the working tree, read them for line numbers; `check_orca_commands`, `_orca_commands`, `ALLOWED_HEADING`, the `copy` fixture and `_edit_skill` already exist and are not part of this diff)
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
