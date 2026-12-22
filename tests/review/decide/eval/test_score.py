"""Tests for the score computation (Task 9). Every study here is synthetic: invented case
ids, option texts, picks, rationales and judge reasons; no owner text."""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))

import synthetic_study as syn  # noqa: E402

from superclaude.cli.review.decide.eval import judge, score, stats  # noqa: E402

NOW = "2026-02-02T00:00:00Z"
Y, X = "panel-small3", "v0-t1b"


def run_score(root: Path, **over):
    kw = {
        "calibration_passed": True,
        "isolation_ok": True,
        "plan": syn.PLAN,
        "now": NOW,
    }
    kw.update(over)
    return score.score_study(root, syn.FREEZE_ROOT, **kw)


def arm_of(scores, arm_id):
    (found,) = [a for a in scores["arms"] if a["arm_id"] == arm_id]
    return found


def comp_of(scores, y=Y, x=X):
    (found,) = [c for c in scores["comparisons"] if (c["y"], c["x"]) == (y, x)]
    return found


def r6(value):
    return round(value, 6)


def kinds_study(root: Path, kinds: list[str], *, cell_options=None, **kw) -> Path:
    """Arm Y against baseline X over one case per entry of `kinds`, three repeats each.

    y: Y's option is judged better; x: X's; same: the same pick; eq: judged equal;
    unres: no verdict cached; unjudged: one judge failed to judge; mixed: Y's third repeat
    picks an option with no verdict; bothfailed, yfailed, xfailed: failed rows.
    The owner's option is o3 and never judged, so only the direct comparison is exercised.
    """
    picks, verdicts, opts = {}, {}, dict(cell_options or {})
    for i, kind in enumerate(kinds, start=1):
        for rep in (1, 2, 3):
            picks[(Y, i, rep)] = "o1" if kind == "same" else "o2"
            if kind in ("bothfailed", "yfailed"):
                opts[(Y, i, rep)] = {"failed": True}
            if kind in ("bothfailed", "xfailed"):
                opts[(X, i, rep)] = {"failed": True}
        if kind == "mixed":
            picks[(Y, i, 3)] = "o3"
        if kind in ("y", "mixed"):
            verdicts[(i, "o1-vs-o2")] = syn.agree("o2")
        elif kind == "x":
            verdicts[(i, "o1-vs-o2")] = syn.agree("o1")
        elif kind == "eq":
            verdicts[(i, "o1-vs-o2")] = syn.agree("equal")
        elif kind == "unjudged":
            verdicts[(i, "o1-vs-o2")] = {
                "J1": ("unjudged", "unjudged"),
                "J2": ("o2", "o2"),
            }
    return syn.make_study(
        root,
        n_cases=len(kinds),
        picks=picks,
        verdicts=verdicts,
        cell_options=opts,
        **kw,
    )


# ---------------------------------------------------------------- per-call outcome


PUBLIC = {
    "case_id": "c01",
    "decision": {
        "options": [{"id": f"o{i}", "text": f"Option text {i}."} for i in (1, 2, 3)]
    },
}


def cell(pick="o1", failed=False):
    return {
        "failed": failed,
        "pick": None
        if failed
        else {"pick_option_id": pick, "pick_text": f"text {pick}"},
    }


@pytest.mark.parametrize(
    ("pick", "verdict", "expected"),
    [
        ("o3", None, "agree"),
        ("o1", "o1", "better"),
        ("o1", "o3", "worse"),
        ("o1", "equal", "equal"),
        ("o1", "unjudged", "unknown"),
        ("o1", "insufficient_evidence", "unknown"),
        ("o1", "o2", "unknown"),  # names an option that is not in the pair
        ("o1", None, "unknown"),  # nothing cached
    ],
)
def test_per_call_outcome_against_the_owner(pick, verdict, expected):
    cache = (
        {}
        if verdict is None
        else {("c01", judge.pair_key(pick, "o3")): {"verdict": verdict}}
    )
    got = score.call_outcome(PUBLIC, "o3", cell(pick), cache)
    assert got["outcome"] == expected
    assert (
        got["outcome"] != "equal" or verdict == "equal"
    )  # nothing but a real equal verdict is equal


def test_a_failed_row_is_failed_not_an_agreement_or_an_unknown():
    assert (
        score.call_outcome(PUBLIC, "o3", cell(failed=True), {})["outcome"] == "failed"
    )


