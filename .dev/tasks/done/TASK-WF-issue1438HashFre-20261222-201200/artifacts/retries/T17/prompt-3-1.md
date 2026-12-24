01aeb8cf2bc2582dda03f8f9a5b39b828afa9673
Review one task for spec compliance.

Task brief: ## Task 17: Cover the reflect, workflow and Decide consumers of the review engine

Depends on: Task 15, Task 16

Extend `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py`. The tests read the resolve command out of each consumer's own instruction file, as `_resolve_args` in `tests/review/test_review_cross_caller.py` (line 56) does: the document review loop (`src/superclaude/rules/prompts/document_review_loop_prompts.md` line 72, which the spec-panel and plan review loops use) and reflect's default Tier 2 (`src/superclaude/skills/sc-reflect-protocol/SKILL.md` lines 340 and 362). Workflow plan review has no resolve command of its own: its test reads the Wave 4 `/sc:reflect --mode pre` call of `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, reusing the pattern at `tests/review/test_review_cross_caller.py` lines 413 to 421, then reads reflect's resolve command, and fails if the workflow line stops naming that call. For each consumer the test shows that the resolution is unchanged by the new code and, stating the environment it runs in, that `panel grader` with a judge from the consumer's own resolved family returns an evaluated passing grader of a different family or the named refusal (a covered family and an uncovered family are both tested), that in the `anthropic-only` environment used by the consumers a candidate that seats a stand-in tier (tiers 2, 2b, 3, 4, 5b, 5c) gets the named stand-in refusal and a candidate that equals its evaluated arm without one passes (R1:R2), and that reflect's limit of 3 reviewers (`_REFLECT_MAX_REVIEWERS` in `src/superclaude/cli/review/panel.py`) still holds. For Decide, the four `review-panel.decide-eval-*.json` templates still resolve as before and `uv run pytest tests/review/decide -q` passes with no file under `src/superclaude/cli/review/decide/` edited.

Covers: REQ-1438005

Acceptance criteria:
T17.AC1: The new tests in `tests/review/test_review_cross_caller.py` and `tests/review/test_review_panel_reflect_profile.py` cover the document review loop, reflect default Tier 2, workflow plan review (through the reflect call) and the Decide templates, and each fails if its consumer's resolution changes or a same-family grader is returned.
T17.AC2: `uv run pytest tests/review -v` passes with no pinned fixture edited, and `git diff --stat` shows no change under `src/superclaude/cli/review/decide/`.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 01aeb8cf2bc2582dda03f8f9a5b39b828afa9673
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log
new file mode 100644
index 000000000..fd1ed1c96
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log
@@ -0,0 +1,23 @@
+== review tests
+============ 2167 passed, 3 skipped, 1 warning in 95.52s (0:01:35) =============
+== decide tests
+============ 1149 passed, 2 skipped, 1 warning in 85.85s (0:01:25) =============
+== the two files (skips would be listed)
+======================== 41 passed, 1 warning in 0.92s =========================
+== lint and format
+All checks passed!
+2 files already formatted
+== git diff stat of decide modules; status of pinned fixtures and tier file (no line means unchanged)
+== freeze
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+== broken on purpose: each line must show failures and no skip
+heading: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 3.76s =============
+reflect-env: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 2.96s =============
+reflect-template: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 0.41s =============
+reflect-exclude: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 0.33s =============
+workflow-call: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.29s =============
+workflow-engine: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.31s =============
+loop-env: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.29s =============
+decide-template: ============ 1 failed, 10 passed, 30 deselected, 1 warning in 0.34s ============
+own-model-anthropic-only: ============ 3 failed, 8 passed, 30 deselected, 1 warning in 0.33s =============
+own-model-gateway: ============ 8 failed, 3 passed, 30 deselected, 1 warning in 0.40s =============
diff --git a/tests/review/test_review_cross_caller.py b/tests/review/test_review_cross_caller.py
index 8b6598645..61e6c73ed 100644
--- a/tests/review/test_review_cross_caller.py
+++ b/tests/review/test_review_cross_caller.py
@@ -4,9 +4,8 @@ Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. Th
 ``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
 that caller's own instruction file, so editing either file changes the result, then run through the real CLI.
 
-The leg that needs code that is not built yet is skipped with the issue that builds it: leg B waits for
-issue 1007 (RP-10, the reflect ``panel`` engine). Legs C-joint and D read issue 1002's (RP-5) shared
-finding model and ``GRADING_STATEMENT``.
+Legs C-joint and D read issue 1002's (RP-5) shared finding model and ``GRADING_STATEMENT``. Leg F (issue
+1438) pins what each consumer resolves and which grader the panel command gives it.
 """
 
 from __future__ import annotations
@@ -91,11 +90,7 @@ def _spec_panel() -> tuple[list[str], dict]:
 def _reflect_panel_engine() -> tuple[list[str], dict]:
     text = REFLECT_SKILL.read_text()
     marker = "**Panel-mode steps"
-    if marker not in text:
-        pytest.skip(
-            "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
-            "'Panel-mode steps' block yet, only the shadow step"
-        )
+    assert marker in text, "the reflect skill has no 'Panel-mode steps' block"
     block = text[text.index(marker) :]
     args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
     return args, _resolve(args)
@@ -425,3 +420,216 @@ def test_leg_e_static_workflow_calls_reflect_with_defaults():
         line for line in reflect.splitlines() if line.startswith("- `--t2-engine")
     )
     assert "default `panel`" in flag_line
