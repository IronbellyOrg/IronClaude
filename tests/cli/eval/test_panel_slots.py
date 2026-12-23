"""Guards the eval-framework spec against the deployed tier data (issue 489).

The spec ``.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`` holds an arm example
(B3.2), a slot-map example (B3.3) and a dated copy of the tier model order (Appendix D). This test
reads them and compares them with ``review-tiers.default.json`` and ``ccsession-models.json``.

What it guards: the two YAML blocks and the Appendix D table. The label and name repairs in the
spec prose are checked only by the search criteria of the plan tasks that made them.

Enforcement type: STATIC (spec text and two data files). Model names are read from the data, never
hard-coded in the logic; the only synthetic id is ``claude-opus-9-9``, added to an in-memory copy.

``policy_violations`` below is a test-local stand-in: the ``superclaude lab`` validator of issue 487
replaces it. It calls the existing production checks of ``panel.py`` for Fable, ``tier0`` and a model
missing from ``classes``; the ceiling comparison, the slot-map adapter and the local ``classes``
check for slots that are not tiers are the only new logic.
"""

import copy
import json
import re
from pathlib import Path

import pytest
import yaml

from superclaude.cli.review.panel import _is_fable, validate_reflect_profile

ROOT = Path(__file__).resolve().parents[3]
SPEC = ROOT / ".dev" / "designs" / "spec-task-eval-framework" / "SPEC-AND-CONTEXT.md"
TIERS_FILE = (
    ROOT
    / "src"
    / "superclaude"
    / "cli"
    / "review"
    / "data"
    / "review-tiers.default.json"
)
MODELS_FILE = (
    ROOT / "src" / "superclaude" / "skills" / "ccsession-tag" / "ccsession-models.json"
)

PANEL_TIERS = ("tier1b", "tier2", "tier2b", "tier3", "tier4")
# The data file has no model above the Opus 5.6 ceiling, so the test adds one to its own copy.
ABOVE_CEILING = "claude-opus-9-9"
UNKNOWN_MODEL = "claude-unknown-1-0"


def _yaml_block(heading: str) -> dict:
    text = SPEC.read_text(encoding="utf-8")
    match = re.search(r"```yaml\n(.*?)```", text[text.index(heading) :], re.S)
    assert match, f"no yaml block after {heading}"
    return yaml.safe_load(match.group(1))


def _appendix_d_table() -> dict:
    text = SPEC.read_text(encoding="utf-8")
    block = text[text.index("### Update of 2026-12-22") :]
    lines = block[block.index("| tier | models in order |") :].splitlines()[2:]
    rows = {}
    for line in lines:
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        rows[cells[0]] = [name.strip() for name in cells[1].split(",")]
    return rows


@pytest.fixture(scope="module")
def tiers() -> dict:
    return json.loads(TIERS_FILE.read_text(encoding="utf-8"))


@pytest.fixture
def slot_map() -> dict:
    return _yaml_block("### B3.3 Slot map")


def with_synthetic_classes(tiers: dict) -> dict:
    """A copy of the tier data that also knows the synthetic above-ceiling model."""
    data = copy.deepcopy(tiers)
    data["classes"][ABOVE_CEILING] = "opus-above-ceiling"
    return data


def policy_violations(slot_map: dict, tiers: dict) -> list:
    """Test-local policy check; the issue 487 validator replaces it."""
    policy = slot_map["policy"]
    classes = tiers["classes"]
    # The policy spells the ceiling "opus-5.6"; model ids are "claude-opus-5-6".
    ceiling_id = "claude-" + policy["ceiling"].replace(".", "-")
    errors = []
    for name, slot in slot_map["slots"].items():
        model = slot["model"]
        if re.fullmatch(r"tier[0-9]{1,2}[a-z]?", name):
            # Adapter: panel.py checks a slot list and the tier file's models, so the slot's own
            # model joins its tier in a copy; one slot per call keeps the 3-reviewer limit out.
            local = copy.deepcopy(tiers)
            local["aliases"].setdefault(name, {"models": []})["models"].append(model)
            errors += validate_reflect_profile(
                {"slots": [{"tier": name, "count": 1}]}, local
            )
        else:
            if _is_fable(model, classes):
                errors.append(f"slot {name}: {model} is a Fable model")
            if model not in classes:
                errors.append(f"slot {name}: {model} has no entry in classes")
        cls = classes.get(model)
        if cls == "opus-above-ceiling" or (cls == "opus" and model != ceiling_id):
            errors.append(
                f"slot {name}: {model} is above the ceiling {policy['ceiling']}"
            )
        elif cls == "opus" and not policy["opus_roles_allowed"]:
            errors.append(
                f"slot {name}: {model} is an Opus model and no role may use Opus"
            )
    return errors