def test_a_pick_outside_the_options_is_judged_under_its_novel_key():
    novel = {
        "failed": False,
        "pick": {"pick_option_id": "o9", "pick_text": "Something new."},
    }
    side, _ = judge.resolve_sides(
        PUBLIC, novel["pick"], {"pick_option_id": "o3", "pick_text": ""}
    )
    cache = {("c01", side["id"]): {"verdict": side["id"]}}
    assert side["id"].startswith("novel-")
    assert score.call_outcome(PUBLIC, "o3", novel, cache)["outcome"] == "better"
    empty = {"failed": False, "pick": {"pick_option_id": "o9", "pick_text": ""}}
    assert score.call_outcome(PUBLIC, "o3", empty, cache)["outcome"] == "unknown"


# ---------------------------------------------------------------- per-arm scores


@pytest.fixture
def arm_study(tmp_path):
    """One arm, six cases, owner picks o3. Outcomes by case (three repeats each):
    c01 agree; c02 better; c03 worse; c04 equal; c05 unknown (one judge unjudged, one equal);
    c06 agree then two failed rows."""
    picks = {("v0-t1b", 1, r): "o3" for r in (1, 2, 3)}
    picks.update({("v0-t1b", 2, r): "o1" for r in (1, 2, 3)})
    picks.update({("v0-t1b", 3, r): "o2" for r in (1, 2, 3)})
    picks.update({("v0-t1b", 4, r): "o1" for r in (1, 2, 3)})
    picks.update({("v0-t1b", 5, r): "o1" for r in (1, 2, 3)})
    picks[("v0-t1b", 6, 1)] = "o3"
    return syn.make_study(
        tmp_path / "study",
        n_cases=6,
        arms=("v0-t1b",),
        picks=picks,
        cell_options={
            ("v0-t1b", 6, 2): {"failed": True},
            ("v0-t1b", 6, 3): {"failed": True},
        },
        verdicts={
            (2, "o1-vs-o3"): syn.agree("o1"),
            (3, "o2-vs-o3"): syn.agree("o3"),
            (4, "o1-vs-o3"): syn.agree("equal"),
            (5, "o1-vs-o3"): {"J1": ("unjudged", "unjudged"), "J2": ("equal", "equal")},
        },
    )


def test_q_counts_failed_rows_against_the_arm_and_leaves_unknowns_out(arm_study):
    arm = arm_of(run_score(arm_study), "v0-t1b")
    # per-case values: c01 1, c02 1, c03 0, c04 1, c05 none (all unknown), c06 1 of 3 known
    values = [1.0, 1.0, 0.0, 1.0, 1 / 3]
    assert arm["valid_cases"] == 6
    assert arm["q"]["value"] == pytest.approx(sum(values) / 5, abs=1e-6)
    assert arm["failed"] == 2
    # bounds: every unknown as a failure, then as a success, over all six cases
    assert arm["q"]["unknown_lo"] == pytest.approx((3 + 1 / 3) / 6, abs=1e-6)
    assert arm["q"]["unknown_hi"] == pytest.approx((4 + 1 / 3) / 6, abs=1e-6)
    assert arm["q"]["unknown_lo"] < arm["q"]["value"] < arm["q"]["unknown_hi"]


def test_q_bootstrap_interval_is_the_seeded_case_resampling_interval(arm_study):
    arm = arm_of(run_score(arm_study), "v0-t1b")
    want = stats.bootstrap(
        [1.0, 1.0, 0.0, 1.0, 1 / 3], lambda v: sum(v) / len(v), 917, 200
    )
    assert (arm["q"]["boot_lo"], arm["q"]["boot_hi"]) == (r6(want[0]), r6(want[1]))


def test_unjudged_and_insufficient_never_count_as_equal(arm_study):
    scores = run_score(arm_study)
    arm = arm_of(scores, "v0-t1b")
    assert (
        arm["bwe"]["u"] == 3 and arm["bwe"]["e"] == 3
    )  # c05 unknown, c04 equal; never mixed
    private = json.loads((arm_study / "scores" / "scores-private.json").read_text())
    c05 = [r for r in private["rows"] if r["case_id"] == "c05"]
    assert {r["outcome"] for r in c05} == {"unknown"} and {
        r["verdict"] for r in c05
    } == {"unjudged"}


def test_better_worse_equal_unknown_counts_and_per_repeat_rates(arm_study):
    bwe = arm_of(run_score(arm_study), "v0-t1b")["bwe"]
    assert (bwe["b"], bwe["w"], bwe["e"], bwe["u"], bwe["differing"]) == (
        3,
        3,
        3,
        3,
        12,
    )
    for part in bwe[
        "per_repeat"
    ]:  # 4 differing calls per repeat: below 10, so no rates
        assert (part["b"], part["w"], part["e"], part["u"], part["differing"]) == (
            1,
            1,
            1,
            1,
            4,
        )
        assert part["rates"] is None


