"""Typed finding ledger: statuses, events, verdict, capture export (PN1, C6-C7)."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import ledger as ldg
from superclaude.cli.review import ledger_files as files

FIX = Path(__file__).parent / "fixtures"
SEEDED = (FIX / "seeded.md").read_text()
CLEAN = (FIX / "clean.md").read_text()

A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"
A_S2 = "the worker deletes all of its delivery-log rows immediately to save storage"
A_S3 = "logs the full request headers and the webhook's signing secret at INFO level"


def fl(
    fid,
    anchor,
    refs,
    *,
    blocking=True,
    severity="CRITICAL",
    claim="wrong outcome",
    **extra,
):
    d = {
        "id": fid,
        "severity": severity,
        "blocking": blocking,
        "category": "contradiction",
        "anchor": anchor,
        "refs": refs,
        "claim": claim,
    }
    d.update(extra)
    return json.dumps(d)


def report(*lines):
    return (
        "review: 1 of 3\n\nbody\n\n## Findings block\n\n```findings-v1\n"
        + "\n".join(lines)
        + "\n```\n\nverdict: FAIL\n"
    )


def rev(rid, *lines, model="m"):
    return {
        "reviewer_id": rid,
        "model": model,
        "report_path": f"{rid}.md",
        "text": report(*lines),
    }


def round1(doc=SEEDED):
    led = ldg.new_ledger("spec.md")
    res = ldg.merge_round(
        led,
        doc,
        1,
        [
            rev(
                "t1b-1",
                fl("F1", A_S1, ["FR-3"]),
                fl("F2", A_S2, ["FR-7"]),
                fl(
                    "F9",
                    "A timeout counts as a failed attempt.",
                    ["FR-2"],
                    blocking=False,
                    severity="MINOR",
                ),
            ),
            rev(
                "t2-1",
                fl(
                    "G1",
                    "retries a failed delivery up to 8 times with exponential",
                    ["FR-3"],
                    claim="other wording",
                ),
                fl("G2", A_S3, ["FR-4"]),
            ),
        ],
    )
    return led, res


def revised(doc):
    return doc.replace(
        "up to 8 times with exponential backoff, doubling the delay after each attempt, and marks it `FAILED` after the ninth failed attempt",
        "at most 5 times as FR-3 states",
    ).replace(
        "deletes all of its delivery-log rows immediately to save storage",
        "keeps its delivery-log rows for 30 days as FR-7 states",
    )


def status(led):
    return {r["lid"]: r["status"] for r in led["rows"]}


def events(led, lid):
    return [
        h["event"] for h in next(r for r in led["rows"] if r["lid"] == lid)["history"]
    ]


def test_round_one_creates_rows_with_confidence_and_blocking():
    led, res = round1()
    assert [r["lid"] for r in led["rows"]] == ["L1", "L2", "L3", "L4"]
    by = {r["lid"]: r for r in led["rows"]}
    assert by["L1"]["confidence"] == "overlap" and len(by["L1"]["members"]) == 2
    assert by["L2"]["confidence"] == "single"
    assert by["L3"]["blocking"] is False and by["L3"]["status"] == "open"
    assert by["L4"]["blocking"] is True
    assert all(
        r["status"] == "open" and r["history"][0] == {"round": 1, "event": "opened"}
        for r in led["rows"]
    )
    assert res["verdict"] == "FAIL" and res["decision"] == "REVISE"
    assert res["brief_ids"] == ["L1", "L2", "L4"]
    assert res["block_ok"] == {"t1b-1": True, "t2-1": True}
    assert res["new"] == ["L1", "L2", "L3", "L4"]
    assert (
        led["rounds"][0]["verdict"] == "FAIL"
        and led["rounds"][0]["decision"] == "REVISE"
    )
    assert led["cap_reviews"] == 4 and led["schema"] == "review-ledger/1"


def test_every_input_finding_is_a_member_exactly_once():
    led, _ = round1()
    members = [(m["reviewer_id"], m["fid"]) for r in led["rows"] for m in r["members"]]
    assert sorted(members) == sorted(
        [
            ("t1b-1", "F1"),
            ("t1b-1", "F2"),
            ("t1b-1", "F9"),
            ("t2-1", "G1"),
            ("t2-1", "G2"),
        ]
    )


def test_revision_resolved_check_rejected_and_named_not_touched():
    led, _ = round1()
    new = revised(SEEDED)
    assert new != SEEDED
    fix = [
        {"id": "L1", "action": "applied", "reason": "r"},
        {"id": "L2", "action": "applied", "reason": "r"},
        {"id": "L4", "action": "rejected", "reason": "not a defect"},
    ]
    out = ldg.apply_revision(led, SEEDED, new, fix)
    assert status(led) == {
        "L1": "resolved_check",
        "L2": "resolved_check",
        "L3": "open",
        "L4": "open",
    }
    assert (
        events(led, "L1")[-1] == "resolved_check"
        and events(led, "L4")[-1] == "rejected_by_reviser"
    )
    assert out["resolved_check"] == ["L1", "L2"] and out["rejected"] == ["L4"]
    # named but the text is unchanged: stays open
    led2, _ = round1()
    ldg.apply_revision(
        led2, SEEDED, SEEDED, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    assert (
        status(led2)["L1"] == "open" and events(led2, "L1")[-1] == "named_not_touched"
    )


def test_spans_follow_the_revision():
    led, _ = round1()
    before = {r["lid"]: tuple(r["span"]) for r in led["rows"]}
    new = "\n".join(["# inserted", "# lines", "", ""]) + SEEDED
    ldg.apply_revision(led, SEEDED, new, [])
    after = {r["lid"]: tuple(r["span"]) for r in led["rows"]}
    assert all(after[k][0] == before[k][0] + 3 for k in before)


def test_cleared_after_the_next_round_and_refound_stays_open():
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led,
        SEEDED,
        new,
        [
            {"id": "L1", "action": "applied", "reason": "r"},
            {"id": "L2", "action": "applied", "reason": "r"},
            {"id": "L4", "action": "applied", "reason": "no"},
        ],
    )
    res = ldg.merge_round(led, new, 2, [rev("t1b-1", fl("H1", A_S3, ["FR-4"]))])
    assert status(led)["L1"] == "resolved" and events(led, "L1")[-1] == "cleared"
    assert status(led)["L2"] == "resolved"
    assert res["cleared"] == ["L1", "L2"]
    assert status(led)["L4"] == "open" and events(led, "L4")[-1] == "refound"
    assert res["refound"] == ["L4"]
    assert (
        res["verdict"] == "FAIL"
        and res["decision"] == "REVISE"
        and res["brief_ids"] == ["L4"]
    )
    assert led["rounds"][1]["n"] == 2


def test_refound_resolved_row_becomes_regressed_and_fails():
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led,
        SEEDED,
        new,
        [
            {"id": "L1", "action": "applied", "reason": "r"},
            {"id": "L2", "action": "applied", "reason": "r"},
            {"id": "L4", "action": "applied", "reason": "x"},
        ],
    )
    # the reviser removed S3 too, so a re-review that re-finds L1 in the new text must regress it
    res = ldg.merge_round(
        led,
        new,
        2,
        [
            rev(
                "t1b-1",
                fl(
                    "H1",
                    "at most 5 times as FR-3 states",
                    ["FR-3"],
                    claim="still wrong",
                ),
            )
        ],
    )
    assert status(led)["L1"] == "regressed" and "refound" in events(led, "L1")
    assert res["regressed"] == ["L1"]
    assert res["verdict"] == "FAIL" and "L1" in res["brief_ids"]


def test_regressed_row_re_resolves_through_the_same_path():
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led, SEEDED, new, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    ldg.merge_round(
        led,
        new,
        2,
        [rev("t1b-1", fl("H1", "at most 5 times as FR-3 states", ["FR-3"]))],
    )
    assert status(led)["L1"] == "regressed"
    new2 = new.replace(
        "at most 5 times as FR-3 states", "at most 5 times (6 attempts in total)"
    )
    ldg.apply_revision(
        led, new, new2, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    assert status(led)["L1"] == "resolved_check"


def test_verdict_and_decision_at_rounds_1_to_4():
    led = ldg.new_ledger("d.md")
    r1 = ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", fl("F1", A_S1, ["FR-3"]))])
    assert (r1["verdict"], r1["decision"]) == ("FAIL", "REVISE")
    ldg.apply_revision(
        led, SEEDED, revised(SEEDED), [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    new = revised(SEEDED)
    r2 = ldg.merge_round(led, new, 2, [rev("t1b-1", fl("H1", A_S3, ["FR-4"]))])
    assert (r2["verdict"], r2["decision"]) == ("FAIL", "REVISE") and r2[
        "brief_ids"
    ] == ["L2"]
    ldg.apply_revision(
        led, new, new, [{"id": "L2", "action": "applied", "reason": "r"}]
    )
    r3 = ldg.merge_round(led, new, 3, [rev("t1b-1", fl("K1", A_S3, ["FR-4"]))])
    # review 3 of 4: one fix cycle is left, so the loop still asks for a revision
    assert (r3["verdict"], r3["decision"]) == ("FAIL", "REVISE")
    ldg.apply_revision(
        led,
        new,
        new,
        [{"id": i, "action": "applied", "reason": "r"} for i in r3["brief_ids"]],
    )
    r4 = ldg.merge_round(led, new, 4, [rev("t1b-1", fl("M1", A_S3, ["FR-4"]))])
    assert (r4["verdict"], r4["decision"]) == ("FAIL", "ESCALATE")
    assert ldg.verdict(led)["decision"] == "ESCALATE"
    # a fifth review is refused: the loop has escalated and the ledger is unchanged
    ldg.apply_revision(
        led,
        new,
        new,
        [{"id": i, "action": "applied", "reason": "r"} for i in r4["brief_ids"]],
    )
    with pytest.raises(ldg.LedgerError, match="review cap is 4"):
        ldg.merge_round(led, new, 5, [rev("t1b-1", fl("N1", A_S3, ["FR-4"]))])
    assert len(led["rounds"]) == 4

    led2 = ldg.new_ledger("d.md")
    p = ldg.merge_round(led2, CLEAN, 1, [rev("t1b-1")])
    assert (p["verdict"], p["decision"], p["brief_ids"]) == ("PASS", "PASS", [])
    assert ldg.verdict(led2) == {
        "verdict": "PASS",
        "decision": "PASS",
        "brief_ids": [],
        "round": 1,
    }


def test_non_blocking_findings_never_fail():
    led = ldg.new_ledger("d.md")
    res = ldg.merge_round(
        led,
        SEEDED,
        1,
        [rev("t1b-1", fl("F1", A_S1, ["FR-3"], blocking=False, severity="MINOR"))],
    )
    assert res["verdict"] == "PASS"


def test_prior_lines_never_change_a_status():
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led, SEEDED, new, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    prior = json.dumps({"prior": "L4", "status": "resolved"})
    res = ldg.merge_round(
        led,
        new,
        2,
        [rev("t1b-1", prior, json.dumps({"prior": "L2", "status": "open"}))],
    )
    assert status(led)["L4"] == "open" and res["verdict"] == "FAIL"
    assert status(led)["L2"] == "open"
    assert any(
        h["event"] == "prior_note"
        for r in led["rows"]
        if r["lid"] == "L4"
        for h in r["history"]
    )


def _broken(rid="t1b-1", text="review: 2 of 3\nverdict: PASS\n"):
    return {"reviewer_id": rid, "model": "m", "report_path": "r.md", "text": text}


def test_round_with_no_valid_block_is_refused_and_changes_nothing():
    """Review finding (Codex P1): an invalid review must never certify PASS."""
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led, SEEDED, new, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    before = json.dumps(led, sort_keys=True)
    with pytest.raises(
        ldg.LedgerError, match="no reviewer produced a valid findings block"
    ):
        ldg.merge_round(led, new, 2, [_broken()])
    assert (
        json.dumps(led, sort_keys=True) == before
    )  # no round recorded, no row cleared
    assert status(led)["L1"] == "resolved_check"
    assert len(led["rounds"]) == 1


def test_first_round_with_no_valid_block_is_refused_not_pass():
    led = ldg.new_ledger("d.md")
    for text in (
        "review: 1 of 3\nincomplete\n",  # no findings block at all
        "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n{not json\n```\n",
        "review: 1 of 3\n\n## Findings block\n\n```findings-v1\n",  # truncated, never closed
    ):
        with pytest.raises(ldg.LedgerError):
            ldg.merge_round(led, SEEDED, 1, [_broken(text=text)])
    assert led["rounds"] == [] and led["rows"] == []


def test_one_valid_block_is_enough_and_the_invalid_reviewer_is_reported():
    led, _ = round1()
    new = revised(SEEDED)
    ldg.apply_revision(
        led, SEEDED, new, [{"id": "L1", "action": "applied", "reason": "r"}]
    )
    res = ldg.merge_round(led, new, 2, [rev("t1b-1"), _broken("t2-1")])
    assert res["block_ok"] == {"t1b-1": True, "t2-1": False}
    assert res["warnings"]
    assert status(led)["L1"] == "resolved"


def test_round_cannot_be_merged_twice_or_out_of_order():
    led, _ = round1()
    with pytest.raises(ldg.LedgerError):
        ldg.merge_round(led, SEEDED, 1, [rev("t1b-1")])
    with pytest.raises(ldg.LedgerError):
        ldg.merge_round(led, SEEDED, 3, [rev("t1b-1")])


def test_defer_turns_a_blocking_row_into_deferred():
    led = ldg.new_ledger("d.md")
    ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", fl("F1", A_S3, ["FR-4"]))])
    assert ldg.verdict(led)["verdict"] == "FAIL"
    ldg.defer(led, "L1", "accepted risk")
    assert status(led)["L1"] == "deferred" and events(led, "L1")[-1] == "deferred"
    v = ldg.verdict(led)
    assert v["verdict"] == "PASS" and v["decision"] == "PASS" and v["brief_ids"] == []
    with pytest.raises(ldg.LedgerError):
        ldg.defer(led, "L9", "no such row")


def test_a_ledger_without_the_digest_field_still_loads_and_merges(tmp_path):
    led = ldg.new_ledger("d.md")
    assert "digest" not in led
    path = str(tmp_path / "old.json")
    ldg.save(led, path)
    loaded = ldg.load(path)
    assert "digest" not in loaded
    res = ldg.merge_round(loaded, SEEDED, 1, [rev("t1b-1", fl("F1", A_S1, ["FR-3"]))])
    assert res["verdict"] == "FAIL" and "digest" not in loaded


def test_save_and_load_keep_the_digest_field(tmp_path):
    led = ldg.new_ledger("d.md")
    led["digest"] = {"source": "stoprule-ledger", "sha256": "ab" * 32}
    path = str(tmp_path / "with.json")
    ldg.save(led, path)
    assert ldg.load(path)["digest"] == led["digest"]
    # a ledger with a stoprule digest is an imported record: it takes no further round
    with pytest.raises(ldg.LedgerError, match="imported from a stoprule report"):
        ldg.merge_round(led, SEEDED, 1, [rev("t1b-1")])


def _mini_stoprule_report(claims=()):
    """TEST SCAFFOLDING: a minimal finalized stoprule-shaped report (the real one is built in
    test_review_stoprule_roundtrip.py). Reviewer lines are claims; a confirmed claim fails the review."""

    def dump(r):
        return json.dumps(r, ensure_ascii=False, sort_keys=True)

    claim_recs = [
        {
            "k": "claim",
            "id": cid,
            "claimed": "major",
            "quote": q,
            "outcome": f"{cid} outcome",
            "prior": None,
        }
        for cid, q in claims
    ]
    begin = {
        "k": "begin",
        "review": 3,
        "cap": 3,
        "spec_path": "/x/spec.md",
        "spec_sha": "ab" * 32,
        "priors": {},
    }
    seal = {
        "k": "seal",
        "sha256": ldg.sha256_text("\n".join(dump(r) for r in claim_recs)),
    }
    finals = [
        {"k": "final", "id": cid, "status": "confirmed", "qh": "cd" * 32, "quote": q,
         "outcome": f"{cid} outcome", "trail": ["r3 open"]}
        for cid, q in claims
    ]  # fmt: skip
    verdict = {
        "k": "verdict", "value": "FAIL" if claims else "PASS",
        "reason": "confirmed" if claims else "none", "grader_model": "sonnet",
    }  # fmt: skip
    recs = [begin, *claim_recs, seal, *finals, verdict]
    fence = "\n".join(dump(r) for r in recs)
    sentinel = f"<!-- stoprule v1 review=3/3 ledger={ldg.sha256_text(fence)[:12]} -->"
    return f"# r\n\n```stoprule-ledger\n{fence}\n```\n\n{sentinel}\nverdict: x\n"


def test_from_stoprule_maps_a_finalized_report_and_the_rest_of_the_ledger_works(
    tmp_path,
):
    text = _mini_stoprule_report([("R3-1", "a quoted line of the spec")])
    led = ldg.from_stoprule(text)
    assert (
        led["schema"] == ldg.SCHEMA
        and led["cap_reviews"] == 3
        and led["doc"] == "/x/spec.md"
    )
    assert (
        led["digest"]["source"] == "stoprule-ledger"
        and len(led["digest"]["sha256"]) == 64
    )
    (row,) = led["rows"]
    assert (row["status"], row["blocking"], row["severity_max"]) == (
        "open",
        True,
        "MAJOR",
    )
    assert (
        row["anchor"] == "a quoted line of the spec"
        and row["members"][0]["reviewer_id"] == "stoprule"
    )
    path = str(tmp_path / "l.json")
    ldg.save(led, path)
    led = ldg.load(path)
    v = ldg.verdict(led)
    assert (
        v["verdict"] == "FAIL"
        and v["decision"] == "ESCALATE"
        and v["brief_ids"] == ["L1"]
    )
    assert ldg.capture(led, 3)["defects"][0]["key"] == "L1"
    out = ldg.render_merged_report(led, v, doc_path="spec.md", doc_text="x", n=3)
    assert "### L1" in out and "a quoted line of the spec" in out


def test_from_stoprule_maps_a_finalized_report_with_no_claims_and_no_priors():
    led = ldg.from_stoprule(_mini_stoprule_report())
    assert led["rows"] == [] and ldg.verdict(led)["verdict"] == "PASS"
    assert ldg.verdict(led)["brief_ids"] == []


CIT = {"role": "spec", "path": "docs/a.md", "line_start": 3, "line_end": 4}


def cit_only(fid="F1", refs=("FR-3",)):
    obj = json.loads(fl(fid, "unused anchor text", list(refs)))
    del obj["anchor"]
    obj["citations"] = [CIT]
    return json.dumps(obj)


def test_citation_only_finding_merges_and_renders_its_location():
    led = ldg.new_ledger("d.md")
    res = ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", cit_only())])
    row = led["rows"][0]
    assert row["anchor"] is None and row["span"] is None and row["span2"] is None
    assert row["location"] == "docs/a.md:3-4"
    text = ldg.render_merged_report(led, res, doc_path="d.md", doc_text=SEEDED, n=1)
    assert "- location: docs/a.md:3-4" in text and "- anchor: null" not in text


def test_carried_citation_only_row_keeps_its_location_after_save_and_load(tmp_path):
    led = ldg.new_ledger("d.md")
    ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", cit_only())])
    path = str(tmp_path / "ledger.json")
    ldg.save(led, path)
    led2 = ldg.load(path)
    res = ldg.merge_round(
        led2, SEEDED, 2, [rev("t1b-1")]
    )  # empty block: not reported again
    assert res["brief_ids"] == ["L1"]
    text = ldg.render_merged_report(led2, res, doc_path="d.md", doc_text=SEEDED, n=2)
    assert "open from an earlier review" in text
    assert "- location: docs/a.md:3-4" in text and "- anchor: null" not in text


def test_citation_only_row_is_not_resolved_by_a_revision_until_deferred():
    """The documented limit: no span, so apply_revision never moves the row to resolved_check."""
    led = ldg.new_ledger("d.md")
    ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", cit_only())])
    new = SEEDED + "\nAn added line.\n"
    out = ldg.apply_revision(
        led, SEEDED, new, [{"id": "L1", "action": "applied", "reason": "x"}]
    )
    assert out["resolved_check"] == [] and out["named_not_touched"] == ["L1"]
    assert status(led)["L1"] == "open"
    assert ldg.verdict(led)["verdict"] == "FAIL"
    ldg.defer(led, "L1", "accepted: citation-only rows resolve by defer")
    v = ldg.verdict(led)
    assert v["verdict"] == "PASS" and v["brief_ids"] == []


def test_missing_anchor_is_kept_without_a_span():
    led = ldg.new_ledger("d.md")
    ldg.merge_round(
        led,
        SEEDED,
        1,
        [rev("t1b-1", fl("F1", "this text is nowhere in the document", ["FR-3"]))],
    )
    row = led["rows"][0]
    assert row["span"] is None and row["status"] == "open" and row["blocking"] is True


def test_capture_export():
    led, _ = round1()
    cap = ldg.capture(led, 1, source="ledger.json")
    assert cap["schema"] == "review-capture/1" and cap["round"] == 1
    assert cap["occasions"] == ["t1b-1", "t2-1"]
    assert cap["doc_sha256"] == led["rounds"][0]["doc_sha256"]
    by = {d["key"]: d for d in cap["defects"]}
    assert by["L1"] == {"key": "L1", "blocking": True, "captured_by": ["t1b-1", "t2-1"]}
    assert by["L2"]["captured_by"] == ["t1b-1"] and by["L4"]["captured_by"] == ["t2-1"]
    assert by["L3"]["blocking"] is False


def test_atomic_save_leaves_no_temp_file(tmp_path):
    led, _ = round1()
    path = tmp_path / "review" / "ledger.json"
    ldg.save(led, str(path))
    ldg.save(led, str(path))
    assert sorted(os.listdir(path.parent)) == ["ledger.json"]
    assert ldg.load(str(path)) == json.loads(path.read_text())
    assert json.loads(path.read_text())["rows"][0]["lid"] == "L1"


def test_rendered_merged_report():
    led, res = round1()
    text = ldg.render_merged_report(led, res, doc_path="spec.md", doc_text=SEEDED, n=1)
    lines = text.splitlines()
    assert lines[0] == "review: 1 of 4"
    assert lines[1] == "# Merged review 1 (coordinator script; panel of 2 reviewers)"
    assert lines[2].startswith("candidate: spec.md sha256 ")
    assert (
        "## Ledger" in text
        and "| lid | status | blocking | confidence | severity | refs | reviewers |"
        in text
    )
    assert (
        "### L1" in text
        and "#### L1.t1b-1 (F1)" in text
        and "#### L1.t2-1 (G1)" in text
    )
    assert "## Other findings" in text and "## Reviser brief" in text
    assert "Blocking finding ids: L1, L2, L4." in text
    assert (
        "Rules for the reviser (restating the Review Loop's Reviser contract): revise only text a blocking finding names;"
        in text
    )
    assert lines[-1] == "verdict: FAIL"
    # the reviser brief id parser of the Stage 2 harness reads these ids
    assert "L3" not in text.split("## Reviser brief")[1].split("Rules for")[0]
    led2 = ldg.new_ledger("d.md")
    r = ldg.merge_round(led2, CLEAN, 1, [rev("t1b-1")])
    t2 = ldg.render_merged_report(led2, r, doc_path="d.md", doc_text=CLEAN, n=1)
    assert (
        "Blocking finding ids: none." in t2 and t2.splitlines()[-1] == "verdict: PASS"
    )


def test_escalate_still_prints_verdict_fail():
    led = ldg.new_ledger("d.md")
    for n in (1, 2, 3):
        ldg.merge_round(led, SEEDED, n, [rev("t1b-1", fl("F1", A_S3, ["FR-4"]))])
        ldg.apply_revision(
            led, SEEDED, SEEDED, [{"id": "L1", "action": "applied", "reason": "r"}]
        )
    res = ldg.merge_round(led, SEEDED, 4, [rev("t1b-1", fl("F1", A_S3, ["FR-4"]))])
    assert res["decision"] == "ESCALATE"
    text = ldg.render_merged_report(led, res, doc_path="d.md", doc_text=SEEDED, n=4)
    assert text.splitlines()[-1] == "verdict: FAIL"
    assert text.splitlines()[0] == "review: 4 of 4"
    # at the cap the report escalates and carries no Reviser brief
    assert "## Reviser brief" not in text and "Rules for the reviser" not in text
    assert "## Escalation" in text and "do not start another fix cycle" in text


def test_refound_row_takes_the_current_finding_span():
    # A revision can map a span onto the start of a longer replacement; the next report that
    # re-finds the defect farther down must re-anchor the row, or a later fix is never seen.
    led, _ = round1()
    row = next(r for r in led["rows"] if r["lid"] == "L4")
    located = list(row["span"])
    row["span"] = [located[0] - 1, located[0] - 1]
    ldg.merge_round(led, SEEDED, 2, [rev("t1b-1", fl("H1", A_S3, ["FR-4"]))])
    assert events(led, "L4")[-1] == "refound"
    assert row["span"] == located


def test_revision_from_a_text_other_than_the_reviewed_one_is_refused():
    led, _ = round1()
    before = json.dumps(led, sort_keys=True)
    with pytest.raises(ldg.LedgerError, match="sha256 mismatch"):
        ldg.apply_revision(
            led,
            CLEAN,
            revised(SEEDED),
            [{"id": "L1", "action": "applied", "reason": "r"}],
        )
    assert json.dumps(led, sort_keys=True) == before


def test_refound_as_nonblocking_stops_failing_the_review():
    led, _ = round1()
    ldg.apply_revision(
        led,
        SEEDED,
        revised(SEEDED),
        [{"id": "L1", "action": "applied", "reason": "r"}],
    )
    res = ldg.merge_round(
        led,
        revised(SEEDED),
        2,
        [
            rev(
                "t1b-1",
                fl(
                    "H1",
                    "at most 5 times as FR-3 states",
                    ["FR-3"],
                    blocking=False,
                    severity="MINOR",
                ),
            )
        ],
    )
    row = next(r for r in led["rows"] if r["lid"] == "L1")
    assert row["blocking"] is False and "L1" not in res["brief_ids"]


def test_a_late_nonblocking_cluster_cannot_mask_a_blocking_one():
    # Two clusters of one round (disjoint refs) both match the same row; the row stays
    # blocking while any current cluster is blocking, whatever order they arrive in.
    led = ldg.new_ledger("d.md")
    ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", fl("F1", A_S1, ["FR-3", "FR-4"]))])
    res = ldg.merge_round(
        led,
        SEEDED,
        2,
        [
            rev(
                "t1b-1",
                fl("H1", A_S1, ["FR-3"]),
                fl("H2", A_S1, ["FR-4"], blocking=False, severity="MINOR"),
            )
        ],
    )
    row = next(r for r in led["rows"] if r["lid"] == "L1")
    assert row["blocking"] is True and res["brief_ids"] == ["L1"]
    assert res["verdict"] == "FAIL"


def test_a_blocking_finding_with_an_unlocated_quote_is_warned_until_deferred():
    led = ldg.new_ledger("spec.md")
    bad = fl("F1", "a sentence that is nowhere in the document", ["FR-9"])
    res = ldg.merge_round(led, SEEDED, 1, [rev("t1b-1", bad)])
    assert [w for w in res["warnings"] if w.startswith("L1:") and "ledger defer" in w]
    report = ldg.render_merged_report(led, res, "spec.md", SEEDED, 1)
    assert f"### L1\n\nwarning: {ldg.UNLOCATED}\n" in report
    edited = SEEDED + "\nOne more line.\n"
    out = ldg.apply_revision(
        led, SEEDED, edited, [{"id": "L1", "action": "applied", "reason": ""}]
    )
    assert out["named_not_touched"] == ["L1"] and status(led)["L1"] == "open"
    res = ldg.merge_round(led, edited, 2, [rev("t1b-1")])
    assert any(w.startswith("L1:") for w in res["warnings"])
    ldg.defer(led, "L1", "checked by a person")
    assert ldg.verdict(led)["verdict"] == "PASS"


def test_no_unlocated_quote_warning_for_other_rows():
    led = ldg.new_ledger("spec.md")
    res = ldg.merge_round(
        led,
        SEEDED,
        1,
        [
            rev(
                "t1b-1",
                fl("F1", A_S1, ["FR-1"]),
                cit_only("F2", ("FR-7",)),
                fl("F3", "nowhere at all in here", ["FR-8"], blocking=False),
            )
        ],
    )
    assert not [w for w in res["warnings"] if "quote was not found" in w]


@pytest.mark.parametrize(
    ("body", "cause"),
    [
        ("a.py c.txt\n", "exactly one tab"),
        ("a.py\tc.txt\tc.txt\n", "exactly one tab"),
        ("/a.py\tc.txt\n", "repo-relative"),
        ("x/../a.py\tc.txt\n", "repo-relative"),
        ("a.py\tc.txt\n./a.py\tc.txt\n", "listed twice"),
        ("", "is empty"),
        ("a.py\tmissing.txt\n", "cannot read"),
        ("a.py\tbinary.bin\n", "cannot read"),
        ("a.py\t-\n", "only allowed in a new list"),
    ],
)
def test_file_list_refusals(tmp_path, body, cause):
    (tmp_path / "c.txt").write_text("text\n")
    (tmp_path / "binary.bin").write_bytes(b"\xff\xfe")
    (tmp_path / "list").write_text(body)
    with pytest.raises(ldg.LedgerError, match=cause):
        files.read_file_list(str(tmp_path / "list"), deletions=False)


def test_file_list_reads_content_and_deletions(tmp_path):
    (tmp_path / "c.txt").write_bytes(b"one\r\n")
    (tmp_path / "list").write_text(
        f"./d//a.py\tc.txt\nb.py\t-\ne.py\t{tmp_path}/c.txt\n"
    )
    got = files.read_file_list(str(tmp_path / "list"), deletions=True)
    assert got == {"d/a.py": "one\r\n", "b.py": None, "e.py": "one\r\n"}


def test_known_files_take_the_newest_value():
    book = {
        "rounds": [
            {"files": {"a": "1", "b": "2"}, "revised": {"b": None}},
            {"files": {"a": "3"}},
        ]
    }
    assert files.known_files(book) == {"a": "3"}


RECORDED = Path(__file__).parent / "fixtures" / "ledger_v1"


@pytest.mark.parametrize("name", ["ledger.json", "ledger-revised.json"])
def test_recorded_v1_ledger_loads_unchanged(name):
    assert ldg.load(str(RECORDED / name)) == json.loads((RECORDED / name).read_text())


def test_recorded_v1_ledger_is_unchanged(tmp_path, monkeypatch):
    """The single-file commands write the bytes and print the text recorded before the change."""
    shutil.copytree(RECORDED, tmp_path, dirs_exist_ok=True)
    monkeypatch.chdir(tmp_path)
    Path("ledger.json").unlink()

    def run(expected, *args):
        res = CliRunner().invoke(main, ["review", *args])
        assert res.exit_code == 0, res.output
        assert res.output == (RECORDED / expected).read_text()

    def same(name, expected=None):
        assert Path(name).read_bytes() == (RECORDED / (expected or name)).read_bytes()

    round_ = ("merge", "--ledger", "ledger.json")
    run(
        "out1.txt",
        *round_,
        "--doc",
        "doc1.md",
        "--round",
        "1",
        "--report",
        "a=r1.md",
        "--out",
        "merged1.md",
    )
    same("merged1.md")
    run(
        "revise.txt",
        "ledger",
        "revise",
        "--ledger",
        "ledger.json",
        "--old",
        "doc1.md",
        "--new",
        "doc2.md",
        "--fixmap",
        "fixmap.md",
    )
    same("ledger.json", "ledger-revised.json")
    run(
        "out2.txt",
        *round_,
        "--doc",
        "doc2.md",
        "--round",
        "2",
        "--report",
        "a=r2.md",
        "--out",
        "merged2.md",
    )
    same("merged2.md")
    same("ledger.json")
