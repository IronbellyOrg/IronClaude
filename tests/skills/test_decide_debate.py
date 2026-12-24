"""The debate and sensitivity stages of the Decide pipeline (Task 16). Invented material only."""

from __future__ import annotations

import json
import re
from typing import Any

import pytest

from superclaude.cli.review.decide.pipeline import debate, sensitivity
from superclaude.cli.review.decide.pipeline import resolve as rs


@pytest.fixture
def out(tmp_path):
    """The run folder `judge_brief` keeps unshown notes in."""
    return tmp_path


QUESTIONS = [
    {"id": "d1", "title": "Shed", "question": "Which colour?", "class": "OPEN"}
]
EVIDENCE = [
    {
        "id": "e1",
        "source": "/invented/record.md",
        "quotation": "The invented shed gets a green door.",
        "questions": ["d1"],
        "label": "Agent-accepted default",
    }
]


def advocate(option: str, objection: str, **over: Any) -> str:
    row = {
        "card": "d1",
        "option": {"id": option, "name": option, "description": "Invented."},
        "cost": "small",
        "assumptions": [],
        "objection": objection,
        **over,
    }
    return json.dumps({"cards": [row]})


def outputs() -> dict[str, list[dict[str, Any]]]:
    return {
        slot: debate.validate_advocate(advocate(option, objection), ["d1"])
        for slot, option, objection in (
            ("advchg", "o1", "Waiting costs a season."),
            ("advmin", "o2", "Paint cannot be undone."),
            ("advauth", "o3", "Nobody allowed a new colour."),
        )
    }


def proposed() -> list[dict[str, Any]]:
    """The advocates' options as the judge sees them, in the order o1, o2, o3."""
    rows = [r for rows_ in outputs().values() for r in rows_]
    return [dict(r["option"]) for r in rows]


def id_of(name: str) -> str:
    return next(o["id"] for o in proposed() if o["name"] == name)


def judge(**over: Any) -> str:
    options = proposed()
    row = {
        "card": "d1",
        "options": options,
        "pick": id_of("o2"),
        "disagreements": [],
        **over,
    }
    row.setdefault(
        "reason",
        [
            {"over": o["id"], "criterion": "cost"}
            for o in row["options"]
            if o["id"] != row["pick"]
        ],
    )
    row.setdefault(
        "comparison",
        [
            {"option": o["id"], **dict.fromkeys(debate.CRITERIA, "noted")}
            for o in row["options"]
        ],
    )
    return json.dumps({"cards": [row]})


def test_the_judge_gets_objections_without_stances_after_the_four_criteria(out):
    brief = debate.judge_brief(QUESTIONS, EVIDENCE, outputs(), {}, out)
    for criterion in (
        "cost",
        "reversibility",
        "strength of evidence",
        "fit with the premises labelled as the owner's",
    ):
        assert brief.index(criterion) < brief.index("## Proposed options")
    objections = brief.split("## Objections", 1)[1].split("## Rebuttals", 1)[0]
    assert "Paint cannot be undone." in objections
    for name in (*debate.STANCES, "change", "minimal", "authority"):
        assert name not in objections


def test_an_advocate_sees_no_verdict_label_or_other_output():
    brief = debate.advocate_brief("advmin", QUESTIONS, EVIDENCE)
    assert "cheapest reversible step" in brief and "green door" in brief
    assert "Agent-accepted default" not in brief and '"class"' not in brief
    assert "strongest workable change" not in brief
    rebuttal = debate.rebuttal_brief("advmin", outputs(), QUESTIONS, EVIDENCE)
    assert "Waiting costs a season." in rebuttal
    assert "Paint cannot be undone." not in rebuttal
    for held in ("Which colour?", "green door", "## Your option", '"o2"'):
        assert held in rebuttal
    assert "Agent-accepted default" not in rebuttal


NO_COUNT = re.compile(
    r"(?:\d+|two|three|four|all|both|most|majority)\s+(?:of\s+(?:the\s+)?)?"
    r"(?:advocates?|stances?)\b|\b(?:votes?|voted|majority|unanim\w+|picked|chose)\b",
    re.I,
)
RULE = "How many advocates agree is not evidence and must not be a reason."


def panel(count: int) -> dict[str, list[dict[str, Any]]]:
    """Neutral outputs of `count` advocates, one option each."""
    return {
        slot: debate.validate_advocate(
            advocate(f"o{n}", f"Point {n} takes a day."), ["d1"]
        )
        for n, slot in enumerate(list(debate.STANCES)[:count])
    }


