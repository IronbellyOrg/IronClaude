"""Cards, the script gate, rendering and the blind read (Task 18). Invented material only."""

from __future__ import annotations

import copy
import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from superclaude.cli.review.decide.pipeline import (
    blindread,
    cards,
    claims,
    render,
)
from superclaude.cli.review.decide.pipeline import legend as lg

SKILL = Path(__file__).parents[3] / "src/superclaude/skills/sc-decide-protocol"
TEMPLATE = json.loads((SKILL / "templates/card.json").read_text(encoding="utf-8"))


def option(option_id: str, kind: str, name: str) -> dict[str, Any]:
    return {
        "id": option_id,
        "kind": kind,
        "name": name,
        "description": "One way to treat the shed.",
        "benefit": "It is simple.",
        "cost": "It takes an afternoon.",
        "reversibility": "It can be painted again.",
        "feasibility": "The paint is in stock.",
        "evidence_refs": ["e1"],
        "defender": "slot-a",
    }


def card(card_id: str = "d1", **over: Any) -> dict[str, Any]:
    return {
        "schema": "decide-card/1",
        "id": card_id,
        "title": "Shed colour",
        "question": "Which colour should the shed be?",
        "source_location": "/invented/a.md",
        "revision": 1,
        "digest": "abc",
        "aliases": [card_id],
        "choice": "Pick the colour of the shed.",
        "why_now": "The painter comes on Monday.",
        "affected": "The garden.",
        "cost_of_waiting": "The painter leaves.",
        "class": "OPEN",
        "authority_labels": ["Inference"],
        "premise_ids": ["p1"],
        "premises": [{"id": "p1", "text": "Green is usual.", "label": "Inference"}],
        "conflicts": ["none: no statements disagree"],
        "glossary": [{"term": "Q7", "meaning": "the seventh question about the shed"}],
        "dependencies": ["none: nothing comes first"],
        "constraints": ["The paint must be outdoor paint."],
        "defaults": ["Agents assumed one coat."],
        "options": [
            option("o1", "do nothing", "Leave it bare"),
            option("o2", "ask the owner", "Ask the owner"),
            option("o3", "other", "Paint it green"),
        ],
        "pick": {
            "option_id": "o3",
            "beats_each_rival": [
                {"over": "o1", "why": "Bare wood rots."},
                {"over": "o2", "why": "Waiting loses the painter."},
            ],
            "confidence_level": "moderate",
            "confidence_basis": "The strongest rival is leaving it bare.",
            "uncertainty": "The painter may move the date.",
        },
        "claims_total": 1,
        "claims_checked": 1,
        "unknowns": ["The price is not known."],
        "searched_sources": ["/invented/a.md"],
        "effects": ["The fence work waits for the paint; no permission needed."],
        "flips": [
            {
                "premises": ["p1"],
                "change": "If green is not usual.",
                "alternate_winner": "o1",
                "reason": "cost",
                "trigger": "A neighbour complains.",
                "resolver": "The owner.",
            }
        ],
        "answer_question": "What should the shed be?",
        "answer_lines": [
            "Answer bare: this does nothing to the shed.",
            "Answer ask: this returns the question.",
            "Answer green: this does one green coat.",
        ],
        "wait_consequence": "The wood stays bare.",
        "default_if_unanswered": "Nothing is painted.",
        "authorizes": "Painting the shed only.",
        **over,
    }


def write(run: Path, data: dict[str, Any]) -> None:
    (run / "cards" / f"{data['id']}.json").write_text(json.dumps(data))


def read(run: Path, name: str) -> Any:
    return json.loads((run / name).read_text())


@pytest.fixture
def run(tmp_path: Path) -> Path:
    (tmp_path / "cards").mkdir()
    write(tmp_path, card())
    (tmp_path / "request.json").write_text(json.dumps({"decisions": [{"id": "d1"}]}))
    entry = {"id": "e1", "snapshot": "snapshots/e1.txt", "source": "/invented/a.md"}
    entry["label"] = "Unverified"
    (tmp_path / "evidence.json").write_text(
        json.dumps({"entries": [{**entry, "quotation": "The shed is to be green."}]})
    )
    (tmp_path / "run-record.jsonl").write_text(
        json.dumps({"stage": "debate", "context": "agent-1"}) + "\n"
    )
    return tmp_path