def test_arm_panel_is_the_settled_panel() -> None:
    arm = _yaml_block("### B3.2 Arm")
    assert arm["panel"]["tiers"] == ["t1b", "t2", "t2b", "t3"]
    assert arm["panel"]["optional_tiers"] == {"t4": False}
    steps = {step["id"]: step for step in arm["steps"]}
    for tier in arm["panel"]["tiers"]:
        assert tier in arm["slots"]
        assert steps[f"R1.{tier}"]["slot"] == tier
    assert "panel.optional_tiers.t4" in steps["R1.t4"]["when"]


def test_slot_map_aliases_and_live_models_match_the_data(
    slot_map: dict, tiers: dict
) -> None:
    known = json.loads(MODELS_FILE.read_text(encoding="utf-8"))["tiers"]
    with_live_model = []
    for name, slot in slot_map["slots"].items():
        if "alias" not in slot:  # `primary` is a plain model, not a tier slot
            continue
        assert name in known, f"{name} is not a ccsession tier"
        assert slot["alias"] == tiers["aliases"][name]["alias"]
        if "live_model" not in slot:  # tier1b has no live stand-in
            continue
        models = tiers["aliases"][name]["models"]
        names = slot["live_model"].split("|")
        assert all(item in models for item in names), (name, names, models)
        assert names[0] == models[0], f"{name} must lead with {models[0]}"
        # A mock slot stays a stand-in: its own model is not the live model.
        assert slot.get("stand_in") is True, f"{name} must stay a stand-in"
        assert slot["model"] not in names, f"{name} stand-in is its live model"
        with_live_model.append(name)
    assert {"tier2", "tier2b", "tier3", "tier4"} <= set(with_live_model)


def test_appendix_d_table_matches_the_data_in_order(tiers: dict) -> None:
    table = _appendix_d_table()
    assert list(table) == list(PANEL_TIERS)
    for tier in PANEL_TIERS:
        assert table[tier] == tiers["aliases"][tier]["models"], tier


def test_real_map_has_no_policy_violation(slot_map: dict, tiers: dict) -> None:
    policy = slot_map["policy"]
    assert {"fable", "tier0"} <= set(policy["forbidden"])
    assert policy["ceiling"] == "opus-5.6"
    assert policy["opus_roles_allowed"] == []
    assert ABOVE_CEILING not in tiers["classes"], (
        "the data now has a model above the ceiling"
    )
    assert policy_violations(slot_map, with_synthetic_classes(tiers)) == []


@pytest.mark.parametrize("tier", PANEL_TIERS)
@pytest.mark.parametrize(
    "model", ["claude-fable-5-1", "claude-opus-5-6", ABOVE_CEILING, UNKNOWN_MODEL]
)
def test_policy_rejects_forbidden_opus_and_unknown_models(
    tier: str, model: str, slot_map: dict, tiers: dict
) -> None:
    slot_map["slots"][tier]["model"] = model
    assert policy_violations(slot_map, with_synthetic_classes(tiers)), (tier, model)


@pytest.mark.parametrize("tier", PANEL_TIERS)
def test_ceiling_comparison_with_an_opus_role_allowed(
    tier: str, slot_map: dict, tiers: dict
) -> None:
    """Only a non-empty `opus_roles_allowed` tells a ceiling check from a blanket no-Opus rule."""
    data = with_synthetic_classes(tiers)
    slot_map["policy"]["opus_roles_allowed"] = ["adjudicator"]
    slot_map["slots"][tier]["model"] = "claude-opus-5-6"
    assert policy_violations(slot_map, data) == []
    slot_map["slots"][tier]["model"] = ABOVE_CEILING
    assert policy_violations(slot_map, data)


def test_policy_rejects_a_tier0_slot(slot_map: dict, tiers: dict) -> None:
    slot_map["slots"]["tier0"] = {
        "alias": "claude-gw-tier0[1m]",
        "model": "claude-sonnet-5-6",
    }
    errors = policy_violations(slot_map, with_synthetic_classes(tiers))
    assert any("tier0" in error for error in errors), errors


def test_no_fable_model_in_the_panel_tiers(tiers: dict) -> None:
    for tier in PANEL_TIERS:
        for model in tiers["aliases"][tier]["models"]:
            assert tiers["classes"].get(model) != "fable", (tier, model)
            assert not _is_fable(model, tiers["classes"]), (tier, model)
