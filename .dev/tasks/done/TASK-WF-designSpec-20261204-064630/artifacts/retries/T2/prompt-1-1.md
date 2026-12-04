ba610a31efefcdb205364b58409db9935c7e2c89
Review one task for spec compliance.

Task brief: ## Task 2: Add `parse_prompt` to the watcher launch module

In `src/superclaude/cli/issue_watch/launch.py` add `parse_prompt(prompt)` next to `prompt_allowed`, `PROMPT_PATTERN` and `NO_STAGE_PROMPT_PATTERN`. It returns `None` unless `prompt_allowed(prompt)` is true; otherwise it returns `(level, stage)` with level one of `none`, `worktree`, `full`, `full-submit` (the words `full --submit` give `full-submit`) and stage one of `research`, `spec`, `plan`, `implement`, `debug`, or `None` for the Ready form that carries no `--stage`. Build it by splitting the already validated string; add no new regular expression and no import from another package module (the boundary test of `tests/issue_watch/test_module_boundaries.py` governs `launch.py`). Add tests to `tests/issue_watch/test_launch.py`.

Acceptance criteria:
- Every closed prompt form parses: each of the four levels with each of the five stages, and the Ready forms of `worktree`, `full` and `full --submit` without a stage, with the expected `(level, stage)`.
- `None`, an integer, an extra flag, trailing text, `--pipeline none` without `--stage`, a Ready form at level `none`, an unknown level and an unknown stage all return `None`, so the parser can never accept what `prompt_allowed` refuses.
- The existing callers of `prompt_allowed` are unchanged and their tests pass: `launch_argv` in `launch.py`, `status_report` and `_replay` in `src/superclaude/cli/issue_watch/cycle.py`, and the `test_1057_*` tests in `tests/issue_watch/test_launch.py`; `uv run pytest tests/issue_watch -q` passes.

AC ids (source order):
T2.AC1: Every closed prompt form parses: each of the four levels with each of the five stages, and the Ready forms of `worktree`, `full` and `full --submit` without a stage, with the expected `(level, stage)`.
T2.AC2: `None`, an integer, an extra flag, trailing text, `--pipeline none` without `--stage`, a Ready form at level `none`, an unknown level and an unknown stage all return `None`, so the parser can never accept what `prompt_allowed` refuses.
T2.AC3: The existing callers of `prompt_allowed` are unchanged and their tests pass: `launch_argv` in `launch.py`, `status_report` and `_replay` in `src/superclaude/cli/issue_watch/cycle.py`, and the `test_1057_*` tests in `tests/issue_watch/test_launch.py`; `uv run pytest tests/issue_watch -q` passes.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: ba610a31efefcdb205364b58409db9935c7e2c89
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/launch.py b/src/superclaude/cli/issue_watch/launch.py
index 879be45e6..6592bd9a1 100644
--- a/src/superclaude/cli/issue_watch/launch.py
+++ b/src/superclaude/cli/issue_watch/launch.py
@@ -52,6 +52,23 @@ def prompt_allowed(prompt: object) -> bool:
     )
 
 
+def parse_prompt(prompt: object) -> tuple[str, str | None] | None:
+    """Split a closed prompt into ``(level, stage)``; ``None`` when it is not closed.
+
+    ``level`` is ``none``, ``worktree``, ``full`` or ``full-submit`` (the words
+    ``full --submit``). ``stage`` is ``None`` for the Ready form, which has no
+    ``--stage``. The string is split only after ``prompt_allowed`` accepts it, so
+    this parser can never take a prompt that ``prompt_allowed`` refuses.
+    """
+    if not isinstance(prompt, str) or not prompt_allowed(prompt):
+        return None
+    level, has_stage, stage = prompt.split(" --pipeline ", 1)[1].partition(" --stage ")
+    return (
+        "full-submit" if level == "full --submit" else level,
+        stage if has_stage else None,
+    )
+
+
 STAGE_OF_STATUS = {
     "Research": "research",
     "Spec": "spec",
diff --git a/tests/issue_watch/test_launch.py b/tests/issue_watch/test_launch.py
index 0003a78eb..81c58240c 100644
--- a/tests/issue_watch/test_launch.py
+++ b/tests/issue_watch/test_launch.py
@@ -185,6 +185,54 @@ def test_1057_prompt_allowed_takes_only_strings(value):
     assert launch.prompt_allowed(value) is False
 
 
+_LEVEL_WORDS = [
+    ("none", "none"),
+    ("worktree", "worktree"),
+    ("full", "full"),
+    ("full --submit", "full-submit"),
+]
+_STAGES = ["research", "spec", "plan", "implement", "debug"]
+
+
+@pytest.mark.parametrize(("pipeline", "level"), _LEVEL_WORDS)
+@pytest.mark.parametrize("stage", _STAGES)
+def test_i770_parse_prompt_reads_each_level_and_stage(pipeline, level, stage):
+    prompt = f"/sc:issue --claim 9 --pipeline {pipeline} --stage {stage}"
+    assert launch.parse_prompt(prompt) == (level, stage)
+
+
+@pytest.mark.parametrize(
+    ("pipeline", "level"),
+    [("worktree", "worktree"), ("full", "full"), ("full --submit", "full-submit")],
+)
+def test_i770_parse_prompt_reads_the_ready_form_without_a_stage(pipeline, level):
+    prompt = f"/sc:issue --claim 12 --pipeline {pipeline}"
+    assert launch.parse_prompt(prompt) == (level, None)
+
+
+@pytest.mark.parametrize(
+    "prompt",
+    [
+        None,
+        9,
+        b"/sc:issue --claim 9 --pipeline none --stage plan",
+        "",
+        "/sc:issue --claim 9 --pipeline none --stage plan --dangerously-skip-permissions",
+        "/sc:issue --claim 9 --pipeline none --stage plan ",
+        "/sc:issue --claim 9 --pipeline none --stage plan\n",
+        "/sc:issue --claim 9 --pipeline none",  # none has no Ready form
+        "/sc:issue --claim 9 --pipeline bogus --stage plan",
+        "/sc:issue --claim 9 --pipeline none --stage bogus",
+        "/sc:issue --claim 9 --pipeline none --stage PLAN",
+        "/sc:issue --claim 9 --pipeline Full --stage plan",
+        "/sc:issue --claim 09 --pipeline none --stage plan",
+    ],
+)
+def test_i770_parse_prompt_refuses_what_prompt_allowed_refuses(prompt):
+    assert launch.prompt_allowed(prompt) is False
+    assert launch.parse_prompt(prompt) is None
+
+
 @pytest.mark.parametrize(
     ("value", "expected"),
     [

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): `parse_prompt` is a new symbol, so it has no callers yet. The existing callers of `prompt_allowed` (codegraph_callers before the edit: `launch_argv` in launch.py, `_replay` and `status_report` in src/superclaude/cli/issue_watch/cycle.py, and the `test_1057_*` tests in tests/issue_watch/test_launch.py) call it unchanged: `prompt_allowed` was not edited.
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
