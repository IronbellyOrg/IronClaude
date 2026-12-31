"""Panel template, tier aliases and resolution (PN1, shared contract C1-C3)."""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.review import panel as pnl
from superclaude.cli.review import panel_cmd


@pytest.fixture
def tiers():
    return pnl.load_tiers()


@pytest.fixture
def tpl():
    return pnl.load_panel("@classic")


def test_default_files_validate(tiers, tpl):
    assert pnl.validate_tiers(tiers) == []
    assert pnl.validate_panel(tpl) == []
    assert pnl.validate_panel(tpl, tiers) == []


@pytest.mark.parametrize(
    "mutate, needle",
    [
        (lambda o: o.update(bogus=1), "unknown key"),
        (lambda o: o["slots"][1].update(tier="tier9"), "not defined"),
        (lambda o: o["slots"][1].update(count=0), "count"),
        (lambda o: o["slots"][1].update(count=5), "count"),
        (lambda o: o["slots"][1].update(strategy="fixed"), "fixed"),
        (lambda o: o["slots"][1].update(slot_id="t1b"), "duplicate"),
        (
            lambda o: o["slots"].extend(
                [
                    {
                        "slot_id": "t4",
                        "tier": "tier4",
                        "count": 4,
                        "strategy": "random",
                    },
                    {
                        "slot_id": "t5",
                        "tier": "tier4",
                        "count": 3,
                        "strategy": "random",
                    },
                ]
            ),
            "total",
        ),
        (lambda o: o.update(apply_to=["sometimes"]), "apply_to"),
        (lambda o: o.update(apply_to=[]), "apply_to"),
        (lambda o: o.update(schema="review-panel/2"), "schema"),
        (lambda o: o.update(version="1.0"), "version"),
        (lambda o: o.update(template_id="Bad Id"), "template_id"),
        (lambda o: o.update(distinct_across_slots="yes"), "distinct_across_slots"),
        (lambda o: o["slots"][0].update(strategy="sometimes"), "strategy"),
        (lambda o: o["slots"][0].update(extra=1), "unknown key"),
        (
            lambda o: o["slots"].__setitem__(0, dict(o["slots"][1], slot_id="t2b")),
            "fixed",
        ),
    ],
)
def test_panel_schema_errors(tiers, tpl, mutate, needle):
    obj = copy.deepcopy(tpl)
    mutate(obj)
    errors = pnl.validate_panel(obj, tiers)
    assert errors, "mutation must be caught"
    assert any(needle in e for e in errors), errors


def test_panel_total_of_nine_reviewers_is_rejected(tiers, tpl):
    obj = copy.deepcopy(tpl)
    obj["slots"] = [
        {"slot_id": "a", "tier": "tier1b", "count": 3, "strategy": "fixed"},
        {"slot_id": "b", "tier": "tier2", "count": 3, "strategy": "random"},
        {"slot_id": "c", "tier": "tier3", "count": 3, "strategy": "random"},
    ]
    errors = pnl.validate_panel(obj, tiers)
    assert any("total" in e for e in errors), errors


def test_panel_two_fixed_slots_are_rejected(tiers, tpl):
    obj = copy.deepcopy(tpl)
    obj["slots"][1]["strategy"] = "fixed"
    assert any("fixed" in e for e in pnl.validate_panel(obj, tiers))


def test_panel_without_fixed_slot_is_rejected(tiers, tpl):
    obj = copy.deepcopy(tpl)
    obj["slots"][0]["strategy"] = "random"
    assert any("fixed" in e for e in pnl.validate_panel(obj, tiers))


def test_tier_schema_errors(tiers):
    def bad(mutate):
        obj = copy.deepcopy(tiers)
        mutate(obj)
        return pnl.validate_tiers(obj)

    assert any(
        "duplicate" in e
        for e in bad(lambda o: o["aliases"]["tier2"]["models"].append("gpt-6.1-sol"))
    )
    assert any(
        "available" in e
        for e in bad(
            lambda o: o["environments"]["anthropic-only"]["stand_ins"].update(
                tier2=["not-served"]
            )
        )
    )
    assert any(
        "tier" in e
        for e in bad(
            lambda o: o["environments"]["anthropic-only"]["stand_ins"].update(
                tier9=["claude-haiku-5-5"]
            )
        )
    )
    assert any("schema" in e for e in bad(lambda o: o.update(schema="x")))
    assert any(
        "models" in e for e in bad(lambda o: o["aliases"]["tier2"].update(models=[]))
    )
    assert any(
        "alias" in e
        for e in bad(
            lambda o: o["aliases"]["tier2"].update(alias="bad alias with spaces")
        )
    )


# --- resolve_slot (C3) -----------------------------------------------------


def _models(tiers, tier):
    return tiers["aliases"][tier]["models"]


def test_stand_in_for_tier3_when_only_haiku_available(tiers):
    r = pnl.resolve_slot(
        _models(tiers, "tier3"),
        "random",
        "s",
        ["claude-haiku-5-5"],
        ["claude-haiku-5-5"],
    )
    assert r["model"] == "claude-haiku-5-5"
    assert r["stand_in"] is True
    assert r["fallback_depth"] == 0


