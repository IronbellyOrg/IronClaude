"""Round trip: a finalized spec-panel-stoprule report maps into review-ledger/1 (issue 1002, RP-5).

The report is built with stoprule.py's own commands (begin, seal, apply-grades, finalize) from the real
control-r1 files in tests/skills/fixtures/stoprule/ctl-r1/. Only the review-2 report that carries the
two prior findings is scaffolding (tests/review/fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json).
Nothing under tests/skills/ or src/superclaude/skills/ is changed; stoprule.py is loaded by path.

Tests:
- test_round_trip_ledger_verdict_capture_and_counts
- test_status_map_for_priors_and_claims
- test_empty_report_maps_to_a_pass_ledger
- refusals, one per case: test_refuses_a_report_with_no_fence, test_refuses_an_unclosed_fence,
  test_refuses_a_non_json_line, test_refuses_a_report_with_no_sentinel, test_refuses_a_wrong_digest,
  test_refuses_an_unsealed_ledger, test_refuses_a_claim_edited_after_the_seal_and_check_agrees,
  test_refuses_a_report_that_is_not_finalized, test_refuses_an_unconfirmed_claim,
  test_refuses_a_real_unclaimed_audit_hunk (alone and with a confirmed claim),
  test_refuses_an_uncovered_hunk_record (alone and with a confirmed claim),
  test_refuses_a_fail_incomplete_verdict_with_no_hunk_record,
  test_refuses_a_verdict_that_does_not_follow_from_the_rows
- test_review_cap_agrees_between_stoprule_and_the_ledger
- test_an_imported_ledger_does_not_take_a_next_round
"""

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

from superclaude.cli.review import ledger as ldg

_SKILL = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-spec-panel-stoprule-protocol"
)
_SCRIPT = _SKILL / "scripts/stoprule.py"
_spec = importlib.util.spec_from_file_location("stoprule_roundtrip_sr", _SCRIPT)
sr = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sr)

CANARIES = _SKILL / "refs/canaries.json"
RUBRIC_TEXT = (_SKILL / "refs/rubric.md").read_text(encoding="utf-8")
CTL = Path(__file__).resolve().parents[1] / "skills/fixtures/stoprule/ctl-r1"
PRIORS = json.loads(
    (
        Path(__file__).resolve().parent
        / "fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json"
    ).read_text(encoding="utf-8")
)
BLOCKING_CLAIMS = ("R3-1", "R3-2")
OUTCOME = "An implementer following this sentence builds a kiosk that releases the locker twice and double charges the rider."


def run(*args, cwd=None):
    proc = subprocess.run(
        [sys.executable, str(_SCRIPT), *map(str, args)],
        capture_output=True,
        text=True,
        cwd=cwd,
    )
    return proc.returncode, proc.stdout + proc.stderr


def records_of(report, kind):
    return [
        r for r in sr.load_ledger(report.read_text(encoding="utf-8")) if r["k"] == kind
    ]


def add_reviewer_lines(report, records):
    lines = report.read_text(encoding="utf-8").splitlines()
    a, b = sr.ledger_bounds(lines)
    lines[b:b] = [json.dumps(r) for r in records]
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def seal(report, spec):
    code, out = run("seal", "--report", report, "--spec", spec)
    if code == 3:  # repairable first seal: the second seal is final
        code, out = run("seal", "--report", report, "--spec", spec)
    assert code == 0, out


def grade_all(report, tmp_path, decide):
    records = sr.load_ledger(report.read_text(encoding="utf-8"))
    for batch in sr.build_batches(records, CANARIES):
        lines = []
        for cid, item in batch["map"].items():
            value = item["answer"] if "canary" in item else decide(item["claim"])
            lines.append(
                json.dumps(
                    {
                        "cid": cid,
                        "blocking": value,
                        "q2": "na",
                        "why": "graded under B1 to B3",
                    }
                )
            )
        reply = tmp_path / f"reply-{batch['batch']}.txt"
        reply.write_text("\n".join(lines) + "\n", encoding="utf-8")
        code, out = run(
            "apply-grades",
            "--report",
            report,
            "--batch",
            batch["batch"],
            "--reply",
            reply,
        )
        assert code == 0, out


