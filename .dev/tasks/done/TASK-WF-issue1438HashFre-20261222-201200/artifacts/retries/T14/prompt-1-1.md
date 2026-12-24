666860d0626caad7115167dcd81d8766c30c995c
Review one task for spec compliance.

Task brief: ## Task 14: Add the family-separation and grader selection module

Depends on: Task 3

Create `src/superclaude/cli/review/grader_select.py`: `model_family(model, tiers)` reads the `classes` map of the tier file and raises `UnknownFamily` for a model that has no entry (fail closed); `check_family_separation(grader_models, judge_models, tiers)` returns the list of collisions; `select_grader(candidates, judge_models, tiers, env, run_id, evaluated)` takes an explicit environment, reads the evaluated passing arms (models, seat multiplicity and aggregation mode) from the data file `src/superclaude/cli/review/data/review-grader-evaluated.json` unless a path is given, resolves each candidate panel template with `resolve` from `src/superclaude/cli/review/panel.py` using `hard_exclude` set to every model id of the judge's families (and `strict_distinct` only for a template that declares distinct seats, never for one that declares repeated seats), rejects with a named reason any resolution that holds a stand-in seat or does not equal an evaluated passing arm, rechecks separation on the result, and returns the first candidate that passes together with the reasons the earlier ones were rejected; when none passes it raises `FamilyCollision`. It does not edit `panel.py` and holds no full Claude model id string. Add tests to `tests/review/test_review_panel.py` and `tests/review/test_review_panel_exclusion.py` using a fixture evaluated-arms file.

Covers: REQ-1438004

