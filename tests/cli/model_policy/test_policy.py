"""Rules of issue 1704. All model names, scores and tiers here are synthetic unless read
from the packaged tier page."""

from __future__ import annotations

import itertools
from pathlib import Path

import pytest

from superclaude.cli.model_policy import lookup, policy
from superclaude.cli.review.decide.eval.evidence import GW_PREFIX


def test_versions_and_families():
    old, new = policy.split_id("example-astra-6.3"), policy.split_id("example-astra-7")
    assert old.family == new.family and new.version > old.version
    assert policy.split_id("x-sol-6.1").family != policy.split_id("x-terra-6.1").family
    assert (
        policy.split_id("x-4-6").version == policy.split_id("x-4.6").version == (4, 6)
    )
    qwen = policy.split_id("qwen4-max")
    assert (qwen.family, qwen.version) == ("qwen-max", (4,))


@pytest.mark.parametrize(
    "model_id",
    [
        "example-opus-6-preview",
        "example-opus-20270101",
        "example-opus-6-05-06",  # month and day
        "example-opus-05-06",
        "example-opus-6.05.06",
        "example-opus-6-12-25",
        "example-opus-latest",
        "opus-example-6",  # reordered words
        "example-6-opus",  # version moved
        "Example-opus-6",  # other case
        "example_opus_6",  # other separator
        "example-opus6",  # version joined to the word
        "example_opus",  # the same without a version
        "Example-opus",
        "opus-example",
        "exampleopus",  # words joined
        "exampleopus-6",
        "example6opus",
    ],
)
def test_unclear_lineage(model_id):
    assert policy.is_unclear_lineage(model_id, ["example-opus-5.6"])


def test_unclear_against_a_placed_name_without_version():
    assert policy.is_unclear_lineage("example_opus_6", ["example-opus"])


@pytest.mark.parametrize(
    ("model_id", "placed"),
    [
        ("example-opus-6", "example-opus-5.6"),
        # Ordinary version spellings stay valid next to the date rule.
        ("example-opus-5-6", "example-opus-5.6"),
        ("example-opus-6.3", "example-opus-5.6"),
        ("example-opus-7", "example-opus-5.6"),
        ("example-opus-6.10", "example-opus-5.6"),
        ("example-opus-10.1", "example-opus-5.6"),
        ("example-nova-1", "example-opus-5.6"),
        ("qwen5-max", "qwen4-max"),
        ("qwen-max", "qwen4-max"),
        ("example-opus", "example-opus-5.6"),
        ("example-opus-6", "example-opus"),
        ("x-8b-2", "x-70b-1"),
    ],
)
def test_clear_lineage_and_new_family(model_id, placed):
    assert not policy.is_unclear_lineage(model_id, [placed])


def test_ineligible_names():
    for name in ("m-1-contributor", "m-1[1m]", GW_PREFIX + "m-1"):
        assert not policy.is_eligible(name)
    assert policy.is_eligible("m-1")


TIER_PAGE = (
    Path(__file__).resolve().parents[3]
    / "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"
)

SYNTHETIC_PAGE = """
## 1. Tiers at a glance

| Tier | Role | Models in failover order (gateway id) | Intelligence | Price | Tier window | profile |
|---|---|---|---|---|---|---|
| **Tier 1a** | r | Opus (`example-opus-5.6`), Sonnet (`example-sonnet-5.6`) | 1 | 2 | 850K | none |

## 2. Full scoreboard

### 2a. Scoreboard, Intelligence Index v5.1

| Model | Provider | Status | Intelligence (v5.1) | HLE | TB | In | Cached | Out | Task | Gateway |
|---|---|---|---|---|---|---|---|---|---|---|
| Opus | p | **Tier 1a** | 65 | 1 | 1 | 1 | 1 | 1 | 1 | yes |
| Old | p | Removed (replaced) | 40 (v4.0) | 1 | 1 | 1 | 1 | 1 | 1 | yes |
| Spare | p | Candidate (not placed) | 40 (v5.0.2) | 1 | 1 | 1 | 1 | 1 | 1 | yes |

## 4. Removed and excluded models

| Model | Decision | Why |
|---|---|---|
| Old (`example-old-1`) | Removed | replaced by `example-opus-5.6` |
"""