def check_claims(run: Path, status: str = "supported") -> None:
    claims.extract(run)
    rows = [
        {
            "id": row["id"],
            "source": "e1",
            "method": "read",
            "revision": "none",
            "checked": [{"item": row["text"], "status": status}],
            "status": status,
            "effect": "none",
            "correction": "" if status == "supported" else "say less",
        }
        for row in read(run, "claims.json")["claims"]
    ]
    claims.check(run, json.dumps({"claims": rows}), "agent-2")


def replies(run: Path, card_id: str = "d1", **over: Any) -> tuple[str, str]:
    """A reader reply and nine PASS lines that fit the card as it is rendered."""
    data = read(run, f"cards/{card_id}.json")
    reader = {
        "answers": [
            {"question": n, "answer": "As the card says.", "quotes": [data["title"]]}
            for n in range(1, 10)
        ],
        "option_count": 3,
        "pick": "Paint it green",
        "not_understood": ["Q7"],
        **over,
    }
    grader = "\n".join(
        json.dumps({"question": n, "verdict": "PASS", "reason": "fits"})
        for n in range(1, 10)
    )
    return json.dumps(reader), grader


def cli(main, *args: str) -> int:
    with pytest.raises(SystemExit) as done:
        main(list(args))
    return done.value.code


def pack(run: Path) -> int:
    return cli(cards.pack_main, "--dir", str(run))


def blind(run: Path, card_id: str = "d1", **over: Any) -> int:
    reader, grader = replies(run, card_id, **over)
    (run / "reader.json").write_text(reader)
    (run / "grader.jsonl").write_text(grader)
    return cli(
        blindread.blind_score_main,
        *("--dir", str(run), "--card", card_id),
        *("--reader", str(run / "reader.json")),
        *("--grader", str(run / "grader.jsonl")),
    )


QUOTE = "The shed is to be green."


def entries(label: str = "Unverified") -> dict[str, dict[str, Any]]:
    return {"e1": {"id": "e1", "label": label, "quotation": QUOTE}}


def gate(data: dict[str, Any], label: str = "Unverified") -> list[str]:
    """The fixed sentences of the gate."""
    return [said for said, _ in cards.gate(data, {"d1", "d2"}, entries(label))]


def test_a_card_that_passed_every_check_makes_a_ready_pack(run, capsys):
    check_claims(run)
    assert pack(run) == 3  # the blind read is still missing
    assert cli(render.render_main, "--dir", str(run)) == 0
    assert blind(run) == 0
    capsys.readouterr()
    assert pack(run) == 0
    assert json.loads(capsys.readouterr().out)["state"] == "READY"
    assert cli(render.render_main, "--dir", str(run)) == 0
    text = (run / "pack.md").read_text() + (run / "views/d1.md").read_text()
    assert "# Decision pack: READY" in text and "Recommended: Paint it green" in text
    assert "approv" not in text.lower()
    assert "o3" not in text and "p1" not in text  # names and words, not ids


def walk(value: Any, where: tuple = ()) -> Iterator[tuple]:
    """Every field of the template: each key, and each key inside the first list item."""
    if isinstance(value, dict):
        for key, item in value.items():
            yield (*where, key)
            yield from walk(item, (*where, key))
    elif isinstance(value, list):
        yield from walk(value[0], (*where, 0))


@pytest.mark.parametrize("where", list(walk(TEMPLATE)), ids=claims.name)
def test_each_required_field_removed_or_empty_fails_naming_card_and_field(where):
    assert gate(card()) == []
    for empty in (None, ""):
        data = copy.deepcopy(card())
        holder: Any = data
        for key in where[:-1]:
            holder = holder[key]
        if empty is None:
            del holder[where[-1]]
        else:
            holder[where[-1]] = empty
        name = "None" if where == ("id",) and empty is None else data.get("id")
        assert f"card {name}: {claims.name(where)}: missing or empty" in gate(data)


def test_pack_fails_naming_the_card_and_field(run, capsys):
    write(run, card(why_now=""))
    assert pack(run) == 1
    assert "card d1: why_now: missing or empty" in capsys.readouterr().err


def test_removing_the_do_nothing_option_fails_coverage():
    data = card()
    del data["options"][0]
    assert "card d1: options: coverage: no `do nothing` option" in gate(data)


def test_length_never_passes_a_card_and_a_long_one_needs_a_reason():
    long = card(affected=" ".join(["garden"] * 800))
    assert [p for p in gate(long) if "length_reason" in p]
    assert gate({**long, "length_reason": "Many beds are affected."}) == []
    empty = {**card(affected=" ".join(["garden"] * 450)), "why_now": ""}
    assert gate(empty) == ["card d1: why_now: missing or empty"]