def test_no_model_available_raises(tiers):
    with pytest.raises(pnl.NoModelAvailable):
        pnl.resolve_slot(
            _models(tiers, "tier3"), "random", "s", ["claude-haiku-5-5"], []
        )


def test_tier1b_falls_back_to_depth_1_and_2(tiers):
    models = _models(tiers, "tier1b")
    r1 = pnl.resolve_slot(models, "fixed", None, ["gpt-6.1-sol"], [])
    assert (r1["model"], r1["fallback_depth"], r1["stand_in"]) == (
        "gpt-6.1-sol",
        1,
        False,
    )
    r2 = pnl.resolve_slot(models, "fixed", None, ["muse-wonder-full-1.0"], [])
    assert (r2["model"], r2["fallback_depth"]) == ("muse-wonder-full-1.0", 2)
    r0 = pnl.resolve_slot(models, "fixed", None, "all", [])
    assert (r0["model"], r0["fallback_depth"]) == ("claude-sonnet-5-6", 0)
    assert r0["fallbacks"] == ["gpt-6.1-sol", "muse-wonder-full-1.0"]


def test_fallbacks_wrap_around_after_the_chosen_model():
    r = pnl.resolve_slot(["a", "b", "c", "d"], "round_robin", 2, "all", [])
    assert r["model"] == "c"
    assert r["fallbacks"] == ["d", "a", "b"]


def test_random_is_reproducible_and_inside_candidates(tiers):
    models = _models(tiers, "tier2")
    first = pnl.resolve_slot(models, "random", "123|t3|1", "all", [])
    for _ in range(20):
        assert pnl.resolve_slot(models, "random", "123|t3|1", "all", []) == first
    seen = {
        pnl.resolve_slot(models, "random", f"s{i}", ["grok-4.7", "qwen4-max"], [])[
            "model"
        ]
        for i in range(40)
    }
    assert seen <= {"grok-4.7", "qwen4-max"}
    assert len(seen) == 2


def test_exclude_applies_only_when_another_candidate_exists():
    models = ["a", "b"]
    for i in range(30):
        assert (
            pnl.resolve_slot(models, "random", f"s{i}", "all", [], exclude=("a",))[
                "model"
            ]
            == "b"
        )
    # only a model that may repeat is re-admitted
    only = pnl.resolve_slot(["x-flash"], "random", "s", "all", [], exclude=("x-flash",))
    assert only["model"] == "x-flash"
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a"], "random", "s", "all", [], exclude=("a",))


def test_distinct_across_slots(tiers, tpl):
    t = copy.deepcopy(tiers)
    t["aliases"]["tier2"]["models"] = ["m1", "m2", "m3"]
    t["aliases"]["tier3"]["models"] = ["m1", "m2", "m3"]
    t["environments"]["x"] = {"available": "all", "stand_ins": {}, "launch": {}}
    for run in ("a", "b", "c", "d", "e"):
        out = pnl.resolve(tpl, t, "x", run)
        by_id = {r["reviewer_id"]: r["model"] for r in out["reviewers"]}
        # few candidates: the second slot instance must differ from the first one
        assert by_id["t3-1"] != by_id["t2-1"]


def test_reordering_alias_list_changes_fixed_result_without_code_change(
    tiers, tpl, tmp_path
):
    t = copy.deepcopy(tiers)
    t["aliases"]["tier1b"]["models"] = ["gpt-6.1-sol", "claude-sonnet-5-6"]
    path = tmp_path / "tiers.json"
    path.write_text(json.dumps(t))
    loaded = pnl.load_tiers(str(path))
    out = pnl.resolve(tpl, loaded, "gateway", "run")
    assert out["reviewers"][0]["model"] == "gpt-6.1-sol"
    base = pnl.resolve(tpl, tiers, "gateway", "run")
    assert base["reviewers"][0]["model"] == "claude-sonnet-5-6"


def test_adding_a_model_family_is_a_data_edit_only(tiers, tpl, tmp_path):
    t = copy.deepcopy(tiers)
    t["aliases"]["tier3"]["models"] = ["acme-1"]
    t["environments"]["acme"] = {
        "available": ["acme-1", "claude-sonnet-5-6", "claude-haiku-5-5"],
        "stand_ins": {"tier2": ["claude-haiku-5-5"], "tier3": ["claude-haiku-5-5"]},
        "launch": {
            "acme-1": "acme-launcher",
            "claude-sonnet-5-6": "sonnet",
            "claude-haiku-5-5": "haiku",
        },
    }
    t["names"]["acme-1"] = "Acme One"
    assert pnl.validate_tiers(t) == []
    path = tmp_path / "t.json"
    path.write_text(json.dumps(t))
    out = pnl.resolve(tpl, pnl.load_tiers(str(path)), "acme", "run")
    ids = {r["reviewer_id"]: r for r in out["reviewers"]}
    assert ids["t3-1"]["model"] == "acme-1" and ids["t3-1"]["launch"] == "acme-launcher"
    assert ids["t3-1"]["model_name"] == "Acme One"
    assert ids["t2-1"]["stand_in"] is True