def proposing(*notes: tuple[str, str]) -> dict[str, list[dict[str, Any]]]:
    """One option, proposed by one advocate per (cost, evidence reference) given."""
    return {
        slot: debate.validate_advocate(
            advocate("o1", "It takes a day.", cost=cost, evidence_refs=[ref]), ["d1"]
        )
        for slot, (cost, ref) in zip(debate.STANCES, notes)
    }


def briefs(outputs_: dict[str, list[dict[str, Any]]], out) -> list[str]:
    answers = {s: [{"card": "d1", "answer": "It still takes a day."}] for s in outputs_}
    return [
        debate.rebuttal_brief("advchg", outputs_, QUESTIONS, EVIDENCE),
        debate.judge_brief(QUESTIONS, EVIDENCE, outputs_, answers, out),
    ]


def test_an_option_has_the_same_shape_for_one_two_or_three_advocates(out):
    """Each advocate words the cost and the assumption differently: identical text would hide
    a second line in the brief."""
    costs = ("A day of work.", "Two coats of paint.", "A week of drying.")
    assumed = ("The shed stays.", "The door is wood.", "It stays dry.")
    shapes, rebuttals = [], []
    for count in (1, 2, 3):
        same = {
            slot: debate.validate_advocate(
                advocate(
                    "o1",
                    "It takes a day.",
                    cost=costs[n],
                    assumptions=[assumed[n]],
                    evidence_refs=["e1"],
                ),
                ["d1"],
            )
            for n, slot in enumerate(list(debate.STANCES)[:count])
        }
        rebuttal, judged = briefs(same, out / str(count))
        (entry,) = options_of(judged)
        assert sum(cost in judged for cost in costs) == 1
        assert sum(one in judged for one in assumed) == 1
        assert not NO_COUNT.search(judged) and not NO_COUNT.search(rebuttal)
        shape = judged.replace(entry["cost"], "COST")
        shapes.append(shape.replace(entry["assumptions"][0], "ASSUMED"))
        rebuttals.append(rebuttal)
    assert shapes[0] == shapes[1] == shapes[2]
    assert rebuttals[1] == rebuttals[2]


@pytest.mark.parametrize("count", (2, 3))
def test_no_brief_the_module_writes_holds_a_count_or_who_picked_what(count, out):
    for brief in briefs(panel(count), out):
        assert not NO_COUNT.search(brief)
        for name in debate.STANCES:
            assert name not in brief
    framing = [
        re.sub(r"(?s)```json.*?```", "", briefs(panel(n), out)[1]) for n in (2, 3)
    ]
    assert framing[0] == framing[1]


NOTES_OF_THREE = (
    ("A day of work.", "e1"),
    ("Two coats of paint.", "e3"),
    ("A week of drying.", "e2"),
)


def options_of(brief: str) -> list[dict[str, Any]]:
    block = brief.split("## Proposed options", 1)[1].split("## Objections", 1)[0]
    return json.loads(block.split("```json", 1)[1].split("```", 1)[0])


def test_one_advocates_notes_are_shown_with_all_their_evidence_references(out):
    brief = debate.judge_brief(QUESTIONS, EVIDENCE, proposing(*NOTES_OF_THREE), {}, out)
    (entry,) = options_of(brief)
    assert entry["evidence_refs"] == ["e1", "e2", "e3"]
    costs = [cost for cost, _ in NOTES_OF_THREE]
    assert entry["cost"] in costs and sum(cost in brief for cost in costs) == 1
    kept = json.loads((out / debate.UNSHOWN).read_text())
    assert sorted(row["cost"] for row in kept) == sorted(set(costs) - {entry["cost"]})
    assert (out / debate.RUN_RECORD).read_text() == debate.UNSHOWN_LINE + "\n"


def test_which_notes_are_shown_follows_from_the_text_and_never_from_the_seat(out):
    built = {}
    for order in (NOTES_OF_THREE, NOTES_OF_THREE[::-1]):
        run = out / str(len(built))
        brief = debate.judge_brief(QUESTIONS, EVIDENCE, proposing(*order), {}, run)
        built[brief] = (run / debate.UNSHOWN).read_text()
    assert len(built) == 1 and len(set(built.values())) == 1
    again = debate.judge_brief(QUESTIONS, EVIDENCE, proposing(*order), {}, run)
    assert built[again] == (run / debate.UNSHOWN).read_text()
    assert (run / debate.RUN_RECORD).read_text().count("\n") == 1


def test_the_judge_is_told_counts_are_no_evidence_before_any_output(out):
    brief = debate.judge_brief(QUESTIONS, EVIDENCE, outputs(), {}, out)
    assert brief.index(RULE) < brief.index("## Proposed options")