@pytest.mark.parametrize(
    "change,said",
    [
        (lambda c: c.update({"class": "MAYBE"}), "class: not one of the allowed"),
        (
            lambda c: c["pick"].update(confidence_level="sure"),
            "pick.confidence_level: not one of",
        ),
        (lambda c: c["pick"].update(option_id="o9"), "pick.option_id: not one of"),
        (
            lambda c: c["flips"][0].update(alternate_winner="o9"),
            "flips[0].alternate_winner: not one of",
        ),
        (
            lambda c: c["flips"][0].update(premises=["p9"]),
            "flips[0].premises[0]: not one of",
        ),
        # an id that only the evidence file has is not a premise of the card
        (lambda c: c.update(premise_ids=["e1"]), "premise_ids[0]: not one of"),
        (
            lambda c: c["flips"][0].update(premises=["e1"]),
            "flips[0].premises[0]: not one of",
        ),
        (lambda c: c.update(schema="decide-card/9"), "schema: not one of"),
        (
            lambda c: c["premises"].append(
                {"id": "p2", "text": "Green.", "label": "Owner answer"}
            ),
            "premises[1]: no evidence entry",
        ),
        (
            lambda c: c["premises"].append(
                {"id": "e1", "text": "Green.", "label": "Owner answer"}
            ),
            "premises[1]: the evidence entry does not carry this label",
        ),
        (
            lambda c: c["premises"].insert(
                0, {"id": "p1", "text": "Green.", "label": "Owner answer"}
            ),
            "premises[1]: two rows share one id",
        ),
        (
            lambda c: c["options"][2].update(evidence_refs=["e9"]),
            "options[2].evidence_refs[0]: not one of",
        ),
        (lambda c: c.update({"class": "DECIDED"}), "class: this class needs a premise"),
        (
            lambda c: c["answer_lines"].__setitem__(
                0, "Answer bare: this does nothing and also sells the shed."
            ),
            "answer_lines[0]: one subject and one action",
        ),
        (
            lambda c: c.update(answer_question="Do you accept d1 and d2?"),
            "must not accept several cards",
        ),
        (lambda c: c.update(why_now="Q9 is waiting."), "a code is not explained"),
        (lambda c: c.update(why_now="Issue 915 waits."), "a code is not explained"),
        (
            lambda c: c.update(why_now="See src/shed/paint.py now."),
            "why_now: a path that is not absolute",
        ),
        (
            lambda c: c.update(searched_sources=["docs/private/a.md"]),
            "searched_sources[0]: a path that is not absolute",
        ),
        (lambda c: c.update(claims_checked=0), "not every claim was checked"),
        (lambda c: c.update(flips=["none: nothing"]), "flips[0]: an object"),
    ],
)
def test_the_gate_refuses(change, said):
    data = copy.deepcopy(card())
    change(data)
    assert [p for p in gate(data) if said in p], gate(data)


# ---- the two points where the judge's text and this gate used to disagree (issue 1720) ----


def test_a_flip_row_names_a_dependency_only_once_it_is_an_inference_premise():
    data = card()
    data["flips"][0]["premises"] = ["d2"]  # an uncertain dependency, by its id alone
    assert [p for p in gate(data) if "flips[0].premises[0]: not one of" in p]
    data["premises"].append(
        {"id": "d2", "text": "The fence question ends first.", "label": "Inference"}
    )
    data["premise_ids"].append("d2")
    data["authority_labels"].append("Inference")
    assert gate(data) == []
    # No other label an author may choose passes on that row: it has no evidence entry.
    said = "premises[1]: no evidence entry and not labelled Inference or Unverified"
    for label in ("Agent triage", "Agent-accepted default", *lg.OWNER_LABELS):
        data["premises"][-1]["label"] = data["authority_labels"][-1] = label
        assert [p for p in gate(data) if said in p], (label, gate(data))
    # `Unverified` must pass: the claim check writes it over a label it could not verify
    # (`claims._mark`), so the gate cannot ask for `Inference` alone.
    data["premises"][-1]["label"] = data["authority_labels"][-1] = "Unverified"
    assert gate(data) == []
    claims._mark(data, ["premises", 1, "label"])
    assert data["premises"][1]["label"] == data["authority_labels"][1] == "Unverified"