def test_real_tier_page():
    page = policy.read_tiers(TIER_PAGE.read_text(encoding="utf-8"))
    assert {name: (tier.window, tier.ids) for name, tier in page.tiers.items()} == {
        "tier0": (850000, ("gpt-6.3-astra", "claude-fable-5-1")),
        "tier1a": (850000, ("claude-opus-5-6", "claude-sonnet-5-6")),
        "tier1b": (
            850000,
            ("claude-sonnet-5-6", "gpt-6.1-sol", "muse-wonder-full-1.0"),
        ),
        "tier2": (
            500000,
            (
                "gpt-6.1-sol",
                "glm-5.4",
                "grok-4.7",
                "qwen4-max",
                "muse-wonder-1.0",
                "muse-spark-1.3",
            ),
        ),
        "tier2b": (
            900000,
            ("gpt-6.1-terra", "glm-5.4", "qwen4-max", "muse-wonder-1.0"),
        ),
        "tier3": (900000, ("glm-5.4", "qwen4-max")),
        "tier4": (
            500000,
            ("gpt-6-luna", "muse-ember-1.1", "claude-haiku-5-5", "grok-4.7"),
        ),
    }
    assert list(page.tiers) == [
        "tier0",
        "tier1a",
        "tier1b",
        "tier2",
        "tier2b",
        "tier3",
        "tier4",
    ]
    assert page.retired == {
        "glm-5.3",
        "Qwen3.8-max",
        "gpt-6-astra",
        "claude-opus-5-5",
        "claude-sonnet-5-5",
    }
    # Today's table is mixed; a full refresh to one edition must update this line.
    assert page.editions == {"v5.0.2", "v5.1"}
    for model_id in page.placed:
        assert policy.split_id(model_id).family


def test_removed_rows_keep_their_old_edition_and_current_rows_count():
    page = policy.read_tiers(SYNTHETIC_PAGE)
    assert page.editions == {"v5.1", "v5.0.2"}
    assert page.retired == {"example-old-1"}


@pytest.mark.parametrize("missing", ["## 1.", "### 2a.", "## 4."])
def test_missing_table_is_an_error(missing):
    with pytest.raises(policy.TierPageError):
        policy.read_tiers(SYNTHETIC_PAGE.replace(missing, "## x."))


def entry(effort="max", window=1000000, price=(2.0, 0.1, 10.0), **scores):
    values = dict.fromkeys(policy.BENCHMARKS, "n/a")
    values.update(scores)
    prices = dict(zip(("input", "cached_input", "output"), price, strict=True))
    return lookup.Entry(effort, values, prices, window)


def model_page(*entries, edition="v5.1"):
    default = entries[0]
    return lookup.ModelPage(
        edition,
        "synthetic",
        "2027-01-05",
        default,
        {e.effort: e for e in entries},
    )


def scored(intelligence, edition="v5.1", **changes):
    return model_page(
        entry(intelligence_index=intelligence, **changes), edition=edition
    )


def tier_page(editions=("v5.1",), **tiers):
    tiers = tiers or {
        "tier1a": policy.Tier(850000, ("ex-opus-5.5", "ex-sonnet-5.5")),
        "tier1b": policy.Tier(500000, ("ex-sonnet-5.5", "ex-terra-6")),
    }
    return policy.TierPage(tiers, frozenset({"ex-opus-4"}), frozenset(editions))


def base_pages(**changes):
    pages = {
        "ex-opus-5.5": scored(55),
        "ex-sonnet-5.5": scored(50),
        "ex-terra-6": scored(49),
        "ex-opus-5.6": scored(65, price=(5.0, 0.25, 25.0)),
        "ex-sonnet-5.6": scored(59),
    }
    pages.update(changes)
    return pages


def answered(model_id, outcome="answered", attempt=1):
    return {
        "requested_id": model_id,
        "served_id": model_id if outcome == "answered" else None,
        "matches_candidate": outcome == "answered",
        "outcome": outcome,
        "attempt": attempt,
    }


def run(ids, pages=None, page=None, outcomes=None):
    pages = base_pages() if pages is None else pages
    outcomes = outcomes or {}
    availability = {i: answered(i, *outcomes.get(i, ())) for i in ids}
    records = policy.decide(
        ids, page or tier_page(), availability, pages.get, lambda _: "high"
    )
    return {r["upstream_id"]: r for r in records}


def verdict(record):
    return record["action"], record["reason"]


def test_row_1_ineligible_placed_and_retired_names_are_ignored_without_a_request():
    records = run(["ex-opus-5.5", "ex-opus-4", "ex-x-1-contributor"], pages={})
    for record in records.values():
        assert verdict(record) == ("ignore", "not_eligible")
        assert record["availability"] is None


@pytest.mark.parametrize(
    ("outcome", "attempt", "expected"),
    [
        ("timeout", 1, ("retry", "availability")),
        ("server_error", 3, ("held", "availability")),
        ("refused", 1, ("held", "availability")),
        ("substituted", 1, ("held", "availability")),
    ],
)
def test_rows_2_and_3_availability(outcome, attempt, expected):
    record = run(["ex-opus-5.6"], outcomes={"ex-opus-5.6": (outcome, attempt)})
    assert verdict(record["ex-opus-5.6"]) == expected


