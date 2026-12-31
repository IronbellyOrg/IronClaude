"""Review telemetry: record schema, append-only files, task variables, loader and views (PN1, C8)."""

from __future__ import annotations

import copy
import json
import sqlite3
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.review import telemetry as tel
from superclaude.cli.review import telemetry_cmd

FIX = Path(__file__).parent / "fixtures"
CLEAN = (FIX / "clean.md").read_text()


def reviewer_record(**over):
    rec = {
        "schema_version": "review-telemetry/1",
        "kind": "reviewer_run",
        "record_id": "a" * 32,
        "ts_utc": "2026-11-10T12:00:00Z",
        "run_id": "b1-r1",
        "step": "R1",
        "round": 1,
        "reviewer_id": "t3-1",
        "panel": {
            "template_id": "default",
            "template_version": "1.0.0",
            "template_sha256": "x",
            "tiers_version": "1.0.0",
            "tiers_sha256": "y",
            "environment": "anthropic-only",
            "panel_size": 4,
        },
        "slot": {
            "slot_id": "t3",
            "tier": "tier3",
            "alias": "claude-gw-tier3[1m]",
            "strategy": "random",
            "seed": "1|t3|1",
            "fallback_depth": 0,
            "stand_in": True,
        },
        "model": {
            "resolved": "claude-haiku-5-5",
            "launch": "haiku",
            "observed": "claude-haiku-5-5",
        },
        "task": {
            "doc_sha256": "d",
            "doc_bytes": 10,
            "doc_lines": 2,
            "language": "en",
            "doc_format": "markdown",
            "specialization": "software-spec",
            "sections": 1,
            "max_heading_depth": 1,
            "tables": 0,
            "table_rows": 0,
            "ids_defined": 0,
            "cross_refs": 0,
            "rfc2119": 0,
            "review_kind": "first",
        },
        "output": {
            "block_ok": True,
            "findings": 2,
            "blocking": 1,
            "by_severity": {"CRITICAL": 1, "MAJOR": 0, "MINOR": 1},
            "verdict": "FAIL",
            "verdict_mismatch": False,
        },
        "cost": {
            "tokens_in": 1,
            "tokens_cache_read": 2,
            "tokens_cache_write": 3,
            "tokens_out": 100,
            "wall_s": 1.5,
        },
        "context": {"experiment": "pn1", "arm": "b1", "replicate": 1},
    }
    rec.update(over)
    return rec


def outcome_record(**over):
    rec = {
        "schema_version": "review-telemetry/1",
        "kind": "outcome",
        "record_id": "b" * 32,
        "ts_utc": "2026-11-10T13:00:00Z",
        "run_id": "b1-r1",
        "reviewer_record_id": "a" * 32,
        "truth_basis": "theme-v1",
        "confirmed_tp": 1,
        "false_pos": None,
        "unconfirmed": 0,
        "unique_tp": 1,
        "overlap_mean_jaccard": None,
        "recall_vs_confirmed": 0.5,
        "precision": None,
        "cost_per_confirmed_tp": 100.0,
        "supersedes": None,
    }
    rec.update(over)
    return rec


def test_valid_records_pass_and_each_missing_key_fails():
    assert tel.validate_record(reviewer_record()) == []
    assert tel.validate_record(outcome_record()) == []
    base = reviewer_record()
    for key in list(base):
        bad = copy.deepcopy(base)
        del bad[key]
        assert tel.validate_record(bad), key
    for group in ("panel", "slot", "model", "task", "output", "cost"):
        for key in list(base[group]):
            bad = copy.deepcopy(base)
            del bad[group][key]
            assert tel.validate_record(bad), (group, key)
    base_o = outcome_record()
    for key in list(base_o):
        bad = copy.deepcopy(base_o)
        del bad[key]
        assert tel.validate_record(bad), key
    assert tel.validate_record(reviewer_record(kind="other"))
    assert tel.validate_record(reviewer_record(run_id="bad run id"))
    assert tel.validate_record(outcome_record(truth_basis="vibes"))
    assert tel.validate_record(reviewer_record(schema_version="x"))


