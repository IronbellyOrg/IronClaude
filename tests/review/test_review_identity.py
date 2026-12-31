"""The identity record: who was asked for, who answered, and how it is stored."""

from __future__ import annotations

import sqlite3

import pytest

from superclaude.cli.review import identity as idn
from superclaude.cli.review import panel as pnl
from superclaude.cli.review import telemetry as tel

TIERS = pnl.load_tiers()
SONNET, HAIKU = "claude-sonnet-5-6", "claude-haiku-5-5"
SOL, WONDER = "gpt-6.1-sol", "muse-wonder-1.0"


def line(served: str, agent: str = "a1") -> str:
    return (
        f"2026-12-30T10:00:00 AGENT asked=claude-gw-x agent={agent} served={served}\n"
    )


def seat(strategy="fixed", depth=0, stand_in=False, first=None) -> dict:
    out = {"strategy": strategy, "fallback_depth": depth, "stand_in": stand_in}
    if first:
        out["seat_first_model"] = first
    return out


def record(requested, log, the_seat=None, replaced=False):
    served = idn.served_identity(log, "a1", requested, TIERS)
    return idn.build_record(requested, "a1", served, the_seat, replaced)


# requested, log, seat -> served_model, served_models, status, proof, used, from
CASES = {
    "served": (SOL, line(SOL), seat(), SOL, [SOL], "served", "gateway", "no", None),
    "substituted": (
        SOL,
        line(WONDER),
        seat(),
        WONDER,
        [WONDER],
        "substituted",
        "gateway",
        "yes",
        SOL,
    ),
    "no line": (SOL, "", seat(), None, [], "unknown", "none", "unknown", None),
    "reply named no model": (
        SOL,
        line("unknown"),
        seat(),
        None,
        [],
        "unknown",
        "none",
        "unknown",
        None,
    ),
    "only another agent": (
        SOL,
        line(SOL, "a10"),
        seat(),
        None,
        [],
        "unknown",
        "none",
        "unknown",
        None,
    ),
    "three models": (
        SOL,
        line(SOL) + line(WONDER) + line(HAIKU) + line(WONDER),
        seat(),
        WONDER,
        [SOL, WONDER, HAIKU],
        "substituted",
        "gateway",
        "yes",
        SOL,
    ),
    "excluded first model": (
        SONNET,
        line(SONNET),
        seat(depth=1, first=WONDER),
        SONNET,
        [SONNET],
        "served",
        "gateway",
        "yes",
        WONDER,
    ),
    "below first before the first model is printed": (
        SONNET,
        line(SONNET),
        seat(depth=1),
        SONNET,
        [SONNET],
        "served",
        "gateway",
        "yes",
        None,
    ),
    "stand-in": (
        HAIKU,
        line(HAIKU),
        seat("random", stand_in=True, first=SOL),
        HAIKU,
        [HAIKU],
        "served",
        "gateway",
        "yes",
        SOL,
    ),
    "random seat depth is not a backup": (
        SOL,
        line(SOL),
        seat("random", depth=2, first=WONDER),
        SOL,
        [SOL],
        "served",
        "gateway",
        "no",
        None,
    ),
    "short name answered by its class": (
        "sonnet",
        line(SONNET),
        None,
        SONNET,
        [SONNET],
        "served",
        "gateway",
        "no",
        None,
    ),
    "newer sonnet for the short name": (
        "sonnet",
        line("claude-sonnet-6-0"),
        None,
        "claude-sonnet-6-0",
        ["claude-sonnet-6-0"],
        "served",
        "gateway",
        "no",
        None,
    ),
    "asked for Claude Haiku, answered by GPT 6.1 Sol": (
        HAIKU,
        line(SOL),
        None,
        SOL,
        [SOL],
        "substituted",
        "gateway",
        "yes",
        HAIKU,
    ),
    "context mark ignored": (
        SONNET,
        line(SONNET + "[1m]"),
        None,
        SONNET,
        [SONNET],
        "served",
        "gateway",
        "no",
        None,
    ),
}


@pytest.mark.parametrize("name", CASES)
def test_the_record_rules(name):
    requested, log, the_seat, model, models, status, proof, used, was = CASES[name]
    got = record(requested, log, the_seat)
    assert tuple(got) == idn.FIELDS or set(got) == set(idn.FIELDS)
    assert (got["served_model"], got["served_models"]) == (model, models)
    assert (got["status"], got["proof"]) == (status, proof)
    assert (got["fallback_used"], got["fallback_from"]) == (used, was)
    assert got["status"] in tel.EVIDENCE_STATUSES
    assert got["proof"] in tel.EVIDENCE_PROOFS


def test_an_older_list_in_place_of_a_panel_is_a_backup():
    got = record("sonnet", line(SONNET), replaced=True)
    assert (got["fallback_used"], got["fallback_from"]) == ("yes", None)


def test_no_requested_model_is_unknown():
    got = record("", line(SONNET))
    assert (got["status"], got["served_model"]) == ("unknown", None)


@pytest.mark.parametrize("name", ["vendor/model-1", "m" * 65])
def test_a_refused_name_is_kept_in_the_record_and_null_in_the_usage_log(name, tmp_path):
    for requested in (SOL, name):
        got = record(requested, line(name))
        assert got["served_model"] == name and got["status"] == "substituted"
    row = idn.telemetry_row(
        run_id="r", step="reflect-pre", round_=1, reviewer_id="t1", attempt=1,
        record=record(SOL, line(name)),
    )  # fmt: skip
    assert row["call_evidence"] == {
        "served_model": None,
        "proof": "gateway",
        "status": "substituted",
    }
    assert tel.validate_record(row) == []