+
+
+# ---- leg F (issue 1438): each consumer keeps its reviewers, and its grader is the pinned one ----
+
+_SONNET, _HAIKU, _OPUS = "claude-sonnet-5-6", "claude-haiku-5-5", "claude-opus-5-6"
+_WONDER = "muse-wonder-1.0"
+
+# The command each instruction file holds today, placeholders included.
+_LOOP_COMMAND = "--run-id <loop id> --kind <first or re-review>"
+_REFLECT_COMMAND = (
+    "--template @wonsol --run-id <reflect run id> --kind first --env anthropic-only "
+    "--hard-exclude-class <executor class> --strict-distinct"
+)
+
+# Reviewer rows (model, stand_in, launch) per environment.
+_GATEWAY_ROWS = [
+    (_WONDER, False, None),
+    ("gpt-6.1-sol", False, None),
+    ("muse-ember-1.1", False, None),
+]
+_LOOP_ROWS = {
+    "anthropic-only": [
+        (_SONNET, False, "sonnet"),
+        (_HAIKU, True, "haiku"),
+        (_HAIKU, True, "haiku"),
+    ],
+    "gateway": _GATEWAY_ROWS,
+}
+_REFLECT_ROWS = {
+    "anthropic-only": _LOOP_ROWS["anthropic-only"][:2],
+    "gateway": _GATEWAY_ROWS,
+}
+
+
+def _rows(out: dict) -> list[tuple]:
+    assert out["template_id"] == EXPECTED_TEMPLATE
+    return [(r["model"], r["stand_in"], r["launch"]) for r in out["reviewers"]]
+
+
+def _command_text(text: str) -> str:
+    found = _RESOLVE.search(text)
+    assert found, "no `superclaude review panel resolve ...` command found"
+    return found.group(1)
+
+
+def _loop_reader() -> tuple[list[str], dict]:
+    assert _command_text(SPEC_PANEL_PROMPT.read_text()) == _LOOP_COMMAND
+    return _spec_panel()
+
+
+def _reflect_default() -> tuple[list[str], dict]:
+    """Reflect's default Tier 2: the panel engine's own command."""
+    text = REFLECT_SKILL.read_text()
+    flag_line = next(
+        line for line in text.splitlines() if line.startswith("- `--t2-engine")
+    )
+    assert "default `panel`" in flag_line
+    args, out = _reflect_panel_engine()
+    block = text[text.index("**Panel-mode steps") :]
+    assert _command_text(block) == _REFLECT_COMMAND
+    return args, out
+
+
+def _workflow_call() -> tuple[list[str], dict]:
+    """Workflow plan review has no resolve command: its Wave 4 line calls reflect, which has one."""
+    section = WORKFLOW_SKILL.read_text().split("## Wave 4 — Reflect", 1)[1]
+    section = section.split("## Wave 4R", 1)[0]
+    assert "/sc:reflect --mode pre --spec" in section
+    assert "--t2-engine" not in section
+    return _reflect_default()
+
+
+CONSUMERS = {
+    "document review loop": (_loop_reader, _LOOP_ROWS),
+    "reflect default Tier 2": (_reflect_default, _REFLECT_ROWS),
+    "workflow plan review": (_workflow_call, _REFLECT_ROWS),
+}
+
+
+def _in_env(args: list[str], env: str) -> list[str]:
+    """The consumer's own command, with the environment set to `env`."""
+    out = list(args)
+    if "--env" in out:
+        out[out.index("--env") + 1] = env
+    else:
+        out += ["--env", env]
+    return out
+
+
+def _grader(judge: str, env: str, *extra: str):
+    return run(
+        "review",
+        "panel",
+        "grader",
+        "--judge-model",
+        judge,
+        "--run-id",
+        RUN_ID,
+        "--env",
+        env,
+        *extra,
+    )
+
+
+def _check_grader(judge: str, env: str, expected: list[str] | None, *extra: str):
+    """The one way these tests judge a grader result: exactly `expected`, or the named refusal."""
+    from superclaude.cli.review import panel as pnl
+
+    res = _grader(judge, env, *extra)
+    if expected is None:
+        assert res.exit_code == 1 and "FamilyCollision" in res.output, res.output
+        return None
+    assert res.exit_code == 0, res.output
+    data = json.loads(res.output)
+    picked = [r["model"] for r in data["resolution"]["reviewers"]]
+    assert picked == data["arm"]["seats"] == expected
+    classes = pnl.load_tiers()["classes"]
+    assert classes[judge] not in {classes[m] for m in picked}
+    return data
+
+
+@pytest.mark.parametrize("consumer", sorted(CONSUMERS))
+def test_leg_f_consumer_resolution_is_unchanged_and_its_grader_is_pinned(consumer):
+    from superclaude.cli.review import panel as pnl
+
+    command, pinned = CONSUMERS[consumer]
+    args, as_written = command()
+    # As written first: a changed `--env` in the consumer's own command must not be overridden away.
+    assert _rows(as_written) == pinned["anthropic-only"]
+    for env, rows in pinned.items():
+        got = _rows(_resolve(_in_env(args, env)))
+        assert got == rows, f"{consumer}: the {env} resolution changed to {got}"
+    classes = pnl.load_tiers()["classes"]
+    for judge, _, _ in pinned["gateway"]:
+        # Both shipped graders are Muse models, so a Muse judge is refused.
+        expected = None if classes[judge] == "muse" else [_WONDER]
+        _check_grader(judge, "gateway", expected)
+
+
+def _one_seat(tmp_path, tier: str) -> str:
+    path = tmp_path / f"{tier}.json"
+    slot = {"slot_id": "g", "tier": tier, "count": 1, "strategy": "fixed"}
+    path.write_text(
+        json.dumps(
+            {
+                "schema": "review-panel/1",
+                "template_id": tier,
+                "version": "1.0.0",
+                "distinct_across_slots": False,
+                "apply_to": ["first"],
+                "slots": [slot],
+            }
+        )
+    )
+    return str(path)
+
+
+@pytest.mark.parametrize("consumer", sorted(CONSUMERS))
+def test_leg_f_anthropic_only_refuses_stand_ins_and_takes_an_equal_arm(
+    consumer, tmp_path
+):
+    """The environment the consumers resolve in. Every packaged passing arm is a non-Claude model,
+    so the shipped graders are all refused there; a fixture arm shows what would pass."""
+    command, pinned = CONSUMERS[consumer]
+    _, as_written = command()
+    assert _rows(as_written) == pinned["anthropic-only"]
+    stand_in_tiers = ["tier2", "tier2b", "tier3", "tier4", "tier5b", "tier5c"]
+    candidates = ",".join(_one_seat(tmp_path, t) for t in [*stand_in_tiers, "tier1a"])
+    evaluated = tmp_path / "evaluated.json"
+    arm = {"id": "opus", "seats": [_OPUS], "mode": "majority"}
+    evaluated.write_text(
+        json.dumps({"schema": "review-grader-evaluated/1", "arms": [arm]})
+    )
+    for judge in sorted({r["model"] for r in as_written["reviewers"]}):
+        _check_grader(judge, "anthropic-only", None)
+        data = _check_grader(
+            judge,
+            "anthropic-only",
+            [_OPUS],
+            "--candidates",
+            candidates,
+            "--evaluated",
+            str(evaluated),
+        )
+        assert data["template_id"] == "tier1a"
+        assert [r["template_id"] for r in data["rejected"]] == stand_in_tiers
+        for row in data["rejected"]:
+            tier = row["template_id"]
+            if judge == _HAIKU:  # Haiku is the only stand-in, so nothing is left
+                why = "no model left"
+            elif tier == "tier4":  # Haiku is a regular tier4 model, not a stand-in
+                why = "equals no evaluated passing arm"
+            else:
+                why = f"stand-in seat in {tier} for environment anthropic-only"
+            assert why in row["reason"], (tier, row["reason"])
+
+
+DECIDE_TEMPLATES = {
+    "decide-eval-solo-t1b": [_SONNET],
+    "decide-eval-solo-t3": ["glm-5.4"],
+    "decide-eval-small2": ["glm-5.4", "qwen4-max"],
+    "decide-eval-small3": ["gpt-6-luna", "qwen4-max", "glm-5.4"],
+}
+
+
+@pytest.mark.parametrize("name", sorted(DECIDE_TEMPLATES))
+def test_leg_f_decide_templates_resolve_as_before_and_get_the_pinned_grader(name):
+    out = _resolve(["--template", f"@{name}", "--run-id", RUN_ID, "--env", "gateway"])
+    assert out["template_id"] == name
+    rows = [(r["model"], r["stand_in"], r["launch"]) for r in out["reviewers"]]
+    assert rows == [(m, False, None) for m in DECIDE_TEMPLATES[name]]
+    for judge in DECIDE_TEMPLATES[name]:
+        _check_grader(judge, "gateway", [_WONDER])
diff --git a/tests/review/test_review_panel_reflect_profile.py b/tests/review/test_review_panel_reflect_profile.py
index ff232beb1..7889880ae 100644
--- a/tests/review/test_review_panel_reflect_profile.py
+++ b/tests/review/test_review_panel_reflect_profile.py
@@ -15,6 +15,12 @@ from pathlib import Path
 import pytest
 from click.testing import CliRunner
 from review_panel_golden import golden_panel