def test_append_is_append_only_and_routes_by_kind(tmp_path):
    r1 = reviewer_record()
    p1 = tel.append_record(tmp_path, r1)
    first = p1.read_bytes()
    r2 = reviewer_record(record_id="c" * 32, reviewer_id="t3-2")
    p2 = tel.append_record(tmp_path, r2)
    assert p1 == p2 and p1.name == "b1-r1.jsonl"
    assert p1.parent == tmp_path / "records" / "2026" / "11"
    assert p1.read_bytes().startswith(first)
    assert len(p1.read_text().splitlines()) == 2
    po = tel.append_record(tmp_path, outcome_record())
    assert po.name == "b1-r1.outcomes.jsonl" and po.parent == p1.parent
    # a later record with another month still lands next to the first one
    p3 = tel.append_record(
        tmp_path, reviewer_record(record_id="d" * 32, ts_utc="2026-12-01T00:00:00Z")
    )
    assert p3 == p1
    with pytest.raises(ValueError):
        tel.append_record(tmp_path, reviewer_record(kind="bogus"))


def test_no_document_text_in_any_record(tmp_path):
    task = tel.task_variables(CLEAN, "software-spec", "first")
    rec = reviewer_record(task={**reviewer_record()["task"], **task})
    path = tel.append_record(tmp_path, rec)
    blob = path.read_text()
    flat = " ".join(CLEAN.split())
    for i in range(0, len(flat) - 40, 7):
        assert flat[i : i + 40] not in blob


def test_task_variables_on_clean_fixture():
    t = tel.task_variables(CLEAN, "software-spec", "first")
    lines = CLEAN.splitlines()
    heads = [ln for ln in lines if ln.startswith("#")]
    assert t["sections"] == len(heads) == 6
    assert t["max_heading_depth"] == 2
    assert t["tables"] == 0 and t["table_rows"] == 0
    assert t["doc_bytes"] == len(CLEAN.encode()) == 2783
    assert t["doc_lines"] == 35
    assert t["language"] == "en" and t["doc_format"] == "markdown"
    assert t["specialization"] == "software-spec" and t["review_kind"] == "first"
    # FR-1 .. FR-8 are each defined once, as `- **FR-n` at a list-item start (hand count, read from the file),
    # and mentioned nowhere else; the file has no "section n" mention and no upper-case RFC 2119 word
    assert t["ids_defined"] == 8
    assert t["cross_refs"] == 0
    assert t["rfc2119"] == 0
    assert "section" not in CLEAN.lower()
    assert len(t["doc_sha256"]) == 64


def test_task_variables_tables_and_ids():
    doc = (
        "# T\n\n## 1 Reqs\n\n| ID | Text |\n|---|---|\n| FR-1 | The system MUST do a thing. |\n| FR-2 | See section 2.1 and FR-1. |\n\n"
        "**NFR-3** is a bold definition. It SHOULD hold, see AC-0.4.\n\n## 2.1 Sub\n\nPlain text and the P0 phase.\n"
    )
    t = tel.task_variables(doc)
    assert t["tables"] == 1 and t["table_rows"] == 2
    assert t["sections"] == 3 and t["max_heading_depth"] == 2
    assert t["ids_defined"] == 3  # FR-1, FR-2, NFR-3
    assert t["rfc2119"] == 2
    # id occurrences: FR-1, FR-2, FR-1, NFR-3, AC-0.4, P0 = 6, plus "section 2.1" = 7, minus 3 defining = 4
    assert t["cross_refs"] == 4
    assert t["specialization"] == "unspecified" and t["review_kind"] == "first"


def test_loader_is_idempotent_and_reports_bad_lines(tmp_path):
    d = tmp_path / "tel"
    tel.append_record(d, reviewer_record())
    tel.append_record(d, outcome_record())
    bad = next((d / "records").rglob("b1-r1.jsonl"))
    with open(bad, "a") as f:
        f.write("not json\n")
        f.write(json.dumps({"kind": "reviewer_run"}) + "\n")
    db = tmp_path / "t.sqlite"
    r1 = tel.load(d, db)
    assert r1["reviewer_runs"] == 1 and r1["outcomes"] == 1 and len(r1["invalid"]) == 2
    assert ":" in r1["invalid"][0]
    r2 = tel.load(d, db)
    assert r2["reviewer_runs"] == 0 and r2["outcomes"] == 0
    con = sqlite3.connect(db)
    row = con.execute(
        "select model_observed, slot_stand_in, task_doc_bytes, cost_tokens_out, output_by_severity_CRITICAL from reviewer_runs"
    ).fetchone()
    assert row == ("claude-haiku-5-5", 1, 10, 100, 1)
    assert con.execute("select count(*) from reviewer_runs").fetchone()[0] == 1


