"""Panel template, roles file and loader of /sc:handoff (design sections 5.4 C11, 5.6, DD-7)."""

from __future__ import annotations

import copy
import hashlib
import json
from importlib import resources
from pathlib import Path

import pytest

from superclaude.cli.review import handoff as handoff_pkg
from superclaude.cli.review import panel
from superclaude.cli.review.handoff import roles as roles_mod
from superclaude.cli.review.handoff.roles import (
    MODEL_SETS,
    RolesError,
    load_roles,
    release_minimum_ok,
    route_ok,
    write_run_tiers,
)

DATA = resources.files("superclaude.cli.review") / "data"
TEMPLATE = json.loads((DATA / "review-panel.handoff-review.json").read_text())
TIERS = json.loads((DATA / "review-tiers.default.json").read_text())
ROLES_TEXT = (DATA / "handoff-roles.default.json").read_text()
SEAT_MODELS = {
    "claude-haiku-5-5",
    "muse-ember-1.1",
    "muse-wonder-1.0",
    "gpt-6-luna",
    "gpt-6.1-sol",
    "grok-4.7",
    "muse-spark-1.3",
}
RUN_IDS = [f"run-{i}" for i in range(100)]


def _write(tmp_path: Path, proven, mutate=None, name: str = "roles.json") -> Path:
    """A roles file built from the committed one: only the ``proven`` ids have a passed
    route proof, whatever the committed file records."""
    raw = json.loads(ROLES_TEXT)
    for mid, entry in raw["models"].items():
        passed = mid in proven
        entry["route_proof"] = {
            "passed": passed,
            "calls": 3 if passed else 0,
            "probe_id": "probe-1" if passed else None,
            "date": "2026-12-23" if passed else None,
        }
    if mutate:
        mutate(raw)
    path = tmp_path / name
    path.write_text(json.dumps(raw))
    return path


def _roles(tmp_path: Path, proven=SEAT_MODELS, mutate=None, tiers=None):
    return load_roles(_write(tmp_path, proven, mutate), tiers)


def _run_tiers(tmp_path: Path, roles) -> dict:
    write_run_tiers(roles, tmp_path / "run")
    return json.loads((tmp_path / "run" / "tiers.json").read_text())


def _resolve(run_tiers: dict, run_id: str, hard_exclude=()) -> list[dict]:
    res = panel.resolve(
        TEMPLATE,
        run_tiers,
        "gateway",
        run_id,
        "first",
        hard_exclude=hard_exclude,
        strict_distinct=True,
    )
    return res["reviewers"]


# ------------------------------------------------------------------ template


def test_template_is_the_design_json() -> None:
    assert panel.validate_panel(TEMPLATE, TIERS) == []
    assert not TEMPLATE["template_id"].startswith("reflect-")
    assert TEMPLATE["schema"] == "review-panel/1"
    assert TEMPLATE["template_id"] == "handoff-review"
    assert TEMPLATE["distinct_across_slots"] is True
    assert TEMPLATE["apply_to"] == ["first", "re-review"]
    assert TEMPLATE["slots"] == [
        {"slot_id": "ra", "tier": "tier2", "count": 1, "strategy": "fixed"},
        {"slot_id": "rb", "tier": "tier4", "count": 2, "strategy": "random"},
    ]
    assert panel.packaged_panel("handoff-review") == TEMPLATE


def test_template_is_valid_against_the_run_tiers(tmp_path: Path) -> None:
    run_tiers = _run_tiers(tmp_path, _roles(tmp_path))
    assert panel.validate_tiers(run_tiers) == []
    assert panel.validate_panel(TEMPLATE, run_tiers) == []


# ------------------------------------------------------------- committed file


def test_committed_roles_file_records_a_probe_for_every_passed_route() -> None:
    roles = load_roles()
    assert roles.tiers_version == TIERS["version"] == "1.6.0"
    # qwen4-max has an entry for its route proof and sits in no seat list (OD-15)
    assert set(roles.models) == SEAT_MODELS | {"gpt-6.1-terra", "qwen4-max"}
    assert "qwen4-max" not in {m for ids in roles.seats.values() for m in ids}
    for entry in roles.models.values():
        proof = entry["route_proof"]
        if proof["passed"]:
            assert proof["probe_id"] and proof["date"] and proof["calls"] >= 3
    assert roles.seats == {
        "summarizer": [
            "claude-haiku-5-5",
            "muse-ember-1.1",
            "muse-wonder-1.0",
            "gpt-6-luna",
        ],
        "assembler": ["gpt-6.1-sol", "muse-wonder-1.0", "grok-4.7", "muse-spark-1.3"],
        "reviewer_ra": ["muse-wonder-1.0", "muse-spark-1.3"],
        "reviewer_rb": ["claude-haiku-5-5", "muse-ember-1.1"],
    }
    assert "gpt-6.1-terra" not in {m for ids in roles.seats.values() for m in ids}
    # 240 s a review and 180 s a draft (real runs of 2026-12-25) leave 18 parts;
    # the study's full-size case has 16
    assert (roles.budget.a_write, roles.budget.a_review) == (180, 240)
    assert roles.budget.n_max() == 18


