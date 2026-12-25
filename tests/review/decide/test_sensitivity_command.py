"""`review decide sensitivity`: the draft cards, the judge's brief and the check of its reply.

No model is called: the test writes the replies the seats would have given. Invented text only.
"""

from __future__ import annotations

import json
from pathlib import Path

from click.testing import CliRunner
from test_debate_command import MODELS, judge_rows, make_run, through_rebuttal

from superclaude.cli.main import main
from superclaude.cli.review.decide.pipeline import legend as lg
from superclaude.cli.review.decide.pipeline import sensitivity

OWNER, DEFAULT = lg.OWNER_LABELS[0], "Agent-accepted default"


def entry(name: str, questions: list[str], label: str) -> dict:
    return {
        "id": name,
        "source": "/invented/record.md",
        "quotation": f"The invented {name} line.",
        "questions": questions,
        "label": label,
    }


def judged_run(tmp_path: Path, count: int = 2) -> Path:
    """A run folder whose debate is over: `count` open questions, each with a judge row.

    d1 rests on an owner premise (e1) and an agent default (e2) and depends on d2, which is
    open; an edge to a question that is not open would not count."""
    run_dir = make_run(tmp_path, count=count + 1, still_open=count)
    entries = [
        entry("e1", ["d1"], OWNER),
        entry("e2", ["d1", "d2"], DEFAULT),
        entry("e3", ["d3"], DEFAULT),
    ]
    (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
    closed = f"d{count + 1}"
    edges = [
        {
            "card": "d1",
            "depends_on": "d2",
            "premise": "The second shed is built first.",
        },
        {"card": "d1", "depends_on": closed, "premise": "The last shed is settled."},
    ]
    (run_dir / "edges.json").write_text(json.dumps({"edges": edges}))
    for call in through_rebuttal(run_dir):
        Path(call["reply_path"]).write_text(json.dumps({"cards": judge_rows(call)}))
    return run_dir


def cli(run_dir: Path, action: str):
    args = ["review", "decide", "sensitivity", action, "--dir", str(run_dir)]
    return CliRunner().invoke(main, args)


def call_of(run_dir: Path) -> dict:
    out = cli(run_dir, "brief")
    assert out.exit_code == 0, out.output
    (call,) = json.loads(out.stdout.splitlines()[-1])["calls"]
    return call


def shown(call: dict) -> list[dict]:
    """The cards the brief shows the judge."""
    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
    return json.loads(brief.rsplit("```json\n", 1)[1].split("\n```", 1)[0])


def flip(card: dict, premises: list[str]) -> dict:
    return {
        "premises": premises,
        "change": "Without it the cheaper way wins.",
        "alternate_winner": card["options"][0],
        "reason": "cost",
        "trigger": "A new quote arrives.",
        "resolver": "The builder.",
    }


def answer(call: dict, cards: list[dict], skip: tuple[str, ...] = ()) -> None:
    rows = []
    for card in cards:
        vary = [p["id"] for p in card["premises"] if p["vary"]]
        vary += [d["id"] for d in card["uncertain_dependencies"]]
        flips = [flip(card, [name]) for name in vary if name not in skip]
        rows.append({"card": card["card"], "flips": flips})
    Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))


# ---- valid input ----


def test_the_brief_holds_the_draft_cards_and_the_reply_is_checked(tmp_path):
    run_dir = judged_run(tmp_path)
    call = call_of(run_dir)
    assert set(call) == {
        "slot",
        "agent",
        "requested_model",
        "brief_path",
        "reply_path",
    }
    assert (call["slot"], call["requested_model"]) == ("judge", MODELS["judge"])
    assert Path(call["brief_path"]).parent == run_dir / "sensitivity"
    first, second = shown(call)
    assert (first["card"], second["card"]) == ("d1", "d2")
    judge = json.loads((run_dir / "debate" / "judge-judge-1.json").read_text())
    row = judge["cards"][0]
    assert first["options"] == [o["id"] for o in row["options"]]
    assert first["pick"] == row["pick"]
    # the judge sees what each id stands for and how the options compared
    assert first["option_details"] == [
        {k: o[k] for k in ("id", "name", "description")} for o in row["options"]
    ]
    assert first["comparison"] == row["comparison"]
    assert "advchg way" in Path(call["brief_path"]).read_text()
    assert [p["id"] for p in first["premises"]] == ["e1", "e2"]
    assert first["premises"][1]["text"] == "The invented e2 line."
    # only the edge to a question that is still open is an uncertain dependency
    assert first["uncertain_dependencies"] == [
        {"id": "d2", "text": "The second shed is built first."}
    ]
    assert [p["id"] for p in second["premises"]] == ["e2"]
    assert second["uncertain_dependencies"] == []
    answer(call, [first, second])
    out = cli(run_dir, "check")
    assert out.exit_code == 0, out.output
    assert json.loads(out.stdout) == {"checked": 2}
    assert sorted(p.name for p in (run_dir / "sensitivity").iterdir()) == [
        "judge.json",
        "judge.md",
    ]