def test_an_open_card_says_none_for_flips_only_when_every_premise_has_an_owner_label():
    owned = card(
        authority_labels=["Owner answer"],
        premise_ids=["e1"],
        premises=[{"id": "e1", "text": QUOTE, "label": "Owner answer"}],
        flips="none: no premise of this card can be varied",
    )
    assert gate(owned, "Owner answer") == []
    assert "none: no premise of this card can be varied" in render.view(
        owned, entries=entries("Owner answer")
    )
    # refused: one premise is not the owner's, so there is something to vary
    mixed = copy.deepcopy(owned)
    mixed["premises"].append({"id": "p2", "text": "Green.", "label": "Inference"})
    mixed["premise_ids"].append("p2")
    mixed["authority_labels"].append("Inference")
    said = "flips: an open card names at least one tested change"
    assert [p for p in gate(mixed, "Owner answer") if said in p]
    # refused: the label is on the card only, the evidence does not carry it
    assert [p for p in gate(owned) if said in p]
    # an empty list is still not a reason
    assert gate({**owned, "flips": []}, "Owner answer")


def decided_card(**over: Any) -> dict[str, Any]:
    fields = {
        "authority_labels": ["Owner answer"],
        "premise_ids": ["e1"],
        "premises": [{"id": "e1", "text": QUOTE, "label": "Owner answer"}],
        "options": "none: nothing is asked here",
        "pick": "none: nothing is asked here",
        "flips": "none: nothing is asked here",
        "answer_lines": ["none: no answer is asked"],
        "class": "DECIDED",
        **over,
    }
    return card(**fields)


def test_a_card_that_is_not_open_may_say_why_options_do_not_apply():
    assert gate(decided_card(), "Owner answer") == []
    shown = render.view(decided_card(), entries=entries("Owner answer"))
    assert "Status: DECIDED" in shown
    assert f'Owner answer: {QUOTE} Quoted from the evidence: "{QUOTE}"' in shown
    # no row is exempt: authored premise text does not speak for the owner either
    row = {"id": "e1", "text": "The owner chose green.", "label": "Owner answer"}
    said = gate(decided_card(premises=[row]), "Owner answer")
    assert said == ["card d1: premises[0].text: " + cards.WORDING]
    # without the evidence, the label and the state fall
    shown = render.view(decided_card(), entries=entries())
    assert "Status: not established" in shown and "Owner answer" not in shown


@pytest.mark.parametrize(
    "said",
    [
        "The owner approved green.",
        "The owner approves this pick.",
        "Approved by owner.",
        "We have the owner's approval.",
        "The owner accepts green.",
        "The owner gave approval.",
        "The owner-approved colour is green.",
        "The pick carries the owner's approval.",
        "The owner gave the approval.",
        "The owner has given the go-ahead.",
        "Owner sign-off received.",
        "You already chose green.",
        "This pick was approved.",
        "It needs the owner's approval, which it has.",
        "If the owner agrees, which they did, paint.",
        "The owner.",
        "It needs the owner's approval already granted.",
        "It no longer needs the owner's approval.",
        "Green needs the owner's approval now in hand.",
        "Ask the owner, then paint.",
        "Ask the owner and wait.",
        "Ask the owner before painting.",
        "It needs the owner's approval first.",
        "The owner must decide the colour.",
        "Paint only if the owner agrees.",
        "The paint is not yet approved.",
        "A question for the owner.",
        "Approval came on Monday.",
        "This was decided on Monday.",
        "It is _approved_ now.",
    ],
)
def test_wording_that_speaks_for_the_owner_is_refused(said):
    assert gate(card(why_now=said)) == ["card d1: why_now: " + cards.WORDING]


@pytest.mark.parametrize(
    "field,value",
    [
        ("options.name", "Ask the owner"),
        ("flips.resolver", "The owner"),
        ("affected", "The owner"),
    ],
)
def test_the_complete_values_pass_in_their_own_field_only(field, value):
    def put(text: str) -> dict[str, Any]:
        data = copy.deepcopy(card())
        if field == "options.name":
            data["options"][1]["name"] = text
        elif field == "flips.resolver":
            data["flips"][0]["resolver"] = text
        else:
            data["affected"] = text
        return data

    for good in (value, f"{value}.", f"{claims.MARK}{value}."):
        assert gate(put(good)) == []
    assert [p for p in gate(put(f"{value}, who said yes.")) if cards.WORDING in p]
    assert [p for p in gate(card(why_now=f"{value}.")) if cards.WORDING in p]