+from test_review_cross_caller import (
+    _REFLECT_ROWS,
+    _check_grader,
+    _reflect_default,
+    _rows,
+)
 
 from superclaude.cli.review import panel as pnl
 from superclaude.cli.review import panel_cmd
@@ -229,3 +235,28 @@ def test_resolve_cmd_passes_sequence_into_the_round_robin_rule(tmp_path):
     ok = runner.invoke(panel_cmd.command, [*base, "--sequence", "2"])
     assert ok.exit_code == 0, ok.output
     assert len(json.loads(ok.output)["reviewers"]) == 2
+
+
+# ------------------------------------------------------------ issue 1438: grader beside reflect Tier 2
+
+
+def test_reflect_default_tier2_keeps_its_reviewers_and_the_limit_of_three(
+    tmp_path, monkeypatch
+):
+    """The command comes from reflect's own instruction file. A grader for one of its reviewers, as
+    judge, is the pinned arm (gateway) or refused (anthropic-only, no passing Claude grader)."""
+    for name in (
+        "SUPERCLAUDE_REVIEW_ENV",
+        "T3Model01",
+        "SUPERCLAUDE_REVIEW_PANEL",
+        "SUPERCLAUDE_REVIEW_TIERS",
+    ):
+        monkeypatch.delenv(name, raising=False)
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    monkeypatch.chdir(tmp_path)
+    _, out = _reflect_default()
+    assert _rows(out) == _REFLECT_ROWS["anthropic-only"]
+    assert pnl._REFLECT_MAX_REVIEWERS == 3 and len(out["reviewers"]) <= 3
+    for reviewer in out["reviewers"]:
+        _check_grader(reviewer["model"], "gateway", ["muse-wonder-1.0"])
+        _check_grader(reviewer["model"], "anthropic-only", None)

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log
index f2f663883..fd1ed1c96 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t17-test.log
@@ -1,15 +1,23 @@
 == review tests