def audit_none_real(report, tmp_path):
    items = sr.audit_items(sr.load_ledger(report.read_text(encoding="utf-8")))
    reply = tmp_path / "audit-reply.txt"
    reply.write_text(
        "\n".join(
            json.dumps({"aid": a, "real": False, "why": "not blocking"}) for a in items
        )
        + "\n",
        encoding="utf-8",
    )
    code, out = run("apply-audit", "--report", report, "--reply", reply)
    assert code == 0, out


def scaffold_review2_report(path, v2_text):
    """TEST SCAFFOLDING: a review-2 report with a coherent ledger whose two findings are confirmed."""
    sha = hashlib.sha256
    recs = [
        {
            "k": "begin",
            "v": 1,
            "review": 2,
            "cap": 4,
            "nonce": "0" * 16,
            "spec_sha": sha(v2_text.encode()).hexdigest(),
            "spec_bytes": len(v2_text.encode()),
            "baseline_sha": None,
            "rubric_sha": sha(RUBRIC_TEXT.encode()).hexdigest(),
            "rubric1": sha(RUBRIC_TEXT.encode()).hexdigest(),
            "ratchet": "off",
            "changed": [],
            "hunks": [],
            "priors": {},
            "history": [],
        }
    ]
    finals = PRIORS["finals"]
    for f in finals:
        recs.append(
            {
                "k": "claim",
                "id": f["id"],
                "claimed": "major",
                "quote": f["quote"],
                "span": f["quote"][:20],
                "outcome": f["outcome"],
                "evidence": [],
                "prior": None,
                "sites": [],
            }
        )
    for f in finals:
        recs.append(
            {
                "k": "mark",
                "id": f["id"],
                "form_ok": True,
                "issues": [],
                "late": False,
                "anchor": "off",
                "quote_lines": [1],
                "verified": [],
                "oh": sr.sha256_text(sr.norm(f["outcome"])),
                "qh": sr.sha256_text(sr.norm(f["quote"])),
            }
        )
    recs.append({"k": "seal", "sha256": "", "final_pass": 1})
    for f in finals:
        recs.append(
            {
                "k": "grade",
                "id": f["id"],
                "blocking": True,
                "q2": "na",
                "why": "fixture grade",
                "batch": "B1",
            }
        )
    for f in finals:
        recs.append(
            {
                "k": "final",
                "id": f["id"],
                "status": "confirmed",
                "oh": sr.sha256_text(sr.norm(f["outcome"])),
                "qh": sr.sha256_text(sr.norm(f["quote"])),
                "quote": f["quote"],
                "outcome": f["outcome"],
                "sites": [],
                "first": 2,
                "trail": ["r2 open"],
            }
        )
    body = [
        "# scaffold review-2 report (test scaffolding)",
        "",
        sr.FENCE_OPEN,
        *[json.dumps(r) for r in recs],
        sr.FENCE_CLOSE,
        "",
        f"<!-- stoprule v1 review=2/4 spec={sha(v2_text.encode()).hexdigest()[:12]} "
        f"rubric={sha(RUBRIC_TEXT.encode()).hexdigest()[:12]} confirmed=2 late=0 minor=0 unconfirmed=0 "
        "reason=confirmed pre_audit=na brief=FAIL grader_model=sonnet ratchet=off ledger=000000000000 -->",
        "verdict: FAIL",
    ]
    path.write_text("\n".join(body) + "\n", encoding="utf-8")
    return path


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    """A finalized review-3 report (9 claims, 2 priors) and a finalized empty review-1 report."""
    tmp = tmp_path_factory.mktemp("stoprule_roundtrip")
    v2 = (CTL / "spec-v2.md").read_text(encoding="utf-8")
    v3 = (CTL / "spec-v3.md").read_text(encoding="utf-8")
    base = tmp / "spec-v2.md"
    base.write_text(v2, encoding="utf-8")
    spec = tmp / "spec-v3.md"
    spec.write_text(v3, encoding="utf-8")
    prior = scaffold_review2_report(tmp / "scaffold-review2.md", v2)
    report = tmp / "review3.md"
    code, out = run(
        "begin",
        "--report",
        report,
        "--spec",
        spec,
        "--re-review",
        prior,
        "--baseline",
        base,
    )
    assert code == 0, out
    claims = [
        json.loads(x)
        for x in (CTL / "review3-claims.jsonl").read_text(encoding="utf-8").splitlines()
        if x.strip()
    ]
    v2_lines = set(v2.splitlines())
    control_line = next(
        x for x in v3.splitlines() if len(x) > 60 and x in v2_lines and v3.count(x) == 1
    )
    control = dict(claims[0], id="CTRL-1", quote=control_line[:120].rstrip(), span=None)
    control["span"] = control["quote"][:20]
    control["outcome"] = OUTCOME
    hunks = records_of(report, "begin")[0]["hunks"]
    checked = [{"k": "checked", "lines": f"{h['new'][0]}-{h['new'][1]}"} for h in hunks]
    prior_lines = [
        {
            "k": "prior",
            "id": "R2-1",
            "status": "resolved",
            "resolved_by": PRIORS["resolved"]["R2-1"],
        },
        {"k": "prior", "id": "R2-2", "status": "open", "resolved_by": None},
    ]
    add_reviewer_lines(report, claims + [control] + checked + prior_lines)
    seal(report, spec)
    grade_all(report, tmp, lambda cid: cid in BLOCKING_CLAIMS)
    code, out = run("finalize", "--report", report)
    assert code == 0, out
    code, out = run("check", "--report", report)
    assert code == 0, out

    empty_spec = tmp / "spec-empty.md"
    empty_spec.write_text(v2, encoding="utf-8")
    empty = tmp / "empty.md"
    code, out = run("begin", "--report", empty, "--spec", empty_spec)
    assert code == 0, out
    seal(empty, empty_spec)
    audit_none_real(empty, tmp)
    code, out = run("finalize", "--report", empty)
    assert code == 0, out
    code, out = run("check", "--report", empty)
    assert code == 0, out
    return {
        "report": report,
        "text": report.read_text(encoding="utf-8"),
        "empty": empty.read_text(encoding="utf-8"),
        "claim_ids": {c["id"] for c in claims} | {"CTRL-1"},
        "tmp": tmp,
    }


