1694f1d7a799cd0b24918dc7cdaf758c07401b92
Review one task for spec compliance.

Task brief: ## Task 16: Ship the grader templates the evaluation supports

Depends on: Task 13, Task 15

Write `./artifacts/fallback-decision.md` quoting the fallback branch of `tests/review/grader_eval/comparison.md`, the numbers it rests on from `tests/review/grader_eval/scores.json`, the best-passing order applied, and the judge families that have no evaluated passing grader. Create `src/superclaude/cli/review/data/review-grader-evaluated.json`, listing each evaluated passing shippable arm (models, seat multiplicity, aggregation mode, tiers, study id and the freeze root). If a shippable smaller-model arm passed in the majority mode, create the templates `src/superclaude/cli/review/data/review-panel.grader-a.json` (and `-b`, `-c` as needed) so that each equals an evaluated passing arm. If no shippable smaller-model arm passed, create 2 to 3 templates among Sonnet, Sol and Wonder, each equal to a larger-model arm that passed the first hypothesis and each on a different family; when fewer than two such families exist, ship nothing, record the count, mark this task and Task 17 not complete and ask the owner. A template's seats are expressed with tier names only, and `superclaude review panel resolve` on each shipped template must return exactly its evaluated arm in the `gateway` environment. Do not name the templates with the prefix `decide-eval-` (a test globs that prefix) and do not edit the tier file.

Covers: REQ-1438004

