"""`superclaude review debate` (issue 1042): stub replies, temporary files, no model call."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.review import debate_cmd as d
from superclaude.cli.review import findings as fnd
from superclaude.cli.review import ledger as led
from superclaude.cli.review import panel as pnl

AGENTS = Path(d.__file__).resolve().parents[2] / "agents"
TIERS = Path(d.__file__).with_name("data") / "review-tiers.default.json"
# One rule per paragraph, far enough apart that findings on different rules never group.
S = [f"The {w} worker keeps its own private queue of jobs." for w in "abcdefgh"]
TWICE = "Each queue is flushed before the worker stops."
DOC = "# Spec\n\n" + "".join(s + "\n" * 9 for s in S) + f"{TWICE}\n{TWICE}\n"


def finding(fid, blocking, anchor, **kw):
    out = {"id": fid, "severity": "MAJOR", "blocking": blocking, "claim": f"c {fid}"}
    return {**out, "category": "contradiction", "anchor": anchor, **kw}


def report(*lines):
    body = "".join(json.dumps(x) + "\n" for x in lines)
    return f"## Findings block\n\n```findings-v1\n{body}```\n"


def parsed(*texts):
    return [
        {"reviewer_id": f"r{n}", "findings": fnd.parse_block(t)["findings"]}
        for n, t in enumerate(texts, 1)
    ]


def select(*reviewers, env="gateway"):
    """Each argument is the list of one reviewer's findings (reviewers r1, r2, ...)."""
    reports = parsed(*(report(*lines) for lines in reviewers))
    models = d.seat_models(json.loads(TIERS.read_text()))
    return d.select(reports, DOC, env, models)


def reasons(left_out):
    return [x["reason"] for x in left_out]


DISPUTE = ([finding("F1", True, S[0])], [finding("F1", False, S[0])])


def test_t2_only_a_mixed_vote_between_reviewers_is_a_dispute():
    items, left = select(*DISPUTE)
    assert [(i["id"], i["reviewer_id"], i["finding_id"]) for i in items] == [
        ("Q1", "r1", "F1")
    ]
    assert [n["reviewer_id"] for n in items[0]["notes"]] == ["r2"] and left == []
    own_notes = [finding("F1", True, S[0]), finding("F2", False, S[0])]
    silent = [finding("F9", False, S[5])]
    assert select(own_notes, silent) == ([], [])
    assert select([finding("F1", True, S[0])], [finding("F1", True, S[0])]) == ([], [])


@pytest.mark.parametrize(
    "blocker, other, reason",
    [
        ({}, {"severity": "CRITICAL"}, "critical"),
        ({}, {"category": "data-loss"}, "protected-category"),
        ({}, {"category": "safety"}, "protected-category"),
        ({"severity": "CRITICAL", "category": "safety"}, {}, "critical"),
        ({"category": "other"}, {}, "other-category"),
        ({"anchor2": "words that are not in the document"}, {}, "unlocated"),
        ({"anchor2": TWICE}, {}, "repeated-quote"),
    ],
)
def test_t3_protected_and_unlocatable_blockers_are_left_out(blocker, other, reason):
    one = [finding("F1", True, S[0], refs=["R-1"]) | blocker]
    two = [finding("F1", False, S[0], refs=["R-1"]) | other]
    assert reasons(select(one, two)[1]) == [reason]


def test_t3_a_blocker_needs_a_direct_match_and_an_other_note_protects_nothing():
    chain = [
        finding("F1", True, S[0], refs=["R-1"]),
        finding("F2", False, S[0], refs=["R-1", "R-2"]),
    ]
    assert reasons(select(chain, [finding("F1", False, S[0], refs=["R-2"])])[1]) == [
        "no-direct-match"
    ]
    note = finding("F1", False, S[0], category="other")
    assert len(select(DISPUTE[0], [note])[0]) == 1


def test_t15_several_blockers_of_one_reviewer_and_agreed_blocking():
    two = [finding("F1", True, S[0]), finding("F2", True, S[0])]
    assert len(select(two, DISPUTE[1])[0]) == 2
    third = [finding("F1", True, S[0])]
    assert reasons(select(two, DISPUTE[1], third)[1]) == ["agreed-blocking"] * 3
    linked = [finding("F1", True, S[0], refs=["R-1"])]
    other = [finding("F1", True, S[0], refs=["R-2"])]
    both = [finding("F1", False, S[0], refs=["R-1", "R-2"])]
    assert reasons(select(linked, other, both)[1]) == ["agreed-blocking"] * 2