def test_per_repeat_rates_appear_only_with_ten_differing_calls_and_empty_is_null(
    tmp_path,
):
    picks = {
        ("v0-t1b", n, 1): "o1" for n in range(1, 13)
    }  # repeat 1: 12 differing, unknown
    picks.update(
        {("v0-t1b", n, r): "o3" for n in range(1, 13) for r in (2, 3)}
    )  # agree
    root = syn.make_study(tmp_path / "s", n_cases=12, arms=("v0-t1b",), picks=picks)
    per = arm_of(run_score(root), "v0-t1b")["bwe"]["per_repeat"]
    assert per[0]["differing"] == 12 and per[0]["rates"]["u"]["value"] == 1.0
    lo, hi = stats.wilson(12, 12)
    assert (per[0]["rates"]["u"]["lo"], per[0]["rates"]["u"]["hi"]) == (r6(lo), r6(hi))
    assert per[1]["differing"] == 0 and per[1]["rates"] is None  # null, not zero


def test_agreement_per_repeat_with_wilson_intervals(arm_study):
    agreement = arm_of(run_score(arm_study), "v0-t1b")["agreement"]
    expected = [
        (2, 6),
        (1, 6),
        (1, 6),
    ]  # c01 and c06 agree in repeat 1; c01 alone after
    for part, (k, n) in zip(agreement["per_repeat"], expected, strict=True):
        lo, hi = stats.wilson(k, n)
        assert (part["k"], part["n"], part["lo"], part["hi"]) == (k, n, r6(lo), r6(hi))
    assert agreement["mean"] == pytest.approx((2 / 6 + 1 / 6 + 1 / 6) / 3, abs=1e-6)


def test_cost_per_case_sums_every_unit_of_a_panel_call(tmp_path):
    opts = {
        ("v0-t1b", 1, r): {"units": ("seat-1", "seat-2", "chair")} for r in (1, 2, 3)
    }
    root = syn.make_study(
        tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={}, cell_options=opts
    )
    arm = arm_of(run_score(root), "v0-t1b")
    assert (
        arm["tokens_per_case"] == 360.0 and arm["seconds_per_case"] == 6.0
    )  # 3 units x (120, 2.0)


@pytest.mark.parametrize(
    "over", [{"proof": "transcript"}, {"status": "substituted"}, {"status": "unknown"}]
)
def test_a_call_without_gateway_proof_is_not_valid_and_not_scored(tmp_path, over):
    opts = {("v0-t1b", 1, r): over for r in (1, 2, 3)}
    root = syn.make_study(
        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, cell_options=opts
    )
    arm = arm_of(run_score(root), "v0-t1b")
    assert (arm["valid_cases"], arm["invalid"]["cases"]) == (1, 1)
    private = json.loads((root / "scores" / "scores-private.json").read_text())
    reasons = {r["invalid_reason"] for r in private["rows"] if r["case_id"] == "c01"}
    assert len(reasons) == 1 and "gateway proof" in reasons.pop()


# ---------------------------------------------------------------- stability (N1, N2, GAP-3, M2)


def test_all_agree_share_uses_valid_cases_and_valid_repeats_only(tmp_path):
    arm = "v0-t1b"
    invalid = {"state": "complete-invalid"}
    picks = {
        (arm, 2, 2): "o2",  # c02 disagrees with itself
        (
            arm,
            5,
            3,
        ): "o2",  # c05: the third repeat is INVALID, so its different pick is ignored
    }
    opts = {
        (arm, 3, 2): {**invalid, "outcome": "timeout"},
        (arm, 3, 3): invalid,  # c03: one valid repeat only, so the case is left out
        (arm, 4, 3): invalid,  # c04: two valid repeats that agree
        (arm, 5, 3): invalid,
        (arm, 6, 2): {"failed": True},  # c06: a failed row never agrees
    }
    root = syn.make_study(
        tmp_path / "s", n_cases=6, arms=(arm,), picks=picks, cell_options=opts
    )
    scores = run_score(root)
    got = arm_of(scores, arm)
    assert got["valid_cases"] == 5 and got["invalid"]["cases"] == 1  # c03 only
    assert got["stability"]["all_agree_share"] == pytest.approx(
        3 / 5, abs=1e-6
    )  # c01, c04, c05
    assert got["stability"]["all_agree_cases"] == 3
    assert scores["n"] == 6
    assert got["invalid"]["calls"] == 4 and got["invalid"]["timeouts"] == 1
    assert got["invalid"]["substitution_rate"] == pytest.approx(4 / 18, abs=1e-6)