# --- resolve (C3) ------------------------------------------------------------


def test_anthropic_only_resolution_for_three_run_ids(tiers, tpl):
    for run in ("b1-r1", "b1-r2", "x"):
        out = pnl.resolve(tpl, tiers, "anthropic-only", run)
        assert out["schema"] == "review-panel-resolution/1"
        assert out["environment"] == "anthropic-only"
        assert out["review_kind"] == "first"
        rows = {r["reviewer_id"]: r for r in out["reviewers"]}
        assert list(rows) == ["t1b-1", "t2-1", "t3-1", "t3-2"]
        assert rows["t1b-1"]["model"] == "claude-sonnet-5-6"
        assert rows["t1b-1"]["launch"] == "sonnet"
        assert rows["t1b-1"]["fallback_depth"] == 0
        assert rows["t1b-1"]["stand_in"] is False
        for rid in ("t2-1", "t3-1", "t3-2"):
            assert rows[rid]["model"] == "claude-haiku-5-5"
            assert rows[rid]["launch"] == "haiku"
            assert rows[rid]["fallback_depth"] == 0
            assert rows[rid]["stand_in"] is True
        assert rows["t3-1"]["seed"].endswith("|t3|1") and rows["t3-2"]["seed"].endswith(
            "|t3|2"
        )
        assert rows["t1b-1"]["seed"] is None


def test_re_review_resolves_only_the_anchor(tiers, tpl):
    out = pnl.resolve(tpl, tiers, "anthropic-only", "b1-r1", review_kind="re-review")
    assert [r["reviewer_id"] for r in out["reviewers"]] == ["t1b-1"]
    assert out["review_kind"] == "re-review"


def test_resolution_is_byte_identical_for_equal_inputs(tiers, tpl):
    a = json.dumps(pnl.resolve(tpl, tiers, "anthropic-only", "r1"), sort_keys=True)
    b = json.dumps(
        pnl.resolve(copy.deepcopy(tpl), copy.deepcopy(tiers), "anthropic-only", "r1"),
        sort_keys=True,
    )
    assert a == b


def test_gateway_resolution_prints_launch_null(tiers, tpl):
    out = pnl.resolve(tpl, tiers, "gateway", "run")
    assert all(r["launch"] is None for r in out["reviewers"])
    assert out["reviewers"][0]["model"] == "claude-sonnet-5-6"
    # only the second Tier 3 seat takes a stand-in
    assert [r["reviewer_id"] for r in out["reviewers"] if r["stand_in"]] == ["t3-2"]
    assert len(out["template_sha256"]) == 64 and len(out["tiers_sha256"]) == 64


def test_round_robin_uses_sequence(tiers):
    tpl = {
        "schema": "review-panel/1",
        "template_id": "rr",
        "version": "1.0.0",
        "distinct_across_slots": False,
        "apply_to": ["first"],
        "slots": [
            {"slot_id": "a", "tier": "tier1b", "count": 1, "strategy": "fixed"},
            {"slot_id": "b", "tier": "tier2", "count": 2, "strategy": "round_robin"},
        ],
    }
    assert pnl.validate_panel(tpl, tiers) == []
    models = [m for m in tiers["aliases"]["tier2"]["models"] if "glm" not in m]
    out = pnl.resolve(tpl, tiers, "gateway", "run", sequence=len(models))
    got = [r["model"] for r in out["reviewers"] if r["slot_id"] == "b"]
    # the second seat indexes into what is left after the first one is taken
    rest = models[1:]
    assert got == [models[0], rest[(len(models) + 1) % len(rest)]]


def test_select_env_precedence():
    """Gateway is the default; only the argument or the variable picks another environment."""
    ao = {"SUPERCLAUDE_REVIEW_ENV": "anthropic-only"}
    assert pnl.select_env(None, {}) == "gateway"
    assert pnl.select_env(None, {"T3Model01": "x"}) == "gateway"
    assert pnl.select_env(None, {"T3Model01": ""}) == "gateway"
    assert pnl.select_env(None, {"SUPERCLAUDE_REVIEW_ENV": ""}) == "gateway"
    assert pnl.select_env("anthropic-only", {}) == "anthropic-only"
    assert pnl.select_env(None, {**ao, "T3Model01": "x"}) == "anthropic-only"
    assert pnl.select_env("gateway", ao) == "gateway"


@pytest.mark.parametrize(
    ("environ", "present"),
    [
        ({}, False),
        ({"T3Model01": ""}, False),
        ({"T3Model01": "x"}, True),
        ({"SUPERCLAUDE_REVIEW_ENV": ""}, False),
        ({"SUPERCLAUDE_REVIEW_ENV": "", "T3Model01": "x"}, True),
        ({"SUPERCLAUDE_REVIEW_ENV": "gateway"}, True),
        ({"SUPERCLAUDE_REVIEW_ENV": "anthropic-only"}, False),
        ({"SUPERCLAUDE_REVIEW_ENV": "anthropic-only", "T3Model01": "x"}, False),
    ],
)
def test_gateway_present(environ, present):
    assert pnl.gateway_present(environ) is present


