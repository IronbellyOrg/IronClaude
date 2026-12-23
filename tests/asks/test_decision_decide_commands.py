"""The ``superclaude asks decide`` commands, end to end on the ledger fixtures (issue 1623, Task 8).

Invented text only. Every file lives under ``tmp_path``; the clock of the new module is pinned.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decide_commands as dcm
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_store import append
from tests.asks import test_decision_consumers as consumers
from tests.asks.test_decision_matching import ask_id, real_ask
from tests.asks.test_decision_rollup import FakeGit, porcelain
from tests.asks.test_decision_store import write_source

# the ledger world of the decided-command tests: a Coordinator checkout and two worktrees
world = consumers.world
decided_lines = consumers.decided_lines

NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
QUESTION = "Which store should hold the cache?"
OPTIONS = [
    {"label": "memory", "description": "fast, lost on restart"},
    {"label": "disk", "description": "slower, kept"},
    {"label": "both", "description": "keeps a copy in each"},
]


@pytest.fixture(autouse=True)
def pinned_clock(monkeypatch):
    monkeypatch.setattr(dcm, "utc_now", lambda: NOW)


def run(*args: str):
    result = CliRunner().invoke(asks_group, ["decide", *args])
    return result.exit_code, result.output


def run_json(*args: str):
    code, out = run(*args)
    return code, json.loads(out)


def classified(n: int, **over) -> dict:
    ask = ask_id(n)
    fields = {
        "question": QUESTION,
        "options": [{"label": o["label"], "effect": o["description"]} for o in OPTIONS],
        "recommend": {"label": "disk", "authority": "Agent triage", "reason": "kept"},
        "context": "The cache is read on every request.",
        "risk": "none",
        "evidence": [],
        "prior_answer": None,
        "multi_select": False,
        "quality": [],
    }
    category = over.pop("category", "open-decision")
    fields.update(over)
    return {
        "event": "classified",
        "event_id": f"classified:{ask}:ask-format/1",
        "ask_id": ask,
        "at": "2026-12-18T08:00:00Z",
        "by": "engine:asks",
        "v": 1,
        "category": category,
        "complexity": "standard",
        "taxonomy_version": "ask-format/1",
        "fields": fields,
    }


def dispatch_ask(n: int, **over) -> dict:
    return real_ask(
        n,
        question=over.pop("question", QUESTION),
        options=OPTIONS,
        kind=over.pop("kind", "dispatch"),
        dispatch=over.pop("dispatch", f"ctx_{n:04d}"),
        **over,
    )


def result_json(**row_over) -> dict:
    row = {
        "id": "d1",
        "class": "OPEN",
        "status": "ok",
        "pick_option_id": "o2",
        "pick_text": "disk: slower, kept",
        "confidence_level": "high",
        "rationale": "It is kept across restarts.",
    }
    row.update(row_over)
    return {
        "schema": "decide-result/1",
        "run_id": "r",
        "config": "v0",
        "depth": "standard",
        "state": "READY",
        "exit_code": 0,
        "decisions": [row],
    }


def build(world, tmp_path, n: int = 1):
    code, out = run_json("build", ask_id(n), "--out-root", str(tmp_path / "runs"))
    return code, out


def write_result(run_dir: str, result: dict | None):
    if result is not None:
        (Path(run_dir) / "result.json").write_text(json.dumps(result), encoding="utf-8")


def seeded(world, *asks_and_notes):
    world.write_asks(*asks_and_notes)


def decided_of(world) -> list[dict]:
    return decided_lines(world)


# ------------------------------------------------------------------------------- help


def test_the_group_lists_its_five_subcommands_and_asks_lists_decide_once():
    from superclaude.cli.main import main

    code, out = run("--help")
    assert code == 0
    block = out.split("Commands:", 1)[1]
    names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
    assert names == ["build", "delivered", "reply-text", "route", "sent"]

    top = CliRunner().invoke(main, ["asks", "--help"])
    assert top.exit_code == 0, top.output
    listed = [
        ln.split()[0]
        for ln in top.output.split("Commands:", 1)[1].splitlines()
        if ln.startswith("  ")
    ]
    assert listed.count("decide") == 1


# --------------------------------------------------------------------- the whole path


def test_build_then_route_live_records_one_decided_line_and_a_second_call_adds_none(
    world,
    tmp_path,
):
    seeded(world, dispatch_ask(1), classified(1))
    code, built = run_json(
        "build", ask_id(1)
    )  # the default folder: .dev/decide of the checkout
    assert (code, built["status"]) == (0, "built")
    run_dir = built["run_dir"]
    assert Path(run_dir).name == "20261218T100000Z-q-000001"
    assert Path(run_dir).parent == (world.coord / ".dev" / "decide").resolve()
    request = json.loads((Path(run_dir) / "request.json").read_text())
    assert request == built["request"] and request["config"] == "v0"
    assert request["output_dir"] == run_dir
    assert request["origin"]["labels"] == ["memory", "disk", "both"]
    write_result(run_dir, result_json())

    code, out = run_json("route", ask_id(1), "--run-dir", run_dir, "--live")
    assert code == 0 and out["status"] == "applied"
    assert (out["route"], out["reason"], out["would_route"]) == (
        "answer",
        "ok",
        "answer",
    )
    assert out["reply_text"].startswith("Decide recommendation (not an owner decision")
    assert "Pick: disk" in out["reply_text"]
    (line,) = decided_of(world)
    assert (line["config"], line["pipeline"], line["route"]) == (
        "v0",
        "standard",
        "answer",
    )
    assert (line["pick"], line["confidence"], line["status"]) == (
        "disk",
        "high",
        "succeeded",
    )
    assert line["attempt"] == Path(run_dir).name and line["answer"].startswith(
        "disk\n\n"
    )
    assert line["result_ref"] == f".dev/decide/{Path(run_dir).name}/result.json"
    held = world.coord_source.read_bytes()

    code, again = run_json("route", ask_id(1), "--run-dir", run_dir, "--live")
    assert (
        code == 0 and again["route"] == "answer"
    )  # the first review found this broken
    assert world.coord_source.read_bytes() == held
    assert len(decided_of(world)) == 1

    code, refused = run_json("build", ask_id(1))
    assert (code, refused) == (
        2,
        {"status": "refused", "reason": "already_decided", "detail": None},
    )


def test_a_third_ask_with_the_same_question_in_the_same_worktree_is_a_repeat(
    world, tmp_path
):
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(3),
        classified(3),
    )
    _, one = build(world, tmp_path, 1)
    write_result(one["run_dir"], result_json())
    assert (
        run_json("route", ask_id(1), "--run-dir", one["run_dir"], "--live")[1]["route"]
        == "answer"
    )

    _, three = build(world, tmp_path, 3)
    write_result(three["run_dir"], result_json())
    code, out = run_json("route", ask_id(3), "--run-dir", three["run_dir"], "--live")
    assert (code, out["route"], out["reason"]) == (0, "escalate", "repeat")
    assert out["reply_text"] is None
    assert [d["route"] for d in decided_of(world)] == ["answer", "escalate"]


# ----------------------------------------------------------------------- the live gate


def test_without_live_the_result_is_a_draft_recorded_with_its_would_be_route(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build(world, tmp_path)
    write_result(built["run_dir"], result_json())
    code, out = run_json("route", ask_id(1), "--run-dir", built["run_dir"])
    assert code == 0
    assert (out["route"], out["reason"], out["would_route"]) == (
        "escalate",
        "shadow_phase",
        "answer",
    )
    assert out["reply_text"] is None
    (line,) = decided_of(world)
    assert (line["route"], line["reason"], line["would_route"]) == (
        "escalate",
        "shadow_phase",
        "answer",
    )
    assert line["pick"] == "disk"  # the draft keeps Decide's pick for the owner


def test_dry_run_records_nothing(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build(world, tmp_path)
    write_result(built["run_dir"], result_json())
    code, out = run_json(
        "route", ask_id(1), "--run-dir", built["run_dir"], "--live", "--dry-run"
    )
    assert (code, out["status"], out["route"]) == (0, "dry_run", "answer")
    assert decided_of(world) == []


# ---------------------------------------------------------------- the escalate cases


def test_a_screen_ask_still_escalates_with_live_and_is_recorded_as_a_draft(
    world, tmp_path
):
    seeded(world, real_ask(1, question=QUESTION, options=OPTIONS), classified(1))
    run_dir = tmp_path / "runs" / "manual-run"
    run_dir.mkdir(parents=True)
    from superclaude.cli.asks import decision_decide as dd

    request = dd.build_request(
        {"ask_id": ask_id(1), "question": QUESTION},
        classified(1),
        run_id="manual-run",
        output_dir=str(run_dir),
    )
    (run_dir / "request.json").write_text(json.dumps(request))
    write_result(str(run_dir), result_json())
    code, out = run_json("route", ask_id(1), "--run-dir", str(run_dir), "--live")
    assert (code, out["route"], out["reason"]) == (0, "escalate", "not_dispatch")
    (line,) = decided_of(world)
    assert (line["route"], line["reason"], line["pick"]) == (
        "escalate",
        "not_dispatch",
        "disk",
    )


def test_a_missing_confidence_or_result_escalates(world, tmp_path):
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(2, question="Other question?"),
        classified(2, question="Other question?"),
    )
    _, one = build(world, tmp_path, 1)
    row = result_json()
    del row["decisions"][0]["confidence_level"]
    write_result(one["run_dir"], row)
    out = run_json("route", ask_id(1), "--run-dir", one["run_dir"], "--live")[1]
    assert (out["route"], out["reason"]) == ("escalate", "confidence_low")

    _, two = build(world, tmp_path, 2)  # no result.json written at all
    out = run_json("route", ask_id(2), "--run-dir", two["run_dir"], "--live")[1]
    assert (out["route"], out["reason"]) == ("escalate", "no_result")
    assert {d["status"] for d in decided_of(world) if d["ask_id"] == ask_id(2)} == {
        "failed"
    }


def test_build_of_an_ask_with_no_classified_line_exits_2_with_no_category(
    world, tmp_path
):
    seeded(world, dispatch_ask(1))
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "no_category")
    assert not (tmp_path / "runs").exists()  # nothing written, no draft


def test_route_refuses_an_unknown_ask_a_closed_ask_and_a_folder_with_no_request(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    assert (
        run_json("route", ask_id(9), "--run-dir", str(tmp_path))[1]["reason"]
        == "unmatched"
    )
    assert (
        run_json("route", ask_id(1), "--run-dir", str(tmp_path))[1]["reason"]
        == "no_request"
    )
    assert decided_of(world) == []
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    code, out = run_json("route", ask_id(1), "--run-dir", str(tmp_path))
    assert (code, out["reason"]) == (2, "not_open")


def test_build_never_follows_an_existing_run_folder(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    planted = tmp_path / "runs" / "20261218T100000Z-q-000001"
    planted.parent.mkdir(parents=True)
    (tmp_path / "elsewhere").mkdir()
    planted.symlink_to(tmp_path / "elsewhere")
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert list((tmp_path / "elsewhere").iterdir()) == []


# ------------------------------------------------------------- the worker's checkout


def symlink_free(path: str) -> bool:
    """The rule of Decide's symlink check (``refuse_symlinked_output``, issue 917) on an output
    folder: absolute, no ``..`` part and no link among the components below the first one."""
    if not os.path.isabs(path):
        return False
    parts = [p for p in path.split("/") if p not in ("", ".")]
    current = "/"
    for i, part in enumerate(parts):
        if part == "..":
            return False
        current = os.path.join(current, part)
        if i > 0 and os.path.islink(current):
            return False
    return True


def test_build_puts_the_workers_checkout_in_the_request_and_the_run_folder_in_the_coordinator_checkout(
    world,
):
    # Decide reads the files a question names inside the checkout it runs in. A question about a
    # file that is only in the worker's branch must be read there, while the three run files
    # stay in the Coordinator checkout.
    seeded(world, dispatch_ask(1), classified(1))
    code, built = run_json("build", ask_id(1))
    assert code == 0
    assert built["worktree"] == str(world.wt)
    request = json.loads((Path(built["run_dir"]) / "request.json").read_text())
    assert request["origin"]["worktree"] == str(world.wt)
    out = Path(request["output_dir"])
    assert out.is_absolute() and world.coord.resolve() in out.parents
    assert world.wt.resolve() not in out.parents
    # PR 1621 refuses an output folder that is, or sits under, a link: this one passes
    assert symlink_free(request["output_dir"])
    assert os.path.realpath(request["output_dir"]) == request["output_dir"]


def test_build_refuses_an_ask_with_no_worktree_and_writes_nothing(world, tmp_path):
    seeded(world, dispatch_ask(1, worktree=None), classified(1))
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "no_worktree")
    assert not (tmp_path / "runs").exists()


def test_build_refuses_a_checkout_that_is_gone_from_disk(world, tmp_path, monkeypatch):
    seeded(world, dispatch_ask(1), classified(1))
    monkeypatch.setattr(dcm, "_checkout_exists", lambda path: False)
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "worktree_gone")
    assert not (tmp_path / "runs").exists()


def test_build_refuses_a_worktree_that_git_no_longer_lists(
    world, tmp_path, monkeypatch
):
    # the ask is read from the mirror of a retired worktree: no checkout of that name is left,
    # and Decide must not read some other checkout instead
    write_source(
        world.coord / ".dev" / "decisions",
        "issue-989.jsonl",
        [dispatch_ask(1), classified(1)],
    )
    git = FakeGit(
        porcelain(
            (world.main, "master"),
            (world.coord, "Coordinator"),
            (world.wt2, "ironbelly/issue-7"),
        )
    )
    monkeypatch.setattr(ds, "default_git_runner", git)
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "worktree_gone")
    assert not (tmp_path / "runs").exists()


# ---------------------------------------------------------------------- reply-text


def test_reply_text_decide_needs_the_recorded_answer_route(world, tmp_path):
    other = "Another question?"
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(2, question=other),
        classified(2, question=other),
    )
    _, draft = build(world, tmp_path, 1)
    write_result(draft["run_dir"], result_json())
    args = ("reply-text", ask_id(1), "--kind", "decide", "--run-dir", draft["run_dir"])
    code, out = run_json(*args)
    assert (code, out["reason"]) == (2, "not_routed_answer")  # nothing recorded yet
    run_json("route", ask_id(1), "--run-dir", draft["run_dir"])  # a draft, no --live
    assert run_json(*args)[1]["reason"] == "not_routed_answer"  # a draft is never sent
    # the same folder cannot be re-routed live: its line is a draft, a changed body is a conflict
    code, out = run_json("route", ask_id(1), "--run-dir", draft["run_dir"], "--live")
    assert (code, out["reason"]) == (2, "event_conflict")

    _, live = build(world, tmp_path, 2)
    write_result(live["run_dir"], result_json())
    run_json("route", ask_id(2), "--run-dir", live["run_dir"], "--live")
    code, out = run_json(
        "reply-text", ask_id(2), "--kind", "decide", "--run-dir", live["run_dir"]
    )
    assert code == 0 and out["status"] == "built"
    assert "Pick: disk" in out["text"] and out["text"].endswith("as WC-12 says.")


def test_route_and_reply_text_refuse_a_run_folder_built_for_another_ask(
    world, tmp_path
):
    other = "Another question?"
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(2, question=other),
        classified(2, question=other),
    )
    _, first = build(world, tmp_path, 1)
    write_result(first["run_dir"], result_json())
    # ask 2 is routed with the folder that was built for ask 1: nothing is recorded
    code, out = run_json("route", ask_id(2), "--run-dir", first["run_dir"], "--live")
    assert (code, out["reason"]) == (2, "request_mismatch")
    assert decided_of(world) == []
    # a folder copied under another name is refused too (the request names its own folder)
    copy = tmp_path / "copy"
    copy.mkdir()
    (copy / "request.json").write_text(
        (Path(first["run_dir"]) / "request.json").read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    code, out = run_json("route", ask_id(1), "--run-dir", str(copy), "--live")
    assert (code, out["reason"]) == (2, "request_mismatch")
    assert decided_of(world) == []
    assert run_json("route", ask_id(1), "--run-dir", first["run_dir"], "--live")[0] == 0
    code, out = run_json(
        "reply-text", ask_id(2), "--kind", "decide", "--run-dir", first["run_dir"]
    )
    # ask 2 has no recorded line for that run
    assert (code, out["reason"]) == (2, "not_routed_answer")


def test_reply_text_refuses_a_folder_that_changed_after_route_recorded_the_pick(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build(world, tmp_path, 1)
    write_result(built["run_dir"], result_json())
    assert run_json("route", ask_id(1), "--run-dir", built["run_dir"], "--live")[0] == 0
    args = ("reply-text", ask_id(1), "--kind", "decide", "--run-dir", built["run_dir"])
    assert run_json(*args)[0] == 0
    write_result(built["run_dir"], result_json(rationale="A different reason."))
    code, out = run_json(*args)  # the same pick with another rationale is a change too
    assert (code, out["reason"]) == (2, "record_changed")
    write_result(
        built["run_dir"],
        result_json(pick_option_id="o1", pick_text="memory: fast, lost on restart"),
    )
    code, out = run_json(*args)
    assert (code, out["reason"]) == (2, "record_changed")


def test_reply_text_fact_and_owner(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    code, out = run_json(
        "reply-text", ask_id(1), "--kind", "fact", "--fact", "It is 12."
    )
    assert (code, out["reason"]) == (2, "no_source")
    code, out = run_json(
        "reply-text",
        ask_id(1),
        "--kind",
        "fact",
        "--fact",
        "It is 12.",
        "--source",
        "a.py:3",
    )
    assert (
        code == 0
        and "Source: a.py:3" in out["text"]
        and out["text"].startswith("Not an owner decision.")
    )
    assert (
        run_json("reply-text", ask_id(1), "--kind", "owner")[1]["reason"]
        == "not_answered"
    )
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    code, out = run_json("reply-text", ask_id(1), "--kind", "owner")
    assert code == 0 and "\nmemory\n" in out["text"] and "Channel: chat" in out["text"]
    assert (
        run_json("reply-text", ask_id(7), "--kind", "owner")[1]["reason"] == "unmatched"
    )


# --------------------------------------------------------------------------- sent

SENT = (
    'Decide answered q-{n:06x} (Question {n}?): sent "disk" with high confidence on {date}. '
    "A recommendation, not your decision; tell the coordinator the new answer to overrule it."
)


def put_decided(
    world,
    n: int,
    at: str,
    route: str = "answer",
    attempt: str | None = None,
    delivered: bool = True,
):
    """One ``decided`` line; by default its answer was also sent (``delivered.json`` beside it)."""
    attempt = attempt or f"run-{n}"
    run_dir = world.coord / ".dev" / "decide" / attempt
    run_dir.mkdir(parents=True, exist_ok=True)
    if delivered and route == "answer":
        (run_dir / "delivered.json").write_text(
            json.dumps(
                {
                    "schema": "decide-delivered/1",
                    "ask_id": ask_id(n),
                    "attempt": attempt,
                    "message_id": "msg_1",
                    "at": at,
                }
            ),
            encoding="utf-8",
        )
    event = {
        "event": "decided",
        "event_id": f"decided:{ask_id(n)}:standard:v0:{attempt}",
        "ask_id": ask_id(n),
        "at": at,
        "pipeline": "standard",
        "config": "v0",
        "attempt": attempt,
        "answer": "disk\n\nIt is kept.",
        "tokens": None,
        "seconds": None,
        "result_ref": f".dev/decide/{attempt}/result.json",
        "status": "succeeded",
        "route": route,
        "reason": "ok" if route == "answer" else "disagrees",
        "would_route": route,
        "confidence": "high",
        "pick": "disk",
    }
    assert append(world.coord_source, event, by="decide:v0").ok


def sent(*flags: str) -> list[str]:
    code, out = run("sent", *flags)
    assert code == 0, out
    return out.strip().splitlines()


def test_sent_lists_an_open_ask_with_a_sent_answer_and_nothing_for_a_draft(world):
    seeded(world, real_ask(1), real_ask(2))
    assert sent() == ["No Decide answers are waiting for the owner."]
    put_decided(world, 1, "2026-12-20T10:00:00Z")
    put_decided(world, 2, "2026-12-20T11:00:00Z", route="escalate")  # a draft
    assert sent() == [SENT.format(n=1, date="2026-12-20")]


def test_an_open_ask_whose_answer_line_is_older_than_since_is_still_listed(world):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z")
    assert sent("--since", "2026-12-22T00:00:00Z") == [
        SENT.format(n=1, date="2026-12-20")
    ]
    assert sent() == sent("--since", "2026-12-22T00:00:00Z")


def test_an_ask_the_owner_answered_is_listed_once_by_the_time_of_its_decide_line(world):
    seeded(world, real_ask(1), real_ask(2))
    put_decided(world, 1, "2026-12-20T10:00:00Z")  # a Decide line after --since
    put_decided(world, 2, "2026-12-18T09:00:00Z")  # a Decide line before --since
    assert world.say("q-000001", "q-000001: memory", "rec-1")[0] == 0
    assert world.say("q-000002", "q-000002: memory", "rec-2")[0] == 0
    assert sent() == [
        "No Decide answers are waiting for the owner."
    ]  # both closed, no --since
    # the owner's answers are both timed after --since, but only the Decide line counts
    assert sent("--since", "2026-12-19T00:00:00Z") == [
        SENT.format(n=1, date="2026-12-20")
    ]


def test_an_ask_that_later_gets_an_escalate_line_is_not_listed_as_open(world):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z", attempt="run-a")
    put_decided(world, 1, "2026-12-21T10:00:00Z", route="escalate", attempt="run-b")
    assert sent() == ["No Decide answers are waiting for the owner."]
    assert sent("--since", "2026-12-21T00:00:00Z") == [
        "No Decide answers are waiting for the owner."
    ]
    assert sent("--since", "2026-12-20T00:00:00Z") == [
        SENT.format(n=1, date="2026-12-20")
    ]


def test_an_answer_recorded_exactly_at_since_is_listed_because_the_boundary_is_inclusive(
    world,
):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z")
    assert (
        world.say("q-000001", "q-000001: memory")[0] == 0
    )  # closed, so only --since can list it
    assert sent("--since", "2026-12-20T10:00:00Z") == [
        SENT.format(n=1, date="2026-12-20")
    ]
    assert sent("--since", "2026-12-20T10:00:01Z") == [
        "No Decide answers are waiting for the owner."
    ]


def test_a_bad_since_is_refused(world):
    seeded(world, real_ask(1))
    code, out = run("sent", "--since", "yesterday")
    assert code == 2 and json.loads(out)["reason"] == "bad_since"


# ------------------------------------------------------------ delivery of a routed answer

UNSENT_LINE = (
    'Decide answered q-{n:06x} (Question {n}?) with "disk" on {date}, but no send is recorded, '
    "so the worker may still be waiting. Send it or relay the question, then record the send "
    "with `superclaude asks decide delivered`."
)


def test_a_routed_answer_with_no_recorded_send_is_not_listed_as_sent(world):
    # Codex and Greptile on PR 1644: route records the answer before anything is sent, and the
    # coordinator sends nothing when the worker's message id is unknown
    seeded(world, real_ask(1), real_ask(2))
    put_decided(world, 1, "2026-12-20T10:00:00Z", delivered=False)
    put_decided(world, 2, "2026-12-20T11:00:00Z")
    assert sent() == [
        SENT.format(n=2, date="2026-12-20"),
        dcm.UNSENT_HEADING,
        UNSENT_LINE.format(n=1, date="2026-12-20"),
    ]


def test_only_unsent_answers_print_the_heading_and_their_lines(world):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z", delivered=False)
    assert sent() == [dcm.UNSENT_HEADING, UNSENT_LINE.format(n=1, date="2026-12-20")]
    assert sent("--since", "2026-12-22T00:00:00Z") == sent()


def test_a_closed_ask_with_an_unsent_answer_is_not_listed_as_unsent(world):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z", delivered=False)
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    assert sent() == ["No Decide answers are waiting for the owner."]


def test_a_delivery_note_of_another_ask_or_attempt_does_not_count(world):
    seeded(world, real_ask(1))
    put_decided(world, 1, "2026-12-20T10:00:00Z", delivered=False)
    note = world.coord / ".dev" / "decide" / "run-1" / "delivered.json"
    for wrong in (
        {"ask_id": ask_id(2), "attempt": "run-1", "message_id": "m"},
        {"ask_id": ask_id(1), "attempt": "run-9", "message_id": "m"},
        {"ask_id": ask_id(1), "attempt": "run-1", "message_id": ""},
    ):
        note.write_text(json.dumps(wrong), encoding="utf-8")
        assert sent()[0] == dcm.UNSENT_HEADING


def routed(world, tmp_path, n: int = 1, live: bool = True) -> dict:
    """Build, give Decide a result and route ask ``n``; return the build output."""
    _, built = build(world, tmp_path, n)
    write_result(built["run_dir"], result_json())
    args = ["route", ask_id(n), "--run-dir", built["run_dir"]]
    assert run_json(*args, *(["--live"] if live else []))[0] == 0
    return built


def test_delivered_records_the_send_once_and_sent_then_lists_the_answer(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    built = routed(world, tmp_path)
    head = sent()
    assert head[0] == dcm.UNSENT_HEADING and len(head) == 2
    args = (
        "delivered",
        ask_id(1),
        "--run-dir",
        built["run_dir"],
        "--message-id",
        "msg_7",
    )
    code, out = run_json(*args)
    assert (code, out["status"], out["message_id"]) == (0, "recorded", "msg_7")
    note = json.loads((Path(built["run_dir"]) / "delivered.json").read_text())
    assert (note["ask_id"], note["attempt"], note["message_id"]) == (
        ask_id(1),
        Path(built["run_dir"]).name,
        "msg_7",
    )
    held = (Path(built["run_dir"]) / "delivered.json").read_bytes()
    code, again = run_json(*args)  # a second call adds nothing
    assert (code, again["status"]) == (0, "duplicate")
    assert (Path(built["run_dir"]) / "delivered.json").read_bytes() == held
    lines = sent()
    assert len(lines) == 1 and lines[0].startswith("Decide answered q-000001")
    assert 'sent "disk"' in lines[0]


def test_delivered_refuses_an_unknown_ask_a_draft_and_a_folder_of_another_ask(
    world, tmp_path
):
    other = "Another question?"
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(2, question=other),
        classified(2, question=other),
    )
    draft = routed(world, tmp_path, 1, live=False)  # a draft: route escalate
    path = ("--run-dir", draft["run_dir"], "--message-id", "m")
    assert run_json("delivered", ask_id(9), *path)[1]["reason"] == "unmatched"
    code, out = run_json("delivered", ask_id(1), *path)
    assert (code, out["reason"]) == (2, "not_routed_answer")
    live = routed(world, tmp_path, 2)
    code, out = run_json(
        "delivered", ask_id(1), "--run-dir", live["run_dir"], "--message-id", "m"
    )
    assert (code, out["reason"]) == (2, "request_mismatch")
    assert not (Path(draft["run_dir"]) / "delivered.json").exists()
    assert not (Path(live["run_dir"]) / "delivered.json").exists()


def test_delivered_needs_a_message_id(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    built = routed(world, tmp_path)
    code, out = run("delivered", ask_id(1), "--run-dir", built["run_dir"])
    assert code == 2 and "message-id" in out
    assert not (Path(built["run_dir"]) / "delivered.json").exists()


@pytest.mark.parametrize("leftover", ["", '{"schema": "decide-deliv', "[]", "null"])
def test_a_partial_delivery_note_does_not_block_the_retry(world, tmp_path, leftover):
    # an interrupted write used to leave an empty or cut file, and every retry then said
    # delivered_conflict while sent listed the send as missing (Greptile review)
    seeded(world, dispatch_ask(1), classified(1))
    built = routed(world, tmp_path)
    folder = Path(built["run_dir"])
    (folder / "delivered.json").write_text(leftover, encoding="utf-8")
    (folder / f"delivered.json.tmp.{os.getpid()}").write_text("{", encoding="utf-8")
    assert sent()[0] == dcm.UNSENT_HEADING  # a damaged note counts for nothing
    args = ("delivered", ask_id(1), "--run-dir", built["run_dir"], "--message-id", "m1")
    code, out = run_json(*args)
    assert (code, out["status"]) == (0, "recorded")
    note = json.loads((folder / "delivered.json").read_text())
    assert (note["ask_id"], note["message_id"]) == (ask_id(1), "m1")
    assert not list(folder.glob("delivered.json.tmp.*"))  # the temporary file is gone
    assert run_json(*args)[1]["status"] == "duplicate"
    assert len(sent()) == 1 and sent()[0].startswith("Decide answered q-000001")


def test_a_complete_note_of_another_ask_is_still_a_conflict(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    built = routed(world, tmp_path)
    note = Path(built["run_dir"]) / "delivered.json"
    other = {
        "ask_id": ask_id(2),
        "attempt": Path(built["run_dir"]).name,
        "message_id": "m",
    }
    note.write_text(json.dumps(other), encoding="utf-8")
    args = ("delivered", ask_id(1), "--run-dir", built["run_dir"], "--message-id", "m1")
    code, out = run_json(*args)
    assert (code, out["reason"]) == (2, "delivered_conflict")
    assert json.loads(note.read_text()) == other  # left as it was