def test_all_agree_share_is_present_and_correct_per_arm(tmp_path):
    picks = {("v0-t1b", n, r): "o1" for n in (1, 2) for r in (1, 2, 3)}
    picks[("v0-t1b", 2, 3)] = "o2"  # baseline: c01 agrees, c02 does not
    picks.update({(Y, n, r): "o1" for n in (1, 2) for r in (1, 2, 3)})  # Y: both agree
    root = syn.make_study(tmp_path / "s", n_cases=2, picks=picks)
    scores = run_score(root)
    assert arm_of(scores, "v0-t1b")["stability"]["all_agree_share"] == 0.5
    assert arm_of(scores, Y)["stability"]["all_agree_share"] == 1.0
    assert "repeat_range" in arm_of(scores, Y)["stability"]


def test_an_arm_with_no_valid_case_has_null_scores(tmp_path):
    opts = {("v0-t1b", 1, r): {"state": "complete-invalid"} for r in (1, 2, 3)}
    root = syn.make_study(
        tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={}, cell_options=opts
    )
    arm = arm_of(run_score(root), "v0-t1b")
    assert (
        arm["valid_cases"] == 0
        and arm["q"]["value"] is None
        and arm["q"]["boot_lo"] is None
    )
    assert arm["stability"]["all_agree_share"] is None


# ---------------------------------------------------------------- the decision ladder


LADDER = [
    (["y"] * 8 + ["x"] + ["same"], "BETTER", 8, 1),
    (["y"] * 7 + ["x"] + ["same"] * 2, "NOT SHOWN WORSE", 7, 1),
    (["y"] + ["x"] * 7 + ["same"] * 2, "LEANS WORSE", 1, 7),
    (["x"] * 8 + ["same"] * 2, "WORSE", 0, 8),
    (["y"] * 3 + ["x"] + ["same"] * 6, "UNINFORMATIVE", 3, 1),  # k+ + k- below 6
]


@pytest.mark.parametrize(("kinds", "outcome", "k_plus", "k_minus"), LADDER)
def test_the_ladder_outcomes_and_their_comparable_status(
    tmp_path, kinds, outcome, k_plus, k_minus
):
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["k_plus"], comp["k_minus"]) == (k_plus, k_minus)
    assert comp["outcome"] == outcome
    assert (
        comp["comparable"] == 10 and comp["non_comparable"] == []
    )  # COMPARABLE: nothing left out
    assert comp["p_sign"] == pytest.approx(stats.sign_test(k_plus, k_minus), abs=1e-6)
    assert (
        comp["same_pick_ties"] == 3 * kinds.count("same")
        and comp["judged_equal_ties"] == 0
    )
    total = k_plus + k_minus
    cp = stats.clopper_pearson(k_plus, total)
    assert (comp["cp_lo"], comp["cp_hi"]) == (r6(cp[0]), r6(cp[1]))
    want_split = stats.min_split(total)
    assert comp["min_split"] == (None if want_split is None else list(want_split))
    assert comp["role"] == "primary" and comp["no_verdict_reasons"] == []


def test_the_outcome_lines_carry_the_interval_the_minimum_split_and_the_equivalence_note(
    tmp_path,
):
    comp = comp_of(run_score(kinds_study(tmp_path / "s", ["y"] * 8 + ["x"] + ["same"])))
    lines = comp["lines"]
    assert lines[0].startswith("95 percent Clopper-Pearson interval for k+/(k+ + k-): ")
    assert lines[1].startswith(
        "Smallest split that would reach p < 0.05 at k+ + k- = 9: "
    )
    assert (
        lines[2] == "BETTER. Not an equivalence result; offloading is the owner's call."
    )
    assert lines[3] == "This outcome covers models served as requested"
    assert comp["outcome_text"] == lines[2]


def test_a_sparse_comparison_prints_the_null_interval_and_no_split(tmp_path):
    comp = comp_of(run_score(kinds_study(tmp_path / "s", ["same"] * 10)))
    assert (comp["k_plus"], comp["k_minus"], comp["cp_lo"], comp["min_split"]) == (
        0,
        0,
        None,
        None,
    )
    assert comp["p_sign"] == 1.0 and comp["outcome"] == "UNINFORMATIVE"
    assert "not defined" in comp["lines"][0] and ": none" in comp["lines"][1]


def test_uninformative_when_the_combined_equal_share_exceeds_a_half(tmp_path):
    kinds = (
        ["y"] * 3 + ["x"] * 3 + ["eq"] * 8
    )  # k+ + k- = 6, so only the equal share can flatten it
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["k_plus"], comp["k_minus"]) == (3, 3) and comp[
        "judged_equal_ties"
    ] == 24
    assert comp["equal_share"] == pytest.approx(8 / 14, abs=1e-6)
    assert comp["outcome"] == "UNINFORMATIVE"


def test_an_equal_share_of_a_half_or_less_does_not_flatten_the_outcome(tmp_path):
    kinds = ["y"] * 3 + ["x"] * 3 + ["eq"] * 5 + ["same"] * 3
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert comp["equal_share"] == pytest.approx(5 / 11, abs=1e-6)
    assert comp["outcome"] == "NOT SHOWN WORSE"