def test_row_4_unclear_or_older_names_are_held():
    records = run(["ex-opus-6-preview", "ex-opus-5.4"])
    for record in records.values():
        assert verdict(record) == ("held", "unclear_lineage")


@pytest.mark.parametrize("unreadable", ["ex-opus-5.6", "ex-opus-5.5"])
def test_row_5_unreadable_candidate_or_predecessor_page(unreadable):
    record = run(["ex-opus-5.6"], base_pages(**{unreadable: None}))["ex-opus-5.6"]
    assert verdict(record) == ("held", "lookup_failed")
    assert unreadable in record["open_questions"][0]


def test_row_6_mixed_table_or_member_page_editions():
    mixed = run(["ex-opus-5.6"], page=tier_page(editions=("v5.0.2", "v5.1")))
    assert verdict(mixed["ex-opus-5.6"]) == ("held", "edition_changed")
    member = base_pages(**{"ex-sonnet-5.5": scored(50, edition="v5.0.2")})
    other = run(["ex-opus-5.6"], member)["ex-opus-5.6"]
    assert verdict(other) == ("held", "edition_changed")


def test_rows_7_and_8_regressions():
    lower = run(["ex-opus-5.6"], base_pages(**{"ex-opus-5.6": scored(54)}))
    assert verdict(lower["ex-opus-5.6"]) == ("held", "regression_score")
    small = base_pages(**{"ex-opus-5.6": scored(65, window=200000)})
    assert verdict(run(["ex-opus-5.6"], small)["ex-opus-5.6"]) == (
        "held",
        "regression_window",
    )


def test_row_9_paired_replacement_with_final_order_windows_and_one_group():
    records = run(["ex-opus-5.6", "ex-sonnet-5.6"])
    opus, sonnet = records["ex-opus-5.6"], records["ex-sonnet-5.6"]
    assert verdict(opus) == verdict(sonnet) == ("replace", "higher_version")
    assert (
        opus["group"]
        == sonnet["group"]
        == [
            "gateway-model:ex-opus-5.6",
            "gateway-model:ex-sonnet-5.6",
        ]
    )
    assert opus["predecessor"] == "ex-opus-5.5"
    assert opus["placements"] == [
        {
            "tier": "tier1a",
            "index": 0,
            "before": ["ex-opus-5.5", "ex-sonnet-5.5"],
            "after": ["ex-opus-5.6", "ex-sonnet-5.6"],
            "tier_window": 850000,
            "slot_window": "preserve",
        }
    ]
    assert [(p["tier"], p["index"]) for p in sonnet["placements"]] == [
        ("tier1a", 1),
        ("tier1b", 0),
    ]
    assert opus["settings"] == {
        "source": "inherit_predecessor",
        "tier_window": 850000,
        "effort": "high",
    }
    assert sonnet["settings"]["tier_window"] is None
    assert opus["evidence"]["price_increase"] is True
    assert sonnet["evidence"]["price_increase"] is False


def test_unpublished_values_and_different_efforts_do_not_hold_an_upgrade():
    pages = base_pages(
        **{
            "ex-opus-5.6": model_page(entry("max", intelligence_index=40)),
            "ex-opus-5.5": model_page(
                entry("xhigh", intelligence_index=55, window="n/a")
            ),
            "ex-sonnet-5.5": None,
        }
    )
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert verdict(record) == ("replace", "higher_version")
    assert any("effort" in q for q in record["open_questions"])
    assert any("ex-sonnet-5.5" in q for q in record["open_questions"])


def test_the_matching_effort_entry_is_compared_and_can_hold():
    pages = base_pages(
        **{
            "ex-opus-5.5": model_page(
                entry("xhigh", intelligence_index=55),
                entry("max", intelligence_index=66),
            )
        }
    )
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert verdict(record) == ("held", "regression_score")
    assert record["evidence"]["predecessor_scores"]["intelligence_index"] == 66


def test_a_shared_non_default_effort_is_compared():
    pages = base_pages(
        **{
            "ex-opus-5.6": model_page(
                entry("max", intelligence_index=90),
                entry("high", intelligence_index=40),
            ),
            "ex-opus-5.5": model_page(
                entry("xhigh", intelligence_index=55),
                entry("high", intelligence_index=50),
            ),
        }
    )
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert verdict(record) == ("held", "regression_score")


@pytest.mark.parametrize(
    "changes",
    [
        {"ex-opus-5.6": scored(54)},
        {"ex-opus-5.6": scored(65, window=200000)},
        {"ex-opus-5.6": scored(65, edition="v5.0.2")},
        {"ex-opus-5.6": None},
    ],
)
def test_an_unreadable_member_page_is_noted_on_held_results(changes):
    pages = base_pages(**changes, **{"ex-sonnet-5.5": None})
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert record["action"] == "held"
    assert "The page of ex-sonnet-5.5 could not be read." in record["open_questions"]