def test_template_lookup_precedence(tmp_path, monkeypatch):
    home = tmp_path / "home"
    proj = tmp_path / "proj"
    for d in (home / ".superclaude", proj / ".superclaude"):
        d.mkdir(parents=True)
    base = pnl.load_panel()

    def write(path, tid):
        obj = copy.deepcopy(base)
        obj["template_id"] = tid
        path.write_text(json.dumps(obj))
        return path

    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_PANEL", raising=False)
    monkeypatch.chdir(proj)
    assert pnl.load_panel()["template_id"] == "wonsol"
    write(home / ".superclaude" / "review-panel.json", "from-user")
    assert pnl.load_panel()["template_id"] == "from-user"
    write(proj / ".superclaude" / "review-panel.json", "from-project")
    assert pnl.load_panel()["template_id"] == "from-project"
    env_file = write(tmp_path / "env.json", "from-env")
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_PANEL", str(env_file))
    assert pnl.load_panel()["template_id"] == "from-env"
    explicit = write(tmp_path / "explicit.json", "from-flag")
    assert pnl.load_panel(str(explicit))["template_id"] == "from-flag"


def test_tier_file_lookup_precedence(tmp_path, monkeypatch):
    home = tmp_path / "home"
    (home / ".superclaude").mkdir(parents=True)
    proj = tmp_path / "proj"
    proj.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("SUPERCLAUDE_REVIEW_TIERS", raising=False)
    monkeypatch.chdir(proj)
    base = pnl.load_tiers()
    user = copy.deepcopy(base)
    user["version"] = "9.0.0"
    (home / ".superclaude" / "review-tiers.json").write_text(json.dumps(user))
    assert pnl.load_tiers()["version"] == "9.0.0"
    envf = copy.deepcopy(base)
    envf["version"] = "8.0.0"
    (tmp_path / "e.json").write_text(json.dumps(envf))
    monkeypatch.setenv("SUPERCLAUDE_REVIEW_TIERS", str(tmp_path / "e.json"))
    assert pnl.load_tiers()["version"] == "8.0.0"


def test_invalid_template_file_is_rejected(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"schema": "review-panel/1"}))
    with pytest.raises(ValueError):
        pnl.load_panel(str(bad))


def test_packaged_defaults_are_read_through_importlib_resources():
    root = Path(pnl.__file__).parent / "data"
    assert (root / "review-default.json").is_file()
    assert (root / "review-tiers.default.json").is_file()


def test_model_family_reads_the_classes_map_and_fails_closed(tiers):
    from superclaude.cli.review import grader_select as gs

    assert gs.model_family("claude-opus-5-6", tiers) == "opus"
    assert gs.model_family("gpt-6.1-sol", tiers) == "gpt"
    assert gs.model_family("muse-ember-1.1", tiers) == "muse"
    with pytest.raises(gs.UnknownFamily):
        gs.model_family("not-a-model", tiers)
    with pytest.raises(gs.UnknownFamily):
        gs.model_family("", tiers)


def test_check_family_separation_lists_every_shared_family(tiers):
    from superclaude.cli.review import grader_select as gs

    assert gs.check_family_separation(["glm-5.4"], ["claude-opus-5-6"], tiers) == []
    out = gs.check_family_separation(
        ["gpt-6.1-terra", "qwen4-max"], ["gpt-6.1-sol", "claude-opus-5-6"], tiers
    )
    assert out == [{"grader": "gpt-6.1-terra", "judge": "gpt-6.1-sol", "family": "gpt"}]
    with pytest.raises(gs.UnknownFamily):
        gs.check_family_separation(["qwen4-max"], ["not-a-model"], tiers)


def test_judge_family_models_lists_every_model_of_the_family(tiers):
    from superclaude.cli.review import grader_select as gs

    assert gs.judge_family_models(["gpt-6-luna"], tiers) == [
        "gpt-6-luna",
        "gpt-6.1-sol",
        "gpt-6.1-terra",
    ]


def test_load_evaluated_checks_schema_and_mode(tmp_path):
    from superclaude.cli.review import grader_select as gs

    good = {
        "schema": gs.EVALUATED_SCHEMA,
        "arms": [{"id": "a", "seats": ["glm-5.4"], "mode": "majority"}],
    }
    path = tmp_path / "e.json"
    path.write_text(json.dumps(good))
    assert gs.load_evaluated(path)["arms"][0]["id"] == "a"
    good["arms"][0]["mode"] = "unanimous"
    path.write_text(json.dumps(good))
    with pytest.raises(gs.GraderSelectError, match="majority"):
        gs.load_evaluated(path)
    path.write_text(json.dumps({"schema": "other/1", "arms": []}))
    with pytest.raises(gs.GraderSelectError, match="schema"):
        gs.load_evaluated(path)
    with pytest.raises(gs.GraderSelectError, match="no evaluated grader file"):
        gs.load_evaluated(tmp_path / "missing.json")