def test_model_scores_arithmetic_and_supersession(tmp_path):
    d = tmp_path / "tel"
    tel.append_record(d, reviewer_record(record_id="1" * 32))
    tel.append_record(d, reviewer_record(record_id="2" * 32, reviewer_id="t3-2"))
    s = reviewer_record(record_id="3" * 32, reviewer_id="t1b-1", run_id="b1-r1")
    s["slot"] = {**s["slot"], "slot_id": "t1b", "tier": "tier1b", "stand_in": False}
    s["model"] = {
        "resolved": "claude-sonnet-5-5",
        "launch": "sonnet",
        "observed": "claude-sonnet-5-5",
    }
    s["cost"] = {**s["cost"], "tokens_out": 300}
    tel.append_record(d, s)
    tel.append_record(
        d,
        outcome_record(
            record_id="o1" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=2,
            false_pos=1,
            unique_tp=1,
            precision=2 / 3,
            recall_vs_confirmed=0.5,
        ),
    )
    tel.append_record(
        d,
        outcome_record(
            record_id="o2" + "0" * 30,
            reviewer_record_id="2" * 32,
            confirmed_tp=1,
            false_pos=0,
            unique_tp=0,
            precision=1.0,
            recall_vs_confirmed=0.25,
        ),
    )
    tel.append_record(
        d,
        outcome_record(
            record_id="o3" + "0" * 30,
            reviewer_record_id="3" * 32,
            confirmed_tp=3,
            false_pos=None,
            unique_tp=2,
            precision=None,
            recall_vs_confirmed=0.75,
        ),
    )
    db = tmp_path / "t.sqlite"
    tel.load(d, db)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    rows = {
        (r["model_observed"], r["slot_tier"], r["slot_stand_in"]): r
        for r in con.execute("select * from model_scores")
    }
    h = rows[("claude-haiku-5-5", "tier3", 1)]
    assert (
        h["n_runs"] == 2
        and h["sum_confirmed_tp"] == 3
        and h["sum_false_pos"] == 1
        and h["sum_unique_tp"] == 1
    )
    assert abs(h["mean_precision"] - (2 / 3 + 1.0) / 2) < 1e-9
    assert abs(h["mean_recall_vs_confirmed"] - 0.375) < 1e-9
    assert abs(h["cost_per_confirmed_tp"] - 200 / 3) < 1e-9
    so = rows[("claude-sonnet-5-5", "tier1b", 0)]
    assert (
        so["n_runs"] == 1
        and so["sum_confirmed_tp"] == 3
        and abs(so["cost_per_confirmed_tp"] - 100.0) < 1e-9
    )
    # a correction supersedes the first outcome of record 1: the old one leaves the view
    tel.append_record(
        d,
        outcome_record(
            record_id="o4" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=5,
            false_pos=0,
            unique_tp=1,
            precision=1.0,
            recall_vs_confirmed=0.9,
            supersedes="o1" + "0" * 30,
            ts_utc="2026-11-10T14:00:00Z",
        ),
    )
    tel.load(d, db)
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    h = next(
        r
        for r in con.execute("select * from model_scores")
        if r["model_observed"] == "claude-haiku-5-5"
    )
    assert h["sum_confirmed_tp"] == 6 and h["sum_false_pos"] == 0
    # nothing was removed from the table itself
    assert con.execute("select count(*) from outcomes").fetchone()[0] == 4


def test_stratum_tag_is_optional_validated_stored_and_never_pooled(tmp_path):
    assert tel.validate_record(reviewer_record(stratum="haiku")) == []
    assert tel.validate_record(outcome_record(stratum="sonnet")) == []
    assert tel.validate_record(reviewer_record(stratum="gpt"))
    d = tmp_path / "tel"
    tel.append_record(d, reviewer_record(record_id="1" * 32, stratum="sonnet"))
    tel.append_record(
        d, reviewer_record(record_id="2" * 32, reviewer_id="t3-2", stratum="haiku")
    )
    tel.append_record(
        d,
        outcome_record(
            record_id="o1" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=1,
            stratum="sonnet",
        ),
    )
    tel.append_record(
        d,
        outcome_record(
            record_id="o2" + "0" * 30,
            reviewer_record_id="2" * 32,
            confirmed_tp=5,
            stratum="haiku",
        ),
    )
    db = tmp_path / "t.sqlite"
    tel.load(d, db)
    con = sqlite3.connect(db)
    rows = con.execute(
        "select stratum, n_runs, sum_confirmed_tp from model_scores order by stratum"
    ).fetchall()
    assert rows == [("haiku", 1, 5), ("sonnet", 1, 1)]
    assert con.execute(
        "select stratum from outcomes order by record_id"
    ).fetchall() == [("sonnet",), ("haiku",)]


