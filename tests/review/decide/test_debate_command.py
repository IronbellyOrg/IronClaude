"""`review decide debate`: the brief files of each round and the check of their replies.

No model is called: the test writes the replies the seats would have given. Invented text only.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review.decide.pipeline import claims, debate
from superclaude.cli.review.decide.pipeline import resolve as rs

MODELS = {
    "judge": "qwen4-max",
    "verify": "gpt-6-luna",
    "advchg": "muse-ember-1.1",
    "advmin": "grok-4.7",
    "advauth": "kimi-k3",
}


def decision(n: int) -> dict:
    return {
        "id": f"d{n}",
        "title": f"Synthetic choice {n}",
        "question": f"Which colour should synthetic shed {n} be?",
        "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
        "source_refs": [],
    }


def make_run(tmp_path: Path, count: int = 1, still_open: int | None = None) -> Path:
    """A run folder with `count` questions, the first `still_open` of them open."""
    run_dir = tmp_path / "run"
    run_dir.mkdir()
    still_open = count if still_open is None else still_open
    files = {
        "request.json": {
            "schema": "decide-request/1",
            "run_id": "20261223T100000Z-synthetic",
            "output_dir": str(run_dir),
            "repo": "IronbellyOrg/IronClaude",
            "config": "standard",
            "decisions": [decision(n) for n in range(1, count + 1)],
        },
        "classification.json": {
            "items": [
                {"id": f"d{n}", "class": "OPEN" if n <= still_open else "DECIDED"}
                for n in range(1, count + 1)
            ]
        },
        "evidence.json": {
            "entries": [
                {
                    "id": "e1",
                    "source": "/invented/record.md",
                    "quotation": "The invented shed gets a green door.",
                    "questions": ["d1"],
                    "label": "Agent-accepted default",
                }
            ]
        },
        "panel-resolution.json": {
            "reviewers": [{"slot_id": s, "model": m} for s, m in MODELS.items()]
        },
    }
    for name, value in files.items():
        (run_dir / name).write_text(json.dumps(value), encoding="utf-8")
    return run_dir


def cli(run_dir: Path, action: str, round_: str):
    args = ["review", "decide", "debate", action, "--dir", str(run_dir)]
    return CliRunner().invoke(main, [*args, "--round", round_])


def calls_of(run_dir: Path, round_: str) -> list[dict]:
    out = cli(run_dir, "brief", round_)
    assert out.exit_code == 0, out.output
    return json.loads(out.stdout.splitlines()[-1])["calls"]


def cards_of(call: dict) -> list[str]:
    """The question ids a brief holds, read from its `## Questions` block."""
    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
    block = brief.split("## Questions\n\n```json\n", 1)[1].split("\n```", 1)[0]
    return [q["id"] for q in json.loads(block)]


def answer_advocates(calls: list[dict]) -> None:
    for call in calls:
        rows = [
            {
                "card": card,
                "option": {"name": f"{call['slot']} way", "description": "Invented."},
                "cost": "small",
                "assumptions": [],
                "objection": f"The other ways cost {call['slot']} a day.",
            }
            for card in cards_of(call)
        ]
        Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))


def answer_rebuttals(calls: list[dict]) -> None:
    for call in calls:
        rows = [{"card": c, "answer": "It costs less."} for c in cards_of(call)]
        Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))


def judge_rows(call: dict) -> list[dict]:
    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
    block = brief.split("## Proposed options\n\n```json\n", 1)[1].split("\n```", 1)[0]
    rows = []
    for card in cards_of(call):
        options = [p["option"] for p in json.loads(block) if p["card"] == card]
        pick = options[0]["id"]
        rows.append(
            {
                "card": card,
                "options": options,
                "pick": pick,
                "reason": [
                    {"over": o["id"], "criterion": "cost"}
                    for o in options
                    if o["id"] != pick
                ],
                "comparison": [
                    {"option": o["id"], **dict.fromkeys(debate.CRITERIA, "noted")}
                    for o in options
                ],
            }
        )
    return rows


def through_rebuttal(run_dir: Path) -> list[dict]:
    """Answer the first two rounds and return the judge's calls."""
    answer_advocates(calls_of(run_dir, "advocates"))
    answer_rebuttals(calls_of(run_dir, "rebuttal"))
    return calls_of(run_dir, "judge")