# ---------------------------------------------------------------- grader commands (issue 1438)


def _template(tmp_path, name, tier, count=1):
    path = tmp_path / f"{name}.json"
    path.write_text(
        json.dumps(
            {
                "schema": "review-panel/1",
                "template_id": name,
                "version": "1.0.0",
                "distinct_across_slots": False,
                "apply_to": ["first"],
                "slots": [
                    {"slot_id": "g", "tier": tier, "count": count, "strategy": "fixed"}
                ],
            }
        )
    )
    return str(path)


def _evaluated_file(tmp_path, *seat_lists):
    path = tmp_path / "evaluated.json"
    path.write_text(
        json.dumps(
            {
                "schema": "review-grader-evaluated/1",
                "arms": [
                    {"id": "+".join(s), "seats": list(s), "mode": "majority"}
                    for s in seat_lists
                ],
            }
        )
    )
    return str(path)


def _grader(args):
    return CliRunner().invoke(panel_cmd.command, ["grader", *args])


OPUS, SONNET = "claude-opus-5-6", "claude-sonnet-5-6"


def test_grader_and_aggregate_document_every_option():
    grader = CliRunner().invoke(panel_cmd.command, ["grader", "--help"])
    assert grader.exit_code == 0
    for option in (
        "--judge-model",
        "--candidates",
        "--run-id",
        "--env",
        "--tiers",
        "--evaluated",
    ):
        assert option in grader.output
    agg = CliRunner().invoke(panel_cmd.command, ["aggregate", "--help"])
    assert agg.exit_code == 0 and "--mode" in agg.output
    for mode in ("majority", "unanimous", "average"):
        assert mode in agg.output


def test_grader_prints_the_resolution_of_the_first_passing_candidate(tmp_path):
    t1a = _template(tmp_path, "solo-t1a", "tier1a")
    ev = _evaluated_file(tmp_path, (OPUS,), (SONNET,))
    out = _grader(
        [
            "--judge-model",
            OPUS,
            "--candidates",
            t1a,
            "--run-id",
            "r1",
            "--evaluated",
            ev,
        ]
    )
    assert out.exit_code == 0, out.output
    data = json.loads(out.output)
    assert data["schema"] == "review-grader-resolution/1"
    assert data["environment"] == "gateway" and data["judge_families"] == ["opus"]
    assert [r["model"] for r in data["resolution"]["reviewers"]] == [SONNET]
    assert data["arm"]["seats"] == [SONNET] and data["rejected"] == []


def test_grader_fails_with_the_collision_message(tmp_path):
    only_gpt = _template(tmp_path, "solo-5b", "tier5b")
    ev = _evaluated_file(tmp_path, ("gpt-6.1-sol",))
    out = _grader(
        [
            "--judge-model",
            "gpt-6-luna",
            "--candidates",
            only_gpt,
            "--run-id",
            "r1",
            "--evaluated",
            ev,
        ]
    )
    assert out.exit_code == 1
    assert "FamilyCollision" in out.output and "solo-5b" in out.output


def test_grader_fails_on_an_unknown_model_and_an_unknown_environment(tmp_path):
    t1a = _template(tmp_path, "solo-t1a", "tier1a")
    ev = _evaluated_file(tmp_path, (OPUS,))
    bad = _grader(
        [
            "--judge-model",
            "nope",
            "--candidates",
            t1a,
            "--run-id",
            "r1",
            "--evaluated",
            ev,
        ]
    )
    assert bad.exit_code == 1 and "UnknownFamily" in bad.output
    env = _grader(
        [
            "--judge-model",
            SONNET,
            "--candidates",
            t1a,
            "--run-id",
            "r1",
            "--evaluated",
            ev,
            "--env",
            "nowhere",
        ]
    )
    assert env.exit_code == 1 and "unknown environment" in env.output


def test_grader_in_anthropic_only_names_the_stand_in_refusal(tmp_path):
    t2 = _template(tmp_path, "solo-t2", "tier2")
    t1a = _template(tmp_path, "solo-t1a", "tier1a")
    ev = _evaluated_file(tmp_path, (OPUS,), ("claude-haiku-5-5",))
    base = ["--judge-model", SONNET, "--run-id", "r1", "--evaluated", ev]
    base += ["--env", "anthropic-only"]
    refused = _grader([*base, "--candidates", t2])
    assert refused.exit_code == 1 and "stand-in seat in tier2" in refused.output
    passed = _grader([*base, "--candidates", f"{t2},{t1a}"])
    assert passed.exit_code == 0, passed.output
    data = json.loads(passed.output)
    assert data["template_id"] == "solo-t1a" and data["environment"] == "anthropic-only"
    assert [r["stand_in"] for r in data["resolution"]["reviewers"]] == [False]
    assert "stand-in seat in tier2" in data["rejected"][0]["reason"]