def test_a_premise_with_an_owner_label_is_never_marked_to_be_varied(tmp_path):
    run_dir = judged_run(tmp_path)
    for label in lg.OWNER_LABELS:
        entries = [entry("e1", ["d1", "d2"], label), entry("e2", ["d1"], DEFAULT)]
        (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
        cards = shown(call_of(run_dir))
        marks = {(c["card"], p["id"]): p["vary"] for c in cards for p in c["premises"]}
        assert marks == {("d1", "e1"): False, ("d1", "e2"): True, ("d2", "e1"): False}
        assert "e1" not in sensitivity.to_vary(sensitivity.draft_cards(run_dir)[0])


def test_an_id_shared_by_two_rows_of_a_card_is_refused_before_any_brief(tmp_path):
    """A mark follows the id, so an owner premise that shared one would be varied."""
    run_dir = judged_run(tmp_path)
    shared = (
        [entry("e1", ["d1"], OWNER), entry("e1", ["d1"], DEFAULT)],  # two premises
        [entry("d2", ["d1"], OWNER)],  # a premise and the question d1 depends on
    )
    for entries in shared:
        (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
        for action in ("brief", "check"):
            out = cli(run_dir, action)
            assert out.exit_code == 2 and "an id names two" in out.output
    assert not (run_dir / "sensitivity").exists()
    # the same id on two different cards is no clash
    entries = [entry("e1", ["d1"], OWNER), entry("e1", ["d2"], DEFAULT)]
    (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
    first, second = shown(call_of(run_dir))
    assert (first["premises"][0]["vary"], second["premises"][0]["vary"]) == (
        False,
        True,
    )


def test_no_open_question_gives_no_call_and_exit_0(tmp_path):
    run_dir = make_run(tmp_path, count=2, still_open=0)
    out = cli(run_dir, "brief")
    assert out.exit_code == 0 and json.loads(out.stdout) == {"calls": []}
    out = cli(run_dir, "check")
    assert out.exit_code == 0 and json.loads(out.stdout) == {"checked": 0}
    assert not (run_dir / "sensitivity").exists()


# ---- a refused reply ----


def test_a_refused_reply_exits_1_with_its_named_error_and_file(tmp_path):
    run_dir = judged_run(tmp_path)
    call = call_of(run_dir)
    cards = shown(call)
    answer(call, cards, skip=("d2",))  # the uncertain dependency is not tested
    out = cli(run_dir, "check")
    assert out.exit_code == 1 and "E-UNTESTED" in out.output
    assert call["reply_path"] in out.output
    row = {"card": "d1", "flips": [flip(cards[0], ["e1"])]}  # the owner premise, varied
    rows = [row, {"card": "d2", "flips": [flip(cards[1], ["e2"])]}]
    Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))
    out = cli(run_dir, "check")
    assert out.exit_code == 1 and "E-OWNER-PREMISE" in out.output


def test_a_refused_debate_reply_stops_the_brief_with_exit_1(tmp_path):
    run_dir = judged_run(tmp_path)
    (run_dir / "debate" / "judge-judge-1.json").write_text("no JSON here")
    out = cli(run_dir, "brief")
    assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
    assert not (run_dir / "sensitivity").exists()


# ---- bad input, a missing file, a link ----


def test_a_missing_or_unreadable_file_exits_2(tmp_path):
    run_dir = judged_run(tmp_path)
    out = cli(run_dir, "check")  # no reply yet
    assert out.exit_code == 2 and "cannot read" in out.output
    assert cli(tmp_path / "nowhere", "brief").exit_code == 2
    call = call_of(run_dir)
    Path(call["reply_path"]).write_bytes(b"\xff\xfe not text")
    assert cli(run_dir, "check").exit_code == 2
    for name in ("edges.json", "evidence.json", "panel-resolution.json"):
        kept = (run_dir / name).read_text()
        (run_dir / name).unlink()
        assert cli(run_dir, "brief").exit_code == 2, name
        (run_dir / name).write_text("{")
        assert cli(run_dir, "brief").exit_code == 2, name
        (run_dir / name).write_text(kept)
    (run_dir / "debate" / "judge-judge-1.json").unlink()
    assert cli(run_dir, "brief").exit_code == 2


def test_a_symbolic_link_among_the_files_is_refused(tmp_path):
    run_dir = judged_run(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (run_dir / "sensitivity").symlink_to(outside)
    assert cli(run_dir, "brief").exit_code == 2
    assert list(outside.iterdir()) == []
    (run_dir / "sensitivity").unlink()
    call = call_of(run_dir)
    (outside / "reply.json").write_text("{}")
    Path(call["reply_path"]).symlink_to(outside / "reply.json")
    assert cli(run_dir, "check").exit_code == 2
    edges = run_dir / "edges.json"
    (outside / "edges.json").write_text(edges.read_text())
    edges.unlink()
    edges.symlink_to(outside / "edges.json")
    assert cli(run_dir, "brief").exit_code == 2