@pytest.mark.parametrize(
    "said",
    [
        "Node 2 won the vote. Do we pin it as leader?",
        "Two of the three advocates picked blue. Which colour?",
    ],
)
def test_a_question_or_an_argument_is_never_refused_for_its_wording(said, out):
    asked = [{**QUESTIONS[0], "question": said}]
    carried = {
        s: debate.validate_advocate(advocate("o1", said), ["d1"])
        for s in debate.STANCES
    }
    assert said in debate.advocate_brief("advmin", asked, EVIDENCE)
    assert said in debate.rebuttal_brief("advmin", carried, asked, EVIDENCE)
    assert said in debate.judge_brief(asked, EVIDENCE, carried, {}, out)
    premise = [{"id": "p2", "text": said, "label": "Inference"}]
    assert said in sensitivity.sensitivity_brief([{**CARD, "premises": premise}])
    row = json.loads(judge())["cards"][0]
    row["comparison"][0]["evidence"] = said
    debate.validate_judge(json.dumps({"cards": [row]}), ["d1"], outputs())


def test_a_reason_names_one_fixed_criterion_for_each_option_the_pick_beats():
    good = json.loads(judge())["cards"][0]["reason"]
    for reason in (
        "Two of the three advocates chose it.",
        "Looks nicest.",
        [{**good[0], "criterion": "number of advocates"}, good[1]],
        [{**good[0], "votes": 2}, good[1]],
        good[:1],
        [good[0], good[0]],
    ):
        with pytest.raises(debate.DebateError, match="E-REASON"):
            debate.validate_judge(judge(reason=reason), ["d1"], outputs())


def test_an_option_carries_only_its_name_and_description_to_the_judge():
    one = json.loads(advocate("o1", "x"))
    one["cards"][0]["option"]["stance"] = "change"
    rows = debate.validate_advocate(json.dumps(one), ["d1"])
    assert sorted(rows[0]["option"]) == ["description", "id", "name"]
    for key in ("assumptions", "evidence_refs"):
        with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
            debate.validate_advocate(
                advocate("o1", "x", **{key: [{"stance": "change"}]}), ["d1"]
            )


def test_a_brief_holds_only_the_questions_of_its_batch(out):
    carried = outputs()
    other = {**carried["advchg"][0], "card": "d2", "objection": "About the roof."}
    carried["advchg"].append(other)
    assert "About the roof." not in debate.rebuttal_brief(
        "advmin", carried, QUESTIONS, EVIDENCE
    )
    answers = {"advchg": [{"card": "d2", "answer": "The roof holds."}]}
    judged = debate.judge_brief(QUESTIONS, EVIDENCE, carried, answers, out)
    assert "About the roof." not in judged and "The roof holds." not in judged
    assert len(options_of(judged)) == 3
    six = [{**QUESTIONS[0], "id": f"d{i}"} for i in range(1, 7)]
    with pytest.raises(debate.DebateError, match="E-BATCH"):
        debate.rebuttal_brief("advmin", outputs(), six, EVIDENCE)


def test_a_combined_option_is_accepted_only_as_a_new_option_with_its_own_id():
    options = proposed()
    one, two = options[0]["id"], options[1]["id"]
    new = {"id": "o4", "name": "both", "combines": [one, two]}
    debate.validate_judge(judge(options=[*options, new], pick="o4"), ["d1"], outputs())
    rewritten = [{**options[0], "combines": [two, options[2]["id"]]}, *options[1:]]
    renamed = [
        {**options[0], "name": "o1 plus o2", "description": "Both."},
        *options[1:],
    ]
    for bad in (
        judge(options=rewritten),
        judge(options=renamed),
        judge(options=[*options, {**new, "id": one}]),
        judge(options=[*options, {**new, "combines": [one, "o9"]}]),
        judge(pick=f"{one}+{two}"),
    ):
        with pytest.raises(debate.DebateError, match="E-COMBINE"):
            debate.validate_judge(bad, ["d1"], outputs())
    for bad in (
        judge(options=[*options, {**new, "combines": 5}]),
        judge(comparison=[*json.loads(judge())["cards"][0]["comparison"]] * 2),
    ):
        with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
            debate.validate_judge(bad, ["d1"], outputs())


def test_a_malformed_judge_reply_gets_the_named_error():
    row = json.loads(judge())["cards"][0]
    for option in (["o1"], {"id": "o1"}, None):
        row["comparison"][0]["option"] = option
        with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
            debate.validate_judge(json.dumps({"cards": [row]}), ["d1"], outputs())
    for text in ("[" * 10_000, '{"cards": 5}', "[]"):
        with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
            debate.validate_judge(text, ["d1"], outputs())
    for named in ([["p2"]], [{"id": "p2"}], "p2"):
        with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
            sensitivity.validate_sensitivity(flips(named), [CARD])