@pytest.mark.parametrize(
    ("new", "old", "effort"),
    [
        (
            [
                ("max", {"intelligence_index": 90}),
                ("xhigh", {"intelligence_index": 40}),
            ],
            [("xhigh", {"intelligence_index": 55}), ("max", {})],
            "xhigh",
        ),
        (
            [
                ("max", {"intelligence_index": 90}),
                ("xhigh", {"intelligence_index": 40}),
            ],
            [
                ("max", {"intelligence_index": 80}),
                ("xhigh", {"intelligence_index": 55}),
            ],
            "xhigh",
        ),
        (
            [("max", {"intelligence_index": 90}), ("xhigh", {"hle_diamond": 30})],
            [("max", {"intelligence_index": 80}), ("xhigh", {"hle_diamond": 40})],
            "xhigh",
        ),
    ],
)
def test_a_lower_score_at_any_shared_effort_holds(new, old, effort):
    pages = base_pages(
        **{
            "ex-opus-5.6": model_page(*(entry(e, **scores) for e, scores in new)),
            "ex-opus-5.5": model_page(*(entry(e, **scores) for e, scores in old)),
        }
    )
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert verdict(record) == ("held", "regression_score")
    assert record["evidence"]["effort"] == effort


def test_scores_published_at_different_efforts_are_noted_not_compared():
    pages = base_pages(
        **{
            "ex-opus-5.6": model_page(
                entry("max", intelligence_index=90), entry("xhigh")
            ),
            "ex-opus-5.5": model_page(
                entry("max"), entry("xhigh", intelligence_index=55)
            ),
        }
    )
    record = run(["ex-opus-5.6"], pages)["ex-opus-5.6"]
    assert verdict(record) == ("replace", "higher_version")
    assert any("intelligence_index" in q for q in record["open_questions"])


@pytest.mark.parametrize(
    "new",
    [
        model_page(entry(window=200000, intelligence_index=65)),
        model_page(entry(window="n/a"), entry("high", window=200000)),
    ],
)
def test_a_smaller_published_window_holds_and_keeps_the_note(new):
    record = run(["ex-opus-5.6"], base_pages(**{"ex-opus-5.6": new}))["ex-opus-5.6"]
    assert verdict(record) == ("held", "regression_window")
    assert any("terminal_bench_4_0" in q for q in record["open_questions"])


def test_two_new_versions_of_one_family():
    pages = base_pages(**{"ex-opus-7": scored(70)})
    records = run(["ex-opus-5.6", "ex-opus-7"], pages)
    assert verdict(records["ex-opus-7"]) == ("replace", "higher_version")
    assert verdict(records["ex-opus-5.6"]) == ("held", "unclear_lineage")
    assert records["ex-opus-5.6"]["placements"] == []


def test_record_keys_and_default_effort():
    record = run(["ex-opus-5.6"])["ex-opus-5.6"]
    assert list(record) == [
        "candidate_id",
        "upstream_id",
        "parent",
        "group",
        "action",
        "reason",
        "predecessor",
        "availability",
        "placements",
        "settings",
        "evidence",
        "open_questions",
    ]
    assert policy.default_effort(None) == "high"
    assert policy.default_effort("gpt-6.1-sol") == "xhigh"


CHEAP = (2.0, 0.1, 10.0)


def ranked(tiers, pages, ids=("ex-nova-1",)):
    """Run new-family candidates against synthetic ``tiers`` of member IDs."""
    page = tier_page(**{n: policy.Tier(500000, m) for n, m in tiers.items()})
    return run(list(ids), pages, page)


def nova(price=CHEAP, **scores):
    return model_page(entry(price=price, **scores))


@pytest.mark.parametrize(
    ("changes", "index"),
    [
        ({"intelligence_index": 70}, 0),
        ({"intelligence_index": 50}, 1),
        ({"intelligence_index": 30}, 2),
        ({"hle_diamond": 20}, 1),
    ],
)
def test_row_11_a_new_family_is_ranked_with_the_scores_it_has(changes, index):
    pages = {
        "ex-alpha-1": scored(60, hle_diamond=30),
        "ex-beta-1": scored(40, hle_diamond=10),
        "ex-nova-1": nova(**changes),
    }
    record = ranked({"tier2": ("ex-alpha-1", "ex-beta-1")}, pages)["ex-nova-1"]
    assert verdict(record) == ("add", "ranked_in_tier")
    (placement,) = record["placements"]
    assert placement["index"] == index
    assert placement["slot_window"] == "tier_default"
    assert [m for m in placement["after"] if m != "ex-nova-1"] == placement["before"]
    assert record["settings"] == {
        "source": "tier_default",
        "tier_window": 500000,
        "effort": "high",
    }


PRICED = {
    "tier0": ("ex-astra-1",),
    "tier2": ("ex-alpha-1", "ex-beta-1"),
}