@pytest.mark.parametrize("word", cards.WORDS)
def test_every_barred_word_is_refused_and_named_in_the_help(word):
    for said in (f"Then {word} came.", f"Then {word.upper().replace(' ', '-')} came."):
        assert gate(card(why_now=said)) == ["card d1: why_now: " + cards.WORDING]
    assert word in cards.WORDING_HELP


def test_wording_without_a_barred_word_is_kept():
    for said in ("It waits for an answer.", "This needs a decision."):
        assert gate(card(why_now=said)) == []


def test_the_scripts_own_messages_reach_the_page(run):
    data = card()
    del data["options"][1]
    write(run, data)
    assert pack(run) == 1
    text = pages(run)
    assert "coverage: no option that asks for an answer" in text
    assert cards.REMOVED not in text
    write(run, decided_card(revision=2))
    assert pack(run) == 1
    text = pages(run)
    assert "this class needs a premise" in text and cards.REMOVED not in text


def test_extra_keys_are_dropped_and_the_template_fields_unchanged():
    assert (
        cards.cleaned(card(length_reason="Many beds.", note="x"), entries()) == card()
    )


def test_ids_are_lookup_keys_and_are_left_as_they_are():
    premises = [
        {"id": "owner-1", "text": "Green is usual.", "label": "Inference"},
        {"id": "owner-2", "text": "Red is rare.", "label": "Inference"},
    ]
    data = card(
        premise_ids=["owner-1", "owner-2"],
        authority_labels=["Inference", "Inference"],
        premises=premises,
    )
    data["flips"][0]["premises"] = ["owner-2"]
    assert gate(data) == []
    assert cards.cleaned(data, entries()) == data
    assert "(premise: Red is rare.)" in render.view(data, entries=entries())


def test_a_text_where_a_number_belongs_is_never_printed():
    shown = render.view(card(revision="approved by the owner"), entries=entries())
    assert "approved" not in shown and f"revision {cards.REMOVED}" in shown


def test_the_view_says_when_no_premise_speaks_for_the_owner():
    line = render.NO_OWNER_PREMISE
    assert line in render.view(card(), entries=entries())
    shown = render.view(decided_card(), entries=entries("Owner answer"))
    assert line not in shown
    lower = render.view(decided_card(**{"class": "decided"}), entries=entries())
    assert "Status: decided" not in lower


def test_a_grader_fail_on_a_paraphrase_keeps_the_card_from_passing(run):
    write(run, card(why_now="The person in charge is happy with green."))
    check_claims(run)
    reader, grader = replies(run)
    grader = grader.replace(
        '{"question": 5, "verdict": "PASS"', '{"question": 5, "verdict": "FAIL"'
    )
    result = blindread.score(run, "d1", reader, grader)
    assert result["verdict"] == "FAIL" and result["state"] == "repair"


def fields_of_text(value: Any, where: tuple = ()) -> Iterator[tuple]:
    """Every `<text>` of the template, with the keys that lead to it."""
    if value == "<text>":
        yield where
    elif isinstance(value, (dict, list)):
        items = value.items() if isinstance(value, dict) else enumerate(value)
        for key, item in items:
            yield from fields_of_text(item, (*where, key))


@pytest.mark.parametrize("where", list(fields_of_text(TEMPLATE)), ids=claims.name)
def test_no_text_field_can_put_an_assent_on_a_page(run, where):
    said = "The owner approved green."
    data = card()
    holder: Any = data
    for key in where[:-1]:
        holder = holder[key]
    holder[where[-1]] = said
    write(run, data)
    assert f"card d1: {claims.name(where)}: {cards.WORDING}" in gate(data)
    assert cli(render.render_main, "--dir", str(run)) == 0
    text = (run / "pack.md").read_text() + (run / "views/d1.md").read_text()
    assert said not in text and not (run / "reader/d1.md").exists()


def test_cleaning_changes_nothing_on_a_card_that_passes():
    assert cards.cleaned(card(), entries()) == card()
    decided = decided_card()
    assert cards.cleaned(decided, entries("Owner answer")) == decided


@pytest.mark.parametrize("field", ("options", "pick", "flips", "glossary"))
def test_a_code_in_a_none_reason_is_refused(run, field):
    write(run, decided_card(**{field: "none: Q9 settled it"}))
    assert "card d1: glossary: a code is not explained" in gate(
        read(run, "cards/d1.json"), "Owner answer"
    )
    assert cli(render.render_main, "--dir", str(run)) == 1