# ---- valid input ----


def test_each_round_writes_its_briefs_and_checks_its_replies(tmp_path):
    run_dir = make_run(tmp_path)
    first = calls_of(run_dir, "advocates")
    assert [c["slot"] for c in first] == ["advchg", "advmin", "advauth"]
    assert set(first[0]) == {
        "slot",
        "agent",
        "requested_model",
        "brief_path",
        "reply_path",
    }
    for call in first:
        assert call["requested_model"] == MODELS[call["slot"]]
        assert call["agent"] == rs.seat_agent(MODELS[call["slot"]])
        assert Path(call["brief_path"]).parent == run_dir / "debate"
        assert "green door" in Path(call["brief_path"]).read_text()
    answer_advocates(first)
    assert cli(run_dir, "check", "advocates").exit_code == 0
    second = calls_of(run_dir, "rebuttal")
    assert "## Objections" in Path(second[0]["brief_path"]).read_text()
    answer_rebuttals(second)
    assert cli(run_dir, "check", "rebuttal").exit_code == 0
    (judge,) = calls_of(run_dir, "judge")
    assert (judge["slot"], judge["requested_model"]) == ("judge", MODELS["judge"])
    rows = judge_rows(judge)
    Path(judge["reply_path"]).write_text(json.dumps({"cards": rows}))
    out = cli(run_dir, "check", "judge")
    assert out.exit_code == 0, out.output
    assert json.loads(out.stdout) == {"round": "judge", "checked": 1}
    # the command reserves no call and keeps no checked copy of a reply
    kept = sorted(p.name for p in run_dir.iterdir())
    assert kept == sorted(
        ["debate", "request.json", "classification.json", "evidence.json"]
        + ["panel-resolution.json"]
    )
    assert len(list((run_dir / "debate").iterdir())) == 14
    # the reply's fields are ones the claim check knows as card fields
    for field in ("options.name", "options.description", "comparison.cost"):
        assert field in claims.PROSE_FIELDS


def test_six_open_questions_make_two_batches(tmp_path):
    run_dir = make_run(tmp_path, count=6)
    first = calls_of(run_dir, "advocates")
    assert len(first) == 6
    assert [len(cards_of(c)) for c in first] == [5, 5, 5, 1, 1, 1]
    judges = through_rebuttal(run_dir)
    assert [cards_of(c) for c in judges] == [["d1", "d2", "d3", "d4", "d5"], ["d6"]]
    for call in judges:
        Path(call["reply_path"]).write_text(json.dumps({"cards": judge_rows(call)}))
    out = cli(run_dir, "check", "judge")
    assert out.exit_code == 0, out.output
    assert json.loads(out.stdout)["checked"] == 2


def test_only_the_open_questions_are_debated(tmp_path):
    run_dir = make_run(tmp_path, count=3, still_open=1)
    assert {tuple(cards_of(c)) for c in calls_of(run_dir, "advocates")} == {("d1",)}


@pytest.mark.parametrize("round_", debate.ROUNDS)
def test_no_open_question_gives_no_call_and_exit_0(tmp_path, round_):
    run_dir = make_run(tmp_path, count=2, still_open=0)
    (run_dir / "panel-resolution.json").unlink()  # nothing else is needed
    assert calls_of(run_dir, round_) == []
    out = cli(run_dir, "check", round_)
    assert out.exit_code == 0 and json.loads(out.stdout)["checked"] == 0
    assert not (run_dir / "debate").exists()


# ---- a refused reply ----