@pytest.mark.parametrize(
    "tier", ["tier2", "tier2b", "tier3", "tier4", "tier5b", "tier5c"]
)
def test_grader_names_the_stand_in_refusal_for_every_stand_in_tier(tmp_path, tier):
    ev = _evaluated_file(tmp_path, ("claude-haiku-5-5",))
    out = _grader(
        ["--judge-model", SONNET, "--run-id", "r1", "--evaluated", ev]
        + ["--env", "anthropic-only", "--candidates", _template(tmp_path, "solo", tier)]
    )
    assert out.exit_code == 1 and f"stand-in seat in {tier}" in out.output


def test_grader_without_candidates_uses_the_packaged_grader_templates(
    tmp_path, monkeypatch
):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    for name, tier in (("grader-b", "tier2"), ("grader-a", "tier1a")):
        template = json.loads(Path(_template(tmp_path, name, tier)).read_text())
        (data_dir / f"review-panel.{name}.json").write_text(json.dumps(template))
    (data_dir / "review-panel.other.json").write_text("{}")
    monkeypatch.setattr(panel_cmd, "_data_dir", lambda: data_dir)
    ev = _evaluated_file(tmp_path, (OPUS,), (SONNET,), ("gpt-6.1-sol",))
    out = _grader(["--judge-model", OPUS, "--run-id", "r1", "--evaluated", ev])
    assert out.exit_code == 0, out.output
    assert json.loads(out.output)["template_id"] == "grader-a"
    monkeypatch.setattr(panel_cmd, "_data_dir", lambda: tmp_path / "empty")
    none = _grader(["--judge-model", OPUS, "--run-id", "r1", "--evaluated", ev])
    assert none.exit_code == 1 and "no candidates" in none.output


PACKAGED_GRADERS = {
    "grader-a": "muse-wonder-1.0",
    "grader-b": "muse-ember-1.1",
}


def test_no_packaged_evaluated_arm_seats_one_model_twice():
    from superclaude.cli.review import grader_select as gs

    for arm in gs.load_evaluated()["arms"]:
        assert len(set(arm["seats"])) == len(arm["seats"]), arm["id"]


@pytest.mark.parametrize("name,model", sorted(PACKAGED_GRADERS.items()))
def test_each_packaged_grader_template_resolves_to_its_evaluated_arm(
    tiers, name, model
):
    from superclaude.cli.review import grader_select as gs

    path = panel_cmd._data_dir() / f"review-panel.{name}.json"
    ok = CliRunner().invoke(panel_cmd.command, ["validate", str(path)])
    assert ok.exit_code == 0, ok.output
    res = pnl.resolve(pnl.load_panel(f"@{name}"), tiers, "gateway", "r1")
    assert [r["model"] for r in res["reviewers"]] == [model]
    assert [model] in [a["seats"] for a in gs.load_evaluated()["arms"]]


@pytest.mark.parametrize("judge", sorted(pnl.load_tiers()["classes"]))
def test_packaged_grader_is_of_another_family_or_refused(tiers, judge):
    from superclaude.cli.review import grader_select as gs

    out = _grader(["--judge-model", judge, "--run-id", "r1"])
    family = tiers["classes"][judge]
    if family == "muse":  # uncovered: every shipped grader is a Muse model
        assert out.exit_code == 1 and "FamilyCollision" in out.output
        return
    assert out.exit_code == 0, out.output
    data = json.loads(out.output)
    models = [r["model"] for r in data["resolution"]["reviewers"]]
    assert data["template_id"] == "grader-a" and data["arm"]["seats"] == models
    assert family not in {tiers["classes"][m] for m in models}
    assert data["arm"] in gs.load_evaluated()["arms"]


@pytest.mark.parametrize(
    "tier,judges",
    [
        ("tier3", ["glm-5.4"]),
        ("tier2b", ["gpt-6.1-terra", "glm-5.4"]),
        ("tier2", ["gpt-6.1-sol", "glm-5.4", "grok-4.7"]),
    ],
)
def test_excluded_judge_families_can_leave_a_tier_with_the_qwen_arm(
    tmp_path, tier, judges
):
    args = [x for judge in judges for x in ("--judge-model", judge)]
    args += ["--run-id", "r1", "--candidates", _template(tmp_path, "solo-q", tier)]
    out = _grader(args)
    assert out.exit_code == 0, out.output
    assert json.loads(out.output)["arm"]["seats"] == ["qwen4-max"]