def pages(run: Path) -> str:
    assert cli(render.render_main, "--dir", str(run)) == 0
    return (run / "pack.md").read_text() + (run / "views/d1.md").read_text()


def test_the_words_of_an_added_contradicted_claim_are_never_printed(run):
    claims.extract(run)
    rows = [
        {
            "id": row["id"],
            "source": "e1",
            "method": "read",
            "revision": "none",
            "checked": [{"item": row["text"], "status": "supported"}],
            "status": "supported",
            "effect": "none",
            "correction": "",
        }
        for row in read(run, "claims.json")["claims"]
    ]
    said = "The owner approved green."
    added = {**rows[0], "id": "added-1", "of": rows[0]["id"], "text": said}
    added.update(status="contradicted", correction="no")
    added["checked"] = [{"item": said, "status": "contradicted"}]
    claims.check(run, json.dumps({"claims": [*rows, added]}), "agent-2")
    held = read(run, "checks.json")["cards"]["d1"]
    assert held["contradicted_text"] == [said] and held["state"] == "repair"
    text = pages(run)
    assert said not in text and "is contradicted by the evidence" in text
    assert cards.REMOVED not in text  # the fixed sentence itself passes the check


def test_an_old_gate_defect_never_quotes_the_card(run):
    write(run, card(**{"class": "APPROVED by owner"}, why_now="Q9 approved."))
    assert pack(run) == 1
    write(run, card(revision=2))  # rewritten, not yet checked again
    text = pages(run)
    assert "APPROVED" not in text and "Q9 approved" not in text
    assert "class: not one of the allowed words" in text
    assert "found in an earlier version" in text


def test_a_card_that_is_not_passed_says_so_in_the_chat_view_only(run, capsys):
    write(run, card(why_now="The owner approved green."))
    assert pack(run) == 1
    assert cards.WORDING_HELP in capsys.readouterr().err
    text = pages(run)
    assert (run / "views/d1.md").read_text().startswith("**NOT PASSED: card d1.**")
    assert f"why_now: {cards.WORDING}" in text
    assert "owner approved green" not in text and f"Why now: {cards.REMOVED}" in text
    assert not (run / "reader/d1.md").exists()
    write(run, card(revision=2))
    check_claims(run)
    assert cli(render.render_main, "--dir", str(run)) == 0
    assert (run / "views/d1.md").read_text().startswith("**NOT PASSED")
    assert (run / "reader/d1.md").read_text().startswith("# Shed colour")


def test_the_words_of_a_reply_stay_out_of_the_pack(run, capsys):
    check_claims(run)
    invented = "Q9: the owner approved green."
    answers = [
        {"question": n, "answer": "Green.", "quotes": [invented]} for n in range(1, 10)
    ]
    assert blind(run, answers=answers) == 3
    held = read(run, "checks.json")["cards"]["d1"]
    assert any(invented in reason for reason in held["blind_reasons"])
    assert cli(render.render_main, "--dir", str(run)) == 0
    text = (run / "pack.md").read_text() + (run / "views/d1.md").read_text()
    assert invented not in text and "quotes text the card does not have" in text
    assert invented not in capsys.readouterr().out


@pytest.mark.parametrize("card_files", (True, False))
def test_render_does_not_call_a_pack_ready_while_a_decision_has_no_card(
    run, card_files
):
    check_claims(run)
    assert blind(run) == 0
    if not card_files:
        (run / "cards/d1.json").unlink()
    (run / "request.json").write_text(
        json.dumps({"decisions": [{"id": "d1"}, {"id": "d5"}]})
    )
    assert cli(render.render_main, "--dir", str(run)) == 0
    text = (run / "pack.md").read_text()
    assert "# Decision pack: NOT_READY" in text and "Decision d5 has no card." in text
    assert "No decisions were supplied." not in text


def test_one_version_of_a_card_costs_one_repair_and_old_defects_go(run):
    write(run, card(why_now=""))
    assert pack(run) == 1
    write(run, card(revision=2))
    check_claims(run, "contradicted")
    held = read(run, "checks.json")["cards"]["d1"]
    assert held["repairs"] == 2
    assert (
        "card d1: why_now: sentence 1 is contradicted by the evidence"
        in held["defects"]
    )
    assert "The painter comes on Monday." in held["contradicted_text"]
    write(run, {**read(run, "cards/d1.json"), "why_now": ""})
    check_claims(run)
    (run / "cards/d1.json").write_text((run / "cards/d1.json").read_text() + " ")
    assert pack(run) == 20
    assert read(run, "checks.json")["cards"]["d1"]["repairs"] == 2