def test_outcome_with_a_conflicting_stratum_is_excluded_and_counted(tmp_path):
    """Review finding (Augment): model_scores must never pool outcomes of another stratum."""
    d = tmp_path / "tel"
    tel.append_record(d, reviewer_record(record_id="1" * 32, stratum="sonnet"))
    tel.append_record(
        d,
        outcome_record(
            record_id="o1" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=1,
            stratum="sonnet",
        ),
    )
    tel.append_record(  # tagged haiku, attached to a sonnet reviewer run
        d,
        outcome_record(
            record_id="o2" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=5,
            stratum="haiku",
        ),
    )
    tel.append_record(  # untagged: inherits the reviewer run's stratum
        d,
        outcome_record(
            record_id="o3" + "0" * 30,
            reviewer_record_id="1" * 32,
            confirmed_tp=2,
        ),
    )
    db = tmp_path / "t.sqlite"
    counts = tel.load(d, db)
    assert counts["stratum_conflicts"] == 1
    con = sqlite3.connect(db)
    rows = con.execute(
        "select stratum, sum_confirmed_tp from model_scores order by stratum"
    ).fetchall()
    assert rows == [("sonnet", 3)]  # 1 + 2, never the haiku-tagged 5


def test_context_takes_short_labels_only():
    ok = reviewer_record(context={"experiment": "p22", "x": 1.5})
    assert tel.validate_record(ok) == []
    assert tel.validate_record(
        reviewer_record(context={"quote": "the worker deletes all of its rows"})
    )
    assert tel.validate_record(reviewer_record(context={"nested": {"a": 1}}))


# ---------------------------------------------------------------- RP-9 optional groups


def evidence(**over):
    return {
        "served_model": "claude-haiku-5-5",
        "proof": "gateway",
        "status": "served",
        **over,
    }


def lane(**over):
    return {
        "lane": "gateway",
        "tokens_in": 1,
        "tokens_cache_read": 2,
        "tokens_cache_write": 3,
        "tokens_out": 100,
        "usd": None,
        **over,
    }


# the names issue 1002 shipped in the review kernel
FORMATS = {
    "finding_format": "findings-v2",
    "parser": "findings.parse_block",
    "ledger_schema": "review-ledger/1",
}
ALL_GROUPS = {
    "call_evidence": evidence(),
    "grader_evidence": evidence(served_model="claude-sonnet-5-5"),
    "token_lane": lane(),
    "reconciliation": {"status": "match", "delta_tokens": 0},
    "formats": FORMATS,
    "model_identity": {
        "attempt": 1,
        "agent_id": "a1b2",
        "fallback_used": "yes",
        "fallback_from": "claude-sonnet-5-6",
        "served_count": 2,
    },
}


def test_optional_groups_are_optional_and_each_validates_alone_and_together():
    assert tel.validate_record(reviewer_record()) == []
    for group, value in ALL_GROUPS.items():
        if group == "reconciliation":  # needs the lane it is computed from
            continue
        assert tel.validate_record(reviewer_record(**{group: value})) == [], group
    assert tel.validate_record(reviewer_record(**ALL_GROUPS)) == []
    # the required keys of the old record are still required with the new groups present
    bad = reviewer_record(**ALL_GROUPS)
    del bad["cost"]
    assert tel.validate_record(bad)
    # outcome records do not take the reviewer groups
    assert tel.validate_record(outcome_record(call_evidence=evidence()))


@pytest.mark.parametrize("group", ["call_evidence", "grader_evidence"])
def test_served_needs_gateway_proof_and_a_model(group):
    def check(**over):
        return tel.validate_record(reviewer_record(**{group: evidence(**over)}))

    assert check() == []
    for proof in ("label-only", "transcript", "none"):
        errors = check(proof=proof)
        assert errors and group in errors[0], proof
    assert check(served_model=None)
    for status in ("substituted", "unserved", "unknown"):
        assert check(status=status, proof="none", served_model=None) == [], status
    assert check(status="unknown", proof="transcript") == []
    assert check(status="maybe")
    # not "served", so only the proof vocabulary can reject this one
    assert check(status="unknown", proof="oracle", served_model=None)