@pytest.mark.parametrize("count", [0, 1, 2, 3])
def test_grader_with_zero_to_three_qualifying_families(tmp_path, count):
    families = [
        ("sonnet", "tier1b", SONNET),
        ("gpt", "tier5b", "gpt-6.1-sol"),
        ("muse", "tier5a", "muse-wonder-1.0"),
    ]
    listed = families[:count]
    ev = _evaluated_file(tmp_path, *[(model,) for _, _, model in listed])
    candidates = ",".join(_template(tmp_path, f, tier) for f, tier, _ in families)
    for judge_family, _, judge in families:
        out = _grader(
            ["--judge-model", judge, "--run-id", "r1", "--evaluated", ev]
            + ["--candidates", candidates]
        )
        others = [model for f, _, model in listed if f != judge_family]
        if not others:
            assert out.exit_code == 1 and "FamilyCollision" in out.output
        else:
            # An excluded first model lets a tier fall through, so check the model, not the template.
            assert out.exit_code == 0, out.output
            picked = json.loads(out.output)["resolution"]["reviewers"]
            assert [r["model"] in others for r in picked] == [True]


def _seat(tmp_path, name, verdicts):
    path = tmp_path / f"{name}.json"
    path.write_text(json.dumps(verdicts))
    return str(path)


def test_aggregate_combines_seat_files(tmp_path):
    files = [
        _seat(tmp_path, "s1", {"c1": True, "c2": False}),
        _seat(tmp_path, "s2", {"c1": True, "c2": True}),
        _seat(tmp_path, "s3", {"c1": False, "c2": True}),
    ]
    out = CliRunner().invoke(
        panel_cmd.command, ["aggregate", "--mode", "majority", *files]
    )
    assert out.exit_code == 0, out.output
    data = json.loads(out.output)
    assert data["seats"] == ["s1", "s2", "s3"]
    assert data["claims"]["c1"]["verdict"] is True
    assert data["claims"]["c2"]["votes"] == {"blocking": 2, "minor": 1}
    unanimous = CliRunner().invoke(
        panel_cmd.command, ["aggregate", "--mode", "unanimous", *files]
    )
    assert json.loads(unanimous.output)["claims"]["c1"]["verdict"] is None
    two = CliRunner().invoke(
        panel_cmd.command, ["aggregate", "--mode", "majority", *files[:1], files[2]]
    )
    assert json.loads(two.output)["claims"]["c1"]["verdict"] is None


def test_aggregate_refuses_an_unknown_mode_and_mismatched_seat_files(tmp_path):
    a = _seat(tmp_path, "a", {"c1": True})
    b = _seat(tmp_path, "b", {"c2": True})
    mode = CliRunner().invoke(panel_cmd.command, ["aggregate", "--mode", "median", a])
    assert mode.exit_code != 0 and "median" in mode.output
    mismatch = CliRunner().invoke(
        panel_cmd.command, ["aggregate", "--mode", "majority", a, b]
    )
    assert mismatch.exit_code == 1 and "same claim ids" in mismatch.output
    bad = tmp_path / "bad.json"
    bad.write_text("not json")
    unreadable = CliRunner().invoke(
        panel_cmd.command, ["aggregate", "--mode", "majority", str(bad)]
    )
    assert unreadable.exit_code == 1 and "cannot read" in unreadable.output


def test_resolve_and_validate_are_unchanged_by_the_new_subcommands():
    names = sorted(panel_cmd.command.commands)
    assert names == ["aggregate", "grader", "resolve", "validate"]


def test_round_robin_skips_excluded_models_when_another_is_free():
    r = pnl.resolve_slot(["a", "b", "c"], "round_robin", 0, "all", [], exclude=("a",))
    assert r["model"] == "b"
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a"], "round_robin", 0, "all", [], exclude=("a",))


# --- GLM and doubled large models (issue 1717) -------------------------------

_SMALL = ("flash", "muse-ember", "-luna", "claude-haiku")


def _packaged_panel_names():
    data = Path(pnl.__file__).parent / "data"
    return sorted(
        p.name[len("review-panel.") : -len(".json")]
        for p in data.glob("review-panel.*.json")
    )


def _assert_seat_rules(out):
    seats = [r["model"] for r in out["reviewers"]]
    listed = seats + [m for r in out["reviewers"] for m in r["fallbacks"]]
    assert not [m for m in listed if "glm" in m], out["template_id"]
    large = [m for m in seats if not any(k in m for k in _SMALL)]
    assert len(large) == len(set(large)), (out["template_id"], seats)
    for r in out["reviewers"]:
        assert not set(r["fallbacks"]) & set(large), (out["template_id"], r)


def test_no_packaged_panel_seats_glm_or_a_large_model_twice(tiers):
    wired = copy.deepcopy(tiers)
    # the reflect profile needs launch values, which the packaged gateway does not set
    wired["environments"]["gateway"]["launch"] = {m: "sonnet" for m in wired["classes"]}
    resolved = set()
    for name in _packaged_panel_names():
        panel = pnl.packaged_panel(name)
        for env in ("gateway", "anthropic-only"):
            table = wired if name.startswith("reflect-") else tiers
            for i in range(60):
                out = pnl.resolve(panel, table, env, f"run-{i}", sequence=i)
                _assert_seat_rules(out)
            resolved.add((name, env))
    assert len(resolved) == 2 * len(_packaged_panel_names())