def test_a_judge_result_that_drops_a_proposed_option_is_rejected():
    with pytest.raises(debate.DebateError, match="proposed options are missing"):
        debate.validate_judge(judge(options=proposed()[:2]), ["d1"], outputs())


def test_two_advocates_that_give_different_options_never_share_an_id():
    same_id = {"id": "o1", "name": "another", "description": "Invented."}
    reply = json.loads(advocate("o1", "x"))
    first = debate.validate_advocate(json.dumps(reply), ["d1"])
    reply["cards"][0]["option"] = same_id
    other = debate.validate_advocate(json.dumps(reply), ["d1"])
    assert first[0]["option"]["id"] != other[0]["option"]["id"]


def test_a_rebuttal_over_150_words_is_rejected():
    for words, ok in ((150, True), (151, False)):
        text = json.dumps({"cards": [{"card": "d1", "answer": "w " * words}]})
        if ok:
            debate.validate_rebuttal(text, ["d1"])
        else:
            with pytest.raises(debate.DebateError, match="over 150 words"):
                debate.validate_rebuttal(text, ["d1"])


def test_the_seats_are_the_four_named_slots_of_the_resolved_panel():
    resolution, _ = rs.resolve_panel("standard", run_id="x")
    seats = debate.seats(resolution)
    assert sorted(seats) == sorted(debate.SEATS)
    assert all(s["agent"].startswith("decide-seat-") for s in seats.values())


@pytest.mark.parametrize("slot", debate.SEATS)
def test_a_panel_without_one_of_the_slots_fails_with_a_named_error(tmp_path, slot):
    source = rs.panel_dirs()
    name = "decide-standard.json"
    panel = next(d / name for d in source if (d / name).is_file())
    data = json.loads(panel.read_text())
    data["slots"] = [s for s in data["slots"] if s["slot_id"] != slot]
    if slot == "judge":  # a panel needs one fixed slot
        data["slots"][0]["strategy"] = "fixed"
        data["slots"][0].pop("seed", None)
    (tmp_path / name).write_text(json.dumps(data))
    resolution, _ = rs.resolve_panel("standard", run_id="x", panel_dir=tmp_path)
    with pytest.raises(debate.DebateError, match=f"E-SEAT-MISSING.*{slot}"):
        debate.seats(resolution)


CARD = {
    "card": "d1",
    "options": ["o1", "o2"],
    "pick": "o2",
    "premises": [
        {"id": "p1", "text": "The owner wants blue.", "label": "Owner answer"},
        {"id": "p2", "text": "Green is the default.", "label": "Agent triage"},
    ],
    "uncertain_dependencies": [{"id": "x1", "text": "The roof is replaced."}],
}


def flips(*named: list[str]) -> str:
    rows = [
        {
            "premises": n,
            "change": "reversed",
            "alternate_winner": "o1",
            "reason": "cost",
            "trigger": "t",
            "resolver": "the owner",
        }
        for n in named
    ]
    return json.dumps({"cards": [{"card": "d1", "flips": rows}]})


def test_every_premise_the_owner_did_not_say_and_every_dependency_is_varied():
    assert sensitivity.to_vary(CARD) == ["p2", "x1"]
    brief = sensitivity.sensitivity_brief([CARD])
    assert '"vary": false' in brief and '"vary": true' in brief
    assert "including uncertain dependency ids, and is never empty" in brief
    assert sensitivity.validate_sensitivity(flips(["p2"], ["x1"]), [CARD])
    with pytest.raises(debate.DebateError, match="E-UNTESTED.*x1"):
        sensitivity.validate_sensitivity(flips(["p2"]), [CARD])


def test_a_flip_row_reason_is_one_of_the_fixed_criteria():
    text = flips(["p2"], ["x1"]).replace('"cost"', '"most advocates"')
    with pytest.raises(debate.DebateError, match="E-REASON"):
        sensitivity.validate_sensitivity(text, [CARD])


def test_an_owner_premise_is_varied_only_when_the_owner_asks():
    both = flips(["p1", "p2"], ["x1"])
    with pytest.raises(debate.DebateError, match="E-OWNER-PREMISE"):
        sensitivity.validate_sensitivity(both, [CARD])
    sensitivity.validate_sensitivity(both, [CARD], owner_asked=("p1",))


def test_a_card_with_nothing_to_vary_passes_with_no_rows():
    card = {**CARD, "premises": CARD["premises"][:1], "uncertain_dependencies": []}
    assert sensitivity.to_vary(card) == []
    assert sensitivity.validate_sensitivity(flips(), [card]) == {"d1": []}
    with pytest.raises(debate.DebateError, match="no flip rows"):
        sensitivity.validate_sensitivity(flips(), [CARD])