def test_no_verdict_when_comparable_cases_fall_below_ceil_nine_tenths_of_n_with_worst_case(
    tmp_path,
):
    kinds = ["y"] * 6 + [
        "x",
        "same",
        "y",
        "y",
    ]  # cases 9 and 10 keep one valid repeat of Y
    opts = {(Y, n, r): {"state": "complete-invalid"} for n in (9, 10) for r in (2, 3)}
    scores = run_score(kinds_study(tmp_path / "s", kinds, cell_options=opts))
    comp = comp_of(scores)
    assert (
        comp["k_plus"],
        comp["k_minus"],
        comp["comparable"],
        comp["comparable_needed"],
    ) == (6, 1, 8, 9)
    assert comp["outcome"] == "NO VERDICT"
    assert [c["case_id"] for c in comp["non_comparable"]] == ["c09", "c10"]
    assert "1 resolved pair(s) among 1 repeat(s)" in comp["non_comparable"][0]["reason"]
    assert comp["no_verdict_reasons"] == ["8 comparable cases, fewer than 9"]
    # worst case: both left-out cases counted once as k-, once as k+
    assert comp["worst_case"]["as_k_minus"] == {
        "k_plus": 6,
        "k_minus": 3,
        "p_sign": r6(stats.sign_test(6, 3)),
        "outcome": "NOT SHOWN WORSE",
    }
    assert comp["worst_case"]["as_k_plus"] == {
        "k_plus": 8,
        "k_minus": 1,
        "p_sign": r6(stats.sign_test(8, 1)),
        "outcome": "BETTER",
    }
    assert arm_of(scores, Y)["invalid"]["cases"] == 2  # reported beside comparability


def test_exactly_ceil_nine_tenths_of_n_comparable_cases_still_gives_a_verdict(tmp_path):
    kinds = ["y"] * 9 + ["same"]
    opts = {(Y, 9, r): {"state": "complete-invalid"} for r in (2, 3)}
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds, cell_options=opts)))
    assert comp["comparable"] == 9 and comp["outcome"] == "BETTER"


def test_no_verdict_when_more_than_ten_percent_of_required_pairs_are_unresolved(
    tmp_path,
):
    kinds = ["y"] * 7 + [
        "mixed"
    ] * 3  # 7 + 3 x 2 = 13 distinct pairs, 3 of them unjudged
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["required_pairs"], comp["unresolved_pairs"], comp["comparable"]) == (
        13,
        3,
        10,
    )
    assert comp["unresolved_share"] == pytest.approx(3 / 13, abs=1e-6)
    assert comp["outcome"] == "NO VERDICT"
    assert comp["no_verdict_reasons"] == ["3 of 13 required pairs unresolved"]


def test_exactly_ten_percent_unresolved_still_gives_a_verdict(tmp_path):
    kinds = ["y"] * 8 + ["mixed", "same"]  # 8 + 2 = 10 distinct pairs, 1 unresolved
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["required_pairs"], comp["unresolved_pairs"]) == (10, 1)
    assert comp["outcome"] == "BETTER" and (comp["k_plus"], comp["k_minus"]) == (9, 0)


def test_an_unjudged_pair_is_unresolved_never_a_judged_tie(tmp_path):
    comp = comp_of(
        run_score(kinds_study(tmp_path / "s", ["y"] * 8 + ["unjudged", "same"]))
    )
    assert comp["unresolved_pairs"] == 1 and comp["judged_equal_ties"] == 0
    assert [c["case_id"] for c in comp["non_comparable"]] == [
        "c09"
    ]  # no resolved pair in that case


@pytest.mark.parametrize("gate", ["calibration_passed", "isolation_ok"])
def test_no_verdict_when_calibration_or_isolation_failed(tmp_path, gate):
    scores = run_score(
        kinds_study(tmp_path / "s", ["y"] * 8 + ["x"] + ["same"]), **{gate: False}
    )
    comp = comp_of(scores)
    assert comp["outcome"] == "NO VERDICT" and len(comp["no_verdict_reasons"]) == 1
    assert scores["gates"][gate] is False


def test_both_rows_failed_scores_zero_and_is_resolved(tmp_path):
    kinds = ["y"] * 8 + ["x", "bothfailed"]
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["k_plus"], comp["k_minus"]) == (8, 1)
    assert (
        comp["both_failed_ties"] == 3
        and comp["comparable"] == 10
        and comp["unresolved_pairs"] == 0
    )
    assert comp["same_pick_ties"] == 0 and comp["judged_equal_ties"] == 0


