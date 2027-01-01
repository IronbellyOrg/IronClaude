"""Run assembly, the version guard, owner answers and the collision report (Task 19).

Invented material only; every model reply is a stub.
"""

from __future__ import annotations

import json
import shutil
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pytest

from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.eval import calls as eval_calls
from superclaude.cli.review.decide.pipeline import (
    blindread,
    cards,
    claims,
    collision,
    record,
    render,
    run,
)
from superclaude.cli.review.decide.pipeline import resolve as rs
from tests.review.decide.test_cards import card, check_claims, cli, read, replies, write

SOURCE = Path(__file__).parents[3] / "src/superclaude"
SKILL = SOURCE / "skills/sc-decide-protocol"


def request(out: Path, *ids: str, **over: Any) -> None:
    decisions = [
        {
            "id": i,
            "title": "Shed colour",
            "question": "Which colour should the shed be?",
            "options": [{"id": "o1", "text": "bare"}, {"id": "o3", "text": "green"}],
        }
        for i in ids
    ]
    data = {
        "schema": "decide-request/1",
        "run_id": "r1",
        "output_dir": str(out),
        "repo": contract.REPO,
        "decisions": decisions,
        "config": "standard",
        **over,
    }
    (out / "request.json").write_text(json.dumps(data))


def folder(out: Path, *ids: str, **over: Any) -> Path:
    """A run folder with one card for each id, ready for the claim check."""
    (out / "cards").mkdir(parents=True, exist_ok=True)
    request(out, *ids, **over)
    for card_id in ids:
        write(out, card(card_id, aliases=[card_id]))
    entry = {"id": "e1", "snapshot": "snapshots/e1.txt", "source": "/invented/a.md"}
    entry.update(label="Unverified", quotation="The shed is to be green.")
    (out / "evidence.json").write_text(json.dumps({"entries": [entry]}))
    (out / "run-record.jsonl").write_text(
        json.dumps({"stage": "debate", "context": "agent-1"}) + "\n"
    )
    return out


def passed(out: Path) -> None:
    """Claim check, script gate, render and a stubbed blind read for every card."""
    check_claims(out)
    render.render(out)
    for path in sorted((out / "cards").glob("*.json")):
        if read(out, "checks.json")["cards"][path.stem]["state"] == "passed":
            blindread.score(out, path.stem, *replies(out, path.stem))


def contract_cli(*args: str) -> int:
    return cli(run.contract_main, *args)


def model_row(
    n: int, role: str, served: str | None, agent: str | None = None
) -> dict[str, Any]:
    status = "served" if served else "unknown"
    return {
        "schema": "decide-models/1",
        "attempt_id": f"a{n:04d}",
        "kind": "call",
        "run_id": "r1",
        "config": "deep",
        "stage": role,
        "panel_role": role,
        "card_ids": [],
        "input_digest": str(n),
        "requested_model": served or "m",
        "launched": {"agent": agent, "picker_id": "p"},
        "effort": "high",
        "call_evidence": {"served_model": served, "proof": "gateway", "status": status},
        "tokens_in": 1,
        "tokens_out": 1,
        "wall_s": 1,
        "outcome": "ok",
        "output": None,
    }


