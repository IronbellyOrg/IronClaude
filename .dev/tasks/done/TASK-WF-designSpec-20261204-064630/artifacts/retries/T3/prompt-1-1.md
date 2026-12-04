a3273f2ec67e92c220a9e0a94afbe2c85a919e4f
Review one task for spec compliance.

Task brief: ## Task 3: Add `declared` to the next-steps checker

In `src/superclaude/cli/issue_pipeline/stage_steps.py` add `declared(text)` returning `(stage, level)` read from the `Stage:` and `Level:` lines of a `next-steps.md` text, using the existing `_STAGE_LINE` and `_LEVEL_LINE` patterns, with the level passed through `normalize_level`, and `None` for a line that is absent. Choose a line the same way `check_next_steps` does. Add tests to `tests/issue_pipeline/test_stage_steps.py`.

Acceptance criteria:
- A text with both lines returns both values; `Level: full --submit` returns `full-submit`; surrounding blanks are trimmed; a text with only one line returns `None` for the other; a text with neither returns `(None, None)`.
- `check_next_steps` and `check_bytes` behave exactly as before: the existing tests in `tests/issue_pipeline/test_stage_steps.py` and `tests/issue_pipeline/test_steps_check_cli.py` pass unchanged, and `src/superclaude/cli/sweep/classify.py`, which imports this module, still imports and its tests in `tests/sweep` pass.

AC ids (source order):
T3.AC1: A text with both lines returns both values; `Level: full --submit` returns `full-submit`; surrounding blanks are trimmed; a text with only one line returns `None` for the other; a text with neither returns `(None, None)`.
T3.AC2: `check_next_steps` and `check_bytes` behave exactly as before: the existing tests in `tests/issue_pipeline/test_stage_steps.py` and `tests/issue_pipeline/test_steps_check_cli.py` pass unchanged, and `src/superclaude/cli/sweep/classify.py`, which imports this module, still imports and its tests in `tests/sweep` pass.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: a3273f2ec67e92c220a9e0a94afbe2c85a919e4f
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/stage_steps.py b/src/superclaude/cli/issue_pipeline/stage_steps.py
index 2d12e0e5f..c7c1b0391 100644
--- a/src/superclaude/cli/issue_pipeline/stage_steps.py
+++ b/src/superclaude/cli/issue_pipeline/stage_steps.py
@@ -80,6 +80,21 @@ def level_group(level: str) -> str:
     return "single" if level in ("none", "worktree") else "chain"
 
 
+def declared(text: str) -> tuple[str | None, str | None]:
+    """The ``(stage, level)`` a ``next-steps.md`` text declares; ``None`` for a line that is absent.
+
+    A value counts only when exactly one such line exists, as in ``check_next_steps``;
+    the value is the trimmed text after the colon, so it may be blank or outside
+    ``STAGES`` and ``LEVELS``. The level goes through ``normalize_level``. It never raises.
+    """
+    stages = _STAGE_LINE.findall(text)
+    levels = _LEVEL_LINE.findall(text)
+    return (
+        stages[0] if len(stages) == 1 else None,
+        normalize_level(levels[0]) if len(levels) == 1 else None,
+    )
+
+
 def _steps(text: str) -> list[tuple[int, str, list[str]]] | None:
     """(number, command, tokens) of every numbered step; ``None`` for a step that is no command."""
     steps: list[tuple[int, str, list[str]]] = []
diff --git a/tests/issue_pipeline/test_stage_steps.py b/tests/issue_pipeline/test_stage_steps.py
index 9f060fde3..6af3527fc 100644
--- a/tests/issue_pipeline/test_stage_steps.py
+++ b/tests/issue_pipeline/test_stage_steps.py
@@ -22,6 +22,7 @@ from superclaude.cli.issue_pipeline.stage_steps import (
     UNREADABLE,
     check_bytes,
     check_next_steps,
+    declared,
 )
 
 APPEND = (
@@ -332,3 +333,49 @@ def test_the_fixture_shape_matches_the_real_template() -> None:
     assert re.search(r"^   - Input: ", template, re.M)
     assert "Stage: <research|spec|plan|implement|debug>" in template
     assert "Level: <none|worktree|full|full --submit>" in template
+
+
+# --- issue 770: the Stage and Level lines a next-steps.md declares ---------------
+
+
+def test_declared_reads_both_lines() -> None:
+    assert declared("Stage: plan\nLevel: worktree\n") == ("plan", "worktree")
+
+
+def test_declared_turns_full_submit_into_the_level_word() -> None:
+    assert declared("Stage: implement\nLevel: full --submit\n") == (
+        "implement",
+        "full-submit",
+    )
+
+
+def test_declared_trims_blanks_around_each_value() -> None:
+    assert declared("Stage:   spec \t\nLevel:\tnone   \n") == ("spec", "none")
+
+
+def test_declared_gives_none_for_the_absent_line() -> None:
+    assert declared("Stage: debug\n") == ("debug", None)
+    assert declared("Level: full\n") == (None, "full")
+
+
+def test_declared_gives_none_none_when_neither_line_exists() -> None:
+    assert declared("") == (None, None)
+    assert declared("no declared lines here\n") == (None, None)
+
+
+def test_declared_keeps_a_blank_or_unknown_value_as_text() -> None:
+    # it only reads; the closed-set check belongs to the caller
+    assert declared("Stage:\nLevel: Full\n") == ("", "Full")
+    assert declared("Stage: bogus\nLevel: bogus\n") == ("bogus", "bogus")
+
+
+def test_declared_gives_none_for_a_line_that_appears_twice() -> None:
+    # check_next_steps rejects a doubled line, so there is no one declared value
+    text = "Stage: plan\nStage: spec\nLevel: none\nLevel: full\n"
+    assert declared(text) == (None, None)
+
+
+def test_declared_agrees_with_check_next_steps_on_a_valid_file() -> None:
+    text = "Stage: plan\nLevel: worktree\n1. `/sc:workflow x`\nPlan boundary: after step 1\n"
+    assert check_next_steps(text, "plan", "worktree") is None
+    assert declared(text) == ("plan", "worktree")

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): `declared` is a new symbol, so it has no callers yet. A word-bounded grep over src/ finds `stage_steps` imported only by src/superclaude/cli/issue_pipeline/cli.py (`stage_steps.check_bytes`, `STAGES`, `LEVELS`, `MISSING`, `UNREADABLE`) and, under tests/, by tests/issue_pipeline/test_stage_steps.py and tests/skills/test_issue_protocol.py. The plan text says src/superclaude/cli/sweep/classify.py imports this module; a grep of src/superclaude/cli/sweep for `stage_steps`, `check_bytes`, `check_next_steps` and `issue_pipeline` finds nothing, so that clause of the acceptance criteria names no real importer. `check_next_steps`, `check_bytes` and `normalize_level` are not edited; `uv run pytest tests/issue_pipeline tests/sweep -q` passed (1983 passed).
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