def test_malformed_optional_groups_are_rejected_naming_the_group():
    cases = [
        ("call_evidence", {**evidence(), "extra": 1}),
        ("call_evidence", {"served_model": None, "proof": "none"}),
        ("call_evidence", evidence(served_model="two words")),
        ("call_evidence", evidence(served_model="x" * 65)),
        ("grader_evidence", "gateway"),
        ("token_lane", lane(tokens_in=True)),
        ("token_lane", lane(tokens_out=-1)),
        ("token_lane", lane(tokens_out=1.5)),
        ("token_lane", lane(lane="proxy")),
        ("token_lane", lane(usd=-0.1)),
        ("token_lane", lane(usd=True)),
        # not < 0, so only the finiteness check rejects these two; they would otherwise
        # be written as non-standard JSON and stored as NULL by SQLite
        ("token_lane", lane(usd=float("nan"))),
        ("token_lane", lane(usd=float("inf"))),
        # integers beyond 2**53: math.isfinite and SQLite's INTEGER binding raise on 10**400
        ("token_lane", lane(usd=10**400)),
        ("token_lane", lane(usd=2**53 + 1)),
        ("token_lane", lane(tokens_out=10**400)),
        ("token_lane", lane(tokens_in=2**53 + 1)),
        ("formats", {**FORMATS, "parser": "has spaces in it"}),
        ("formats", {"finding_format": "findings-v2", "parser": None}),
        ("model_identity", {**ALL_GROUPS["model_identity"], "attempt": -1}),
        ("model_identity", {**ALL_GROUPS["model_identity"], "served_count": "2"}),
        ("model_identity", {**ALL_GROUPS["model_identity"], "agent_id": "a b"}),
        ("model_identity", {**ALL_GROUPS["model_identity"], "fallback_from": "a/b"}),
        ("model_identity", {**ALL_GROUPS["model_identity"], "fallback_used": "maybe"}),
        ("model_identity", {"attempt": 1}),
    ]
    for group, value in cases:
        errors = tel.validate_record(reviewer_record(**{group: value}))
        assert errors and any(group in e for e in errors), (group, value)
    # The lane equals the cost counters, so the stored match recomputes and False == 0:
    # only the type check on delta_tokens can reject this record.
    errors = tel.validate_record(
        reviewer_record(
            token_lane=lane(),
            reconciliation={"status": "match", "delta_tokens": False},
        )
    )
    assert errors and any("reconciliation.delta_tokens" in e for e in errors)


def test_a_huge_number_is_an_invalid_line_and_never_crashes_validation_or_load(
    tmp_path,
):
    edge = reviewer_record(token_lane=lane(usd=2**53, tokens_out=2**53))
    assert tel.validate_record(edge) == []  # the largest accepted values
    d = tmp_path / "t"
    tel.append_record(d, reviewer_record())
    path = next((d / "records").rglob("b1-r1.jsonl"))
    huge = reviewer_record(
        record_id="f" * 32, token_lane=lane(usd=10**400, tokens_in=10**30)
    )
    with open(path, "a") as fh:
        fh.write(json.dumps(huge) + "\n")
    counts = tel.load(d, tmp_path / "t.sqlite")  # must not raise OverflowError
    assert counts["reviewer_runs"] == 1 and len(counts["invalid"]) == 1
    assert "token_lane" in counts["invalid"][0]


def test_reconcile_match():
    rec = reviewer_record(token_lane=lane(tokens_in=1, tokens_cache_read=2))
    assert tel.reconcile(rec) == {"status": "match", "delta_tokens": 0}
    rec["reconciliation"] = tel.reconcile(rec)
    assert tel.validate_record(rec) == []


def test_reconcile_mismatch_sums_each_counter_and_never_folds_cache_into_input():
    rec = reviewer_record(token_lane=lane(tokens_in=4, tokens_out=90))
    assert tel.reconcile(rec) == {"status": "mismatch", "delta_tokens": 3 + 10}
    swapped = reviewer_record(token_lane=lane(tokens_in=2, tokens_cache_read=1))
    assert tel.reconcile(swapped) == {"status": "mismatch", "delta_tokens": 2}
    rec["reconciliation"] = tel.reconcile(rec)
    assert tel.validate_record(rec) == []


def test_reconcile_unknown_when_a_lane_or_counter_is_missing_and_never_raises():
    assert tel.reconcile(reviewer_record()) == {
        "status": "unknown",
        "delta_tokens": None,
    }
    assert (
        tel.reconcile(reviewer_record(token_lane=lane(tokens_in=None)))["status"]
        == "unknown"
    )
    nulled = reviewer_record(token_lane=lane())
    nulled["cost"]["tokens_out"] = None
    assert tel.reconcile(nulled)["status"] == "unknown"
    for junk in ({}, 5, None, {"token_lane": 3, "cost": []}):
        assert tel.reconcile(junk)["status"] == "unknown"
    rec = reviewer_record(reconciliation={"status": "unknown", "delta_tokens": None})
    assert tel.validate_record(rec) == []