Acceptance criteria:
T14.AC1: Tests parametrized over every family in the `classes` map of the tier file (opus, sonnet, haiku, fable, gpt, muse, glm, grok, qwen) show that `select_grader` never returns a grader model of the judge's family, and a test with candidates that all sit in the judge's family raises `FamilyCollision`.
T14.AC2: Tests show that a winning same-model two-seat arm is returned unchanged, that a resolution that differs from every evaluated passing arm is refused with a reason, and that a stand-in seat in the `anthropic-only` environment is refused with a named reason.
T14.AC3: A judge or grader model missing from `classes` raises `UnknownFamily`; at least one new test fails before the module exists.
T14.AC4: `uv run pytest tests/review/test_review_panel.py tests/review/test_review_panel_exclusion.py -v` passes, including `test_no_exclusion_is_byte_identical_to_golden`.
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 666860d0626caad7115167dcd81d8766c30c995c
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t14-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t14-test.log
new file mode 100644
index 000000000..05503f3fb
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t14-test.log
@@ -0,0 +1,8 @@
+== panel.py status
+== format and lint
+3 files already formatted
+All checks passed!
+== tests
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 290 passed, 1 warning in 6.52s ========================
diff --git a/src/superclaude/cli/review/grader_select.py b/src/superclaude/cli/review/grader_select.py
new file mode 100644
index 000000000..53731c8fc
--- /dev/null
+++ b/src/superclaude/cli/review/grader_select.py
@@ -0,0 +1,181 @@
+"""Family separation and grader selection for the shared review panel (issue 1438).
+
+A grader and the judge it serves never share a model family. The family of a model is its entry
+in the `classes` map of the tier file; a model without an entry has no family and every function
+here fails closed (`UnknownFamily`). `select_grader` resolves candidate panel templates with the
+judge's whole family excluded (`hard_exclude`), refuses a stand-in seat, re-checks the family
+separation on the result, and returns the first candidate whose resolution equals an arm that the
+evaluation found to pass (`data/review-grader-evaluated.json`). It edits nothing in `panel.py`.
+"""
+
+from __future__ import annotations
+
+import json
+from collections.abc import Mapping, Sequence
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review import panel as pnl
+
+EVALUATED_SCHEMA = "review-grader-evaluated/1"
+EVALUATED_PATH = Path(__file__).resolve().parent / "data/review-grader-evaluated.json"
+PASS_MODE = "majority"
+
+
+class GraderSelectError(Exception):
+    """A grader selection was refused."""
+
+
+class UnknownFamily(GraderSelectError):
+    """A model has no entry in the `classes` map of the tier file."""
+
+
+class FamilyCollision(GraderSelectError):
+    """No candidate gives a grader of another family than the judge; `reasons` says why each failed."""
+
+    def __init__(self, message: str, reasons: Sequence[str] = ()) -> None:
+        super().__init__(message)
+        self.reasons = list(reasons)
+
+
+def model_family(model: str, tiers: Mapping[str, Any]) -> str:
+    """The family of a model (its `classes` entry); `UnknownFamily` when it has none."""
+    family = tiers.get("classes", {}).get(model)
+    if not isinstance(family, str) or not family:
+        raise UnknownFamily(f"model {model} has no family in the tier file classes map")
+    return family
+
+
+def check_family_separation(
+    grader_models: Sequence[str],
+    judge_models: Sequence[str],
+    tiers: Mapping[str, Any],
+) -> list[dict[str, str]]:
+    """Every pair of a grader model and a judge model that share a family (empty when separated)."""
+    out = []
+    for grader in grader_models:
+        for judge in judge_models:
+            if model_family(grader, tiers) == model_family(judge, tiers):
+                out.append(
+                    {
+                        "grader": grader,
+                        "judge": judge,
+                        "family": model_family(grader, tiers),
+                    }
+                )
+    return out
+
+
+def judge_family_models(
+    judge_models: Sequence[str], tiers: Mapping[str, Any]
+) -> list[str]:
+    """Every model id of the judge's families, sorted (the `hard_exclude` set)."""
+    families = {model_family(m, tiers) for m in judge_models}
+    return sorted(m for m, f in tiers.get("classes", {}).items() if f in families)
+
+
+def load_evaluated(path: Path | str | None = None) -> dict[str, Any]:
+    """The evaluated passing arms (`review-grader-evaluated/1`); the packaged file by default."""
+    target = Path(path) if path is not None else EVALUATED_PATH
+    try:
+        data = json.loads(target.read_text(encoding="utf-8"))
+    except OSError as exc:
+        raise GraderSelectError(f"no evaluated grader file: {target}") from exc
+    if not isinstance(data, dict) or data.get("schema") != EVALUATED_SCHEMA:
+        raise GraderSelectError(f"{target}: schema must be {EVALUATED_SCHEMA}")
+    for arm in data.get("arms", []):
+        if arm.get("mode") != PASS_MODE:
+            raise GraderSelectError(
+                f"{target}: arm {arm.get('id')} is not a {PASS_MODE} arm"
+            )
+    return data
+
+
+def _arm_for(models: Sequence[str], evaluated: Mapping[str, Any]) -> dict | None:
+    want = sorted(models)
+    for arm in evaluated.get("arms", []):
+        if sorted(arm["seats"]) == want:
+            return arm
+    return None
+
+
+def select_grader(
+    candidates: Sequence[Mapping[str, Any]],
+    judge_models: Sequence[str],
+    tiers: Mapping[str, Any],
+    env: str,
+    run_id: str,
+    evaluated: Mapping[str, Any] | Path | str | None = None,
+    *,
+    review_kind: str = "first",
+) -> dict[str, Any]:
+    """The first candidate template whose resolution is a grader of another family than every
+    judge model and equals an evaluated passing arm; raises `FamilyCollision` when none does.
+
+    Each candidate resolves with `hard_exclude` set to every model id of the judge's families, and
+    `strict_distinct` only when the template declares distinct seats (a template that repeats a
+    model, such as a same-model pair, is never forced apart). A resolution with a stand-in seat is
+    refused. An explicit environment is required.
+    """
+    if not judge_models:
+        raise GraderSelectError("select_grader needs at least one judge model")
+    if env not in tiers["environments"]:
+        raise GraderSelectError(f"unknown environment '{env}'")
+    data = evaluated if isinstance(evaluated, Mapping) else load_evaluated(evaluated)
+    hard = judge_family_models(judge_models, tiers)
+    rejected: list[dict[str, str]] = []
+
+    def refuse(template_id: str, reason: str) -> None:
+        rejected.append({"template_id": template_id, "reason": reason})
+
+    for panel in candidates:
+        template_id = str(panel.get("template_id"))
+        try:
+            resolution = pnl.resolve(
+                panel,
+                tiers,
+                env,
+                run_id,
+                review_kind,
+                hard_exclude=hard,
+                strict_distinct=bool(panel.get("distinct_across_slots")),
+            )
+        except (pnl.NoModelAvailable, ValueError) as exc:
+            refuse(
+                template_id, f"no model left after excluding the judge family: {exc}"
+            )
+            continue
+        reviewers = resolution["reviewers"]
+        stand = [r["tier"] for r in reviewers if r["stand_in"]]
+        if stand:
+            refuse(
+                template_id,
+                f"stand-in seat in {', '.join(stand)} for environment {env}",
+            )
+            continue
+        models = [r["model"] for r in reviewers]
+        collisions = check_family_separation(models, judge_models, tiers)
+        if collisions:
+            refuse(template_id, f"family collision: {collisions[0]}")
+            continue
+        arm = _arm_for(models, data)
+        if arm is None:
+            refuse(
+                template_id,
+                f"the resolution {sorted(models)} equals no evaluated passing arm",
+            )
+            continue
+        return {
+            "template_id": template_id,
+            "resolution": resolution,
+            "arm": arm,
+            "judge_models": list(judge_models),
+            "judge_families": sorted({model_family(m, tiers) for m in judge_models}),
+            "rejected": rejected,
+        }
+    reasons = [f"{r['template_id']}: {r['reason']}" for r in rejected]
+    raise FamilyCollision(
+        "no candidate gives an evaluated grader of another family than the judge: "
+        + ("; ".join(reasons) or "no candidates"),
+        reasons,
+    )
diff --git a/tests/review/test_review_panel.py b/tests/review/test_review_panel.py
index e90a0e200..640ab1051 100644
--- a/tests/review/test_review_panel.py
+++ b/tests/review/test_review_panel.py
@@ -402,6 +402,61 @@ def test_packaged_defaults_are_read_through_importlib_resources():
     assert (root / "review-tiers.default.json").is_file()
 
 