def test_t16_a_note_with_a_missing_or_repeated_quote_is_no_direct_match():
    cite = [{"role": "spec", "path": "a.md", "line_start": 1, "line_end": 1}]
    no_anchor = finding("F1", False, None, anchor2=S[0], citations=cite)
    repeated = finding("F1", False, S[0], anchor2=TWICE)
    for note in (no_anchor, repeated):
        items, left = select(DISPUTE[0], [note])
        assert items == [] and reasons(left) == ["no-direct-match"]


def test_t20_a_group_over_the_limit_is_skipped_and_a_later_one_still_runs():
    one = [finding(f"F{n}", True, S[0]) for n in range(4)]
    one += [finding(f"G{n}", True, S[2]) for n in range(2)]
    one += [finding("H1", True, S[4])]
    two = [finding(f"F{n}", False, S[n]) for n in (0, 2, 4)]
    items, left = select(one, two)
    assert [i["finding_id"] for i in items] == ["F0", "F1", "F2", "F3", "H1"]
    assert reasons(left) == ["over-limit"] * 2


def test_t21_environment_and_seat_names():
    assert reasons(select(*DISPUTE, env="anthropic-only")[1]) == ["environment"]
    reports = parsed(*(report(*x) for x in DISPUTE))
    assert reasons(d.select(reports, DOC, "gateway", {})[1]) == ["no-seat-model"]
    names = pnl.load_tiers(str(TIERS))["names"]
    for agent in d.SEAT_AGENTS.values():
        assert len([m for m in names if d.seat_agent(m) == agent]) == 1


def test_t23_both_seat_files_are_read_only():
    for agent in (d.ADVOCATE_SEAT, d.JUDGE_SEAT):
        assert "\ntools: Read, Grep, Glob\n" in (AGENTS / f"{agent}.md").read_text()


def test_groups_equal_the_groups_of_review_merge():
    texts = [
        report(finding("F1", True, S[0]), finding("F2", True, S[2])),
        report(finding("F1", False, S[0]), finding("F2", True, S[2])),
        report(finding("F1", False, S[6], refs=["R-1"])),
    ]
    reports = parsed(*texts)
    merged = led.merge_round(
        led.new_ledger("spec.md"),
        DOC,
        1,
        [{"reviewer_id": f"r{n}", "text": t} for n, t in enumerate(texts, 1)],
    )
    assert [[(m["_reviewer"], m["id"]) for m in g] for g in d.groups(reports, DOC)] == [
        [(m["reviewer_id"], m["fid"]) for m in c["members"]] for c in merged["clusters"]
    ]


def resolution(*ids):
    reviewers = [{"reviewer_id": i} for i in ids]
    env = {"schema": pnl.RESOLUTION_SCHEMA, "environment": "gateway"}
    return {**env, "reviewers": reviewers}


def write_reports(tmp_path, *texts):
    pairs = []
    for n, text in enumerate(texts, 1):
        (tmp_path / f"r{n}.md").write_bytes(text.encode("utf-8"))
        pairs.append(f"r{n}={tmp_path / f'r{n}.md'}")
    return pairs


def refusal(code, pairs, res):
    with pytest.raises(d.Refused) as exc:
        d.read_reports(pairs, res)
    assert exc.value.code == code and exc.value.message.startswith(code)


def test_reports_are_checked_before_any_selection(tmp_path):
    good = report(*DISPUTE[0])
    a, b = write_reports(tmp_path, good, good)
    res = resolution("r1", "r2")
    assert len(d.read_reports([a, b], res)) == 2
    unsafe = f"../x={tmp_path / 'r2.md'}"
    for pairs in ([a], [a, a], [a, unsafe], [a, "r2="], [a, f"r2={tmp_path / 'no'}"]):
        refusal("E-REPORT", pairs, res)
    refusal("E-RESOLUTION", [a, b], resolution("r1"))
    refusal("E-RESOLUTION", [a, b], {"reviewers": []})


def test_t24_a_cut_off_block_refuses_also_outside_any_dispute(tmp_path):
    cut = report(finding("F1", False, S[7])).rsplit("```", 1)[0]
    pairs = write_reports(tmp_path, *(report(*x) for x in DISPUTE), cut)
    refusal("E-REPORT", pairs, resolution("r1", "r2", "r3"))


def test_a_lone_surrogate_escape_in_a_finding_refuses(tmp_path):
    bad = report(finding("F1", False, S[0], claim="c \ud800"))
    pairs = write_reports(tmp_path, report(*DISPUTE[0]), bad)
    with pytest.raises(d.Refused, match="E-REPORT: .*surrogates not allowed"):
        d.read_reports(pairs, resolution("r1", "r2"))