Acceptance criteria:
T16.AC1: `./artifacts/fallback-decision.md` states which branch applies, quotes the numbers and lists the uncovered judge families; the template files and `review-grader-evaluated.json` match that branch.
T16.AC2: Every created template passes `uv run superclaude review panel validate <file>`, `panel resolve` on it equals its evaluated arm, and for every judge model in the `classes` map `superclaude review panel grader` returns a grader whose resolution equals an evaluated passing arm of a different family, or fails closed with the family-collision refusal; a test in `tests/review/test_review_panel.py` covers a covered family, an uncovered family and the zero, one, two and three qualifying-family counts.
T16.AC3: `uv run pytest tests/review tests/skills/test_model_alias_policy.py -q` passes without editing any pinned fixture or golden file.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 1694f1d7a799cd0b24918dc7cdaf758c07401b92
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md
new file mode 100644
index 000000000..eb0baec92
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md
@@ -0,0 +1,38 @@
+# Fallback decision
+
+## Branch
+
+**Pass branch.** `tests/review/grader_eval/comparison.md`, section "Fallback decision": "The **pass branch** applies: a smaller-model setup that a template can express passed."
+
+## Numbers it rests on
+
+From `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json` (`fallback.branch` = `pass`; freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`). Opus kept 33 of 36 items consistent; a setup needs 32.
+
+| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded) |
+|---|---|---|---|---|---|
+| gpt-6.1-sol (larger) | 35 | 1 | 4,331 | 14.6 | tier2, tier5b |
+| qwen4-max | 35 | 1 | 4,707 | 14.5 | none |
+| muse-wonder-1.0 | 32 | 1 | 5,528 | 9.4 | tier5a |
+| muse-ember-1.1 | 32 | 1 | 6,463 | 10.0 | tier5c |
+| muse-wonder-1.0 twice | 32 | 2 | 11,162 | 9.9 | tier5a with count 2 |
+
+## Best passing order applied
+
+Highest consistency, then fewest seats, then lower median tokens, then lower median seconds, then setup id. It gives the order of the table above.
+
+## What is shipped
+
+- `review-panel.grader-a.json`: muse-wonder-1.0, the first smaller setup in the order that a plain `panel resolve` returns.
+- `review-panel.grader-b.json`: muse-ember-1.1.
+- No template for the two-seat muse-wonder-1.0 setup. It costs about twice the tokens and has no more consistent items.
+- No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
+- No template for gpt-6.1-sol: this branch ships smaller-model setups.
+- `review-grader-evaluated.json` lists all five passing setups. A caller's template that resolves to one of them, with no stand-in seat and another family than the judges, is accepted. `tiers` in that file is the first tier that lists the model, copied from the frozen arms file, not the seat a shipped template uses.
+
+## Seats when judges are given
+
+In the `gateway` environment: A fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given are excluded together, so a tier can return a different setup when judges are given. Examples for qwen4-max: tier3 with a GLM judge; tier2b with GPT and GLM judges; tier2 with GPT, GLM and Grok judges.
+
+## Judge families without an evaluated passing grader
+
+The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippable. With the shipped templates, **muse** is uncovered: any judge set that includes a Muse model gets the family-collision refusal. The frozen rule allows a named refusal. The other eight families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log
new file mode 100644
index 000000000..7dbe038de
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log
@@ -0,0 +1,23 @@
+src/superclaude/cli/review/data/review-panel.grader-a.json: valid panel file
+      "model": "muse-wonder-1.0",
+src/superclaude/cli/review/data/review-panel.grader-b.json: valid panel file
+      "model": "muse-ember-1.1",
+== covered judge
+    "template_id": "grader-a",
+  "template_id": "grader-a"
+== muse judge
+Error: FamilyCollision: no candidate gives an evaluated grader of another family than the judge: grader-a: the resolution ['claude-sonnet-5-6'] equals no evaluated passing arm; grader-b: no model left after excluding the judge family: no model available for tier5c after exclusion
+exit=1
+== tests
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+============ 2338 passed, 3 skipped, 1 warning in 100.46s (0:01:40) ============
+== lint and format
+All checks passed!
+1 file already formatted
+== freeze
+verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+== evaluated entries against arms.json
+5 entries, 5 equal on id, seats, mode, tiers
+== pinned files (no line means unchanged)
diff --git a/src/superclaude/cli/review/data/review-grader-evaluated.json b/src/superclaude/cli/review/data/review-grader-evaluated.json
new file mode 100644
index 000000000..4a6f573c1
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-grader-evaluated.json
@@ -0,0 +1,12 @@
+{
+  "schema": "review-grader-evaluated/1",
+  "study_id": "grader-eval-1438-2",
+  "freeze_root": "8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2",
+  "arms": [
+    {"id": "gpt-6.1-sol", "seats": ["gpt-6.1-sol"], "mode": "majority", "tiers": ["tier1b"]},
+    {"id": "qwen4-max", "seats": ["qwen4-max"], "mode": "majority", "tiers": ["tier2"]},
+    {"id": "muse-wonder-1.0", "seats": ["muse-wonder-1.0"], "mode": "majority", "tiers": ["tier2"]},
+    {"id": "muse-ember-1.1", "seats": ["muse-ember-1.1"], "mode": "majority", "tiers": ["tier4"]},
+    {"id": "muse-wonder-1.0+muse-wonder-1.0", "seats": ["muse-wonder-1.0", "muse-wonder-1.0"], "mode": "majority", "tiers": ["tier2", "tier2"]}
+  ]
+}
diff --git a/src/superclaude/cli/review/data/review-panel.grader-a.json b/src/superclaude/cli/review/data/review-panel.grader-a.json
new file mode 100644
index 000000000..3bf43351f
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.grader-a.json
@@ -0,0 +1,11 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "grader-a",
+  "version": "1.0.0",
+  "description": "Stop-rule claim grader, one seat on Tier 5a (Muse Wonder 1.0). Passed study grader-eval-1438-2.",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "g", "tier": "tier5a", "count": 1, "strategy": "fixed"}
+  ]
+}
diff --git a/src/superclaude/cli/review/data/review-panel.grader-b.json b/src/superclaude/cli/review/data/review-panel.grader-b.json
new file mode 100644
index 000000000..6e26effe4
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.grader-b.json
@@ -0,0 +1,11 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "grader-b",
+  "version": "1.0.0",
+  "description": "Stop-rule claim grader, one seat on Tier 5c (Muse Ember 1.1). Passed study grader-eval-1438-2.",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "g", "tier": "tier5c", "count": 1, "strategy": "fixed"}
+  ]
+}
diff --git a/tests/review/test_review_panel.py b/tests/review/test_review_panel.py
index 7b02a7ce0..a406b7602 100644
--- a/tests/review/test_review_panel.py
+++ b/tests/review/test_review_panel.py
@@ -632,6 +632,86 @@ def test_grader_without_candidates_uses_the_packaged_grader_templates(
     assert none.exit_code == 1 and "no candidates" in none.output
 
 
+PACKAGED_GRADERS = {
+    "grader-a": "muse-wonder-1.0",
+    "grader-b": "muse-ember-1.1",
+}
+
+
+@pytest.mark.parametrize("name,model", sorted(PACKAGED_GRADERS.items()))
+def test_each_packaged_grader_template_resolves_to_its_evaluated_arm(
+    tiers, name, model
+):
+    from superclaude.cli.review import grader_select as gs
+
+    path = panel_cmd._data_dir() / f"review-panel.{name}.json"
+    ok = CliRunner().invoke(panel_cmd.command, ["validate", str(path)])
+    assert ok.exit_code == 0, ok.output
+    res = pnl.resolve(pnl.load_panel(f"@{name}"), tiers, "gateway", "r1")
+    assert [r["model"] for r in res["reviewers"]] == [model]
+    assert [model] in [a["seats"] for a in gs.load_evaluated()["arms"]]
+
+
+@pytest.mark.parametrize("judge", sorted(pnl.load_tiers()["classes"]))
+def test_packaged_grader_is_of_another_family_or_refused(tiers, judge):
+    from superclaude.cli.review import grader_select as gs
+
+    out = _grader(["--judge-model", judge, "--run-id", "r1"])
+    family = tiers["classes"][judge]
+    if family == "muse":  # uncovered: every shipped grader is a Muse model
+        assert out.exit_code == 1 and "FamilyCollision" in out.output
+        return
+    assert out.exit_code == 0, out.output
+    data = json.loads(out.output)
+    models = [r["model"] for r in data["resolution"]["reviewers"]]
+    assert data["template_id"] == "grader-a" and data["arm"]["seats"] == models
+    assert family not in {tiers["classes"][m] for m in models}
+    assert data["arm"] in gs.load_evaluated()["arms"]
+
+
+@pytest.mark.parametrize(
+    "tier,judges",
+    [
+        ("tier3", ["glm-5.4"]),
+        ("tier2b", ["gpt-6.1-terra", "glm-5.4"]),
+        ("tier2", ["gpt-6.1-sol", "glm-5.4", "grok-4.7"]),
+    ],
+)
+def test_excluded_judge_families_can_leave_a_tier_with_the_qwen_arm(
+    tmp_path, tier, judges
+):
+    args = [x for judge in judges for x in ("--judge-model", judge)]
+    args += ["--run-id", "r1", "--candidates", _template(tmp_path, "solo-q", tier)]
+    out = _grader(args)
+    assert out.exit_code == 0, out.output
+    assert json.loads(out.output)["arm"]["seats"] == ["qwen4-max"]
+
+
+@pytest.mark.parametrize("count", [0, 1, 2, 3])
+def test_grader_with_zero_to_three_qualifying_families(tmp_path, count):
+    families = [
+        ("sonnet", "tier1b", SONNET),
+        ("gpt", "tier5b", "gpt-6.1-sol"),
+        ("muse", "tier5a", "muse-wonder-1.0"),
+    ]
+    listed = families[:count]
+    ev = _evaluated_file(tmp_path, *[(model,) for _, _, model in listed])
+    candidates = ",".join(_template(tmp_path, f, tier) for f, tier, _ in families)
+    for judge_family, _, judge in families:
+        out = _grader(
+            ["--judge-model", judge, "--run-id", "r1", "--evaluated", ev]
+            + ["--candidates", candidates]
+        )
+        others = [model for f, _, model in listed if f != judge_family]
+        if not others:
+            assert out.exit_code == 1 and "FamilyCollision" in out.output
+        else:
+            # An excluded first model lets a tier fall through, so check the model, not the template.
+            assert out.exit_code == 0, out.output
+            picked = json.loads(out.output)["resolution"]["reviewers"]
+            assert [r["model"] in others for r in picked] == [True]
+
+
 def _seat(tmp_path, name, verdicts):
     path = tmp_path / f"{name}.json"
     path.write_text(json.dumps(verdicts))

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md
index 4e5a215aa..eb0baec92 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md
@@ -8,13 +8,13 @@
 
 From `tests/review/grader_eval/studies/grader-eval-1438-2/scores.json` (`fallback.branch` = `pass`; freeze root `8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2`). Opus kept 33 of 36 items consistent; a setup needs 32.
 
-| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tier that seats it |
+| Setup | Consistent items | Seats | Median tokens (frozen count) | Median s | Tiers whose single fixed seat returns it from a plain `panel resolve` (gateway, packaged tier file, nothing excluded) |
 |---|---|---|---|---|---|
 | gpt-6.1-sol (larger) | 35 | 1 | 4,331 | 14.6 | tier2, tier5b |
-| qwen4-max | 35 | 1 | 4,707 | 14.5 | tier3, only when glm-5.4 is excluded (a GLM judge) |
+| qwen4-max | 35 | 1 | 4,707 | 14.5 | none |
 | muse-wonder-1.0 | 32 | 1 | 5,528 | 9.4 | tier5a |
 | muse-ember-1.1 | 32 | 1 | 6,463 | 10.0 | tier5c |
-| muse-wonder-1.0 twice | 32 | 2 | 11,162 | 9.9 | tier5a |
+| muse-wonder-1.0 twice | 32 | 2 | 11,162 | 9.9 | tier5a with count 2 |
 
 ## Best passing order applied
 
@@ -22,13 +22,17 @@ Highest consistency, then fewest seats, then lower median tokens, then lower med
 
 ## What is shipped
 
-- `review-panel.grader-a.json`: muse-wonder-1.0, the first smaller setup in the order that a template can seat.
+- `review-panel.grader-a.json`: muse-wonder-1.0, the first smaller setup in the order that a plain `panel resolve` returns.
 - `review-panel.grader-b.json`: muse-ember-1.1.
-- No template for the two-seat muse-wonder-1.0 setup. It costs twice the tokens, is no steadier, and the default choice could never reach it: it is refused for exactly the judges that refuse grader-a.
+- No template for the two-seat muse-wonder-1.0 setup. It costs about twice the tokens and has no more consistent items.
 - No template for qwen4-max: no one-seat template returns it from a plain `panel resolve`.
 - No template for gpt-6.1-sol: this branch ships smaller-model setups.
-- `review-grader-evaluated.json` lists all five passing setups, gpt-6.1-sol and qwen4-max included, so a caller's own template that resolves to one of them is accepted. qwen4-max is reached only through a tier3 seat for a GLM judge; no shipped template uses it.
+- `review-grader-evaluated.json` lists all five passing setups. A caller's template that resolves to one of them, with no stand-in seat and another family than the judges, is accepted. `tiers` in that file is the first tier that lists the model, copied from the frozen arms file, not the seat a shipped template uses.
+
+## Seats when judges are given
+
+In the `gateway` environment: A fixed seat returns the first model in its tier's list whose family is not a judge's family. The families of all judges given are excluded together, so a tier can return a different setup when judges are given. Examples for qwen4-max: tier3 with a GLM judge; tier2b with GPT and GLM judges; tier2 with GPT, GLM and Grok judges.
 
 ## Judge families without an evaluated passing grader
 
-The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippable. With the shipped templates, **muse** is uncovered: a Muse judge gets the family-collision refusal. The frozen rule allows a named refusal. opus, sonnet, haiku, fable, gpt, glm, grok and qwen are covered.
+The frozen scores say none (`fallback.uncovered_families` is empty), because they count qwen4-max as shippable. With the shipped templates, **muse** is uncovered: any judge set that includes a Muse model gets the family-collision refusal. The frozen rule allows a named refusal. The other eight families (opus, sonnet, haiku, fable, gpt, glm, grok, qwen) are covered.
diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log
index d6da82d23..7dbe038de 100644
--- a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t16-test.log
@@ -1,14 +1,23 @@
-  "arm": {
-    "id": "qwen4-max",
-    "mode": "majority",
-    "seats": [
+src/superclaude/cli/review/data/review-panel.grader-a.json: valid panel file
+      "model": "muse-wonder-1.0",
+src/superclaude/cli/review/data/review-panel.grader-b.json: valid panel file
+      "model": "muse-ember-1.1",
+== covered judge
+    "template_id": "grader-a",
+  "template_id": "grader-a"
+== muse judge
 Error: FamilyCollision: no candidate gives an evaluated grader of another family than the judge: grader-a: the resolution ['claude-sonnet-5-6'] equals no evaluated passing arm; grader-b: no model left after excluding the judge family: no model available for tier5c after exclusion
 exit=1
+== tests
     return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
 
 -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-============ 2336 passed, 3 skipped, 1 warning in 131.10s (0:02:11) ============
+============ 2338 passed, 3 skipped, 1 warning in 100.46s (0:01:40) ============
+== lint and format
 All checks passed!
 1 file already formatted
+== freeze
 verify ok root 8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2
+== evaluated entries against arms.json
+5 entries, 5 equal on id, seats, mode, tiers
 == pinned files (no line means unchanged)
diff --git a/src/superclaude/cli/review/data/review-grader-evaluated.json b/src/superclaude/cli/review/data/review-grader-evaluated.json
index 53d985c12..4a6f573c1 100644
--- a/src/superclaude/cli/review/data/review-grader-evaluated.json
+++ b/src/superclaude/cli/review/data/review-grader-evaluated.json
@@ -3,10 +3,10 @@
   "study_id": "grader-eval-1438-2",
   "freeze_root": "8cdd61b1ff3e478c60dea56e66983056529d45eac31d1f0976632bdbd40afbc2",
   "arms": [
-    {"id": "gpt-6.1-sol", "seats": ["gpt-6.1-sol"], "mode": "majority", "tiers": ["tier2", "tier5b"]},
-    {"id": "qwen4-max", "seats": ["qwen4-max"], "mode": "majority", "tiers": ["tier3"]},
-    {"id": "muse-wonder-1.0", "seats": ["muse-wonder-1.0"], "mode": "majority", "tiers": ["tier5a"]},
-    {"id": "muse-ember-1.1", "seats": ["muse-ember-1.1"], "mode": "majority", "tiers": ["tier5c"]},
-    {"id": "muse-wonder-1.0+muse-wonder-1.0", "seats": ["muse-wonder-1.0", "muse-wonder-1.0"], "mode": "majority", "tiers": ["tier5a"]}
+    {"id": "gpt-6.1-sol", "seats": ["gpt-6.1-sol"], "mode": "majority", "tiers": ["tier1b"]},
+    {"id": "qwen4-max", "seats": ["qwen4-max"], "mode": "majority", "tiers": ["tier2"]},
+    {"id": "muse-wonder-1.0", "seats": ["muse-wonder-1.0"], "mode": "majority", "tiers": ["tier2"]},
+    {"id": "muse-ember-1.1", "seats": ["muse-ember-1.1"], "mode": "majority", "tiers": ["tier4"]},
+    {"id": "muse-wonder-1.0+muse-wonder-1.0", "seats": ["muse-wonder-1.0", "muse-wonder-1.0"], "mode": "majority", "tiers": ["tier2", "tier2"]}
   ]
 }
diff --git a/tests/review/test_review_panel.py b/tests/review/test_review_panel.py
index d3380fc42..a406b7602 100644
--- a/tests/review/test_review_panel.py
+++ b/tests/review/test_review_panel.py
@@ -669,11 +669,20 @@ def test_packaged_grader_is_of_another_family_or_refused(tiers, judge):
     assert data["arm"] in gs.load_evaluated()["arms"]
 
 
-def test_a_tier3_template_gives_a_glm_judge_the_evaluated_qwen_arm():
-    out = _grader(
-        ["--judge-model", "glm-5.4", "--run-id", "r1"]
-        + ["--candidates", "@decide-eval-solo-t3"]
-    )
+@pytest.mark.parametrize(
+    "tier,judges",
+    [
+        ("tier3", ["glm-5.4"]),
+        ("tier2b", ["gpt-6.1-terra", "glm-5.4"]),
+        ("tier2", ["gpt-6.1-sol", "glm-5.4", "grok-4.7"]),
+    ],
+)
+def test_excluded_judge_families_can_leave_a_tier_with_the_qwen_arm(
+    tmp_path, tier, judges
+):
+    args = [x for judge in judges for x in ("--judge-model", judge)]
+    args += ["--run-id", "r1", "--candidates", _template(tmp_path, "solo-q", tier)]
+    out = _grader(args)
     assert out.exit_code == 0, out.output
     assert json.loads(out.output)["arm"]["seats"] == ["qwen4-max"]
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T16.AC1 at=src/superclaude/cli/review/data/review-grader-evaluated.json:5 anchor="listing each evaluated passing shippable arm" chk=y,n,n,n family=qwen-arm-omitted fix=add the qwen4-max arm (tier3) and update fallback-decision.md covers="listing each evaluated passing shippable arm" first=A1 origin=new: The frozen scores mark qwen4-max as passing and shippable but the list omits it, so a GLM judge with a tier3 template is refused.
F1.2 sev=blocking trigger=B2 ac=T16.AC1 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:30 anchor=src/superclaude/cli/review/data/review-tiers.default.json:9 chk=n,y,n,n family=qwen-seat-claim fix=say a tier3 seat returns qwen4-max when glm is excluded first=A1 origin=new: The note says no tier seats qwen4-max.
F2.1 sev=blocking trigger=B2 ac=T16.AC1 at=.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:30 anchor=src/superclaude/cli/review/data/review-tiers.default.json:8 chk=n,y,n,n family=qwen-seat-claim fix=replace "qwen4-max is reached only through a tier3 seat for a GLM judge" with "with one judge model, qwen4-max is reached only through a tier3 seat for a GLM judge", and drop or narrow "only when" on line 14 the same way first=A2 origin=fix-induced: The note says only a tier3 seat for a GLM judge reaches qwen4-max, but the grader command accepts several judges. With GPT and GLM judges a tier2b seat returns qwen4-max, and with GPT, GLM and Grok judges a tier2 seat does too.

Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/data/review-grader-evaluated.json:7
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:14
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:28
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:30
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:34
.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/fallback-decision.md:38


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