def models_file(out: Path, *rows: dict[str, Any]) -> None:
    (out / "models.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))


# ---- versions, stages and resume ----


@pytest.fixture
def installed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """An installed copy of the skill and agents that a test may change."""
    home = tmp_path / "home"
    shutil.copytree(SKILL, home / ".claude/skills/sc-decide-protocol")
    (home / ".claude/agents").mkdir()
    for path in (SOURCE / "agents").glob("decide-*.md"):
        shutil.copy(path, home / ".claude/agents" / path.name)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.chdir(tmp_path)
    return home / ".claude"


@pytest.mark.parametrize(
    "name,path",
    [
        ("rubric", "skills/sc-decide-protocol/refs/rubric.md"),
        ("stage_table", "skills/sc-decide-protocol/refs/stages.md"),
        ("card_template", "skills/sc-decide-protocol/templates/card.json"),
        ("agent:decide-grader", "agents/decide-grader.md"),
    ],
)
def test_a_changed_steering_file_makes_resume_refuse(
    tmp_path, installed, name, path, capsys
):
    out = folder(tmp_path / "out", "d1")
    assert contract_cli("--run", str(out)) == 0
    assert contract_cli("--run", str(out)) == 0  # resumed unchanged
    with (installed / path).open("a") as fh:
        fh.write(" ")  # a trailing newline alone is not read as a change
    capsys.readouterr()
    assert contract_cli("--run", str(out)) == 22
    assert f"E-DIGEST-MISMATCH: changed since the run started: {name}" in (
        capsys.readouterr().err
    )


def test_a_schema_mismatch_exits_22_with_a_named_error(tmp_path, capsys):
    assert contract_cli("--expect-version", "2") == 22
    assert "E-SCHEMA-MISMATCH" in capsys.readouterr().err
    out = folder(tmp_path, "d1")
    assert contract_cli("--run", str(out)) == 0
    state = read(out, "run-state.json")
    state["schemas"]["card"] = "decide-card/0"
    (out / "run-state.json").write_text(json.dumps(state))
    capsys.readouterr()
    assert contract_cli("--run", str(out)) == 22
    assert "E-SCHEMA-MISMATCH" in capsys.readouterr().err


def test_contract_prints_the_schemas_and_the_minimum_version(capsys):
    assert contract_cli("--expect-version", "1") == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["schemas"] == contract.SCHEMAS
    assert printed["min_cli_version"] == run.MIN_CLI_VERSION
    assert printed["module_version"] and "legend_parser" in printed["digests"]
    # the text the skill prints for an older CLI (Task 7)
    said = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "installed CLI too old: run the install step" in said


def test_the_stage_table_has_a_row_for_every_stage_in_order():
    table = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
    rows = table.split("## Running the pipeline")[0].splitlines()
    names = [r.split("|")[1].strip() for r in rows if r.startswith("| ")]
    assert tuple(names[1:]) == run.STAGES


def test_the_full_pipeline_is_told_to_pick_its_panel_before_any_model_call():
    text = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
    running = text.split("## Running the pipeline")[1].split("\n## ")[0]
    first, marks = running.index("preflight --request"), running.index("Mark every")
    assert first < marks and "panel-resolution.json" in running
    assert rs.seat_agent("glm-5.4") == "decide-seat-glm-5-4"  # the rule it states


def test_the_stage_notes_close_every_call_and_give_the_writer_the_request():
    text = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
    running = text.split("## Running the pipeline")[1].split("\n## ")[0]
    assert "models-ledger finish" in running and "--agent-id" in running
    row = next(x for x in text.splitlines() if x.startswith("| cards |"))
    for name in ("request.json", "classification.json", "edges.json", "evidence.json"):
        assert name in row.split("|")[2] and name in running


def test_stages_run_in_order_record_their_context_and_time_out(tmp_path, capsys):
    out = folder(tmp_path, "d1")
    (out / "run-record.jsonl").unlink()
    args = ("--run", str(out), "--stage")
    assert contract_cli(*args, "evidence", "--status", "running") == 1
    assert "E-STAGE-ORDER: evidence waits for intake, legend" in capsys.readouterr().err
    assert contract_cli(*args, "intake", "--status", "done") == 0
    assert contract_cli(*args, "legend", "--status", "skipped") == 0
    assert contract_cli(*args, "evidence", "--status", "running") == 0
    state = read(out, "run-state.json")
    assert state["max_parallel"] == 3 and state["call_cap"] == 45
    later = datetime.now(timezone.utc) + timedelta(seconds=200)
    assert run.over_timeout(state) == []
    assert run.over_timeout(state, later) == ["evidence"]
    done = ("evidence", "--status", "done", "--context", "agent-7")
    assert contract_cli(*args, *done) == 0
    line = json.loads((out / "run-record.jsonl").read_text())
    assert line == {"stage": "evidence", "context": "agent-7"}
    assert contract_cli(*args, "nothing", "--status", "done") == 2


# ---- collision ----


def test_one_model_for_two_seats_is_independence_unknown(tmp_path):
    models_file(
        tmp_path,
        model_row(1, "advocate_a", "m1"),
        model_row(2, "judge", "m1"),
        model_row(3, "verify", "m2"),
    )
    found = collision.report(tmp_path)
    assert found["state"] == "independence unknown"
    assert found["overlaps"] == [
        {"served_model": "m1", "roles": ["advocate_a", "judge"], "exempt": False}
    ]


def test_an_instrument_is_exempt_and_its_overlap_is_still_written(tmp_path):
    models_file(
        tmp_path,
        model_row(1, "judge", "m1"),
        model_row(2, "grade", "m1", "decide-grader"),
        model_row(3, "verify", "m2"),
    )
    found = collision.report(tmp_path)
    assert found["state"] == "independent" and found["overlaps"][0]["exempt"]
    lines = (tmp_path / "models.jsonl").read_text().splitlines()
    marked = [json.loads(line).get("overlap") for line in lines]
    assert marked == [{"roles": ["grader", "judge"], "exempt": True}] * 2 + [None]
    # the eval still reads the file
    assert len(eval_calls.read_calls(tmp_path / "models.jsonl")) == 3


def test_two_seats_beside_an_instrument_and_an_unknown_model_are_reported(tmp_path):
    models_file(
        tmp_path,
        model_row(1, "judge", "m1"),
        model_row(2, "verify", "m1"),
        model_row(3, "reader", "m1"),
    )
    assert collision.report(tmp_path)["state"] == "independence unknown"
    models_file(tmp_path, model_row(1, "judge", "m1"), model_row(2, "verify", None))
    assert collision.report(tmp_path)["state"] == "independence unknown"
    models_file(tmp_path)
    assert collision.report(tmp_path)["state"] == "independence unknown"


# ---- owner answers and the recording plan ----


def said(card_id: str, **over: Any) -> dict[str, Any]:
    return {
        "card": card_id,
        "words": "Paint it green.",
        "reference": f"chat message 4 about {card_id}",
        "revision": 1,
        "option_id": "o3",
        "scope": "the shed only",
        "authorizes": "one coat",
        **over,
    }


def edit(card_id: str) -> dict[str, Any]:
    return {
        "card": card_id,
        "answer": f"chat message 4 about {card_id}",
        "target": "the shed record",
        "change": "note the colour",
    }


@pytest.fixture
def delivered(tmp_path: Path) -> Path:
    """d2 depends on d1; d3 stands alone. All three passed."""
    out = folder(tmp_path, "d1", "d2", "d3")
    edges = [{"card": "d2", "depends_on": "d1", "premise": "p"}]
    (out / "edges.json").write_text(json.dumps({"edges": edges}))
    passed(out)
    return out


def answer(out: Path, *rows: dict[str, Any]) -> list[str]:
    return record.answer(out, {"answers": list(rows)})["reentered"]


def test_answer_reenters_only_the_named_cards_and_their_dependents(delivered):
    before = read(delivered, "checks.json")["cards"]["d3"]
    assert answer(delivered, said("d1")) == ["d1", "d2"]
    held = read(delivered, "checks.json")["cards"]
    assert held["d3"] == before and "owner_regenerations" not in before
    for card_id in ("d1", "d2"):
        assert held[card_id]["state"] == "repair" and "blind" not in held[card_id]
    assert claims.extract(delivered).keys() == {"d1", "d2"}  # checked again
    assert answer(delivered, said("d1")) == []  # the same answer is recorded once


@pytest.mark.parametrize(
    "over,error",
    [
        ({"option_id": None}, "E-ANSWER-AMBIGUOUS"),
        ({"option_id": "o9"}, "E-ANSWER-AMBIGUOUS"),
        ({"revision": 7}, "E-ANSWER-STALE"),
        ({"words": " "}, "E-ANSWER-EMPTY"),
        ({"card": "d9"}, "E-ANSWER-CARD"),
    ],
)
def test_an_answer_that_is_not_clear_records_nothing(delivered, over, error):
    before = read(delivered, "checks.json")
    with pytest.raises(record.RecordError, match=error):
        answer(delivered, said("d1", **over))
    assert not (delivered / "answers.json").exists()
    assert read(delivered, "checks.json") == before


def test_record_plan_needs_an_answer_and_a_card_that_passed_again(delivered, capsys):
    edits = delivered / "edits.json"
    edits.write_text(json.dumps({"edits": [edit("d3")]}))
    args = ("--dir", str(delivered), "--edits", str(edits))
    assert cli(record.record_plan_main, *args) == 1
    assert "E-PLAN-NO-ANSWER" in capsys.readouterr().err
    assert not (delivered / "recording-plan.md").exists()
    answer(delivered, said("d3"))
    assert cli(record.record_plan_main, *args) == 1
    assert "E-PLAN-NOT-PASSED" in capsys.readouterr().err
    passed(delivered)
    assert cli(record.record_plan_main, *args) == 0
    assert cli(record.record_plan_main, *args) == 0  # no duplicate
    plan = (delivered / "recording-plan.md").read_text()
    assert plan.count("## Card d3") == 1 and '"Paint it green."' in plan
    # a later answer voids the pending edit of the card
    answer(delivered, said("d3", reference="chat message 9"))
    assert "## Card d3" not in (delivered / "recording-plan.md").read_text()


def test_record_plan_refuses_an_answer_the_owner_replaced(delivered):
    answer(delivered, said("d3"))
    passed(delivered)
    answer(delivered, said("d3", reference="chat message 9", option_id="o1"))
    passed(delivered)
    with pytest.raises(record.RecordError) as refused:
        record.record_plan(delivered, {"edits": [edit("d3")]})
    text = str(refused.value)
    assert text.startswith("E-PLAN-OLD-ANSWER: card d3: the answer chat message 4")
    assert text.endswith("chat message 9")
    assert "## Card d3" not in (delivered / "recording-plan.md").read_text()
    newest = {**edit("d3"), "answer": "chat message 9"}
    assert record.record_plan(delivered, {"edits": [newest]}) == 1


def test_only_the_answered_card_gets_the_extra_repair(delivered):
    answer(delivered, said("d1"))
    held = read(delivered, "checks.json")["cards"]
    assert held["d1"]["owner_regenerations"] == 1
    assert "owner_regenerations" not in held["d2"] and held["d2"]["state"] == "repair"
    for revision in (2, 3, 4):  # both fail three times
        for card_id in ("d1", "d2"):
            write(delivered, card(card_id, aliases=[card_id], revision=revision))
        check_claims(delivered, "contradicted")
    held = read(delivered, "checks.json")["cards"]
    assert held["d2"]["state"] == "blocked" and "blocked_by" not in held["d2"]
    assert held["d1"]["state"] == "repair"  # the answered card has one more


def test_record_plan_refuses_an_edit_once_the_answered_option_changed(delivered):
    answer(delivered, said("d3"))
    data = card("d3", aliases=["d3"], revision=2)
    data["options"][2]["description"] = "Two coats of green."
    write(delivered, data)
    passed(delivered)
    with pytest.raises(record.RecordError, match="E-PLAN-STALE"):
        record.record_plan(delivered, {"edits": [edit("d3")]})


def test_a_card_that_used_its_repairs_gets_exactly_one_more(tmp_path):
    out = folder(tmp_path, "d1")
    for revision in (1, 2, 3):
        write(out, card("d1", revision=revision))
        check_claims(out, "contradicted")
    assert read(out, "checks.json")["cards"]["d1"]["state"] == "blocked"
    assert answer(out, said("d1", revision=3)) == ["d1"]
    write(out, card("d1", revision=4))
    check_claims(out, "contradicted")
    assert read(out, "checks.json")["cards"]["d1"]["state"] == "repair"
    write(out, card("d1", revision=5))
    check_claims(out, "contradicted")
    assert read(out, "checks.json")["cards"]["d1"]["state"] == "blocked"


# ---- a stubbed standard run ----


def tree(path: Path) -> set[str]:
    return {str(p.relative_to(path)) for p in path.rglob("*")}


def stubbed(repo: Path, *ids: str, **over: Any) -> Path:
    out = repo / ".dev/decide/run"
    folder(out, *ids, **over)
    assert contract_cli("--run", str(out)) == 0
    return out


@pytest.mark.parametrize(
    "route,state", [("none", "READY"), ("person-only", "AWAITING_OWNER")]
)
def test_a_standard_run_writes_its_result_and_nothing_outside_its_folder(
    tmp_path, route, state
):
    (tmp_path / "keep.txt").write_text("x")
    before = tree(tmp_path)
    origin = {"kind": "worker", "reply_route": route}
    out = stubbed(tmp_path, "d1", origin=origin)
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    result = read(out, "result.json")
    assert result["state"] == state and result["exit_code"] == 0
    assert result["pack_path"] == str(out / "pack.md") and result["verified"]
    assert result["decisions"] == [
        {
            "id": "d1",
            "class": "OPEN",
            "status": "ok",
            "pick_option_id": "o3",
            "pick_text": "Paint it green",
            "confidence_level": "moderate",
            "rationale": "Over Leave it bare: Bare wood rots. Over Ask the owner: "
            "Waiting loses the painter.",
            "card_path": str(out / "cards/d1.json"),
        }
    ]
    assert result["independence"]["state"] == "independence unknown"  # no calls made
    assert result["min_cli_version"] == run.MIN_CLI_VERSION and result["digests"]
    assert contract.validate_row(result["decisions"][0]) == []
    new = tree(tmp_path) - before
    allowed = (".dev", ".dev/decide", ".dev/decide/run")
    assert new and all(p in allowed or p.startswith(".dev/decide/run/") for p in new)


def test_an_unfinished_run_writes_no_result(tmp_path, capsys):
    out = stubbed(tmp_path, "d1")
    check_claims(out)  # no blind read
    assert contract_cli("--run", str(out), "--finish") == 3
    assert "E-NOT-FINISHED: no card has passed for d1" in capsys.readouterr().err
    assert not (out / "result.json").exists()


def test_a_run_stopped_by_the_call_cap_is_partial(tmp_path):
    out = stubbed(tmp_path, "d1", "d2", call_cap=1)
    check_claims(out)
    render.render(out)
    blindread.score(out, "d1", *replies(out, "d1"))
    held = {"attempt_id": "a0001", "kind": "call", "stage": "blind-read"}
    (out / "reservations.jsonl").write_text(json.dumps(held) + "\n")
    assert contract_cli("--run", str(out), "--finish") == 20
    result = read(out, "result.json")
    assert result["state"] == "PARTIAL" and result["blocked_ids"] == ["d2"]
    assert result["decisions"][1]["rationale"] == "cap reached"
    assert result["calls"] == {"used": 1, "cap": 1, "by_stage": {"blind-read": 1}}
    text = (out / "pack.md").read_text()
    assert "# Decision pack: PARTIAL" in text and "**BLOCKED: card d2.**" in text
    assert "cap reached" in text and "earlier version" not in text


def test_an_option_the_pipeline_added_is_reported_as_the_pick(tmp_path):
    out = stubbed(tmp_path, "d1")
    data = json.loads((out / "request.json").read_text())
    data["decisions"][0]["options"] = [{"id": "o1", "text": "bare"}]
    (out / "request.json").write_text(json.dumps(data))
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    row = read(out, "result.json")["decisions"][0]
    assert row["status"] == "ok" and row["pick_option_id"] == "o3"


def test_an_open_card_keeps_every_option_the_request_gave(tmp_path, capsys):
    out = stubbed(tmp_path, "d1")
    renamed = json.dumps(card("d1", aliases=["d1"])).replace('"o3"', '"opt-1a2b"')
    write(out, json.loads(renamed))
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 3  # even without `pack`
    assert not (out / "result.json").exists()
    _, states, problems = cards.pack(out)
    assert states["d1"] == "repair"
    assert [w for said, w in problems if "keep every option" in said] == ["o3"]


def finished_again(out: Path, card_id: str, code: int, revision: int = 1) -> None:
    """Without a new answer `finish` refuses; with one it keeps the old file and writes."""
    old = (out / "result.json").read_text()
    assert contract_cli("--run", str(out), "--finish") == 2  # nothing was answered
    assert (out / "result.json").read_text() == old
    answer(out, said(card_id, revision=revision))
    write(out, card(card_id, aliases=[card_id], revision=revision + 1))
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == code
    kept = list(out.glob("result.2*.json"))  # dated, and nothing is deleted
    assert [p.read_text() for p in kept] == [old]
    assert contract_cli("--run", str(out), "--finish") == 2  # the answer counts once


def test_a_waiting_result_is_written_again_after_an_answer(tmp_path):
    origin = {"kind": "worker", "reply_route": "person-only"}
    out = stubbed(tmp_path, "d1", origin=origin)
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    assert read(out, "result.json")["state"] == "AWAITING_OWNER"
    finished_again(out, "d1", 0)
    assert read(out, "result.json")["state"] == "READY"


def test_a_partial_result_is_written_again_after_an_answer(tmp_path):
    out = stubbed(tmp_path, "d1", "d2", call_cap=1)
    check_claims(out)
    render.render(out)
    blindread.score(out, "d1", *replies(out, "d1"))
    held = {"attempt_id": "a0001", "kind": "call", "stage": "blind-read"}
    (out / "reservations.jsonl").write_text(json.dumps(held) + "\n")
    assert contract_cli("--run", str(out), "--finish") == 20
    finished_again(out, "d1", 20)  # d2 is still cut off by the call cap
    result = read(out, "result.json")
    assert result["state"] == "PARTIAL" and result["blocked_ids"] == ["d2"]


def test_a_blocked_result_is_written_again_after_an_answer(tmp_path):
    out = stubbed(tmp_path, "d1")
    for revision in (1, 2, 3):
        write(out, card("d1", aliases=["d1"], revision=revision))
        check_claims(out, "contradicted")
    assert contract_cli("--run", str(out), "--finish") == 20
    assert read(out, "result.json")["blocked_ids"] == ["d1"]
    finished_again(out, "d1", 0, revision=3)
    assert read(out, "result.json")["blocked_ids"] == []


def test_a_decided_card_gives_an_ok_row_with_no_pick(tmp_path):
    out = stubbed(tmp_path, "d1")
    data = card(
        "d1",
        aliases=["d1"],
        authority_labels=["Owner answer"],
        premise_ids=["e1"],
        premises=[{"id": "e1", "text": "Green it is.", "label": "Owner answer"}],
        options="none: the question is closed",
        pick="none: the question is closed",
        flips="none: the question is closed",
        answer_lines=["none: no answer is asked"],
        **{"class": "DECIDED"},
    )
    write(out, data)
    evidence = read(out, "evidence.json")
    evidence["entries"][0]["label"] = "Owner answer"
    (out / "evidence.json").write_text(json.dumps(evidence))
    check_claims(out)
    render.render(out)
    reader, grader = replies(out, "d1", option_count=0)
    assert blindread.score(out, "d1", reader, grader)["verdict"] == "PASS"
    assert contract_cli("--run", str(out), "--finish") == 0
    row = read(out, "result.json")["decisions"][0]
    assert (row["class"], row["status"], row["pick_option_id"]) == (
        "DECIDED",
        "ok",
        None,
    )


def test_a_run_with_no_decisions_is_empty(tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    request(out)
    assert contract_cli("--run", str(out), "--finish") == 21
    result = read(out, "result.json")
    assert result["state"] == "EMPTY" and result["pack_path"] is None


def test_a_decision_the_cap_left_without_a_card_is_blocked_in_the_pack(tmp_path):
    out = stubbed(tmp_path, "d1", "d2", call_cap=1)
    (out / "cards/d2.json").unlink()
    passed(out)
    held = {"attempt_id": "a0001", "kind": "call", "stage": "blind-read"}
    (out / "reservations.jsonl").write_text(json.dumps(held) + "\n")
    assert contract_cli("--run", str(out), "--finish") == 20
    text = (out / "pack.md").read_text()
    assert "# Decision pack: PARTIAL" in text
    assert "**BLOCKED: decision d2 has no card.** cap reached" in text


@pytest.mark.parametrize(
    "row,added,said",
    [
        ({}, set(), None),
        ({"pick_option_id": None}, set(), "an OPEN row with options needs a pick"),
        ({"pick_option_id": None, "class": "DECIDED"}, set(), None),
        ({"pick_option_id": "opt-9"}, set(), "not in the request and not added"),
        ({"pick_option_id": "opt-9"}, {"opt-9"}, None),
        ({"status": "failed"}, set(), "only an ok row has a pick"),
        ({"status": "BLOCKED", "pick_option_id": None}, set(), None),
    ],
)
def test_the_result_writer_checks_the_rows_of_the_full_pipeline(
    tmp_path, row, added, said, capsys
):
    request(tmp_path, "d1")
    asked = json.loads((tmp_path / "request.json").read_text())
    built = {"id": "d1", "class": "OPEN", "status": "ok", "pick_option_id": "o3"}
    built.update(pick_text="Paint it green", rationale="Bare wood rots.")
    built.update(row)
    now = "2026-01-02T03:04:05Z"
    code = contract.write_result(
        tmp_path / "result.json",
        asked,
        None,
        tmp_path / "models.jsonl",
        now,
        now,
        pack_path=tmp_path / "pack.md",
        graded=[built],
        added={"d1": added},
    )
    if said is None:
        assert code in (0, 20) and (tmp_path / "result.json").exists()
    else:
        assert code == 2 and said in capsys.readouterr().err
        assert not (tmp_path / "result.json").exists()


def test_a_request_with_no_options_needs_no_pick_id(tmp_path):
    out = stubbed(tmp_path, "d1")
    data = json.loads((out / "request.json").read_text())
    del data["decisions"][0]["options"]
    (out / "request.json").write_text(json.dumps(data))
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    row = read(out, "result.json")["decisions"][0]
    assert row["pick_option_id"] is None and row["pick_text"] == "Paint it green"


# ---- an answer whose reset was cut short (issue 1770) ----


def cut_short(out: Path, monkeypatch, *rows: dict[str, Any]) -> None:
    """`answer` stopped after `answers.json`, before the check state."""

    def boom(*_: Any) -> None:
        raise KeyboardInterrupt

    with monkeypatch.context() as patch:
        patch.setattr(record, "_write_plan", boom)
        with pytest.raises(KeyboardInterrupt):
            answer(out, *rows)


def test_a_cut_short_answer_is_redone_when_given_again(delivered, monkeypatch, capsys):
    cut_short(delivered, monkeypatch, said("d1"))
    with pytest.raises(record.RecordError, match="E-PLAN-NOT-PASSED"):
        record.record_plan(delivered, {"edits": [edit("d1")]})
    assert answer(delivered, said("d1")) == ["d1", "d2"]
    assert answer(delivered, said("d1")) == []
    held = read(delivered, "checks.json")["cards"]["d1"]
    assert held["answer"] == said("d1")["reference"]
    assert held["owner_regenerations"] == 1


def test_finish_refuses_while_a_reset_is_unfinished(tmp_path, monkeypatch, capsys):
    out = stubbed(tmp_path, "d1")
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    cut_short(out, monkeypatch, said("d1"))
    assert contract_cli("--run", str(out), "--finish") == 2
    assert "E-ANSWER-UNFINISHED" in capsys.readouterr().err


def test_one_card_answered_twice_writes_a_result_each_time(tmp_path):
    out = stubbed(tmp_path, "d1")
    passed(out)
    assert contract_cli("--run", str(out), "--finish") == 0
    for revision, reference in ((1, "first"), (2, "second")):
        answer(out, said("d1", revision=revision, reference=reference))
        write(out, card("d1", aliases=["d1"], revision=revision + 1))
        passed(out)
        assert contract_cli("--run", str(out), "--finish") == 0
    assert len(list(out.glob("result.2*.json"))) == 2


def test_the_user_panel_copy_wins_and_changes_the_digests(tmp_path, monkeypatch):
    from superclaude.cli.review.decide.pipeline import resolve as rs

    home, project = tmp_path / "home", tmp_path / "project"
    monkeypatch.setenv("HOME", str(home))
    project.mkdir()
    monkeypatch.chdir(project)
    before = run.steering_files()
    for root, text in ((project, "{}"), (home, '{"user": true}')):
        folder = root / ".claude" / rs.SKILL
        folder.mkdir(parents=True)
        (folder / "decide-deep.json").write_text(text)
    assert rs.find_panel_file("decide-deep").is_relative_to(home)
    after = run.steering_files()
    assert after["panel:decide-deep"] != before["panel:decide-deep"]
    assert set(after) >= {"panel:decide-standard", "panel:decide-deep"}


def test_a_boolean_stage_limit_is_refused():
    assert any(
        "stage_limit" in p
        for p in contract.validate_result_extras({"stage_limit": True}, "v0")
    )