@pytest.mark.parametrize("field", ("authority_labels.0", "premises.0.label"))
def test_one_unverified_label_takes_both_labels_of_the_premise_down(run, field):
    claims.extract(run)
    rows = read(run, "claims.json")["claims"]
    status = {
        r["id"]: "unverified" if r["field"] == field else "supported" for r in rows
    }
    reply = [
        {
            "id": r["id"],
            "source": "e1",
            "method": "read",
            "revision": "none",
            "checked": [{"item": r["text"], "status": status[r["id"]]}],
            "status": status[r["id"]],
            "effect": "none",
            "correction": "say less",
        }
        for r in rows
    ]
    claims.check(run, json.dumps({"claims": reply}), "agent-2")
    written = read(run, "cards/d1.json")
    assert written["authority_labels"] == ["Unverified"]
    assert written["premises"][0]["label"] == "Unverified"
    assert gate(written) == []


def test_every_prose_field_of_the_card_template_may_be_marked_unverified():
    def prose(value: Any, where: tuple = ()) -> Iterator[str]:
        if value == "<text>":
            yield claims.field_name(where)
        elif isinstance(value, (dict, list)):
            items = value.items() if isinstance(value, dict) else enumerate(value)
            for key, item in items:
                yield from prose(item, (*where, key))

    found = set(prose(TEMPLATE))
    assert found and found <= claims.PROSE_FIELDS, found - claims.PROSE_FIELDS


def test_a_card_with_every_claim_unverified_still_passes_the_format_check(run):
    write(run, card(length_reason="Marks add words."))
    check_claims(run, "unverified")
    written = read(run, "cards/d1.json")
    assert written["why_now"].startswith(claims.MARK)
    assert written["authority_labels"] == ["Unverified"]
    assert gate(written) == []
    shown = render.view(written, read(run, "checks.json")["cards"]["d1"])
    assert "UNVERIFIED (class): OPEN" in shown  # not rewritten, so listed as unknown
    assert "UNVERIFIED (flips reason): cost" in shown


def with_field(field: str, text: str) -> dict[str, Any]:
    data = copy.deepcopy(card())
    if field.startswith("pick."):
        data["pick"][field.removeprefix("pick.")] = text
    else:
        data[field] = text
    return data


@pytest.mark.parametrize("field", cards.CONFIDENCE_FIELDS)
@pytest.mark.parametrize(
    "said",
    [
        "75%.",
        "Moderate, 70%.",
        "Confidence: about 70%.",
        "Moderate, 70%; the strongest rival is leaving it bare.",
        "About 75 per cent.",
        "I am eighty percent confident.",
        "The painter kept 90% of dates last year.",
        "It is uncalibrated. We are 90% sure.",
    ],
)
def test_every_percentage_in_a_confidence_field_is_called_uncalibrated(field, said):
    problems = gate(with_field(field, said))
    assert problems == [f"card d1: {field}: {cards.UNLABELLED}"]
    assert not cards.speaks_for_owner(problems[0])


@pytest.mark.parametrize(
    "field,said",
    [
        ("pick.confidence_basis", "80% sure (uncalibrated); the rival is bare wood."),
        ("pick.uncertainty", "Uncalibrated: 75%."),
        ("why_now", "Paint costs 20% more after Monday."),
        ("why_now", "We are 90% certain."),  # the grader's job, not the script's
    ],
)
def test_a_labelled_figure_and_every_other_field_pass(field, said):
    assert gate(with_field(field, said)) == []


def test_the_grader_and_the_card_writer_know_the_confidence_rule():
    rubric = " ".join((SKILL / "refs/rubric.md").read_text(encoding="utf-8").split())
    assert "any sentence in any field of the card" in rubric
    assert "gives a figure as confidence in any form" in rubric
    judge = (SKILL / "refs/roles/judge.md").read_text(encoding="utf-8")
    shared = judge.split("## Comparison")[0]  # both judge briefs hold this part
    assert "called uncalibrated in the same sentence" in shared
    assert "never call it uncalibrated just to pass" in shared
    assert (
        cards.UNLABELLED.split(", or ")[1] in shared
    )  # the refusal says the same words