def priced_pages(score, price):
    return {
        "ex-astra-1": scored(90),
        "ex-alpha-1": scored(60),
        "ex-beta-1": scored(40),
        "ex-nova-1": nova(price=price, intelligence_index=score),
    }


@pytest.mark.parametrize(
    ("score", "price", "tier", "index"),
    [(50, (8.0, 0.8, 40.0), "tier0", 1), (95, CHEAP, "tier2", 0)],
)
def test_the_price_band_decides_tier_0(score, price, tier, index):
    record = ranked(PRICED, priced_pages(score, price))["ex-nova-1"]
    (placement,) = record["placements"]
    assert (placement["tier"], placement["index"]) == (tier, index)


@pytest.mark.parametrize("price", [(12.0, 1.0, 60.0), (8.0, 0.8, 30.0)])
def test_a_price_rule_5_does_not_settle_is_flagged(price):
    record = ranked(PRICED, priced_pages(50, price))["ex-nova-1"]
    assert verdict(record) == ("held", "placement_undetermined")
    assert "rule 5" in record["open_questions"][-1]
    assert record["placements"] == []


def test_row_10_no_scores():
    record = ranked(PRICED, priced_pages("n/a", CHEAP))["ex-nova-1"]
    assert verdict(record) == ("held", "no_scores")


TWO = {"tier1a": ("ex-x-1", "ex-y-1"), "tier2": ("ex-alpha-1", "ex-beta-1")}


@pytest.mark.parametrize(
    ("x", "y", "alpha", "beta", "new", "case"),
    [
        (60, 40, 55, 45, {"intelligence_index": 50}, "two or more tiers"),
        (80, 70, 60, 40, {"intelligence_index": 65}, "a gap"),
        (90, 80, 60, 40, {"intelligence_index": 60}, "no single position"),
        (90, 80, 40, 60, {"intelligence_index": 50}, "no single position"),
    ],
)
def test_row_12_unresolved_ranking_is_held_and_flagged(x, y, alpha, beta, new, case):
    pages = {
        "ex-x-1": scored(x),
        "ex-y-1": scored(y),
        "ex-alpha-1": scored(alpha),
        "ex-beta-1": scored(beta),
        "ex-nova-1": nova(**new),
    }
    record = ranked(TWO, pages)["ex-nova-1"]
    assert verdict(record) == ("held", "placement_undetermined")
    assert case in record["open_questions"][-1]


def test_disagreeing_benchmarks_are_held():
    pages = {
        "ex-alpha-1": scored(60, hle_diamond=10),
        "ex-beta-1": scored(40, hle_diamond=30),
        "ex-nova-1": nova(intelligence_index=50, hle_diamond=20),
    }
    record = ranked({"tier2": ("ex-alpha-1", "ex-beta-1")}, pages)["ex-nova-1"]
    assert verdict(record) == ("held", "placement_undetermined")


@pytest.mark.parametrize(
    ("members", "new", "index"),
    [
        (("ex-hle-1", "ex-beta-1"), 50, None),  # nothing comparable first
        (("ex-alpha-1", "ex-none-1", "ex-beta-1"), 50, None),  # in the middle
        (("ex-alpha-1", "ex-none-1"), 50, None),  # last
        (("ex-beta-1", "ex-alpha-1"), 70, 0),  # unordered, above all of them
        (("ex-alpha-1", "ex-hle-1", "ex-beta-1"), 50, None),
    ],
)
def test_a_member_without_values_at_the_insertion_point(members, new, index):
    pages = {
        "ex-alpha-1": scored(60),
        "ex-beta-1": scored(40),
        "ex-hle-1": model_page(entry(hle_diamond=10)),
        "ex-none-1": None,
        "ex-nova-1": nova(intelligence_index=new),
    }
    record = ranked({"tier2": members}, pages)["ex-nova-1"]
    if index is None:
        assert verdict(record) == ("held", "placement_undetermined")
    else:
        assert record["placements"][0]["index"] == index
    if "ex-none-1" in members:
        assert any("ex-none-1" in q for q in record["open_questions"])


def test_one_member_without_a_benchmark_leaves_it_in_use_for_the_others():
    pages = {
        "ex-alpha-1": scored(60),
        "ex-beta-1": scored(40, hle_diamond=30),
        "ex-nova-1": nova(intelligence_index=50, hle_diamond=20),
    }
    record = ranked({"tier2": ("ex-alpha-1", "ex-beta-1")}, pages)["ex-nova-1"]
    # beta is below on intelligence and above on HLE-Diamond: the benchmarks disagree.
    assert verdict(record) == ("held", "placement_undetermined")