+def test_model_family_reads_the_classes_map_and_fails_closed(tiers):
+    from superclaude.cli.review import grader_select as gs
+
+    assert gs.model_family("claude-opus-5-5", tiers) == "opus"
+    assert gs.model_family("gpt-6.1-sol", tiers) == "gpt"
+    assert gs.model_family("muse-ember-1.1", tiers) == "muse"
+    with pytest.raises(gs.UnknownFamily):
+        gs.model_family("not-a-model", tiers)
+    with pytest.raises(gs.UnknownFamily):
+        gs.model_family("", tiers)
+
+
+def test_check_family_separation_lists_every_shared_family(tiers):
+    from superclaude.cli.review import grader_select as gs
+
+    assert gs.check_family_separation(["glm-5.4"], ["claude-opus-5-5"], tiers) == []
+    out = gs.check_family_separation(
+        ["gpt-6.1-terra", "qwen4-max"], ["gpt-6.1-sol", "claude-opus-5-5"], tiers
+    )
+    assert out == [{"grader": "gpt-6.1-terra", "judge": "gpt-6.1-sol", "family": "gpt"}]
+    with pytest.raises(gs.UnknownFamily):
+        gs.check_family_separation(["qwen4-max"], ["not-a-model"], tiers)
+
+
+def test_judge_family_models_lists_every_model_of_the_family(tiers):
+    from superclaude.cli.review import grader_select as gs
+
+    assert gs.judge_family_models(["gpt-6-luna"], tiers) == [
+        "gpt-6-luna",
+        "gpt-6.1-sol",
+        "gpt-6.1-terra",
+    ]
+
+
+def test_load_evaluated_checks_schema_and_mode(tmp_path):
+    from superclaude.cli.review import grader_select as gs
+
+    good = {
+        "schema": gs.EVALUATED_SCHEMA,
+        "arms": [{"id": "a", "seats": ["glm-5.4"], "mode": "majority"}],
+    }
+    path = tmp_path / "e.json"
+    path.write_text(json.dumps(good))
+    assert gs.load_evaluated(path)["arms"][0]["id"] == "a"
+    good["arms"][0]["mode"] = "unanimous"
+    path.write_text(json.dumps(good))
+    with pytest.raises(gs.GraderSelectError, match="majority"):
+        gs.load_evaluated(path)
+    path.write_text(json.dumps({"schema": "other/1", "arms": []}))
+    with pytest.raises(gs.GraderSelectError, match="schema"):
+        gs.load_evaluated(path)
+    with pytest.raises(gs.GraderSelectError, match="no evaluated grader file"):
+        gs.load_evaluated(tmp_path / "missing.json")
+
+
 def test_round_robin_skips_excluded_models_when_another_is_free():
     r = pnl.resolve_slot(["a", "b", "c"], "round_robin", 0, "all", [], exclude=("a",))
     assert r["model"] == "b"