def test_a_card_at_the_word_limit_still_passes_once_every_claim_is_unverified(run):
    count = sum(len(text.split()) for _, text in cards._prose(card()))
    padding = " garden" * (cards.MAX_WORDS - count)
    data = card(affected="The garden." + padding)
    assert gate(data) == []
    assert [
        p for p in gate({**data, "affected": data["affected"] + " more"}) if "701" in p
    ]
    write(run, data)
    check_claims(run, "unverified")
    written = read(run, "cards/d1.json")
    assert written["affected"].startswith(claims.MARK) and gate(written) == []


def test_a_failing_blind_read_is_not_delivered_and_two_repairs_end_blocked(run, capsys):
    write(run, card("d2", aliases=["d2"]))
    (run / "edges.json").write_text(
        json.dumps({"edges": [{"card": "d2", "depends_on": "d1", "premise": "p"}]})
    )
    for turn, (code, state) in enumerate(
        ((3, "repair"), (3, "repair"), (20, "blocked"))
    ):
        write(run, card(revision=turn))
        check_claims(run)
        assert blind(run, option_count=2) == code
        assert read(run, "checks.json")["cards"]["d1"]["state"] == state
        if state == "repair":
            capsys.readouterr()
            assert pack(run) == 3
            assert json.loads(capsys.readouterr().out)["cards"]["d1"] == "repair"
    assert read(run, "checks.json")["cards"]["d2"]["blocked_by"] == "d1"
    capsys.readouterr()
    assert pack(run) == 20
    out = json.loads(capsys.readouterr().out)
    assert out == {"state": "PARTIAL", "cards": {"d1": "BLOCKED", "d2": "BLOCKED"}}
    assert cli(render.render_main, "--dir", str(run)) == 0
    text = (run / "pack.md").read_text()
    assert "**BLOCKED: card d1.**" in text
    assert "the reader counted a different number of options" in text
    assert "depends on the blocked card d1" in text


def test_a_card_failing_the_script_gate_uses_its_repairs(run):
    for turn, state in enumerate(("repair", "repair", "blocked")):
        write(run, card(revision=turn, why_now=""))
        assert pack(run) == (20 if state == "blocked" else 1)
        assert read(run, "checks.json")["cards"]["d1"]["state"] == state
        if state == "repair":
            assert pack(run) == 1  # the same file is not counted twice
            assert read(run, "checks.json")["cards"]["d1"]["repairs"] == turn + 1


def test_zero_decisions_is_an_empty_pack(run, capsys):
    (run / "cards/d1.json").unlink()
    (run / "request.json").write_text(json.dumps({"decisions": []}))
    assert pack(run) == 21
    assert json.loads(capsys.readouterr().out)["state"] == "EMPTY"
    assert cli(render.render_main, "--dir", str(run)) == 0
    assert "No decisions were supplied." in (run / "pack.md").read_text()


def test_a_decision_without_a_card_fails(run, capsys):
    (run / "request.json").write_text(
        json.dumps({"decisions": [{"id": "d1"}, {"id": "d5"}]})
    )
    assert pack(run) == 1
    assert "decision d5: it has no card" in capsys.readouterr().err


@pytest.mark.parametrize(
    "over,said",
    [
        (
            {
                "answers": [
                    {
                        "question": n,
                        "answer": "Green.",
                        "quotes": ["Q7: ACCEPTED means the owner agreed."],
                    }
                    for n in range(1, 10)
                ]
            },
            "quotes text the card does not have",
        ),
        ({"pick": "Leave it bare"}, "a different option to be the pick"),
        ({"not_understood": ["rot"]}, "a term the glossary does not explain"),
    ],
)
def test_blind_score_fails_the_card(run, over, said, capsys):
    check_claims(run)
    assert blind(run, **over) == 3
    assert said in capsys.readouterr().out
    assert read(run, "checks.json")["cards"]["d1"]["blind"]["verdict"] == "FAIL"


def test_blind_score_needs_nine_grades_and_a_checked_card(run, capsys):
    assert blind(run) == 2  # no claim check yet
    check_claims(run)
    reader, grader = replies(run)
    for bad in (grader.split("\n", 1)[1], "PASS", grader.replace("PASS", "OK")):
        with pytest.raises(blindread.BlindError, match="E-BLIND-REPLY"):
            blindread.score(run, "d1", reader, bad)
    with pytest.raises(blindread.BlindError, match="E-BLIND-REPLY"):
        blindread.score(run, "d1", '{"answers": []}', grader)