def test_a_run_id_is_made_safe_only_when_the_usage_log_would_refuse_it():
    assert idn.telemetry_run_id("2026-11-13.run_1") == "2026-11-13.run_1"
    for bad in ("2026-11-13T01:13-shadow09", "x" * 80, "a b", ""):
        safe = idn.telemetry_run_id(bad)
        assert tel._RUN_ID.match(safe), bad
    assert idn.telemetry_run_id("a:b") != idn.telemetry_run_id("a b")


def test_the_row_id_covers_every_part():
    base = ("run", "reflect-pre", 1, "t1", 1)
    ids = {idn.row_id(*base)}
    for n, other in enumerate(("run2", "document-loop", 2, "t2", 2)):
        ids.add(idn.row_id(*base[:n], other, *base[n + 1 :]))
    assert len(ids) == 6
    assert idn.row_id(*base) == idn.row_id(*base)


def test_distinct_models_counts_requested_and_served():
    rows = [
        record(SOL, line(SOL)),
        record(WONDER, line(SOL)),
        record(HAIKU, line(HAIKU)),
    ]
    assert idn.distinct_models(rows) == {"requested": 3, "served": 2}
    assert idn.distinct_models([*rows, record(SOL, "")]) == {
        "requested": 3,
        "served": "unknown",
    }


def test_a_new_row_is_appended_and_read_back(tmp_path):
    resolution = {
        "template_id": "wonsol",
        "template_version": "1.0.0",
        "environment": "gateway",
        "review_kind": "first",
    }
    the_seat = seat(first=WONDER, depth=1) | {"slot_id": "t5a", "tier": "tier5a"}
    row = idn.telemetry_row(
        run_id="run:1", step="reflect-pre", round_=2, reviewer_id="t5a-1", attempt=1,
        record=record(SONNET, line(SONNET), the_seat), resolution=resolution,
        seat=the_seat, launch="reflect-reviewer-claude-sonnet",
    )  # fmt: skip
    assert tel.validate_record(row) == []
    tel.append_record(tmp_path / "t", row)
    counts = tel.load(tmp_path / "t", tmp_path / "t.sqlite")
    assert counts["reviewer_runs"] == 1 and counts["invalid"] == []
    con = sqlite3.connect(tmp_path / "t.sqlite")
    con.row_factory = sqlite3.Row
    got = con.execute("SELECT * FROM reviewer_runs").fetchone()
    assert got["model_resolved"] == SONNET
    assert got["model_launch"] == "reflect-reviewer-claude-sonnet"
    assert got["call_evidence_status"] == "served"
    assert got["model_identity_fallback_used"] == "yes"
    assert got["model_identity_fallback_from"] == WONDER
    assert got["model_identity_served_count"] == 1
    assert (got["panel_template_id"], got["slot_slot_id"]) == ("wonsol", "t5a")
    assert got["round"] == 2 and got["cost_tokens_in"] is None


# the classes of the reviewers that finished (issue 1086)


def answer(requested, served=None, completion="complete"):
    return {
        "requested_model": requested,
        "served_model": served,
        "served_models": [served] if served else [],
        "proof": "gateway" if served else "none",
        "completion": completion,
    }


@pytest.mark.parametrize(
    ("records", "author", "classes", "unmet"),
    [
        # Sol failed and both Muse reviewers finished
        (
            [
                answer("muse-wonder-1.0"),
                answer("gpt-6.1-sol", completion="failed"),
                answer("muse-ember-1.1"),
            ],
            None,
            ["muse"],
            True,
        ),
        # two seats answered by one model
        (
            [
                answer("muse-wonder-1.0", "gpt-6.1-sol"),
                answer("gpt-6.1-sol", "gpt-6.1-sol"),
            ],
            None,
            ["gpt"],
            True,
        ),
        # a proved answer in the author's class, with two classes
        (
            [
                answer("muse-wonder-1.0", "muse-wonder-1.0"),
                answer("gpt-6.1-sol", "gpt-6.1-sol"),
            ],
            "gpt",
            ["gpt", "muse"],
            True,
        ),
        # an unproved answer in the author's class is no proof
        (
            [answer("muse-wonder-1.0"), answer("gpt-6.1-sol")],
            "gpt",
            ["gpt", "muse"],
            False,
        ),
        # all unknown: the classes asked for, a short name being its own class
        ([answer("sonnet"), answer("haiku")], None, ["haiku", "sonnet"], False),
        # Sonnet answered by a newer Sonnet the model list does not name
        (
            [
                answer("claude-sonnet-5-6", "claude-sonnet-5-9"),
                answer("muse-wonder-1.0", "muse-wonder-1.0"),
            ],
            None,
            ["muse", "sonnet"],
            False,
        ),
        # a proved name with no known class adds none
        (
            [answer("gpt-6.1-sol", "something-new"), answer("muse-wonder-1.0")],
            None,
            ["muse"],
            True,
        ),
        ([], None, [], True),
    ],
)
def test_class_result(records, author, classes, unmet):
    found = idn.class_result(records, pnl.load_tiers(), author)
    assert found == {"classes": classes, "floor_unmet": unmet}