def test_a_stored_reconciliation_must_equal_the_recomputation():
    good = reviewer_record(token_lane=lane())  # all four counters equal: match
    assert (
        tel.validate_record(
            {**good, "reconciliation": {"status": "match", "delta_tokens": 0}}
        )
        == []
    )
    for claim in (
        {"status": "mismatch", "delta_tokens": 5},
        {"status": "unknown", "delta_tokens": None},
        {"status": "match", "delta_tokens": 7},
    ):
        errors = tel.validate_record({**good, "reconciliation": claim})
        assert errors and "reconciliation" in errors[0], claim
    # a match claimed without any lane to compare is also refused
    assert tel.validate_record(
        reviewer_record(reconciliation={"status": "match", "delta_tokens": 0})
    )


def test_usd_never_changes_the_reconciliation():
    without = reviewer_record(token_lane=lane(usd=None))
    priced = reviewer_record(token_lane=lane(usd=12.5))
    assert tel.reconcile(without) == tel.reconcile(priced)
    assert tel.validate_record(priced) == []


def test_format_provenance_present_and_absent_both_validate_unchanged():
    legacy = reviewer_record()
    with_formats = reviewer_record(formats=copy.deepcopy(FORMATS))
    assert tel.validate_record(legacy) == []
    assert tel.validate_record(with_formats) == []
    assert "formats" not in legacy
    assert with_formats["formats"] == FORMATS  # validation never rewrites a record
    # a format that is not recorded stays null; null labels are valid
    assert (
        tel.validate_record(
            reviewer_record(
                formats={"finding_format": None, "parser": None, "ledger_schema": None}
            )
        )
        == []
    )


def test_formats_take_the_shipped_names_and_one_optional_version_suffix():
    def check(**over):
        return tel.validate_record(reviewer_record(formats={**FORMATS, **over}))

    # the names issue 1002 shipped
    assert check() == []
    for name in ("review-ledger/1", "review-capture/1", "x/1234", "findings-v1"):
        assert check(ledger_schema=name) == [], name
    assert check(finding_format="findings-v1", parser="findings_v2.parse_block") == []
    for bad in (
        "../x",
        "a/b/c",
        "/review-ledger/1",
        "review-ledger/",
        "review-ledger/12345",
        "review-ledger/v1",
        "review-ledger//1",
        "review ledger/1",
        "review-ledger/1\n",
        "x" * 65 + "/1",
        "free text about the ledger",
    ):
        errors = check(ledger_schema=bad)
        assert errors and "formats.ledger_schema" in errors[0], bad
    # the slash belongs to the formats group only
    assert tel.validate_record(
        reviewer_record(call_evidence=evidence(served_model="claude/1"))
    )
    assert tel.validate_record(reviewer_record(context={"experiment": "a/1"}))
    assert tel.validate_record(reviewer_record(run_id="a/1"))


def test_new_groups_hold_labels_and_numbers_only_so_no_text_can_ride_along(tmp_path):
    rec = reviewer_record(**{**ALL_GROUPS, "record_id": "e" * 32})
    path = tel.append_record(tmp_path, rec)
    stored = path.read_text()
    for value in ("the worker deletes all of its rows", "free text with spaces"):
        assert value not in stored
        assert tel.validate_record(
            reviewer_record(
                call_evidence=evidence(served_model=value),
                formats={**FORMATS, "parser": value},
            )
        )


# ---------------------------------------------------------------- RP-9 persistence

OPTIONAL_VALUES = {
    "call_evidence_served_model": "claude-haiku-5-5",
    "call_evidence_proof": "gateway",
    "call_evidence_status": "served",
    "grader_evidence_served_model": "claude-sonnet-5-5",
    "grader_evidence_proof": "gateway",
    "grader_evidence_status": "served",
    "token_lane_lane": "gateway",
    "token_lane_tokens_in": 1,
    "token_lane_tokens_cache_read": 2,
    "token_lane_tokens_cache_write": 3,
    "token_lane_tokens_out": 100,
    "token_lane_usd": 0.25,
    "reconciliation_status": "match",
    "reconciliation_delta_tokens": 0,
    "formats_finding_format": "findings-v2",
    "formats_parser": "findings.parse_block",
    "formats_ledger_schema": "review-ledger/1",
    "model_identity_attempt": 1,
    "model_identity_agent_id": "a1b2",
    "model_identity_fallback_used": "yes",
    "model_identity_fallback_from": "claude-sonnet-5-6",
    "model_identity_served_count": 2,
}


def full_record(**over):
    groups = {**ALL_GROUPS, "token_lane": lane(usd=0.25)}
    return reviewer_record(record_id="c" * 32, reviewer_id="t3-2", **{**groups, **over})