def rewrap(text, mutate):
    """Edit the ledger records, then keep the sentinel's ledger= value in step so only the edit is wrong."""
    lines = text.splitlines()
    a = lines.index("```stoprule-ledger")
    b = next(j for j in range(a + 1, len(lines)) if lines[j].strip() == "```")
    recs = [json.loads(x) for x in lines[a + 1 : b] if x.strip()]
    recs = mutate(recs)
    body = [sr.dump(r) for r in recs]
    lines[a + 1 : b] = body
    digest = hashlib.sha256("\n".join(body).encode("utf-8")).hexdigest()
    return re.sub(
        r"ledger=[0-9a-f]{12}", f"ledger={digest[:12]}", "\n".join(lines) + "\n"
    )


def refused(text, case):
    with pytest.raises(ldg.StopruleMapError) as exc:
        ldg.from_stoprule(text)
    assert str(exc.value).startswith(case + ":"), str(exc.value)


# --- the round trip and the status map ----------------------------------------------------


def test_round_trip_ledger_verdict_capture_and_counts(built, tmp_path):
    text = built["text"]
    led = ldg.from_stoprule(text)
    path = str(tmp_path / "ledger.json")
    ldg.save(led, path)
    led = ldg.load(path)
    fence = "\n".join(
        x
        for x in text.split("```stoprule-ledger\n")[1].split("\n```")[0].splitlines()
        if x.strip()
    )
    assert led["digest"] == {
        "source": "stoprule-ledger",
        "sha256": hashlib.sha256(fence.encode("utf-8")).hexdigest(),
    }
    v = ldg.verdict(led)
    # review 3 of 4: one fix cycle is left, so the ledger asks for a revision
    assert v["verdict"] == "FAIL" and v["decision"] == "REVISE" and v["round"] == 3
    assert ldg.capture(led, 3)["defects"]
    records = sr.load_ledger(text)
    vrec = next(r for r in records if r["k"] == "verdict")
    from_claims = [r for r in led["rows"] if r["source_id"] in built["claim_ids"]]
    open_blocking = [r for r in from_claims if r["blocking"] and r["status"] == "open"]
    assert len(open_blocking) == vrec["counts"]["confirmed"] == len(BLOCKING_CLAIMS)
    cm = [r for r in from_claims if r["severity_max"] in ("CRITICAL", "MAJOR")]
    assert len(cm) == sr.label_counts(records)["m0_label_cm"] == len(built["claim_ids"])
    assert all(r["severity_max"] in ldg._SEV_RANK for r in led["rows"])


