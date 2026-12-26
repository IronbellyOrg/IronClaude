"""Tests for the /sc:handoff eval arm builder and its past-run data."""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest

from superclaude.cli.review.handoff.eval import combos
from superclaude.cli.review.handoff.roles import BARRED_CLASSES, load_roles

REPO = Path(__file__).resolve().parents[2]
REVIEW = REPO / "src/superclaude/cli/review"
TIERS = REVIEW / "data/review-tiers.default.json"
PAST = REVIEW / "handoff/eval/data/past-panels.json"
ID_MAP = REVIEW / "handoff/eval/data/id-map.json"
# the report names a model by a short word, not by its id
SHORT = {
    "claude-haiku-5-5": "haiku",
    "gpt-6-luna": "luna",
    "gpt-6.1-terra": "terra",
    "gpt-6.1-sol": "sol",
    "grok-4.7": "grok",
    "glm-5.3": "glm",
    "muse-wonder-1.0": "muse",
    "muse-ember-1.0": "ember",
}


def _past() -> dict:
    return json.loads(PAST.read_text(encoding="utf-8"))


def _build(tmp_path: Path, past: dict | None = None, **kwargs) -> dict:
    path = PAST
    if past is not None:
        path = tmp_path / "past.json"
        path.write_text(json.dumps(past), encoding="utf-8")
    return combos.build_arms(TIERS, path, ID_MAP, **kwargs)


def _by_kind(body: dict, kind: str) -> list[dict]:
    return [a for a in body["arms"] if a["kind"] == kind]


def test_committed_data_gives_the_arms(tmp_path):
    body = _build(tmp_path)
    tiers = json.loads(TIERS.read_text(encoding="utf-8"))
    panels = _by_kind(body, "panel")
    assert body["tiers_sha256"] == hashlib.sha256(TIERS.read_bytes()).hexdigest()
    assert len(panels) >= 15
    assert len({frozenset(a["models"]) for a in panels}) == len(panels)
    assert all(len(set(a["models"])) == len(a["models"]) for a in panels)
    assert not any("derived" in a for a in body["arms"])
    for arm in panels + _by_kind(body, "repeat"):
        assert arm["provenance"]["line"] > 0 and arm["provenance"]["row"]
        assert set(arm["models"]) <= set(body["universe"])
        assert "qwen4-max" not in arm["models"]
        assert not {tiers["classes"][m] for m in arm["models"]} & set(BARRED_CLASSES)
    assert [a["arm_id"] for a in _by_kind(body, "repeat")] == [
        f"X{n}" for n in range(1, 5)
    ]
    assert all(a["same_model_by_design"] is True for a in _by_kind(body, "repeat"))
    assert [(a["arm_id"], a["panel"]) for a in _by_kind(body, "control")] == [
        ("C0", None),
        ("C1", "handoff-review"),
    ]
    assert {d["arm_id"] for d in body["dropped"]} == {
        "P01", "P04", "P05", "P06", "P09", "P10", "X5",
    }  # fmt: skip
    assert all(d["reason"] for d in body["dropped"])


def test_qwen_sits_once_in_each_added_combination(tmp_path):
    added = _by_kind(_build(tmp_path), "added")

    assert [a["arm_id"] for a in added] == ["Q1", "Q2", "Q3"]
    assert all(a["models"][1] == "qwen4-max" for a in added)
    assert all(a["models"].count("qwen4-max") == 1 for a in added)
    # proven or not, qwen stays out of the seat lists (OD-15): Stage P seats none
    assert all(a["provenance"]["row"] and not a["stage_p"] for a in added)


def test_id_map_is_applied_and_stage_p_follows_the_roles_file(tmp_path):
    body = _build(tmp_path)
    arms = {a["arm_id"]: a for a in body["arms"]}
    used = {m for a in body["arms"] for m in a["models"]}
    assert not used & {"glm-5.3", "muse-ember-1.0"}
    assert "muse-ember-1.1" in arms["P13"]["models"]
    proven = {m for m, e in load_roles().models.items() if e["route_proof"]["passed"]}
    proven -= combos.KEPT_OUT.keys()
    for arm in body["arms"]:
        assert arm["stage_p"] is all(m in proven for m in arm["models"])


def test_glm_is_in_no_arm_and_is_listed_as_not_tested(tmp_path):
    """The owner's order of 2026-12-23; the past rows named glm-5.3, mapped to 5.4."""
    body = _build(tmp_path)
    assert not {"glm-5.3", "glm-5.4"} & {m for a in body["arms"] for m in a["models"]}
    ordered = {d["arm_id"] for d in body["dropped"] if "remove glm 5.4" in d["reason"]}
    assert ordered == {"P05", "P09", "P10", "X5"}
    assert "glm-5.4" in body["universe"] and "glm-5.4" in combos.NO_ARM


def test_every_row_is_on_its_line_of_the_report():
    past = _past()
    report = REPO / past["report"]
    if not report.is_file():
        pytest.skip("the past-run report is not in this checkout")
    lines = report.read_text(encoding="utf-8").splitlines()
    for row in past["panels"] + past["repeat_panels"]:
        line = lines[row["report_line"] - 1]
        assert f"| {row['row_label']} |" in line, row["arm_id"]
        assert all(SHORT[m] in line for m in row["models"]), row["arm_id"]


def test_shortfall_aborts_and_derived_arms_need_the_switch(tmp_path):
    past = _past()
    past["panels"] = [r for r in past["panels"] if r["arm_id"] != "P19"]
    with pytest.raises(combos.CombosError, match=r"shortfall: 14 .*\(1 short\)"):
        _build(tmp_path, past)
    panels = _by_kind(_build(tmp_path, past, allow_derived=True), "panel")
    assert [a["arm_id"] for a in panels if a.get("derived")] == ["P01"]
    assert len(panels) == 15 and panels[-1]["rationale"]


@pytest.mark.parametrize(
    ("models", "reason"),
    [
        (["claude-sonnet-5-6", "grok-4.7"], "class sonnet"),
        (["muse-wonder-full-1.0", "grok-4.7"], "outside"),
        (["glm-5.4", "grok-4.7"], "not tested"),
        (["Qwen3.8-max", "grok-4.7"], "id map drops"),
        (["grok-4.7", "grok-4.7"], "repeats a model"),
        (["grok-4.7", "claude-haiku-5-5"], "same models as P02"),
    ],
)
def test_a_dropped_panel_has_its_reason(tmp_path, models, reason):
    past = _past()
    row = copy.deepcopy(past["panels"][1])
    past["panels"].append({**row, "arm_id": "Z1", "models": models})
    body = _build(tmp_path, past)
    assert "Z1" not in {a["arm_id"] for a in body["arms"]}
    assert reason in next(d["reason"] for d in body["dropped"] if d["arm_id"] == "Z1")


def test_a_universe_that_is_not_ten_models_aborts(tmp_path):
    tiers = json.loads(TIERS.read_text(encoding="utf-8"))
    tiers["aliases"]["tier3"]["models"].append("one-more")
    path = tmp_path / "tiers.json"
    path.write_text(json.dumps(tiers), encoding="utf-8")
    with pytest.raises(combos.CombosError, match="11 models"):
        combos.build_arms(path, PAST, ID_MAP)