diff --git a/tests/review/test_review_panel_exclusion.py b/tests/review/test_review_panel_exclusion.py
index fa59f183f..56adb75b0 100644
--- a/tests/review/test_review_panel_exclusion.py
+++ b/tests/review/test_review_panel_exclusion.py
@@ -13,6 +13,7 @@ from pathlib import Path
 import pytest
 from review_panel_golden import golden_panel
 
+from superclaude.cli.review import grader_select as gs
 from superclaude.cli.review import panel as pnl
 
 FIX = Path(__file__).parent / "fixtures"
@@ -212,3 +213,219 @@ def test_soft_distinct_without_exclusion_still_repeats_a_model(frozen_tiers):
         pnl.packaged_panel("live7"), frozen_tiers, "anthropic-only", "r1", "first"
     )
     assert _models(res).count(HAIKU) == 6
+
+
+# ---------------------------------------------------------------- grader selection (issue 1438)
+
+
+@pytest.fixture(scope="module")
+def real_tiers():
+    return pnl.load_tiers()
+
+
+def _solo(tier, template_id, count=1, distinct=False):
+    return dict(
+        _panel(
+            [{"slot_id": "g", "tier": tier, "count": count, "strategy": "fixed"}],
+            distinct=distinct,
+        ),
+        template_id=template_id,
+    )
+
+
+def _evaluated(tiers, *pairs):
+    arms = [
+        {"id": m, "seats": [m], "mode": "majority", "study_id": "s", "freeze_root": "r"}
+        for m in tiers["classes"]
+    ]
+    arms += [
+        {
+            "id": "+".join(p),
+            "seats": list(p),
+            "mode": "majority",
+            "study_id": "s",
+            "freeze_root": "r",
+        }
+        for p in pairs
+    ]
+    return {"schema": gs.EVALUATED_SCHEMA, "arms": arms}
+
+
+CANDIDATES = [
+    _solo("tier1a", "solo-t1a"),
+    _solo("tier2", "solo-t2"),
+    _solo("tier4", "solo-t4"),
+]
+
+
+def _families(tiers):
+    return sorted(set(tiers["classes"].values()))
+
+
+def test_every_family_is_known_and_the_family_list_is_the_documented_nine(real_tiers):
+    assert _families(real_tiers) == [
+        "fable",
+        "glm",
+        "gpt",
+        "grok",
+        "haiku",
+        "muse",
+        "opus",
+        "qwen",
+        "sonnet",
+    ]
+
+
+@pytest.mark.parametrize(
+    "family",
+    ["opus", "sonnet", "haiku", "fable", "gpt", "muse", "glm", "grok", "qwen"],
+)
+def test_select_grader_never_returns_the_judges_family(real_tiers, family):
+    judge = next(m for m, f in real_tiers["classes"].items() if f == family)
+    out = gs.select_grader(
+        CANDIDATES, [judge], real_tiers, "gateway", "r1", _evaluated(real_tiers)
+    )
+    models = [r["model"] for r in out["resolution"]["reviewers"]]
+    assert all(real_tiers["classes"][m] != family for m in models)
+    assert out["judge_families"] == [family]
+    assert gs.check_family_separation(models, [judge], real_tiers) == []
+    assert out["resolution"]["excluded"]["classes"] == [family]
+
+
+def test_candidates_that_all_sit_in_the_judges_family_raise_a_collision(real_tiers):
+    only_sol = [_solo("tier5b", "solo-5b")]
+    with pytest.raises(gs.FamilyCollision) as err:
+        gs.select_grader(
+            only_sol,
+            ["gpt-6-luna"],
+            real_tiers,
+            "gateway",
+            "r1",
+            _evaluated(real_tiers),
+        )
+    assert err.value.reasons and "solo-5b" in err.value.reasons[0]
+    with pytest.raises(gs.FamilyCollision):
+        gs.select_grader(
+            [], ["gpt-6-luna"], real_tiers, "gateway", "r1", _evaluated(real_tiers)
+        )
+
+
+def test_a_winning_same_model_two_seat_arm_is_returned_unchanged(real_tiers):
+    pair = _solo("tier3", "pair-t3", count=2)
+    evaluated = _evaluated(
+        real_tiers, ("glm-5.4", "glm-5.4"), ("qwen4-max", "qwen4-max")
+    )
+    out = gs.select_grader([pair], [OPUS], real_tiers, "gateway", "r1", evaluated)
+    models = [r["model"] for r in out["resolution"]["reviewers"]]
+    assert models == ["glm-5.4", "glm-5.4"]
+    assert out["arm"]["id"] == "glm-5.4+glm-5.4" and out["rejected"] == []
+    with_glm_judge = gs.select_grader(
+        [pair], ["glm-5.4"], real_tiers, "gateway", "r1", evaluated
+    )
+    assert [r["model"] for r in with_glm_judge["resolution"]["reviewers"]] == [
+        "qwen4-max",
+        "qwen4-max",
+    ]
+
+
+def test_a_distinct_seats_template_is_forced_apart_and_a_repeat_template_is_not(
+    real_tiers,
+):
+    distinct = _solo("tier3", "distinct-t3", count=2, distinct=True)
+    out = gs.select_grader(
+        [distinct],
+        [OPUS],
+        real_tiers,
+        "gateway",
+        "r1",
+        _evaluated(real_tiers, ("glm-5.4", "qwen4-max")),
+    )
+    assert [r["model"] for r in out["resolution"]["reviewers"]] == [
+        "glm-5.4",
+        "qwen4-max",
+    ]
+
+
+def test_a_resolution_that_matches_no_evaluated_arm_is_refused_with_a_reason(
+    real_tiers,
+):
+    only_opus = {
+        "schema": gs.EVALUATED_SCHEMA,
+        "arms": [{"id": OPUS, "seats": [OPUS], "mode": "majority"}],
+    }
+    with pytest.raises(gs.FamilyCollision) as err:
+        gs.select_grader(
+            [_solo("tier2", "solo-t2")],
+            [SONNET],
+            real_tiers,
+            "gateway",
+            "r1",
+            only_opus,
+        )
+    assert "equals no evaluated passing arm" in err.value.reasons[0]
+    out = gs.select_grader(
+        [_solo("tier2", "solo-t2"), _solo("tier1a", "solo-t1a")],
+        [SONNET],
+        real_tiers,
+        "gateway",
+        "r1",
+        only_opus,
+    )
+    assert out["template_id"] == "solo-t1a"
+    assert "equals no evaluated passing arm" in out["rejected"][0]["reason"]
+
+
+def test_a_stand_in_seat_is_refused_with_a_named_reason(real_tiers):
+    with pytest.raises(gs.FamilyCollision) as err:
+        gs.select_grader(
+            [_solo("tier2", "solo-t2")],
+            [OPUS],
+            real_tiers,
+            "anthropic-only",
+            "r1",
+            _evaluated(real_tiers),
+        )
+    assert "stand-in seat in tier2" in err.value.reasons[0]
+    out = gs.select_grader(
+        [_solo("tier2", "solo-t2"), _solo("tier1a", "solo-t1a")],
+        [SONNET],
+        real_tiers,
+        "anthropic-only",
+        "r1",
+        _evaluated(real_tiers),
+    )
+    assert out["template_id"] == "solo-t1a"
+    assert [r["model"] for r in out["resolution"]["reviewers"]] == [OPUS]
+    assert "stand-in seat in tier2" in out["rejected"][0]["reason"]
+
+
+def test_a_judge_or_grader_model_without_a_family_fails_closed(real_tiers):
+    with pytest.raises(gs.UnknownFamily):
+        gs.select_grader(
+            CANDIDATES,
+            ["no-such-model"],
+            real_tiers,
+            "gateway",
+            "r1",
+            _evaluated(real_tiers),
+        )
+    stripped = {
+        **real_tiers,
+        "classes": {k: v for k, v in real_tiers["classes"].items() if k != OPUS},
+    }
+    with pytest.raises(gs.UnknownFamily):
+        gs.select_grader(
+            [_solo("tier1a", "solo-t1a")],
+            [SONNET],
+            stripped,
+            "gateway",
+            "r1",
+            _evaluated(real_tiers),
+        )
+
+
+def test_an_unknown_environment_is_refused(real_tiers):
+    with pytest.raises(gs.GraderSelectError, match="unknown environment"):
+        gs.select_grader(
+            CANDIDATES, [OPUS], real_tiers, "nowhere", "r1", _evaluated(real_tiers)
+        )

Codegraph context
Run state of this run: index_state fresh. Q2b: the new module grader_select.py is imported by no other module; the edited files are tests only (the panel module itself is unchanged).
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