def test_status_map_for_priors_and_claims(built):
    by_source = {r["source_id"]: r for r in ldg.from_stoprule(built["text"])["rows"]}
    assert (by_source["R2-1"]["status"], by_source["R2-1"]["blocking"]) == (
        "resolved",
        False,
    )
    assert (by_source["R2-2"]["status"], by_source["R2-2"]["blocking"]) == (
        "open",
        True,
    )
    assert (by_source["R3-3"]["status"], by_source["R3-3"]["blocking"]) == (
        "open",
        False,
    )
    assert (by_source["CTRL-1"]["status"], by_source["CTRL-1"]["blocking"]) == (
        "open",
        False,
    )
    assert by_source["R3-1"]["blocking"] is True


def test_empty_report_maps_to_a_pass_ledger(built):
    led = ldg.from_stoprule(built["empty"])
    assert led["rows"] == [] and ldg.verdict(led)["verdict"] == "PASS"
    assert ldg.verdict(led)["brief_ids"] == []
    assert (
        led["digest"]["source"] == "stoprule-ledger"
        and len(led["digest"]["sha256"]) == 64
    )


# --- named refusals ----------------------------------------------------------------------


def test_refuses_a_report_with_no_fence(built):
    text = built["text"].replace("```stoprule-ledger", "```text")
    refused(text, "no-fence")


def test_refuses_an_unclosed_fence(built):
    lines = built["text"].splitlines()
    a = lines.index("```stoprule-ledger")
    b = next(j for j in range(a + 1, len(lines)) if lines[j].strip() == "```")
    del lines[b]
    refused("\n".join(lines) + "\n", "unclosed-fence")


def test_refuses_a_non_json_line(built):
    text = built["text"].replace(
        "```stoprule-ledger\n", "```stoprule-ledger\nnot json\n", 1
    )
    refused(text, "non-json-line")


def test_refuses_a_report_with_no_sentinel(built):
    text = "\n".join(
        x for x in built["text"].splitlines() if not x.startswith("<!-- stoprule v1 ")
    )
    refused(text, "no-sentinel")


def test_refuses_a_wrong_digest(built):
    text = re.sub(r"ledger=[0-9a-f]{12}", "ledger=000000000000", built["text"])
    refused(text, "digest-mismatch")


def test_refuses_an_unsealed_ledger(built):
    refused(
        rewrap(built["text"], lambda recs: [r for r in recs if r["k"] != "seal"]),
        "unsealed",
    )


def test_refuses_a_claim_edited_after_the_seal_and_check_agrees(built):
    def edit(recs):
        claim = next(r for r in recs if r["k"] == "claim")
        claim["outcome"] = claim["outcome"] + " edited"
        return recs

    text = rewrap(built["text"], edit)
    refused(text, "seal-mismatch")
    edited = built["tmp"] / "edited.md"
    edited.write_text(text, encoding="utf-8")
    code, out = run("check", "--report", edited)
    assert code == 6, out