def test_additions_and_a_replacement_share_one_final_order():
    pages = {
        "ex-alpha-1": scored(60),
        "ex-beta-1": scored(40),
        "ex-alpha-2": scored(65),
        "ex-nova-1": nova(intelligence_index=70),
        "ex-kappa-1": nova(intelligence_index=30),
    }
    records = ranked(
        {"tier2": ("ex-alpha-1", "ex-beta-1")},
        pages,
        ids=("ex-nova-1", "ex-kappa-1", "ex-alpha-2"),
    )
    after = ["ex-nova-1", "ex-alpha-2", "ex-beta-1", "ex-kappa-1"]
    for record in records.values():
        assert record["placements"][0]["after"] == after
        assert len(record["group"]) == 3


def test_only_the_highest_new_version_of_one_new_family_is_placed():
    pages = {
        "ex-alpha-1": scored(60),
        "ex-nova-1": nova(intelligence_index=70),
        "ex-nova-2": nova(intelligence_index=80),
    }
    records = ranked({"tier2": ("ex-alpha-1",)}, pages, ("ex-nova-1", "ex-nova-2"))
    assert verdict(records["ex-nova-2"]) == ("add", "ranked_in_tier")
    assert verdict(records["ex-nova-1"]) == ("held", "unclear_lineage")


@pytest.mark.parametrize(
    ("tb", "expected"),
    [
        (20, ("held", "placement_undetermined")),
        ("n/a", ("add", "ranked_in_tier")),
    ],
)
def test_page_rule_2_needs_all_three_evals_and_prices(tb, expected):
    three = {"hle_diamond": 30, "terminal_bench_4_0": 30}
    pages = {
        "ex-alpha-1": model_page(
            entry(price=(1.0, 0.05, 5.0), intelligence_index=60, **three)
        ),
        "ex-beta-1": scored(40, hle_diamond=10, terminal_bench_4_0=10),
        "ex-nova-1": nova(intelligence_index=50, hle_diamond=20, terminal_bench_4_0=tb),
    }
    record = ranked({"tier2": ("ex-alpha-1", "ex-beta-1")}, pages)["ex-nova-1"]
    assert verdict(record) == expected
    if tb == 20:
        assert "page rule 2" in record["open_questions"][-1]


def both_orders(*ids):
    return [ids, ids[::-1]]


BETWEEN = {"tier2": ("ex-alpha-1", "ex-beta-1")}
BETWEEN_PAGES = {"ex-alpha-1": scored(60), "ex-beta-1": scored(40)}


@pytest.mark.parametrize("ids", both_orders("ex-nova-1", "ex-kappa-1"))
def test_a_tie_between_new_families_holds_both_in_either_order(ids):
    pages = dict(
        BETWEEN_PAGES,
        **{
            "ex-nova-1": nova(intelligence_index=50),
            "ex-kappa-1": nova(intelligence_index=50),
        },
    )
    records = ranked(BETWEEN, pages, ids)
    for model_id, other in (ids, ids[::-1]):
        record = records[model_id]
        assert verdict(record) == ("held", "placement_undetermined")
        assert record["placements"] == []
        assert "no single position" in record["open_questions"][-1]
        assert other in record["open_questions"][-1]


@pytest.mark.parametrize("ids", both_orders("ex-nova-1", "ex-kappa-1"))
def test_page_rule_2_between_new_families_ignores_input_order(ids):
    three = {"hle_diamond": 30, "terminal_bench_4_0": 30}
    low = {"hle_diamond": 1, "terminal_bench_4_0": 1}
    pages = {
        "ex-alpha-1": scored(90, hle_diamond=60, terminal_bench_4_0=60),
        "ex-beta-1": scored(10, **low),
        "ex-nova-1": model_page(
            entry(price=(1.0, 0.05, 5.0), intelligence_index=60, **three)
        ),
        "ex-kappa-1": nova(
            intelligence_index=50, hle_diamond=20, terminal_bench_4_0=20
        ),
    }
    records = ranked(BETWEEN, pages, ids)
    assert verdict(records["ex-nova-1"]) == ("add", "ranked_in_tier")
    assert verdict(records["ex-kappa-1"]) == ("held", "placement_undetermined")
    assert "page rule 2" in records["ex-kappa-1"]["open_questions"][-1]


@pytest.mark.parametrize("ids", both_orders("ex-opus-5.6", "ex-opus-5-6"))
def test_two_spellings_of_one_version_are_both_held(ids):
    records = run(list(ids), base_pages(**{"ex-opus-5-6": scored(65)}))
    for model_id, other in (ids, ids[::-1]):
        assert verdict(records[model_id]) == ("held", "unclear_lineage")
        assert other in records[model_id]["open_questions"][-1]