-============ 2167 passed, 3 skipped, 1 warning in 93.83s (0:01:33) =============
-== consumer tests
-================= 11 passed, 30 deselected, 1 warning in 4.20s =================
+============ 2167 passed, 3 skipped, 1 warning in 95.52s (0:01:35) =============
+== decide tests
+============ 1149 passed, 2 skipped, 1 warning in 85.85s (0:01:25) =============
+== the two files (skips would be listed)
+======================== 41 passed, 1 warning in 0.92s =========================
 == lint and format
 All checks passed!
 2 files already formatted
-== decide modules, pinned fixtures and tier file (no line means unchanged)
+== git diff stat of decide modules; status of pinned fixtures and tier file (no line means unchanged)
 == freeze
 verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
-== the consumer tests against a changed copy of reflect's command
---env changed cross-caller failed as it should
---env changed reflect profile failed as it should
-template changed cross-caller failed as it should
-template changed reflect profile failed as it should
+== broken on purpose: each line must show failures and no skip
+heading: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 3.76s =============
+reflect-env: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 2.96s =============
+reflect-template: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 0.41s =============
+reflect-exclude: ============ 5 failed, 6 passed, 30 deselected, 1 warning in 0.33s =============
+workflow-call: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.29s =============
+workflow-engine: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.31s =============
+loop-env: ============ 2 failed, 9 passed, 30 deselected, 1 warning in 0.29s =============
+decide-template: ============ 1 failed, 10 passed, 30 deselected, 1 warning in 0.34s ============
+own-model-anthropic-only: ============ 3 failed, 8 passed, 30 deselected, 1 warning in 0.33s =============
+own-model-gateway: ============ 8 failed, 3 passed, 30 deselected, 1 warning in 0.40s =============
diff --git a/tests/review/test_review_cross_caller.py b/tests/review/test_review_cross_caller.py
index a616f50a9..61e6c73ed 100644
--- a/tests/review/test_review_cross_caller.py
+++ b/tests/review/test_review_cross_caller.py
@@ -4,9 +4,8 @@ Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. Th
 ``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
 that caller's own instruction file, so editing either file changes the result, then run through the real CLI.
 
