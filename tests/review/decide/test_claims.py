"""The claim check of the Decide pipeline (Task 17). Invented material only."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import claims

# with the title and the two questions, a card of these has forty claims
FACTS = [f"Fact {n} holds for the shed." for n in range(37)]


def card(card_id: str, **over: Any) -> dict[str, Any]:
    return {
        "id": card_id,
        "title": "Shed colour",
        "question": "Which colour?",
        "constraints": FACTS,
        "answer_question": "What should the shed be?",
        **over,
    }


@pytest.fixture
def run(tmp_path: Path) -> Path:
    (tmp_path / "cards").mkdir()
    write_card(tmp_path, card("d1"))
    (tmp_path / "evidence.json").write_text(
        json.dumps(
            {
                "entries": [
                    {
                        "id": "e1",
                        "snapshot": "snapshots/e1.txt",
                        "source": "/invented/a.md",
                        "quotation": "The shed is to be green.",
                    }
                ]
            }
        )
    )
    (tmp_path / "run-record.jsonl").write_text(
        json.dumps({"stage": "debate", "context": "agent-1"})
        + "\n"
        + json.dumps({"stage": "debate", "note": "a line without a context"})
        + "\n"
    )
    return tmp_path


def write_card(run: Path, data: dict[str, Any]) -> None:
    (run / "cards" / f"{data['id']}.json").write_text(json.dumps(data))


def read(run: Path, name: str) -> Any:
    return json.loads((run / name).read_text())


def reply(run: Path, **status: str) -> str:
    """One row per extracted claim, `supported` unless `status` names the claim id."""
    rows = []
    for claim in read(run, "claims.json")["claims"]:
        said = status.get(claim["id"].replace("-", "_"), "supported")
        rows.append(
            {
                "id": claim["id"],
                "source": "e1",
                "method": "read",
                "revision": "none",
                "checked": [{"item": claim["text"], "status": said}],
                "status": said,
                "effect": "none",
                "correction": "" if said == "supported" else "say otherwise",
            }
        )
    return json.dumps({"claims": rows})


def cli(*args: str) -> int:
    with pytest.raises(SystemExit) as done:
        claims.claims_main(list(args))
    return done.value.code


def test_removing_one_claim_row_among_forty_fails_coverage(run, capsys):
    assert claims.extract(run) == {"d1": 40}
    rows = json.loads(reply(run))["claims"]
    short = json.dumps({"claims": rows[:17] + rows[18:]})
    with pytest.raises(claims.ClaimsError, match="E-CLAIMS-COVERAGE.*d1-18"):
        claims.check(run, short, "agent-2")
    assert read(run, "checks.json")["cards"]["d1"]["state"] == "pending"
    (run / "reply.json").write_text(short)
    args = ("check", "--dir", str(run), "--reply", str(run / "reply.json"))
    assert cli(*args, "--context", "agent-2") == 1
    assert "E-CLAIMS-COVERAGE" in capsys.readouterr().err


def test_a_contradicted_card_goes_back_twice_and_is_then_blocked(run, capsys):
    write_card(run, card("d2"))
    write_card(run, card("d3"))
    (run / "edges.json").write_text(
        json.dumps(
            {
                "edges": [
                    {"card": "d3", "depends_on": "d2", "premise": "p"},
                    {"card": "d2", "depends_on": "d1", "premise": "p"},
                ]
            }
        )
    )
    args = ("check", "--dir", str(run), "--reply", str(run / "reply.json"))
    for turn, (code, state) in enumerate(
        ((3, "repair"), (3, "repair"), (20, "blocked"))
    ):
        assert cli("extract", "--dir", str(run)) == 0
        assert [c for c in read(run, "claims.json")["claims"] if c["card"] == "d1"]
        (run / "reply.json").write_text(reply(run, d1_3="contradicted"))
        assert cli(*args, "--context", "agent-2") == code
        held = read(run, "checks.json")["cards"]
        assert held["d1"]["state"] == state
        assert held["d1"]["repairs"] == min(turn + 1, 2)
        assert held["d1"]["contradicted"] == ["d1-3"]
        if state == "repair":
            claims.extract(run)  # the judge has not changed the card yet
            assert read(run, "claims.json")["claims"] == []
            write_card(run, card("d1", revision=turn + 2))
    assert held["d2"]["blocked_by"] == "d1" and held["d3"]["blocked_by"] == "d2"
    assert claims.extract(run) == {}


def test_an_unverified_claim_is_marked_once_and_added_claims_are_counted(run):
    claims.extract(run)
    rows = json.loads(reply(run, d1_3="unverified"))["claims"]
    added = {**rows[2], "id": "added-1", "of": "d1-4", "text": "The door is new."}
    rows.append({**added, "where": ["id"]})
    checks = claims.check(run, json.dumps({"claims": rows}), "agent-2")
    held = checks["d1"]
    assert (held["state"], held["extracted"], held["added"]) == ("passed", 40, 1)
    written = read(run, "cards/d1.json")
    assert written["claims_total"] == written["claims_checked"] == 41
    assert written["constraints"][0] == "UNVERIFIED: " + FACTS[0]
    assert written["constraints"][1] == "UNVERIFIED: " + FACTS[1]  # the added claim
    assert written["constraints"][2] == FACTS[2]
    assert written["id"] == "d1"  # a field path in the reply is not obeyed
    assert claims.extract(run) == {}


LABELLED = dict(
    premise_ids=["e1", "p2"],
    premises=[{"id": "p2", "text": "Green is the default."}],
    authority_labels=["Owner answer", "Owner answer"],
)


def test_a_label_claim_carries_its_premise_and_a_snapshot_its_evidence_id(run):
    write_card(run, card("d1", **LABELLED))
    claims.extract(run)
    labels = [c for c in read(run, "claims.json")["claims"] if c["kind"] == "label"]
    assert [c["premise"] for c in labels] == [
        {"id": "e1", "words": "The shed is to be green."},
        {"id": "p2", "words": "Green is the default."},
    ]
    brief = claims.verifier_brief(run)
    assert '"id": "e1",\n    "snapshot"' in brief
    assert '"words": "Green is the default."' in brief
    claims.check(
        run, reply(run, **{labels[1]["id"].replace("-", "_"): "unverified"}), "agent-2"
    )
    written = read(run, "cards/d1.json")["authority_labels"]
    assert written == ["Owner answer", "Unverified"]


@pytest.mark.parametrize(
    "over",
    (
        {"authority_labels": ["Inference"]},
        {"authority_labels": ["Inference"], "premise_ids": ["nowhere"]},
    ),
)
def test_a_label_without_a_premise_with_words_is_refused(run, over, capsys):
    write_card(run, card("d1", **over))
    assert cli("extract", "--dir", str(run)) == 2
    assert "no premise with words" in capsys.readouterr().err


HARD = {
    "title": "Paint v3.5",
    "question": "Do we keep 3.5 mm trim, e.g. the oak one? Ask no. 2 first.",
    "why_now": "See issue no. 915. It costs 3.5 units vs. 2 before. "
    "Read /srv/app/v1.2/run.py:12, e.g. the loop.\nOk. ? A.",
    "choice": 'The owner said "Keep it green. Never paint it red." and left. Done.',
    "cost": "  Leading and trailing space.  ",
    "class": "OPEN",
    "constraints": ["One entry. It has two sentences.", "x"],
    "pick": {"option_id": "o1", "confidence_basis": "\u201cTwo. Three.\u201d"},
}


def test_the_claims_of_every_text_field_join_back_into_the_field():
    rows = claims.extract_card({"id": "d1", **HARD})
    fields = {
        "title": HARD["title"],
        "question": HARD["question"],
        "why_now": HARD["why_now"],
        "choice": HARD["choice"],
        "cost": HARD["cost"],
        "class": "OPEN",
        "constraints.0": HARD["constraints"][0],
        "constraints.1": "x",
        "pick.confidence_basis": HARD["pick"]["confidence_basis"],
    }
    got: dict[str, list[str]] = {}
    for row in rows:
        got.setdefault(row["field"], []).append(row["text"])
    assert {field: "".join(texts) for field, texts in got.items()} == fields
    # a value that is not prose is one claim
    for field in ("class", "constraints.0", "constraints.1", "pick.confidence_basis"):
        assert len(got[field]) == 1
    # titles, questions and very short pieces have rows too
    assert got["title"] == ["Paint v3.5"]
    assert "915. " in got["why_now"] and "? " in got["why_now"]


@pytest.mark.parametrize(
    "said",
    [
        HARD["choice"],
        'A 5" pipe leaks. The owner said "Keep it green. Never paint it red."',
        '"Green" was rejected. We chose "red."',
        "The note reads \u201cGreen. Not red. Then stop.",
    ],
)
def test_a_field_with_a_double_quote_mark_is_one_claim(said):
    rows = claims.extract_card({"id": "d1", "choice": said})
    assert [r["text"] for r in rows] == [said]


def test_a_fixed_word_field_keeps_its_value_and_a_label_becomes_unverified(run):
    write_card(
        run,
        card("d1", pick={"confidence_level": "moderate"}, **{"class": "OPEN"})
        | LABELLED
        | {"premises": [{"id": "p2", "text": "Green.", "label": "Owner answer"}]},
    )
    claims.extract(run)
    fields = ("class", "pick.confidence_level", "premises.0.label")
    marked = [
        c["id"] for c in read(run, "claims.json")["claims"] if c["field"] in fields
    ]
    assert len(marked) == 3
    checks = claims.check(
        run,
        reply(run, **{one.replace("-", "_"): "unverified" for one in marked}),
        "agent-2",
    )
    assert sorted(checks["d1"]["unverified"]) == sorted(marked)
    assert read(run, "checks.json")["cards"]["d1"]["unsettled"].keys() == set(marked)
    written = read(run, "cards/d1.json")
    # the shared format rules still hold
    assert written["class"] in contract.CLASSES
    assert written["pick"]["confidence_level"] in contract.CONFIDENCE
    assert written["premises"][0]["label"] == "Unverified"
    row = {"class": written["class"], **written["pick"]}
    assert not [
        p
        for p in contract.validate_row(row)
        if p.startswith(("class", "confidence_level"))
    ]


def mark_all(run: Path, fields: str) -> dict[str, Any]:
    """Checks the card with every claim of a field that starts with `fields` unverified."""
    claims.extract(run)
    marked = {
        c["id"].replace("-", "_"): "unverified"
        for c in read(run, "claims.json")["claims"]
        if c["field"].startswith(fields)
    }
    return claims.check(run, reply(run, **marked), "agent-2")["d1"]


def test_a_flips_row_keeps_its_ids_and_its_fixed_reason(run):
    row = {
        "premises": ["p1"],
        "change": "It is reversed.",
        "alternate_winner": "o2",
        "reason": "owner_fit",
        "trigger": "A new note.",
        "resolver": "The owner.",
    }
    premises = [{"id": "p1", "text": "Green is usual."}]
    write_card(run, card("d1", flips=[row], premises=premises))
    held = mark_all(run, "flips.")
    fields = [c["field"] for c in read(run, "claims.json")["claims"]]
    assert "premises.0.text" in fields  # the card's own premises text is checked
    assert [f for f in fields if f.startswith("flips.")] == [
        "flips.0.change",
        "flips.0.reason",
        "flips.0.trigger",
        "flips.0.resolver",
    ]
    assert len(held["unverified"]) == 4
    assert read(run, "cards/d1.json")["flips"] == [
        {
            **row,
            "change": "UNVERIFIED: It is reversed.",
            "trigger": "UNVERIFIED: A new note.",
            "resolver": "UNVERIFIED: The owner.",
        }
    ]


def test_a_field_not_known_as_prose_is_listed_and_not_rewritten(run):
    write_card(run, card("d1", made_up={"label": "Something new."}))
    held = mark_all(run, "made_up.")
    assert len(held["unverified"]) == 1
    assert read(run, "cards/d1.json")["made_up"] == {"label": "Something new."}


def test_the_verifier_gets_only_claim_rows_and_snapshots(run):
    write_card(run, card("d1", pick={"option_id": "o2", "note": "Green wins."}))
    claims.extract(run)
    brief = claims.verifier_brief(run)
    role, claim_rows, snapshots = re.split(r"\n\n## (?:Claims|Snapshots)\n\n", brief)
    assert str(run / "snapshots/e1.txt") in snapshots
    assert "Fact 36 holds for the shed." in claim_rows
    assert "option_id" not in brief and '"o2"' not in brief
    assert "`Read`, `Grep` and `Glob`" in role
    assert "`states no fact`, with status `supported`" in role
    assert not re.search(r"\b(Bash|Write|Edit|WebFetch|Agent tool|gh|git)\b", brief)


@pytest.mark.parametrize("stage", ("evidence", "collect", "classify", "debate"))
def test_a_collecting_classifying_or_advocating_context_is_rejected(run, stage):
    claims.extract(run)
    (run / "run-record.jsonl").write_text(
        json.dumps({"stage": stage, "context": "agent-9"}) + "\n"
    )
    with pytest.raises(claims.ClaimsError, match="E-CONTEXT"):
        claims.check(run, reply(run), "agent-9")


@pytest.mark.parametrize("context", ("agent-1", ""))
def test_a_verifier_in_a_producing_context_is_rejected(run, context):
    claims.extract(run)
    with pytest.raises(claims.ClaimsError, match="E-CONTEXT"):
        claims.check(run, reply(run), context)
    assert read(run, "checks.json")["cards"]["d1"]["state"] == "pending"


def test_a_run_record_that_names_no_producing_context_is_rejected(run):
    claims.extract(run)
    (run / "run-record.jsonl").unlink()
    with pytest.raises(claims.ClaimsError, match="E-CONTEXT"):
        claims.check(run, reply(run), "agent-2")


def test_a_malformed_verifier_reply_gets_a_named_error(run):
    claims.extract(run)
    good = json.loads(reply(run))["claims"]
    one = good[0]
    mixed = [{"item": "a", "status": "supported"}]
    for bad in (
        "not json",
        '{"claims": [1]}',
        json.dumps({"claims": [{**one, "status": "fine"}]}),
        json.dumps({"claims": [{**one, "source": ""}]}),
        json.dumps({"claims": [*good, one]}),
        json.dumps({"claims": [*good, {**one, "id": "d9-1"}]}),
    ):
        with pytest.raises(claims.ClaimsError, match="E-CLAIMS-REPLY"):
            claims.check(run, bad, "agent-2")
    # a row without its list of checked items, or one that hides a failed item
    for checked in (
        None,
        [],
        "all",
        [{"item": "a"}],
        [{"item": "", "status": "supported"}],
        [*mixed, {"item": "b", "status": "unverified"}],
        [*mixed, {"item": "b", "status": "contradicted"}],
    ):
        row = {**one, "checked": checked}
        with pytest.raises(claims.ClaimsError, match="E-CLAIMS-REPLY.*checked"):
            claims.check(run, json.dumps({"claims": [row, *good[1:]]}), "agent-2")
    assert read(run, "checks.json")["cards"]["d1"]["state"] == "pending"


def test_checks_name_the_items_of_an_unverified_claim_that_were_not_settled(run):
    claims.extract(run)
    rows = json.loads(reply(run))["claims"]
    checked = [
        {"item": "the line", "status": "supported"},
        {"item": "the date", "status": "unverified"},
        {"item": "the name", "status": "unverified"},
    ]
    rows[2].update(checked=checked, status="unverified", correction="say less")
    checks = claims.check(run, json.dumps({"claims": rows}), "agent-2")
    assert checks["d1"]["unsettled"] == {"d1-3": ["the date", "the name"]}


def test_one_contradicted_item_sends_the_card_back(run):
    claims.extract(run)
    rows = json.loads(reply(run))["claims"]
    checked = [
        {"item": "a", "status": "supported"},
        {"item": "b", "status": "unverified"},
        {"item": "c", "status": "contradicted"},
    ]
    rows[2].update(checked=checked, status="contradicted", correction="c is wrong")
    checks = claims.check(run, json.dumps({"claims": rows}), "agent-2")
    assert checks["d1"]["state"] == "repair"


def test_a_changed_card_leaves_every_card_unwritten(run):
    write_card(run, card("d2"))
    assert cli("extract", "--dir", str(run)) == 0
    (run / "reply.json").write_text(reply(run))
    write_card(run, card("d2", revision=2))  # the second card changes after extract
    before = (run / "cards" / "d1.json").read_bytes()
    args = ("check", "--dir", str(run), "--reply", str(run / "reply.json"))
    assert cli(*args, "--context", "agent-2") == 2
    assert (run / "cards" / "d1.json").read_bytes() == before