def old_schema_db(path):
    """A reviewer_runs table as the code before RP-9 created it (no optional columns)."""
    optional = {col for col, _, _ in tel._optional_columns()}
    con = sqlite3.connect(path)
    cols = [c for c in tel._reviewer_columns() if c not in optional]
    con.execute(
        "CREATE TABLE reviewer_runs ("
        + ", ".join(
            f'"{c}"' + (" PRIMARY KEY" if c == "record_id" else "") for c in cols
        )
        + ")"
    )
    con.commit()
    con.close()
    return cols


def test_new_groups_survive_the_jsonl_append_unchanged(tmp_path):
    rec = full_record()
    path = tel.append_record(tmp_path, rec)
    stored = json.loads(path.read_text().splitlines()[-1])
    for group in ALL_GROUPS:
        assert stored[group] == rec[group], group


def test_every_optional_key_reads_back_from_sqlite_equal_to_what_was_appended(
    tmp_path,
):
    tel.append_record(tmp_path / "t", full_record())
    db = tmp_path / "t.sqlite"
    counts = tel.load(tmp_path / "t", db)
    assert counts["reviewer_runs"] == 1 and counts["invalid"] == []
    assert counts["reconciliation"] == {"match": 1, "mismatch": 0, "unknown": 0}
    con = sqlite3.connect(db)
    con.row_factory = sqlite3.Row
    row = con.execute("SELECT * FROM reviewer_runs").fetchone()
    assert set(OPTIONAL_VALUES) == {col for col, _, _ in tel._optional_columns()}
    for col, value in OPTIONAL_VALUES.items():
        assert row[col] == value, col


def test_legacy_records_store_null_in_every_optional_column_and_load_is_repeatable(
    tmp_path,
):
    tel.append_record(tmp_path / "t", reviewer_record())
    db = tmp_path / "t.sqlite"
    first = tel.load(tmp_path / "t", db)
    second = tel.load(tmp_path / "t", db)
    assert first["reviewer_runs"] == 1 and second["reviewer_runs"] == 0
    assert (
        first["reconciliation"]
        == second["reconciliation"]
        == {
            "match": 0,
            "mismatch": 0,
            "unknown": 0,
        }
    )
    con = sqlite3.connect(db)
    for col in OPTIONAL_VALUES:
        assert con.execute(f'SELECT "{col}" FROM reviewer_runs').fetchone() == (None,)


def test_a_database_made_before_the_optional_groups_loads_and_gains_the_columns(
    tmp_path,
):
    db = tmp_path / "old.sqlite"
    old_cols = old_schema_db(db)
    col_sql = ", ".join(f'"{c}"' for c in old_cols)
    legacy_row = tel._flatten_reviewer(reviewer_record())  # the pre-existing row
    con = sqlite3.connect(db)
    con.execute(
        f"INSERT INTO reviewer_runs ({col_sql}) VALUES ({', '.join('?' * len(old_cols))})",
        [tel._sql_value(legacy_row.get(c)) for c in old_cols],
    )
    con.commit()
    before = con.execute(f"SELECT {col_sql} FROM reviewer_runs").fetchall()
    con.close()
    tel.append_record(
        tmp_path / "t", reviewer_record()
    )  # the same record again: ignored
    tel.append_record(tmp_path / "t", full_record())
    counts = tel.load(tmp_path / "t", db)
    assert (
        counts["reviewer_runs"] == 1 and counts["invalid"] == []
    )  # only the new record
    con = sqlite3.connect(db)
    cols = [r[1] for r in con.execute("PRAGMA table_info(reviewer_runs)")]
    assert cols[: len(old_cols)] == old_cols  # the old column order is a prefix
    assert set(OPTIONAL_VALUES) <= set(cols)
    rows = con.execute(
        "SELECT record_id, call_evidence_status, formats_parser FROM reviewer_runs "
        "ORDER BY record_id"
    ).fetchall()
    assert rows == [
        ("a" * 32, None, None),
        ("c" * 32, "served", "findings.parse_block"),
    ]
    # the row that existed before is unchanged apart from the new, empty columns
    now = con.execute(
        f"SELECT {col_sql} FROM reviewer_runs WHERE record_id = ?", ("a" * 32,)
    ).fetchall()
    assert now == before


