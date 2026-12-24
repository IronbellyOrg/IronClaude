"""K1 hard exclusion and strict distinctness in panel resolution (reflect Tier 2 panel, Stage 1).

The byte-identity golden is taken with a FROZEN copy of review-tiers.default.json
(fixtures/review-tiers.frozen-1.0.0.json). The packaged tier file will gain a `classes` object, which
changes `tiers_sha256`; the frozen copy keeps this golden valid after that change.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from review_panel_golden import golden_panel

from superclaude.cli.review import grader_select as gs
from superclaude.cli.review import panel as pnl

FIX = Path(__file__).parent / "fixtures"
SONNET, OPUS, HAIKU = "claude-sonnet-5-5", "claude-opus-5-5", "claude-haiku-5-5"


@pytest.fixture(scope="module")
def frozen_tiers():
    return json.loads((FIX / "review-tiers.frozen-1.0.0.json").read_text())


def _panel(slots, distinct=True):
    return {
        "schema": pnl.PANEL_SCHEMA,
        "template_id": "kernel-test",
        "version": "1.0.0",
        "distinct_across_slots": distinct,
        "apply_to": ["first"],
        "slots": slots,
    }


REFLECT_PRE = _panel(
    [
        {"slot_id": "t1b", "tier": "tier1b", "count": 1, "strategy": "fixed"},
        {"slot_id": "t4", "tier": "tier4", "count": 1, "strategy": "random"},
        {"slot_id": "t1a", "tier": "tier1a", "count": 1, "strategy": "random"},
    ]
)


def _models(res):
    return [r["model"] for r in res["reviewers"]]


# ------------------------------------------------------------ byte identity (AC1)


GOLDEN = json.loads((FIX / "panel-golden-default-live7.json").read_text())


@pytest.mark.parametrize("key", sorted(GOLDEN))
@pytest.mark.parametrize("explicit", [False, True])
def test_no_exclusion_is_byte_identical_to_golden(frozen_tiers, key, explicit):
    name, env, kind = key.split("|")
    extra = {"hard_exclude": (), "strict_distinct": False} if explicit else {}
    if env == "gateway" and kind == "first":
        # these panels hold two Tier 3 seats, and the frozen file has no stand-in for the second
        frozen_tiers = copy.deepcopy(frozen_tiers)
        frozen_tiers["environments"]["gateway"]["stand_ins"] = pnl.load_tiers()[
            "environments"
        ]["gateway"]["stand_ins"]
    res = pnl.resolve(
        golden_panel(name),
        frozen_tiers,
        env,
        "golden-run",
        kind,
        None,
        100,
        **extra,
    )
    assert json.dumps(res, sort_keys=True, separators=(",", ":")) == GOLDEN[key]
    assert "skipped_slots" not in res and "excluded" not in res


# ------------------------------------------------------------ resolve_slot (AC2)


def test_excluded_model_is_the_fixed_anchor(frozen_tiers):
    models = frozen_tiers["aliases"]["tier1b"]["models"]
    assert pnl.resolve_slot(models, "fixed", None, "all", [])["model"] == SONNET
    out = pnl.resolve_slot(models, "fixed", None, "all", [], hard_exclude=[SONNET])
    assert out["model"] == models[1]
    assert SONNET not in out["fallbacks"]


def test_fixed_anchor_with_only_the_excluded_model_is_exhausted(frozen_tiers):
    models = frozen_tiers["aliases"]["tier1b"]["models"]
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(
            models, "fixed", None, [SONNET, OPUS], [], hard_exclude=[SONNET]
        )


@pytest.mark.parametrize("strategy", ["random", "round_robin"])
def test_emptied_pool_does_not_readmit_the_excluded_model(strategy):
    # soft exclusion alone re-admits the only candidate when it may repeat
    soft = pnl.resolve_slot(["x-flash"], strategy, 3, "all", [], ["x-flash"])
    assert soft["model"] == "x-flash"
    # with a hard exclusion the pool is never refilled
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a", "b"], strategy, 3, "all", [], ["a"], hard_exclude=["b"])
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a"], strategy, 3, "all", [], hard_exclude=["a"])


@pytest.mark.parametrize("strategy", ["fixed", "random", "round_robin"])
def test_no_primary_or_fallback_is_an_excluded_model(strategy):
    for seed in range(6):
        out = pnl.resolve_slot(
            ["a", "b", "c"], strategy, seed, "all", [], hard_exclude=["b"]
        )
        assert out["model"] != "b" and "b" not in out["fallbacks"]


def test_strict_distinct_removes_models_already_chosen():
    out = pnl.resolve_slot(
        ["a", "b"], "random", 1, "all", [], ["a"], strict_distinct=True
    )
    assert out["model"] == "b"
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a"], "fixed", None, "all", [], ["a"], strict_distinct=True)


def test_stand_in_is_used_only_after_filtering():
    # a candidate survives the filter: the stand-in stays unused
    out = pnl.resolve_slot(["a", "b"], "fixed", None, "all", ["s"], hard_exclude=["a"])
    assert (out["model"], out["stand_in"]) == ("b", False)
    # nothing available from the models: the stand-in is used
    out = pnl.resolve_slot(["a", "b"], "fixed", None, ["s"], ["s"], hard_exclude=["a"])
    assert (out["model"], out["stand_in"]) == ("s", True)
    # filtering empties the models: the stand-in is tried, filtered the same way
    out = pnl.resolve_slot(["a"], "fixed", None, ["a", "s"], ["s"], hard_exclude=["a"])
    assert (out["model"], out["stand_in"]) == ("s", True)
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(
            ["a"], "fixed", None, ["a", "s"], ["s"], hard_exclude=["a", "s"]
        )


def test_exhaustion_is_a_no_model_available_but_only_when_exclusion_caused_it():
    assert issubclass(pnl.ExclusionExhausted, pnl.NoModelAvailable)
    with pytest.raises(pnl.ExclusionExhausted):
        pnl.resolve_slot(["a"], "fixed", None, "all", [], hard_exclude=["a"])
    with pytest.raises(pnl.NoModelAvailable) as err:
        pnl.resolve_slot(["a"], "fixed", None, ["z"], [], hard_exclude=["a"])
    assert not isinstance(err.value, pnl.ExclusionExhausted)


# ------------------------------------------------------------ resolve (scenarios of the contract)


def test_executor_sonnet_makes_the_anchor_fatal(frozen_tiers):
    with pytest.raises(pnl.ExclusionExhausted) as err:
        pnl.resolve(
            REFLECT_PRE,
            frozen_tiers,
            "anthropic-only",
            "r1",
            hard_exclude=[SONNET],
            strict_distinct=True,
        )
    assert err.value.tier == "tier1b" and type(err.value) is pnl.ExclusionExhausted


def test_executor_haiku_skips_the_t4_slot(frozen_tiers):
    res = pnl.resolve(
        REFLECT_PRE,
        frozen_tiers,
        "anthropic-only",
        "r1",
        hard_exclude=[HAIKU],
        strict_distinct=True,
    )
    assert _models(res) == [SONNET, OPUS]
    assert [s["slot_id"] for s in res["skipped_slots"]] == ["t4"]
    assert res["excluded"] == {"models": [HAIKU], "classes": []}


def test_executor_opus_with_strict_distinctness_has_no_duplicate(frozen_tiers):
    res = pnl.resolve(
        REFLECT_PRE,
        frozen_tiers,
        "anthropic-only",
        "r1",
        hard_exclude=[OPUS],
        strict_distinct=True,
    )
    assert _models(res) == [SONNET, HAIKU]
    assert len(set(_models(res))) == len(_models(res))
    assert [s["slot_id"] for s in res["skipped_slots"]] == ["t1a"]


def test_strict_distinct_alone_records_the_additive_keys(frozen_tiers):
    res = pnl.resolve(
        REFLECT_PRE, frozen_tiers, "anthropic-only", "r1", strict_distinct=True
    )
    assert len(set(_models(res))) == len(res["reviewers"])
    assert res["excluded"] == {"models": [], "classes": []}
    assert "skipped_slots" in res


def test_excluded_classes_come_from_the_class_map_when_present(frozen_tiers):
    tiers = {**frozen_tiers, "classes": {HAIKU: "haiku", OPUS: "opus"}}
    res = pnl.resolve(REFLECT_PRE, tiers, "anthropic-only", "r1", hard_exclude=[HAIKU])
    assert res["excluded"] == {"models": [HAIKU], "classes": ["haiku"]}


def test_soft_distinct_without_exclusion_still_repeats_a_model(frozen_tiers):
    # live7 in anthropic-only is 1 Sonnet + 6 Haiku today: soft distinctness re-admits Haiku
    res = pnl.resolve(
        pnl.packaged_panel("live7"), frozen_tiers, "anthropic-only", "r1", "first"
    )
    assert _models(res).count(HAIKU) == 6


# ---------------------------------------------------------------- grader selection (issue 1438)

# The grader tests use the packaged tier file (not the frozen copy above), so they take the
# Opus and Sonnet model ids from its classes map: a later model upgrade needs no edit here.
_PACKAGED_CLASSES = pnl.load_tiers()["classes"]
G_OPUS = next(m for m, f in _PACKAGED_CLASSES.items() if f == "opus")
G_SONNET = next(m for m, f in _PACKAGED_CLASSES.items() if f == "sonnet")


@pytest.fixture(scope="module")
def real_tiers():
    return pnl.load_tiers()


def _solo(tier, template_id, count=1, distinct=False):
    return dict(
        _panel(
            [{"slot_id": "g", "tier": tier, "count": count, "strategy": "fixed"}],
            distinct=distinct,
        ),
        template_id=template_id,
    )


def _evaluated(tiers, *pairs):
    arms = [
        {"id": m, "seats": [m], "mode": "majority", "study_id": "s", "freeze_root": "r"}
        for m in tiers["classes"]
    ]
    arms += [
        {
            "id": "+".join(p),
            "seats": list(p),
            "mode": "majority",
            "study_id": "s",
            "freeze_root": "r",
        }
        for p in pairs
    ]
    return {"schema": gs.EVALUATED_SCHEMA, "arms": arms}


CANDIDATES = [
    _solo("tier1a", "solo-t1a"),
    _solo("tier2", "solo-t2"),
    _solo("tier4", "solo-t4"),
]


def _families(tiers):
    return sorted(set(tiers["classes"].values()))


def test_every_family_is_known_and_the_family_list_is_the_documented_nine(real_tiers):
    assert _families(real_tiers) == [
        "fable",
        "glm",
        "gpt",
        "grok",
        "haiku",
        "muse",
        "opus",
        "qwen",
        "sonnet",
    ]


@pytest.mark.parametrize(
    "family",
    ["opus", "sonnet", "haiku", "fable", "gpt", "muse", "glm", "grok", "qwen"],
)
def test_select_grader_never_returns_the_judges_family(real_tiers, family):
    judge = next(m for m, f in real_tiers["classes"].items() if f == family)
    out = gs.select_grader(
        CANDIDATES, [judge], real_tiers, "gateway", "r1", _evaluated(real_tiers)
    )
    models = [r["model"] for r in out["resolution"]["reviewers"]]
    assert all(real_tiers["classes"][m] != family for m in models)
    assert out["judge_families"] == [family]
    assert gs.check_family_separation(models, [judge], real_tiers) == []
    assert out["resolution"]["excluded"]["classes"] == [family]


def test_candidates_that_all_sit_in_the_judges_family_raise_a_collision(real_tiers):
    only_sol = [_solo("tier5b", "solo-5b")]
    with pytest.raises(gs.FamilyCollision) as err:
        gs.select_grader(
            only_sol,
            ["gpt-6-luna"],
            real_tiers,
            "gateway",
            "r1",
            _evaluated(real_tiers),
        )
    assert err.value.reasons and "solo-5b" in err.value.reasons[0]
    with pytest.raises(gs.FamilyCollision):
        gs.select_grader(
            [], ["gpt-6-luna"], real_tiers, "gateway", "r1", _evaluated(real_tiers)
        )


def test_a_winning_same_model_two_seat_arm_is_returned_unchanged(real_tiers):
    # Only Flash, Muse Ember, GPT Luna and Claude Haiku may be seated twice in a test.
    pair = _solo("tier4", "pair-t4", count=2)
    evaluated = _evaluated(
        real_tiers,
        ("gpt-6-luna", "gpt-6-luna"),
        ("muse-ember-1.1", "muse-ember-1.1"),
    )
    out = gs.select_grader([pair], [G_OPUS], real_tiers, "gateway", "r1", evaluated)
    models = [r["model"] for r in out["resolution"]["reviewers"]]
    assert models == ["gpt-6-luna", "gpt-6-luna"]
    assert out["arm"]["id"] == "gpt-6-luna+gpt-6-luna" and out["rejected"] == []
    with_gpt_judge = gs.select_grader(
        [pair], ["gpt-6.1-sol"], real_tiers, "gateway", "r1", evaluated
    )
    assert [r["model"] for r in with_gpt_judge["resolution"]["reviewers"]] == [
        "muse-ember-1.1",
        "muse-ember-1.1",
    ]


def test_a_distinct_seats_template_is_forced_apart_and_a_repeat_template_is_not(
    real_tiers,
):
    distinct = _solo("tier2b", "distinct-t2b", count=2, distinct=True)
    out = gs.select_grader(
        [distinct],
        [G_OPUS],
        real_tiers,
        "gateway",
        "r1",
        _evaluated(real_tiers, ("gpt-6.1-terra", "qwen4-max")),
    )
    assert [r["model"] for r in out["resolution"]["reviewers"]] == [
        "gpt-6.1-terra",
        "qwen4-max",
    ]


def test_a_resolution_that_matches_no_evaluated_arm_is_refused_with_a_reason(
    real_tiers,
):
    only_opus = {
        "schema": gs.EVALUATED_SCHEMA,
        "arms": [{"id": G_OPUS, "seats": [G_OPUS], "mode": "majority"}],
    }
    with pytest.raises(gs.FamilyCollision) as err:
        gs.select_grader(
            [_solo("tier2", "solo-t2")],
            [G_SONNET],
            real_tiers,
            "gateway",
            "r1",
            only_opus,
        )
    assert "equals no evaluated passing arm" in err.value.reasons[0]
    out = gs.select_grader(
        [_solo("tier2", "solo-t2"), _solo("tier1a", "solo-t1a")],
        [G_SONNET],
        real_tiers,
        "gateway",
        "r1",
        only_opus,
    )
    assert out["template_id"] == "solo-t1a"
    assert "equals no evaluated passing arm" in out["rejected"][0]["reason"]


def test_a_stand_in_seat_is_refused_with_a_named_reason(real_tiers):
    with pytest.raises(gs.FamilyCollision) as err:
        gs.select_grader(
            [_solo("tier2", "solo-t2")],
            [G_OPUS],
            real_tiers,
            "anthropic-only",
            "r1",
            _evaluated(real_tiers),
        )
    assert "stand-in seat in tier2" in err.value.reasons[0]
    out = gs.select_grader(
        [_solo("tier2", "solo-t2"), _solo("tier1a", "solo-t1a")],
        [G_SONNET],
        real_tiers,
        "anthropic-only",
        "r1",
        _evaluated(real_tiers),
    )
    assert out["template_id"] == "solo-t1a"
    assert [r["model"] for r in out["resolution"]["reviewers"]] == [G_OPUS]
    assert "stand-in seat in tier2" in out["rejected"][0]["reason"]


def test_a_judge_or_grader_model_without_a_family_fails_closed(real_tiers):
    with pytest.raises(gs.UnknownFamily):
        gs.select_grader(
            CANDIDATES,
            ["no-such-model"],
            real_tiers,
            "gateway",
            "r1",
            _evaluated(real_tiers),
        )
    stripped = {
        **real_tiers,
        "classes": {k: v for k, v in real_tiers["classes"].items() if k != G_OPUS},
    }
    with pytest.raises(gs.UnknownFamily):
        gs.select_grader(
            [_solo("tier1a", "solo-t1a")],
            [G_SONNET],
            stripped,
            "gateway",
            "r1",
            _evaluated(real_tiers),
        )


def test_an_unknown_environment_is_refused(real_tiers):
    with pytest.raises(gs.GraderSelectError, match="unknown environment"):
        gs.select_grader(
            CANDIDATES, [G_OPUS], real_tiers, "nowhere", "r1", _evaluated(real_tiers)
        )