def test_committed_run_tiers_hold_proven_models_and_the_hash_matches_the_file(
    tmp_path: Path,
) -> None:
    roles = load_roles()
    sha = write_run_tiers(roles, tmp_path)
    data = (tmp_path / "tiers.json").read_bytes()
    assert sha == hashlib.sha256(data).hexdigest()
    aliases = json.loads(data)["aliases"]
    for tier in ("tier2", "tier4"):
        assert all(route_ok(roles, m) for m in aliases[tier]["models"])


def test_gateway_prefix_is_held_by_the_roles_file_only() -> None:
    prefix = load_roles().gateway_prefix
    assert prefix and prefix in ROLES_TEXT
    folder = Path(handoff_pkg.__file__).parent
    holders = [p.name for p in folder.glob("*.py") if prefix in p.read_text()]
    assert holders == []


# ------------------------------------------------------------------ loader


def test_loader_reads_a_proven_fixture(tmp_path: Path) -> None:
    roles = _roles(tmp_path)
    assert all(route_ok(roles, m) for m in SEAT_MODELS)
    assert route_ok(roles, "gpt-6.1-terra") is False
    assert route_ok(roles, "not-a-model") is False


def _add_model(raw: dict, mid: str, cls: str, tier: str = "tier4") -> None:
    raw["models"][mid] = {
        "from_tiers": [tier],
        "class": cls,
        "route_proof": {"passed": False, "calls": 0, "probe_id": None, "date": None},
    }


def test_id_outside_tiers_2_to_4_raises(tmp_path: Path) -> None:
    # claude-opus-5-6 and claude-sonnet-5-6 exist in the tier file, but not in tiers 2 to 4
    for mid, cls in (("claude-opus-5-6", "opus"), ("claude-sonnet-5-6", "sonnet")):
        with pytest.raises(RolesError, match="outside tiers"):
            _roles(tmp_path, mutate=lambda raw: _add_model(raw, mid, cls))


@pytest.mark.parametrize(
    ("mid", "cls"),
    [
        ("claude-opus-5-6", "opus"),
        ("claude-sonnet-5-6", "sonnet"),
        ("claude-fable-5-1", "fable"),
    ],
)
def test_barred_class_raises_even_when_listed_in_tier4(
    tmp_path: Path, mid: str, cls: str
) -> None:
    tiers = copy.deepcopy(TIERS)
    tiers["aliases"]["tier4"]["models"].append(mid)
    with pytest.raises(RolesError, match=f"class '{cls}'"):
        _roles(tmp_path, mutate=lambda raw: _add_model(raw, mid, cls), tiers=tiers)


def test_zero_n_max_raises(tmp_path: Path) -> None:
    with pytest.raises(RolesError, match="n_max"):
        _roles(tmp_path, mutate=lambda raw: raw["budget"].update(wall_s=700))


@pytest.mark.parametrize(
    "mutate",
    [
        lambda raw: raw.update(schema="handoff-roles/2"),
        lambda raw: raw.pop("gateway_prefix"),
        lambda raw: raw["budget"].update(unknown=1),
        lambda raw: raw["budget"].update(wall_s="1800"),
        lambda raw: raw["models"]["grok-4.7"].update(**{"class": "gpt"}),
        lambda raw: raw["models"]["grok-4.7"].update(from_tiers=["tier2"]),
        lambda raw: raw["models"]["grok-4.7"]["route_proof"].update(passed="yes"),
        lambda raw: raw["seats"]["assembler"].append("muse-wonder-full-1.0"),
        lambda raw: raw["seats"].pop("reviewer_rb"),
    ],
)
def test_loader_fails_closed(tmp_path: Path, mutate) -> None:
    with pytest.raises(RolesError):
        _roles(tmp_path, mutate=mutate)


def test_unreadable_file_raises(tmp_path: Path) -> None:
    bad = tmp_path / "bad.json"
    bad.write_text("{")
    with pytest.raises(RolesError):
        load_roles(bad)
    with pytest.raises(RolesError):
        load_roles(tmp_path / "missing.json")


# ------------------------------------------------------------ release minimum


def test_release_minimum(tmp_path: Path) -> None:
    minimum = {"gpt-6.1-sol", "claude-haiku-5-5", "muse-wonder-1.0", "muse-ember-1.1"}
    assert release_minimum_ok(_roles(tmp_path, minimum)) is True
    # one rb model fewer
    assert release_minimum_ok(_roles(tmp_path, minimum - {"muse-ember-1.1"})) is False
    # first assembler model unproven
    assert release_minimum_ok(_roles(tmp_path, minimum - {"gpt-6.1-sol"})) is False
    # no ra model
    assert release_minimum_ok(_roles(tmp_path, minimum - {"muse-wonder-1.0"})) is False
    # no summarizer
    only = {"gpt-6.1-sol", "muse-wonder-1.0", "grok-4.7", "muse-spark-1.3"}
    assert release_minimum_ok(_roles(tmp_path, only)) is False