def test_a_refused_reply_exits_1_with_its_named_error(tmp_path):
    run_dir = make_run(tmp_path)
    first = calls_of(run_dir, "advocates")
    answer_advocates(first)
    Path(first[1]["reply_path"]).write_text("no JSON here")
    for action, round_ in (("check", "advocates"), ("brief", "rebuttal")):
        out = cli(run_dir, action, round_)
        assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
        assert first[1]["reply_path"] in out.output  # which reply to ask for again
    assert not list((run_dir / "debate").glob("rebuttal-*"))


def test_a_reply_or_run_file_that_is_not_text_or_json_exits_2(tmp_path):
    run_dir = make_run(tmp_path)
    first = calls_of(run_dir, "advocates")
    answer_advocates(first)
    Path(first[0]["reply_path"]).write_bytes(b"\xff\xfe not text")
    out = cli(run_dir, "check", "advocates")
    assert out.exit_code == 2 and "cannot read" in out.output
    assert "Traceback" not in out.output and out.exception.code == 2


def test_the_notes_the_judge_is_not_shown_are_kept_in_the_run_folder(tmp_path):
    run_dir = make_run(tmp_path)
    first = calls_of(run_dir, "advocates")
    for call in first:  # one option from all three, with different notes
        row = {
            "card": "d1",
            "option": {"name": "Same way", "description": "Invented."},
            "cost": f"the cost {call['slot']} sees",
            "assumptions": [],
            "objection": "The other ways take a day.",
        }
        Path(call["reply_path"]).write_text(json.dumps({"cards": [row]}))
    answer_rebuttals(calls_of(run_dir, "rebuttal"))
    calls_of(run_dir, "judge")
    assert len(json.loads((run_dir / debate.UNSHOWN).read_text())) == 2
    assert (run_dir / debate.RUN_RECORD).read_text() == debate.UNSHOWN_LINE + "\n"
    (run_dir / debate.UNSHOWN).write_text("{")
    out = cli(run_dir, "brief", "judge")
    assert out.exit_code == 2 and out.exception.code == 2


def test_a_judge_reply_that_drops_an_option_exits_1(tmp_path):
    run_dir = make_run(tmp_path)
    (judge,) = through_rebuttal(run_dir)
    rows = judge_rows(judge)
    rows[0]["options"] = rows[0]["options"][:1]
    Path(judge["reply_path"]).write_text(json.dumps({"cards": rows}))
    out = cli(run_dir, "check", "judge")
    assert out.exit_code == 1 and "E-BAD-REPLY" in out.output


# ---- bad input, a missing file, a link ----


@pytest.mark.parametrize(
    "name",
    ["request.json", "classification.json", "evidence.json", "panel-resolution.json"],
)
def test_a_missing_or_unreadable_input_file_exits_2(tmp_path, name):
    run_dir = make_run(tmp_path)
    (run_dir / name).unlink()
    assert cli(run_dir, "brief", "advocates").exit_code == 2
    (run_dir / name).write_text("{")
    assert cli(run_dir, "brief", "advocates").exit_code == 2
    assert not (run_dir / "debate").exists()


def test_a_missing_reply_or_run_folder_or_slot_exits_2(tmp_path):
    run_dir = make_run(tmp_path)
    assert cli(tmp_path / "nowhere", "brief", "advocates").exit_code == 2
    calls_of(run_dir, "advocates")
    out = cli(run_dir, "check", "advocates")
    assert out.exit_code == 2 and "cannot read" in out.output
    assert cli(run_dir, "brief", "judge").exit_code == 2
    short = {"reviewers": [{"slot_id": "judge", "model": "qwen4-max"}]}
    (run_dir / "panel-resolution.json").write_text(json.dumps(short))
    out = cli(run_dir, "brief", "advocates")
    assert out.exit_code == 2 and "E-SEAT-MISSING" in out.output