@pytest.mark.parametrize("name", ["live7", "classic"])
def test_gateway_fills_the_second_tier3_seat_with_a_stand_in(tiers, name):
    stand_ins = tiers["environments"]["gateway"]["stand_ins"]["tier3"]
    for i in range(60):
        out = pnl.resolve(pnl.packaged_panel(name), tiers, "gateway", f"run-{i}")
        assert [r["model"] for r in out["reviewers"]].count("qwen4-max") <= 1
        others = [
            r
            for r in out["reviewers"]
            if r["tier"] == "tier3" and r["model"] != "qwen4-max"
        ]
        assert others
        assert all(r["stand_in"] and r["model"] in stand_ins for r in others)


def test_live7_without_a_gateway_is_one_sonnet_and_six_haiku(tiers):
    out = pnl.resolve(pnl.packaged_panel("live7"), tiers, "anthropic-only", "r1")
    models = [r["model"] for r in out["reviewers"]]
    assert models.count("claude-sonnet-5-6") == 1
    assert models.count("claude-haiku-5-5") == 6


def test_cli_stops_when_no_different_model_is_left(tiers, tmp_path):
    t = copy.deepcopy(tiers)
    t["environments"]["gateway"]["stand_ins"] = {}
    path = tmp_path / "tiers.json"
    path.write_text(json.dumps(t))
    args = ["resolve", "--template", "@classic", "--env", "gateway"]
    args += ["--run-id", "r1", "--tiers", str(path)]
    out = CliRunner().invoke(panel_cmd.command, args)
    assert out.exit_code != 0
    assert "environments.gateway.stand_ins.tier3" in out.output
    strict = CliRunner().invoke(panel_cmd.command, [*args, "--strict-distinct"])
    assert strict.exit_code == 0, strict.output
    assert {s["slot_id"] for s in json.loads(strict.output)["skipped_slots"]} == {"t3"}


@pytest.mark.parametrize("strategy", ["fixed", "random", "round_robin"])
def test_a_small_model_takes_no_third_seat_while_another_model_is_usable(strategy):
    twice = ("x-flash", "x-flash")
    listed = pnl.resolve_slot(["x-flash", "b"], strategy, 0, "all", [], exclude=twice)
    assert listed["model"] == "b" and "x-flash" not in listed["fallbacks"]
    spare = pnl.resolve_slot(["x-flash"], strategy, 0, "all", ["s"], exclude=twice)
    assert spare["model"] == "s" and spare["stand_in"]
    only = pnl.resolve_slot(["x-flash"], strategy, 0, "all", [], exclude=twice)
    assert only["model"] == "x-flash"


@pytest.mark.parametrize("distinct", [True, False])
@pytest.mark.parametrize(
    "slots",
    [
        [("a", 1), ("b", 3)],
        [("a", 1), ("b", 2), ("c", 1)],
    ],
)
def test_resolve_caps_a_small_model_at_two_seats(tiers, tpl, distinct, slots):
    t = copy.deepcopy(tiers)
    t["aliases"]["tier1b"]["models"] = ["anchor"]
    t["aliases"]["tier2"]["models"] = ["x-flash"]
    t["environments"]["x"] = {
        "available": "all",
        "stand_ins": {"tier2": ["spare"]},
        "launch": {},
    }
    panel = copy.deepcopy(tpl)
    panel["distinct_across_slots"] = distinct
    panel["slots"] = [{**panel["slots"][0], "slot_id": "t1b", "count": 1}] + [
        {"slot_id": sid, "tier": "tier2", "count": n, "strategy": "fixed"}
        for sid, n in slots[1:]
    ]
    out = pnl.resolve(panel, t, "x", "r1")
    models = [r["model"] for r in out["reviewers"]]
    assert models.count("x-flash") == 2 and models.count("spare") == 1
    assert not [r for r in out["reviewers"] if "x-flash" in r["fallbacks"]]


@pytest.mark.parametrize("strategy", ["random", "round_robin"])
def test_a_full_small_model_is_still_seated_under_a_hard_exclusion(strategy):
    picked = pnl.resolve_slot(
        ["x-flash"],
        strategy,
        0,
        "all",
        [],
        exclude=("x-flash", "x-flash"),
        hard_exclude=("other",),
    )
    assert picked["model"] == "x-flash"


def test_round_robin_without_a_sequence_is_seeded_by_the_run_id(tiers, tpl):
    panel = copy.deepcopy(tpl)
    for slot in panel["slots"][1:]:
        slot["strategy"] = "round_robin"
    first = pnl.resolve(panel, tiers, "gateway", "r1")
    base = int(hashlib.sha256(b"r1").hexdigest()[:8], 16)
    seeds = [r["seed"] for r in first["reviewers"] if r["strategy"] == "round_robin"]
    assert seeds and all(s - base in (0, 1) for s in seeds)
    assert pnl.resolve(panel, tiers, "gateway", "r1") == first
    given = pnl.resolve(panel, tiers, "gateway", "r1", sequence=5)
    assert {
        r["seed"] for r in given["reviewers"] if r["strategy"] == "round_robin"
    } <= {
        5,
        6,
    }