@pytest.mark.parametrize(
    ("ids", "outcomes"),
    [
        (ids, outcomes)
        # One spelling is already held: written another way, or not answered.
        for other, outcomes in (
            ("ex_opus_5.6", {}),
            ("ex-opus-5-6", {"ex-opus-5-6": ("timeout", 1)}),
        )
        for ids in both_orders("ex-opus-5.6", other)
    ],
)
def test_a_spelling_held_for_another_reason_still_holds_its_twin(ids, outcomes):
    records = run(list(ids), outcomes=outcomes)
    for model_id, other in (ids, ids[::-1]):
        assert verdict(records[model_id]) == ("held", "unclear_lineage")
        assert other in records[model_id]["open_questions"][-1]


@pytest.mark.parametrize("ids", both_orders("ex-nova-1", "ex-kappa-1"))
def test_unequal_new_families_in_one_position_are_added_in_score_order(ids):
    pages = dict(
        BETWEEN_PAGES,
        **{
            "ex-nova-1": nova(intelligence_index=51),
            "ex-kappa-1": nova(intelligence_index=49),
        },
    )
    for record in ranked(BETWEEN, pages, ids).values():
        assert verdict(record) == ("add", "ranked_in_tier")
        assert record["placements"][0]["after"] == [
            "ex-alpha-1",
            "ex-nova-1",
            "ex-kappa-1",
            "ex-beta-1",
        ]


MIXED_PAGES = {
    "ex-x-1": scored(90),
    "ex-y-1": scored(80),
    "ex-alpha-1": scored(60),
    "ex-beta-1": scored(40),
    "ex-alpha-2": scored(65),
    "ex-nova-1": nova(intelligence_index=50),
    "ex-kappa-1": nova(intelligence_index=50),
    "ex-zeta-1": nova(intelligence_index=55),
    "ex-omega-1": nova(intelligence_index=85),
}


def outcome(record):
    return (
        verdict(record),
        [(p["tier"], p["index"], p["after"]) for p in record["placements"]],
        sorted(record["group"]),
    )


def test_every_input_order_gives_the_same_decisions():
    ids = ("ex-nova-1", "ex-kappa-1", "ex-zeta-1", "ex-omega-1", "ex-alpha-2")
    results = [
        {i: outcome(r) for i, r in ranked(TWO, MIXED_PAGES, order).items()}
        for order in itertools.permutations(ids)
    ]
    assert all(result == results[0] for result in results)
    first = results[0]
    # Only the tied pair is held; the others are placed around it.
    for tied in ("ex-nova-1", "ex-kappa-1"):
        assert first[tied][0] == ("held", "placement_undetermined")
    assert first["ex-zeta-1"][1][0][2] == ["ex-alpha-2", "ex-zeta-1", "ex-beta-1"]
    assert first["ex-omega-1"][1][0][2] == ["ex-x-1", "ex-omega-1", "ex-y-1"]
    assert first["ex-alpha-2"][0] == ("replace", "higher_version")


HLE_AND_TB = ("hle_diamond", "terminal_bench_4_0", "terminal_bench_4_1")


@pytest.mark.parametrize(
    ("alpha", "beta", "new"),
    [
        (  # nothing comparable between the two
            {"intelligence_index": 60, "hle_diamond": 30},
            {"intelligence_index": 40, "hle_diamond": 10},
            [{"intelligence_index": 50}, {"hle_diamond": 20}],
        ),
        (  # a circle: each pair shares a different benchmark
            dict.fromkeys(HLE_AND_TB, 30),
            dict.fromkeys(HLE_AND_TB, 10),
            [
                {"hle_diamond": 25, "terminal_bench_4_1": 20},
                {"hle_diamond": 20, "terminal_bench_4_0": 25},
                {"terminal_bench_4_0": 20, "terminal_bench_4_1": 25},
            ],
        ),
    ],
)
def test_no_order_between_new_families_holds_them(alpha, beta, new):
    ids = [f"ex-{name}-1" for name in ("nova", "kappa", "zeta")[: len(new)]]
    pages = {
        "ex-alpha-1": model_page(entry(**alpha)),
        "ex-beta-1": model_page(entry(**beta)),
        **{i: nova(**scores) for i, scores in zip(ids, new, strict=True)},
    }
    for record in ranked(BETWEEN, pages, ids).values():
        assert verdict(record) == ("held", "placement_undetermined")
        assert "no single position" in record["open_questions"][-1]


def test_a_direct_comparison_that_contradicts_the_positions_holds_both():
    pages = {
        "ex-alpha-1": scored(60),
        "ex-gamma-1": scored(50),
        "ex-beta-1": scored(40),
        "ex-nova-1": nova(intelligence_index=55, terminal_bench_4_0=10),
        "ex-kappa-1": nova(intelligence_index=45, terminal_bench_4_0=20),
    }
    tiers = {"tier2": ("ex-alpha-1", "ex-gamma-1", "ex-beta-1")}
    records = ranked(tiers, pages, ("ex-nova-1", "ex-kappa-1"))
    for record in records.values():
        assert verdict(record) == ("held", "placement_undetermined")