def test_new_groups_leave_model_scores_unchanged(tmp_path):
    def scores(records):
        d = tmp_path / f"t{len(list(tmp_path.iterdir()))}"
        for rec in records:
            tel.append_record(d, rec)
        db = d.with_suffix(".sqlite")
        tel.load(d, db)
        return sqlite3.connect(db).execute("SELECT * FROM model_scores").fetchall()

    legacy = [reviewer_record(), outcome_record()]
    mixed = legacy + [
        reviewer_record(record_id="d" * 32, reviewer_id="t3-3"),
        outcome_record(record_id="e" * 32, reviewer_record_id="d" * 32),
    ]
    only_new_fields = [
        reviewer_record(**ALL_GROUPS),
        outcome_record(),
    ]
    assert scores(only_new_fields) == scores(legacy)
    assert scores(mixed)[0][5] == 2  # n_runs: the two plain reviewer runs


def test_grader_evidence_adds_no_row_and_no_cohort_weight(tmp_path):
    plain = reviewer_record()
    graded = reviewer_record(grader_evidence=evidence(served_model="claude-sonnet-5-5"))

    def run(rec, name):
        d = tmp_path / name
        tel.append_record(d, rec)
        tel.append_record(d, outcome_record())
        db = tmp_path / f"{name}.sqlite"
        tel.load(d, db)
        con = sqlite3.connect(db)
        n = con.execute("SELECT COUNT(*) FROM reviewer_runs").fetchone()[0]
        view = con.execute(
            "SELECT n_runs, cost_per_confirmed_tp FROM model_scores"
        ).fetchall()
        return n, view

    assert run(graded, "graded") == run(plain, "plain") == (1, [(1, 100.0)])


def test_load_command_prints_the_old_keys_and_the_reconciliation_counts(tmp_path):
    d = tmp_path / "t"
    tel.append_record(d, reviewer_record())  # legacy record: no reconciliation
    tel.append_record(d, full_record())  # new record: a match
    res = CliRunner().invoke(
        telemetry_cmd.command,
        ["load", "--dir", str(d), "--db", str(tmp_path / "t.sqlite")],
    )
    assert res.exit_code == 0, res.output
    out = json.loads(res.output)
    assert out == {
        "reviewer_runs": 2,
        "outcomes": 0,
        "invalid": 0,
        "stratum_conflicts": 0,
        "reconciliation": {"match": 1, "mismatch": 0, "unknown": 0},
    }


SENTENCE = "the worker deletes all of its delivery-log rows"


@pytest.mark.parametrize(
    "rec",
    [
        reviewer_record(step=SENTENCE),
        reviewer_record(reviewer_id=SENTENCE),
        reviewer_record(supersedes=SENTENCE),
        reviewer_record(record_id=SENTENCE),
        reviewer_record(task={**reviewer_record()["task"], "specialization": SENTENCE}),
        reviewer_record(output={**reviewer_record()["output"], "verdict": SENTENCE}),
        reviewer_record(
            output={
                **reviewer_record()["output"],
                "by_severity": {"CRITICAL": 1, "MAJOR": 0, "MINOR": 1, SENTENCE: 1},
            }
        ),
        outcome_record(confirmed_tp=SENTENCE),
        reviewer_record(run_id="b1-r1\n"),
        reviewer_record(ts_utc="2026-11-10T12:00:00Z\n"),
    ],
)
def test_text_and_trailing_newlines_are_refused(rec):
    assert tel.validate_record(rec)


@pytest.mark.parametrize("bad", [2**64, -(2**64), float("nan"), float("inf")])
def test_numbers_sqlite_cannot_hold_are_refused(bad):
    for rec in (
        reviewer_record(step=bad),
        reviewer_record(round=bad),
        reviewer_record(context={"arm": bad}),
        outcome_record(confirmed_tp=bad),
    ):
        assert tel.validate_record(rec)


def test_load_reports_a_number_too_long_to_read(tmp_path):
    tel.append_record(tmp_path, outcome_record())
    (log,) = tmp_path.rglob("*.jsonl")
    with log.open("a") as fh:
        fh.write('{"n": ' + "9" * 5000 + "}\n")
    counts = tel.load(tmp_path, tmp_path / "t.db")
    assert counts["outcomes"] == 1 and len(counts["invalid"]) == 1


def test_load_upgrades_an_outcomes_table_without_stratum(tmp_path):
    tel.append_record(tmp_path, outcome_record())
    db = tmp_path / "old.db"
    con = sqlite3.connect(db)
    old = [c for c in tel.OUTCOME_COLUMNS if c != "stratum"]
    con.execute(
        "CREATE TABLE outcomes ("
        + ", ".join(
            f'"{c}"' + (" PRIMARY KEY" if c == "record_id" else "") for c in old
        )
        + ")"
    )
    con.commit()
    con.close()
    assert tel.load(tmp_path, db)["outcomes"] == 1