def test_eval_only_model_is_outside_the_gate(tmp_path: Path) -> None:
    roles = _roles(tmp_path, SEAT_MODELS)
    assert route_ok(roles, "gpt-6.1-terra") is False
    assert release_minimum_ok(roles) is True


# ------------------------------------------------------------- run tiers


def test_run_tiers_keep_proven_models_in_seat_order(tmp_path: Path) -> None:
    roles = _roles(tmp_path, SEAT_MODELS - {"muse-wonder-1.0"})
    run_tiers = _run_tiers(tmp_path, roles)
    assert run_tiers["aliases"]["tier2"]["models"] == ["muse-spark-1.3"]
    tier4 = run_tiers["aliases"]["tier4"]["models"]
    assert tier4 == ["claude-haiku-5-5", "muse-ember-1.1"]
    assert panel.validate_tiers(run_tiers) == []


def test_run_tiers_full(tmp_path: Path) -> None:
    run_tiers = _run_tiers(tmp_path, _roles(tmp_path))
    assert run_tiers["aliases"]["tier2"]["models"] == [
        "muse-wonder-1.0",
        "muse-spark-1.3",
    ]
    assert run_tiers["aliases"]["tier4"]["models"] == [
        "claude-haiku-5-5",
        "muse-ember-1.1",
    ]


# ------------------------------------------------------------- exclusion (F2)


def _ids_of_class(roles, cls: str) -> list[str]:
    return [m for m, e in roles.models.items() if e["class"] == cls]


def test_exclusion_a_class_gpt(tmp_path: Path) -> None:
    roles = _roles(tmp_path)
    run_tiers = _run_tiers(tmp_path, roles)
    gpt = _ids_of_class(roles, "gpt")
    assert gpt
    for run_id in RUN_IDS:
        models = [r["model"] for r in _resolve(run_tiers, run_id, gpt)]
        assert len(models) == 3 and len(set(models)) == 3
        assert not set(models) & set(gpt)


def test_exclusion_b_one_model(tmp_path: Path) -> None:
    run_tiers = _run_tiers(tmp_path, _roles(tmp_path))
    for run_id in RUN_IDS:
        reviewers = _resolve(run_tiers, run_id, ["muse-wonder-1.0"])
        by_slot = {r["slot_id"]: r["model"] for r in reviewers if r["slot_id"] == "ra"}
        assert by_slot == {"ra": "muse-spark-1.3"}
        models = [r["model"] for r in reviewers]
        assert "muse-wonder-1.0" not in models and len(set(models)) == 3


def test_exclusion_c_class_muse_empties_the_fixed_slot(tmp_path: Path) -> None:
    roles = _roles(tmp_path)
    run_tiers = _run_tiers(tmp_path, roles)
    muse = _ids_of_class(roles, "muse")
    for run_id in RUN_IDS:
        with pytest.raises(panel.ExclusionExhausted):
            _resolve(run_tiers, run_id, muse)


def test_exclusion_d_unproven_models_are_never_resolved(tmp_path: Path) -> None:
    unproven = {"muse-wonder-1.0", "grok-4.7"}
    roles = _roles(tmp_path, SEAT_MODELS - unproven)
    run_tiers = _run_tiers(tmp_path, roles)
    for run_id in RUN_IDS:
        reviewers = _resolve(run_tiers, run_id)
        ra = [r["model"] for r in reviewers if r["slot_id"] == "ra"]
        assert ra == ["muse-spark-1.3"]
        models = [r["model"] for r in reviewers]
        assert not set(models) & unproven and len(set(models)) == 3


# ------------------------------------------------------------- model sets


def test_model_sets_sizes(tmp_path: Path) -> None:
    roles = load_roles()
    assert list(MODEL_SETS) == [
        "seat_models",
        "models_entries",
        "probed_models",
        "eval_universe",
        "arms",
    ]
    seat_models = {m for ids in roles.seats.values() for m in ids}
    universe = {
        m
        for t in ("tier2", "tier2b", "tier3", "tier4")
        for m in TIERS["aliases"][t]["models"]
    }
    assert MODEL_SETS["seat_models"]["size"] == len(seat_models) == 7
    assert MODEL_SETS["models_entries"]["size"] == len(roles.models) == 9
    assert MODEL_SETS["probed_models"]["size"] == len(seat_models) == 7
    assert MODEL_SETS["eval_universe"]["size"] == len(universe) == 10
    assert "arms" in MODEL_SETS
    for entry in MODEL_SETS.values():
        assert entry["source"] and entry["tasks"]


def test_roles_module_does_not_name_the_run_state_file() -> None:
    assert "run.json" not in Path(roles_mod.__file__).read_text()