def test_a_class_for_an_id_the_request_lacks_exits_2(tmp_path):
    run_dir = make_run(tmp_path)
    items = {"items": [{"id": "d9", "class": "OPEN"}]}
    (run_dir / "classification.json").write_text(json.dumps(items))
    assert cli(run_dir, "brief", "advocates").exit_code == 2


@pytest.mark.parametrize(
    "items",
    [
        [{"id": "d1", "class": "OPNE"}, {"id": "d2", "class": "OPEN"}],  # mistyped
        [{"id": "d1"}, {"id": "d2", "class": "OPEN"}],  # no class
        [{"id": "d2", "class": "OPEN"}],  # d1 has no item and is no alias
        [{"class": "OPEN"}, {"id": "d2", "class": "OPEN"}],  # no id
    ],
)
def test_a_question_never_vanishes_through_a_bad_classification(tmp_path, items):
    run_dir = make_run(tmp_path, count=2)
    (run_dir / "classification.json").write_text(json.dumps({"items": items}))
    for action in ("brief", "check"):
        out = cli(run_dir, action, "advocates")
        assert out.exit_code == 2 and "classification.json" in out.output
    assert not (run_dir / "debate").exists()


def test_a_question_named_as_an_alias_of_another_item_is_not_debated_twice(tmp_path):
    run_dir = make_run(tmp_path, count=2)
    items = [{"id": "d1", "class": "OPEN", "aliases": ["d2"]}]
    (run_dir / "classification.json").write_text(json.dumps({"items": items}))
    assert {tuple(cards_of(c)) for c in calls_of(run_dir, "advocates")} == {("d1",)}


def test_a_symbolic_link_among_the_files_is_refused(tmp_path):
    run_dir = make_run(tmp_path)
    outside = tmp_path / "outside"
    outside.mkdir()
    (run_dir / "debate").symlink_to(outside)
    assert cli(run_dir, "brief", "advocates").exit_code == 2
    assert list(outside.iterdir()) == []
    (run_dir / "debate").unlink()
    first = calls_of(run_dir, "advocates")
    answer_advocates(first)
    reply = Path(first[0]["reply_path"])
    (outside / "reply.json").write_text(reply.read_text())
    reply.unlink()
    reply.symlink_to(outside / "reply.json")
    assert cli(run_dir, "check", "advocates").exit_code == 2
    reply.unlink()
    answer_advocates(first)
    evidence = run_dir / "evidence.json"
    (outside / "evidence.json").write_text(evidence.read_text())
    evidence.unlink()
    evidence.symlink_to(outside / "evidence.json")
    assert cli(run_dir, "check", "advocates").exit_code == 2


def test_a_bad_round_or_action_is_a_usage_error(tmp_path):
    run_dir = make_run(tmp_path)
    assert cli(run_dir, "brief", "closing").exit_code == 2
    assert cli(run_dir, "write", "advocates").exit_code == 2


def test_the_run_record_line_is_appended_not_rewritten(tmp_path, monkeypatch):
    out, record = tmp_path / "run", tmp_path / "run" / debate.RUN_RECORD
    out.mkdir()
    record.write_text('{"stage": "debate"}\n')
    write = debate.contract.write_atomic

    def another_writer(path, text):
        write(path, text)
        with record.open("a") as fh:  # a stage mark that lands meanwhile
            fh.write('{"stage": "judge"}\n')

    monkeypatch.setattr(debate.contract, "write_atomic", another_writer)
    debate._keep_unshown(out, [{"card": "d1"}])
    lines = record.read_text().splitlines()
    assert lines == ['{"stage": "debate"}', '{"stage": "judge"}', debate.UNSHOWN_LINE]


def test_the_judge_brief_says_pick_is_a_bare_option_id():
    role = (
        Path(__file__).resolve().parents[3]
        / "src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md"
    ).read_text(encoding="utf-8")
    assert "`pick` is one option id as a plain string." in debate.brief_section(
        role, "Comparison"
    )