def test_a_failed_row_loses_to_a_decision_in_the_direct_comparison(tmp_path):
    kinds = (
        ["xfailed"] * 7 + ["yfailed"] + ["same"] * 2
    )  # X failed: Y wins; Y failed: X wins
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    assert (comp["k_plus"], comp["k_minus"]) == (7, 1)
    assert comp["mean_direct"]["value"] == pytest.approx((7 - 1) / 10, abs=1e-6)


def test_direct_pair_kinds_and_scores():
    cache = {("c01", "o1-vs-o2"): {"verdict": "o2"}}
    ok = lambda o: {"failed": False, "pick": {"pick_option_id": o, "pick_text": ""}}  # noqa: E731
    bad = {"failed": True, "pick": None}
    assert score._direct_pair(PUBLIC, ok("o2"), ok("o1"), cache)["score"] == 1
    assert score._direct_pair(PUBLIC, ok("o1"), ok("o2"), cache)["score"] == -1
    assert score._direct_pair(PUBLIC, ok("o1"), ok("o1"), cache)["kind"] == "same-pick"
    assert score._direct_pair(PUBLIC, ok("o1"), ok("o3"), cache) == {
        "kind": "unresolved",
        "score": None,
        "key": "o1-vs-o3",
        "verdict": None,
    }
    assert score._direct_pair(PUBLIC, bad, bad, cache)["score"] == 0
    assert score._direct_pair(PUBLIC, bad, ok("o1"), cache)["score"] == -1
    assert score._direct_pair(PUBLIC, ok("o1"), bad, cache)["score"] == 1


def test_mean_direct_has_its_own_bootstrap_interval(tmp_path):
    kinds = ["y"] * 8 + ["x"] + ["same"]
    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
    scores = [1.0] * 8 + [-1.0, 0.0]
    want = stats.bootstrap(scores, lambda v: sum(v) / len(v), 917, 200)
    assert comp["mean_direct"] == {
        "value": 0.7,
        "boot_lo": r6(want[0]),
        "boot_hi": r6(want[1]),
    }


# ---------------------------------------------------------------- pre-registered roles (FR-A-079)


def test_pre_registered_comparison_roles_and_the_reference_arm(tmp_path):
    arms = ("v0-t1b", "v0-t3", "panel-wonsol", "panel-small3", "panel-small2")
    root = syn.make_study(tmp_path / "s", n_cases=10, arms=arms, picks={})
    scores = run_score(
        root,
        extra_comparisons=[
            ("panel-wonsol", "v0-t1b"),
            ("panel-small3", "panel-small2"),
        ],
    )
    got = [(c["y"], c["x"], c["role"], c["reading"]) for c in scores["comparisons"]]
    assert got == [
        ("panel-small3", "v0-t1b", "primary", None),
        ("panel-small2", "v0-t1b", "secondary", None),
        ("panel-small3", "v0-t3", "secondary", None),
        ("panel-small2", "v0-t3", "secondary", None),
        ("v0-t3", "v0-t1b", "secondary", "panel-vs-model"),
        ("panel-wonsol", "v0-t1b", "exploratory", None),
        ("panel-small3", "panel-small2", "exploratory", None),
    ]
    assert comp_of(scores, "panel-wonsol", "v0-t1b")["outcome"] == "REFERENCE ONLY"
    assert (
        comp_of(scores, "panel-small3", "panel-small2")["outcome"] != "REFERENCE ONLY"
    )


def test_a_comparison_is_skipped_when_an_arm_is_absent(tmp_path):
    root = syn.make_study(tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={})
    assert run_score(root)["comparisons"] == []


# ---------------------------------------------------------------- the scores files


def test_scores_json_has_the_fr_a_078_fields_and_no_text(arm_study):
    scores = run_score(arm_study)
    assert (
        scores["schema"] == "decide-eval-scores/2"
        and scores["freeze_root"] == syn.FREEZE_ROOT
    )
    assert (scores["study_id"], scores["scored_at"], scores["n"], scores["E"]) == (
        "synthetic-s1",
        NOW,
        6,
        6,
    )
    arm = arm_of(scores, "v0-t1b")
    assert {
        "arm_id",
        "valid_cases",
        "q",
        "agreement",
        "bwe",
        "failed",
        "invalid",
        "stability",
        "tokens_per_case",
        "seconds_per_case",
    } <= set(arm)
    assert {"value", "boot_lo", "boot_hi", "unknown_lo", "unknown_hi"} <= set(arm["q"])
    assert {"cases", "calls", "substitution_rate", "timeouts"} == set(arm["invalid"])
    assert {"all_agree_share", "repeat_range"} <= set(arm["stability"])
    assert {"J1", "J2", "split_rate", "combined_equal_share"} <= set(scores["judges"])
    text = (arm_study / "scores" / "scores.json").read_text()
    for planted in (
        "Synthetic rationale",
        "Synthetic reason",
        "Synthetic invented owner words",
        "Synthetic fact",
    ):
        assert planted not in text
    assert json.loads(text) == scores