def test_refuses_a_report_that_is_not_finalized(built):
    refused(
        rewrap(built["text"], lambda recs: [r for r in recs if r["k"] != "verdict"]),
        "not-finalized",
    )


def test_refuses_an_unconfirmed_claim(built):
    def edit(recs):
        next(r for r in recs if r["k"] == "final" and r["id"] == "R3-3")["status"] = (
            "unconfirmed"
        )
        return recs

    refused(rewrap(built["text"], edit), "unmappable-status")


@pytest.mark.parametrize("base", ["empty", "text"])
def test_refuses_a_real_unclaimed_audit_hunk(built, base):
    def edit(recs):
        return recs + [
            {"k": "audit", "hunk": [3, 4], "real": True, "why": "real defect"}
        ]

    refused(rewrap(built[base], edit), "audit-hunk")


@pytest.mark.parametrize("base", ["empty", "text"])
def test_refuses_an_uncovered_hunk_record(built, base):
    def edit(recs):
        return recs + [{"k": "uncovered", "hunk": [3, 4]}]

    refused(rewrap(built[base], edit), "uncovered-hunk")


def test_refuses_a_fail_incomplete_verdict_with_no_hunk_record(built):
    def edit(recs):
        v = next(r for r in recs if r["k"] == "verdict")
        v["value"], v["reason"] = "FAIL", "incomplete"
        return recs

    refused(rewrap(built["empty"], edit), "incomplete-verdict")


def test_refuses_a_verdict_that_does_not_follow_from_the_rows(built):
    def edit(recs):
        next(r for r in recs if r["k"] == "verdict")["value"] = "PASS"
        return recs

    refused(rewrap(built["text"], edit), "verdict-mismatch")


# --- the shared cap and the limit of the import -------------------------------------------


def test_review_cap_agrees_between_stoprule_and_the_ledger(built):
    cap = (
        sr.build_parser()
        .parse_args(["begin", "--report", "r.md", "--spec", "s.md"])
        .cap
    )
    assert cap == ldg.new_ledger("d")["cap_reviews"] == 4
    assert "at most 3 fix cycles (4 reviews)" in sr.CAP_SENTENCE
    led = ldg.new_ledger("d")
    assert ldg._decision(led, "FAIL", 4) == "ESCALATE"
    assert ldg._decision(led, "FAIL", 3) == "REVISE"
    assert ldg.from_stoprule(built["text"])["cap_reviews"] == cap


def test_an_imported_ledger_does_not_take_a_next_round(built):
    led = ldg.from_stoprule(built["text"])
    reviewer = {"reviewer_id": "r1", "model": "m", "report_path": None, "text": ""}
    for n in (2, 4):  # 2 is len(rounds)+1 and would sit before the imported round 3
        with pytest.raises(ldg.LedgerError, match="imported from a stoprule report"):
            ldg.merge_round(led, "doc", n, [reviewer])
    assert [r["n"] for r in led["rounds"]] == [3]


@pytest.mark.parametrize("key", ["review", "cap"])
@pytest.mark.parametrize("value", [None, "three"])
def test_refuses_a_begin_record_without_integer_counts(built, key, value):
    def edit(recs):
        begin = next(r for r in recs if r["k"] == "begin")
        if value is None:
            del begin[key]
        else:
            begin[key] = value
        return recs

    refused(rewrap(built["empty"], edit), "bad-begin")


@pytest.mark.parametrize("counts", [(0, 4), (1, 0), (5, 4)])
def test_refuses_a_review_number_outside_the_cap(built, counts):
    def edit(recs):
        begin = next(r for r in recs if r["k"] == "begin")
        begin["review"], begin["cap"] = counts
        return recs

    refused(rewrap(built["empty"], edit), "bad-begin")