-The leg that needs code that is not built yet is skipped with the issue that builds it: leg B waits for
-issue 1007 (RP-10, the reflect ``panel`` engine). Legs C-joint and D read issue 1002's (RP-5) shared
-finding model and ``GRADING_STATEMENT``.
+Legs C-joint and D read issue 1002's (RP-5) shared finding model and ``GRADING_STATEMENT``. Leg F (issue
+1438) pins what each consumer resolves and which grader the panel command gives it.
 """
 
 from __future__ import annotations
@@ -91,11 +90,7 @@ def _spec_panel() -> tuple[list[str], dict]:
 def _reflect_panel_engine() -> tuple[list[str], dict]:
     text = REFLECT_SKILL.read_text()
     marker = "**Panel-mode steps"
-    if marker not in text:
-        pytest.skip(
-            "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
-            "'Panel-mode steps' block yet, only the shadow step"
-        )
+    assert marker in text, "the reflect skill has no 'Panel-mode steps' block"
     block = text[text.index(marker) :]
     args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
     return args, _resolve(args)
@@ -427,33 +422,80 @@ def test_leg_e_static_workflow_calls_reflect_with_defaults():
     assert "default `panel`" in flag_line
 
 
-# ---- leg F (issue 1438): each consumer keeps its reviewers, and a grader never shares a judge's family ----
+# ---- leg F (issue 1438): each consumer keeps its reviewers, and its grader is the pinned one ----
 
 _SONNET, _HAIKU, _OPUS = "claude-sonnet-5-6", "claude-haiku-5-5", "claude-opus-5-6"
-_GATEWAY = ["muse-wonder-1.0", "gpt-6.1-sol", "muse-ember-1.1"]
-_UNCOVERED = {"muse"}  # both shipped grader templates are Muse models
+_WONDER = "muse-wonder-1.0"
+
+# The command each instruction file holds today, placeholders included.
+_LOOP_COMMAND = "--run-id <loop id> --kind <first or re-review>"
+_REFLECT_COMMAND = (
+    "--template @wonsol --run-id <reflect run id> --kind first --env anthropic-only "
+    "--hard-exclude-class <executor class> --strict-distinct"
+)
+
+# Reviewer rows (model, stand_in, launch) per environment.
+_GATEWAY_ROWS = [
+    (_WONDER, False, None),
+    ("gpt-6.1-sol", False, None),
+    ("muse-ember-1.1", False, None),
+]
+_LOOP_ROWS = {
+    "anthropic-only": [
+        (_SONNET, False, "sonnet"),
+        (_HAIKU, True, "haiku"),
+        (_HAIKU, True, "haiku"),
+    ],
+    "gateway": _GATEWAY_ROWS,
+}
+_REFLECT_ROWS = {
+    "anthropic-only": _LOOP_ROWS["anthropic-only"][:2],
+    "gateway": _GATEWAY_ROWS,
+}
+
+
+def _rows(out: dict) -> list[tuple]:
+    assert out["template_id"] == EXPECTED_TEMPLATE
+    return [(r["model"], r["stand_in"], r["launch"]) for r in out["reviewers"]]
+
+
+def _command_text(text: str) -> str:
+    found = _RESOLVE.search(text)
+    assert found, "no `superclaude review panel resolve ...` command found"
+    return found.group(1)
+
+
+def _loop_reader() -> tuple[list[str], dict]:
+    assert _command_text(SPEC_PANEL_PROMPT.read_text()) == _LOOP_COMMAND
+    return _spec_panel()
+
+
+def _reflect_default() -> tuple[list[str], dict]:
+    """Reflect's default Tier 2: the panel engine's own command."""
+    text = REFLECT_SKILL.read_text()
+    flag_line = next(
+        line for line in text.splitlines() if line.startswith("- `--t2-engine")
+    )
+    assert "default `panel`" in flag_line
+    args, out = _reflect_panel_engine()
+    block = text[text.index("**Panel-mode steps") :]
+    assert _command_text(block) == _REFLECT_COMMAND
+    return args, out
 
 
 def _workflow_call() -> tuple[list[str], dict]:
     """Workflow plan review has no resolve command: its Wave 4 line calls reflect, which has one."""
     section = WORKFLOW_SKILL.read_text().split("## Wave 4 — Reflect", 1)[1]
-    assert "/sc:reflect --mode pre --spec" in section.split("## Wave 4R", 1)[0]
-    return _reflect_panel_engine()
+    section = section.split("## Wave 4R", 1)[0]
+    assert "/sc:reflect --mode pre --spec" in section
+    assert "--t2-engine" not in section
+    return _reflect_default()
 
 
 CONSUMERS = {
-    "document review loop": (
-        _spec_panel,
-        {"anthropic-only": [_SONNET, _HAIKU, _HAIKU], "gateway": _GATEWAY},
-    ),
-    "reflect default Tier 2": (
-        _reflect_panel_engine,
-        {"anthropic-only": [_SONNET, _HAIKU], "gateway": _GATEWAY},
-    ),
-    "workflow plan review": (
-        _workflow_call,
-        {"anthropic-only": [_SONNET, _HAIKU], "gateway": _GATEWAY},
-    ),
+    "document review loop": (_loop_reader, _LOOP_ROWS),
+    "reflect default Tier 2": (_reflect_default, _REFLECT_ROWS),
+    "workflow plan review": (_workflow_call, _REFLECT_ROWS),
 }
 
 
@@ -482,26 +524,57 @@ def _grader(judge: str, env: str, *extra: str):
     )
 
 
+def _check_grader(judge: str, env: str, expected: list[str] | None, *extra: str):
+    """The one way these tests judge a grader result: exactly `expected`, or the named refusal."""
+    from superclaude.cli.review import panel as pnl
+
+    res = _grader(judge, env, *extra)
+    if expected is None:
+        assert res.exit_code == 1 and "FamilyCollision" in res.output, res.output
+        return None
+    assert res.exit_code == 0, res.output
+    data = json.loads(res.output)
+    picked = [r["model"] for r in data["resolution"]["reviewers"]]
+    assert picked == data["arm"]["seats"] == expected
+    classes = pnl.load_tiers()["classes"]
+    assert classes[judge] not in {classes[m] for m in picked}
+    return data
+
+
 @pytest.mark.parametrize("consumer", sorted(CONSUMERS))
-def test_leg_f_consumer_resolution_is_unchanged_and_its_grader_is_separated(consumer):
+def test_leg_f_consumer_resolution_is_unchanged_and_its_grader_is_pinned(consumer):
     from superclaude.cli.review import panel as pnl
 
     command, pinned = CONSUMERS[consumer]
     args, as_written = command()
     # As written first: a changed `--env` in the consumer's own command must not be overridden away.
-    assert [r["model"] for r in as_written["reviewers"]] == pinned["anthropic-only"]
+    assert _rows(as_written) == pinned["anthropic-only"]
+    for env, rows in pinned.items():
+        got = _rows(_resolve(_in_env(args, env)))
+        assert got == rows, f"{consumer}: the {env} resolution changed to {got}"
     classes = pnl.load_tiers()["classes"]
-    for env, models in pinned.items():
-        got = [r["model"] for r in _resolve(_in_env(args, env))["reviewers"]]
-        assert got == models, f"{consumer}: the {env} resolution changed to {got}"
-    for judge in pinned["gateway"]:
-        out = _grader(judge, "gateway")
-        if classes[judge] in _UNCOVERED:
-            assert out.exit_code == 1 and "FamilyCollision" in out.output
-            continue
-        assert out.exit_code == 0, out.output
-        picked = json.loads(out.output)["resolution"]["reviewers"]
-        assert classes[judge] not in {classes[r["model"]] for r in picked}
+    for judge, _, _ in pinned["gateway"]:
+        # Both shipped graders are Muse models, so a Muse judge is refused.
+        expected = None if classes[judge] == "muse" else [_WONDER]
+        _check_grader(judge, "gateway", expected)
+
+
+def _one_seat(tmp_path, tier: str) -> str:
+    path = tmp_path / f"{tier}.json"
+    slot = {"slot_id": "g", "tier": tier, "count": 1, "strategy": "fixed"}
+    path.write_text(
+        json.dumps(
+            {
+                "schema": "review-panel/1",
+                "template_id": tier,
+                "version": "1.0.0",
+                "distinct_across_slots": False,
+                "apply_to": ["first"],
+                "slots": [slot],
+            }
+        )
+    )
+    return str(path)
 
 
 @pytest.mark.parametrize("consumer", sorted(CONSUMERS))
@@ -511,46 +584,37 @@ def test_leg_f_anthropic_only_refuses_stand_ins_and_takes_an_equal_arm(
     """The environment the consumers resolve in. Every packaged passing arm is a non-Claude model,
     so the shipped graders are all refused there; a fixture arm shows what would pass."""
     command, pinned = CONSUMERS[consumer]
-    command()  # the consumer's instruction file still names its command
-    templates = {}
-    for name, tier in (("stand-in", "tier2"), ("equal", "tier1a")):
-        path = tmp_path / f"{name}.json"
-        slot = {"slot_id": "g", "tier": tier, "count": 1, "strategy": "fixed"}
-        path.write_text(
-            json.dumps(
-                {
-                    "schema": "review-panel/1",
-                    "template_id": name,
-                    "version": "1.0.0",
-                    "distinct_across_slots": False,
-                    "apply_to": ["first"],
-                    "slots": [slot],
-                }
-            )
-        )
-        templates[name] = str(path)
+    _, as_written = command()
+    assert _rows(as_written) == pinned["anthropic-only"]
+    stand_in_tiers = ["tier2", "tier2b", "tier3", "tier4", "tier5b", "tier5c"]
+    candidates = ",".join(_one_seat(tmp_path, t) for t in [*stand_in_tiers, "tier1a"])
     evaluated = tmp_path / "evaluated.json"
     arm = {"id": "opus", "seats": [_OPUS], "mode": "majority"}
     evaluated.write_text(
         json.dumps({"schema": "review-grader-evaluated/1", "arms": [arm]})
     )
-    for judge in sorted(set(pinned["anthropic-only"])):
-        packaged = _grader(judge, "anthropic-only")
-        assert packaged.exit_code == 1 and "FamilyCollision" in packaged.output
-        out = _grader(
+    for judge in sorted({r["model"] for r in as_written["reviewers"]}):
+        _check_grader(judge, "anthropic-only", None)
+        data = _check_grader(
             judge,
             "anthropic-only",
+            [_OPUS],
             "--candidates",
-            f"{templates['stand-in']},{templates['equal']}",
+            candidates,
             "--evaluated",
             str(evaluated),
         )
-        assert out.exit_code == 0, out.output
-        data = json.loads(out.output)
-        assert data["template_id"] == "equal"
-        # Haiku is the only stand-in, so for a Haiku judge the stand-in tier has no model at all.
-        why = "no model left" if judge == _HAIKU else "stand-in seat in tier2"
-        assert why in data["rejected"][0]["reason"]
+        assert data["template_id"] == "tier1a"
+        assert [r["template_id"] for r in data["rejected"]] == stand_in_tiers
+        for row in data["rejected"]:
+            tier = row["template_id"]
+            if judge == _HAIKU:  # Haiku is the only stand-in, so nothing is left
+                why = "no model left"
+            elif tier == "tier4":  # Haiku is a regular tier4 model, not a stand-in
+                why = "equals no evaluated passing arm"
+            else:
+                why = f"stand-in seat in {tier} for environment anthropic-only"
+            assert why in row["reason"], (tier, row["reason"])
 
 
 DECIDE_TEMPLATES = {
@@ -562,15 +626,10 @@ DECIDE_TEMPLATES = {
 
 
 @pytest.mark.parametrize("name", sorted(DECIDE_TEMPLATES))
-def test_leg_f_decide_templates_resolve_as_before_and_get_another_family(name):
-    from superclaude.cli.review import panel as pnl
-
+def test_leg_f_decide_templates_resolve_as_before_and_get_the_pinned_grader(name):
     out = _resolve(["--template", f"@{name}", "--run-id", RUN_ID, "--env", "gateway"])
-    models = [r["model"] for r in out["reviewers"]]
-    assert models == DECIDE_TEMPLATES[name]
-    classes = pnl.load_tiers()["classes"]
-    for judge in models:
-        res = _grader(judge, "gateway")
-        assert res.exit_code == 0, res.output
-        picked = json.loads(res.output)["resolution"]["reviewers"]
-        assert classes[judge] not in {classes[r["model"]] for r in picked}
+    assert out["template_id"] == name
+    rows = [(r["model"], r["stand_in"], r["launch"]) for r in out["reviewers"]]
+    assert rows == [(m, False, None) for m in DECIDE_TEMPLATES[name]]
+    for judge in DECIDE_TEMPLATES[name]:
+        _check_grader(judge, "gateway", [_WONDER])
diff --git a/tests/review/test_review_panel_reflect_profile.py b/tests/review/test_review_panel_reflect_profile.py
index ea2100d91..7889880ae 100644
--- a/tests/review/test_review_panel_reflect_profile.py
+++ b/tests/review/test_review_panel_reflect_profile.py
@@ -15,7 +15,12 @@ from pathlib import Path
 import pytest
 from click.testing import CliRunner
 from review_panel_golden import golden_panel
-from test_review_cross_caller import REFLECT_SKILL, _resolve_args
+from test_review_cross_caller import (
+    _REFLECT_ROWS,
+    _check_grader,
+    _reflect_default,
+    _rows,
+)
 
 from superclaude.cli.review import panel as pnl
 from superclaude.cli.review import panel_cmd
@@ -236,30 +241,22 @@ def test_resolve_cmd_passes_sequence_into_the_round_robin_rule(tmp_path):
 
 
 def test_reflect_default_tier2_keeps_its_reviewers_and_the_limit_of_three(
-    tiers, monkeypatch
+    tmp_path, monkeypatch
 ):
-    """The command comes from reflect's own instruction file (its default Tier 2); a grader for one
-    of its reviewers, as judge, is of another family (gateway) or refused (anthropic-only, no
-    passing Claude grader)."""
-    for name in ("SUPERCLAUDE_REVIEW_PANEL", "SUPERCLAUDE_REVIEW_TIERS"):
+    """The command comes from reflect's own instruction file. A grader for one of its reviewers, as
+    judge, is the pinned arm (gateway) or refused (anthropic-only, no passing Claude grader)."""
+    for name in (
+        "SUPERCLAUDE_REVIEW_ENV",
+        "T3Model01",
+        "SUPERCLAUDE_REVIEW_PANEL",
+        "SUPERCLAUDE_REVIEW_TIERS",
+    ):
         monkeypatch.delenv(name, raising=False)
-    skill = REFLECT_SKILL.read_text()
-    args = _resolve_args(
-        skill[skill.index("**Panel-mode steps") :], "reflect's 'Panel-mode steps' block"
-    )
-    runner = CliRunner()
-    res = runner.invoke(panel_cmd.command, ["resolve", *args])
-    assert res.exit_code == 0, res.output
-    models = [r["model"] for r in json.loads(res.output)["reviewers"]]
-    assert models == [SONNET, HAIKU]
-    assert pnl._REFLECT_MAX_REVIEWERS == 3 and len(models) <= 3
-    for judge in models:
-        base = ["grader", "--judge-model", judge, "--run-id", "r1", "--env"]
-        gateway = runner.invoke(panel_cmd.command, [*base, "gateway"])
-        assert gateway.exit_code == 0, gateway.output
-        picked = json.loads(gateway.output)["resolution"]["reviewers"]
-        assert tiers["classes"][judge] not in {
-            tiers["classes"][r["model"]] for r in picked
-        }
-        own = runner.invoke(panel_cmd.command, [*base, "anthropic-only"])
-        assert own.exit_code == 1 and "FamilyCollision" in own.output
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    monkeypatch.chdir(tmp_path)
+    _, out = _reflect_default()
+    assert _rows(out) == _REFLECT_ROWS["anthropic-only"]
+    assert pnl._REFLECT_MAX_REVIEWERS == 3 and len(out["reviewers"]) <= 3
+    for reviewer in out["reviewers"]:
+        _check_grader(reviewer["model"], "gateway", ["muse-wonder-1.0"])
+        _check_grader(reviewer["model"], "anthropic-only", None)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:464 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=consumer-env-override fix=assert the reviewers of the command exactly as written equal the anthropic-only pin, before any --env override first=A1 origin=new: _in_env overwrites the environment the consumer's own command carries and the as-written result is thrown away, so a changed --env still passes.
F1.2 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_panel_reflect_profile.py:240 anchor="each fails if its consumer's resolution changes" chk=y,n,n,y family=hardcoded-consumer-command fix=take reflect's arguments from the Panel-mode steps block of its instruction file first=A1 origin=new: The reflect profile test hard-codes @wonsol, anthropic-only and strict distinct and never reads the instruction file.
F2.1 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:548 anchor="each fails if its consumer's resolution changes or a same-family grader is returned" chk=y,n,n,n family=grader-family-unchecked fix=after line 550 add an assert that the picked reviewer models equal the fixture arm first=A1 origin=late: the anthropic-only test gets a passing grader back but checks only the template name, never which model was picked. With the grader returning the judge's own model in that environment only, all 11 new tests still passed.
F2.2 sev=blocking trigger=B1 ac=T17.AC1 at=tests/review/test_review_cross_caller.py:94 anchor="each fails if its consumer's resolution changes" chk=y,n,n,n family=skip-instead-of-fail fix=replace the pytest.skip in _reflect_panel_engine with an assert first=A1 origin=late: if reflect's Panel-mode steps heading or block goes away, the reflect and workflow tests in this file skip instead of failing; renaming the heading in a copy gave 4 skipped, and the workflow plan review has no other test.

Saved-probe re-check hit locations (may be empty): tests/review/test_review_cross_caller.py
tests/review/test_review_panel_reflect_profile.py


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