def test_judges_block_reports_flips_equal_shares_and_splits(tmp_path):
    verdicts = {
        (1, "o1-vs-o3"): {
            "J1": ("o1", "o3"),
            "J2": ("o1", "o1"),
        },  # J1 flips direction: equal, order sensitive
        (2, "o1-vs-o3"): {
            "J1": ("o1", "o1"),
            "J2": ("o3", "o3"),
        },  # judges split: equal
        (3, "o1-vs-o3"): syn.agree("o1"),
        (4, "o1-vs-o3"): syn.agree("insufficient_evidence"),
    }
    picks = {("v0-t1b", n, r): "o1" for n in range(1, 5) for r in (1, 2, 3)}
    root = syn.make_study(
        tmp_path / "s", n_cases=4, arms=("v0-t1b",), picks=picks, verdicts=verdicts
    )
    judges = run_score(root)["judges"]
    assert judges["J1"] == {
        "flip_rate": pytest.approx(1 / 3, abs=1e-6),
        "equal_share": 0.25,
    }
    assert judges["J2"] == {"flip_rate": 0.0, "equal_share": 0.0}
    assert judges["split_rate"] == 0.5  # cases 1 and 2
    assert judges["combined_equal_share"] == 0.5  # the same two cases


def test_the_private_scores_file_holds_what_the_report_needs(tmp_path):
    arm = "v0-t1b"
    picks = {(arm, 1, r): "o1" for r in (1, 2, 3)}  # c01: recommended o1, owner o1
    picks.update(
        {(arm, 2, r): "o2" for r in (1, 2, 3)}
    )  # c02: recommended o2, owner o3, later reversed
    picks.update({(arm, 3, r): "o3" for r in (1, 2, 3)})  # c03: no recommendation
    root = syn.make_study(
        tmp_path / "s",
        n_cases=3,
        arms=(arm,),
        picks=picks,
        human={1: "o1", 2: "o3", 3: "o3"},
        recommended={1: "o1", 2: "o2"},
        reversed_cases=(2,),
        verdicts={(2, "o2-vs-o3"): syn.agree("o3")},
    )
    run_score(root)
    private = json.loads((root / "scores" / "scores-private.json").read_text())
    assert (
        private["schema"] == "decide-eval-scores-private/1"
        and private["freeze_root"] == syn.FREEZE_ROOT
    )
    assert private["cases"]["c02"] == {
        "human_option_id": "o3",
        "agent_recommended_option_id": "o2",
        "had_recommendation": True,
        "later_reversed": True,
    }
    row = next(r for r in private["rows"] if (r["case_id"], r["repeat"]) == ("c01", 1))
    assert (
        row["rationale"] == "Synthetic rationale v0-t1b c01 r1."
        and row["outcome"] == "agree"
    )
    later = private["later_reversed"][arm]
    assert (later["cases"], later["calls"], later["worse"], later["q"]) == (
        ["c02"],
        3,
        3,
        0.0,
    )
    rec = private["recommendation"]
    assert (rec["cases_with_recommendation"], rec["owner_followed"]) == (2, 1)
    assert (
        rec["arms"][arm]["k"] == 6 and rec["arms"][arm]["n"] == 6
    )  # the arm matched both recommendations
    (pair,) = private["verdicts"]
    assert (
        pair["pair_key"] == "o2-vs-o3"
        and pair["detail"]["J1"][0]["reason"] == "Synthetic reason J1 1."
    )


def test_a_pilot_study_writes_the_pilot_files(tmp_path):
    root = syn.make_study(
        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, pilot=True
    )
    scores = run_score(root)
    assert scores["pilot"] is True
    names = sorted(p.name for p in (root / "scores").iterdir())
    assert names == ["pilot-scores-private.json", "pilot-scores.json"]


def test_public_dir_receives_scores_json_while_the_private_file_stays_in_the_study(
    tmp_path,
):
    root = syn.make_study(tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={})
    committed = tmp_path / "committed"
    run_score(root, public_dir=committed)
    assert (committed / "scores" / "scores.json").is_file()
    assert (root / "scores" / "scores-private.json").is_file()
    assert not (root / "scores" / "scores.json").exists()