@pytest.mark.parametrize("ids", both_orders("ex-nova-1", "ex-nova-2", "ex-kappa-1"))
def test_a_lower_version_is_not_added_past_a_tied_higher_one(ids):
    pages = dict(
        BETWEEN_PAGES,
        **{
            "ex-nova-1": nova(intelligence_index=45),
            "ex-nova-2": nova(intelligence_index=50),
            "ex-kappa-1": nova(intelligence_index=50),
        },
    )
    records = ranked(BETWEEN, pages, ids)
    for record in records.values():
        assert verdict(record) == ("held", "placement_undetermined")
    assert "ex-nova-2" in records["ex-nova-1"]["open_questions"][-1]


def test_a_circle_holds_its_whole_group_even_when_one_member_clashes_elsewhere():
    ids = [f"ex-{name}-1" for name in ("nova", "kappa", "zeta", "omega")]
    pages = {
        "ex-alpha-1": model_page(entry(**dict.fromkeys(HLE_AND_TB, 30))),
        "ex-beta-1": model_page(entry(**dict.fromkeys(HLE_AND_TB, 10))),
        "ex-nova-1": nova(hle_diamond=25, terminal_bench_4_1=20),
        "ex-kappa-1": nova(hle_diamond=20, terminal_bench_4_0=25),
        "ex-zeta-1": nova(
            terminal_bench_4_0=20, terminal_bench_4_1=25, intelligence_index=20
        ),
        # Above every member, yet below zeta on intelligence.
        "ex-omega-1": nova(intelligence_index=10, **dict.fromkeys(HLE_AND_TB, 40)),
    }
    for record in ranked(BETWEEN, pages, ids).values():
        assert verdict(record) == ("held", "placement_undetermined")


def test_a_lower_version_is_not_added_past_a_higher_one_beaten_by_a_member():
    three = {"hle_diamond": 30, "terminal_bench_4_0": 30}
    pages = {
        "ex-alpha-1": model_page(
            entry(price=(1.0, 0.05, 5.0), intelligence_index=60, **three)
        ),
        "ex-beta-1": scored(40, hle_diamond=10, terminal_bench_4_0=10),
        "ex-nova-1": nova(intelligence_index=45),
        "ex-nova-2": nova(intelligence_index=50, hle_diamond=20, terminal_bench_4_0=20),
    }
    records = ranked(BETWEEN, pages, ("ex-nova-1", "ex-nova-2"))
    assert "page rule 2" in records["ex-nova-2"]["open_questions"][-1]
    assert verdict(records["ex-nova-1"]) == ("held", "placement_undetermined")
    assert "ex-nova-2" in records["ex-nova-1"]["open_questions"][-1]


@pytest.mark.parametrize(
    ("nova_scores", "others"),
    [
        (  # a circle: nova beats kappa, kappa beats zeta, zeta beats nova
            {"intelligence_index": 20, "hle_diamond": 25, "terminal_bench_4_0": 20},
            {
                "ex-kappa-1": {"hle_diamond": 20, "terminal_bench_4_1": 25},
                "ex-zeta-1": {"terminal_bench_4_1": 20, "terminal_bench_4_0": 25},
            },
        ),
        (  # a tie with nova
            dict.fromkeys(policy.BENCHMARKS[:3], 20),
            {"ex-kappa-1": {"intelligence_index": 20}},
        ),
        (  # kappa claims a lower position, yet is higher than nova on one benchmark
            dict.fromkeys(policy.BENCHMARKS, 20),
            {"ex-kappa-1": {"intelligence_index": 12, "terminal_bench_4_1": 25}},
        ),
    ],
)
def test_a_candidate_beaten_by_a_member_still_holds_its_partners(nova_scores, others):
    pages = {
        "ex-alpha-1": model_page(
            entry(price=(1.0, 0.05, 5.0), **dict.fromkeys(policy.BENCHMARKS, 30))
        ),
        "ex-gamma-1": model_page(entry(**dict.fromkeys(policy.BENCHMARKS[:3], 15))),
        "ex-beta-1": model_page(entry(**dict.fromkeys(policy.BENCHMARKS, 10))),
        "ex-nova-1": nova(**nova_scores),
        **{i: nova(**scores) for i, scores in others.items()},
    }
    tiers = {"tier2": ("ex-alpha-1", "ex-gamma-1", "ex-beta-1")}
    for ids in itertools.permutations(["ex-nova-1", *others]):
        records = ranked(tiers, pages, ids)
        for record in records.values():
            assert verdict(record) == ("held", "placement_undetermined")
            assert any("no single position" in q for q in record["open_questions"])
        assert any("page rule 2" in q for q in records["ex-nova-1"]["open_questions"])