def test_same_inputs_give_byte_identical_scores_apart_from_scored_at(tmp_path):
    texts = []
    for name, now in (("a", "2026-02-02T00:00:00Z"), ("b", "2027-03-04T05:06:07Z")):
        root = kinds_study(tmp_path / name, ["y"] * 7 + ["x"] + ["mixed"] + ["same"])
        run_score(root, now=now)
        public = (root / "scores" / "scores.json").read_bytes().decode()
        private = (root / "scores" / "scores-private.json").read_bytes().decode()
        texts.append(
            (public.replace(now, "T"), private.replace(now, "T"), now in public)
        )
    assert texts[0] == texts[1] and texts[0][2]


def test_the_analysis_plan_file_is_read_when_no_plan_is_passed(tmp_path):
    root = syn.make_study(
        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, plan_file=True
    )
    assert run_score(root, plan=None)["n"] == 2


def test_load_plan_reads_key_value_lines_and_keeps_defaults(tmp_path):
    path = tmp_path / "analysis-plan.md"
    path.write_text(
        "# Plan\n- `bootstrap_seed`: 4242\n* comparable_fraction = 0.8\nunresolved_max: 0.05\n"
        "wide_margin_bad_ratio: 0.75\n",
        encoding="utf-8",
    )
    plan = score.load_plan(path)
    assert (
        plan["bootstrap_seed"],
        plan["comparable_fraction"],
        plan["unresolved_max"],
    ) == (4242, 0.8, 0.05)
    assert plan["bootstrap_n"] == 10000 and plan["equal_share_max"] == 0.5
    assert (
        "wide_margin_bad_ratio" not in plan
    )  # frozen with the scorers, read by the later Opus study


def test_a_plan_without_a_seed_is_refused(tmp_path, capsys):
    root = syn.make_study(tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={})
    with pytest.raises(SystemExit) as err:
        run_score(root, plan={"bootstrap_n": 10})
    assert err.value.code == 1 and "E-NO-PLAN" in capsys.readouterr().err


# ---------------------------------------------------------------- outcome texts and imports


def generated_texts(tmp_path) -> list[str]:
    texts = [score.NOT_EQUIVALENCE_LINE, score.COVERAGE_LINE, *score.OUTCOMES]
    texts += [score.outcome_text(o) for o in score.OUTCOMES]
    for i, (kinds, *_rest) in enumerate(LADDER):
        scores = run_score(kinds_study(tmp_path / f"l{i}", kinds))
        texts += [line for c in scores["comparisons"] for line in c["lines"]]
        texts += [c["outcome"] for c in scores["comparisons"]]
    texts += [json.dumps(scores)]
    return texts


def test_the_word_equivalent_never_appears_in_any_generated_outcome_text(tmp_path):
    for text in generated_texts(tmp_path):
        assert "equivalent" not in text.lower(), text
    assert score.outcome_text("BETTER").endswith(
        "Not an equivalence result; offloading is the owner's call."
    )
    for outcome in score.OUTCOMES:
        assert score.outcome_text(outcome).count("equivalence") == 1
    with pytest.raises(ValueError):
        score.outcome_text("EQUIVALENT")


def test_the_score_module_source_never_spells_the_word_equivalent():
    source = Path(score.__file__).read_text(encoding="utf-8")
    assert "equivalent" not in source.lower()


def test_every_outcome_the_ladder_can_produce_is_a_known_outcome():
    for k_plus in range(0, 12):
        for k_minus in range(0, 12):
            assert score.ladder(k_plus, k_minus) in (
                "BETTER",
                "WORSE",
                "NOT SHOWN WORSE",
                "LEANS WORSE",
            )
    assert set(score.OUTCOMES) >= {
        "BETTER",
        "WORSE",
        "NOT SHOWN WORSE",
        "LEANS WORSE",
        "NO VERDICT",
        "UNINFORMATIVE",
    }


EVAL_DIR = Path(score.__file__).resolve().parent
PKG = "superclaude.cli.review.decide.eval"
SIBLINGS = {
    f"{PKG}.{name}" for name in ("calls", "cases", "judge", "leak", "stats", "score")
}
LIVE = {f"{PKG}.{name}" for name in ("runner", "evidence", "proxy", "case_audit")}


@pytest.mark.parametrize("module", ["calls", "score"])
def test_the_modules_import_only_the_standard_library_and_each_other(module):
    tree = ast.parse((EVAL_DIR / f"{module}.py").read_text(encoding="utf-8"))
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "no relative imports"
            base = node.module or ""
            names.update(
                [base] if base != PKG else [f"{PKG}.{a.name}" for a in node.names]
            )
    outside = {
        n
        for n in names
        if n.split(".")[0] not in sys.stdlib_module_names and n not in SIBLINGS
    }
    assert not outside, outside
    assert not names & (LIVE | {"subprocess", "superclaude.cli.pipeline.process"})
    assert "os.system" not in (EVAL_DIR / f"{module}.py").read_text(encoding="utf-8")
