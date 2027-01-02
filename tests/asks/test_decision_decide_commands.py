"""The ``superclaude asks decide`` commands, end to end on the ledger fixtures (issue 1623, Task 8).

Invented text only. Every file lives under ``tmp_path``; the clock of the new module is pinned.
"""

from __future__ import annotations

import json
import os
import subprocess
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decide_commands as dcm
from superclaude.cli.asks import decide_worker as dw
from superclaude.cli.asks import decision_decide as dd
from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_store import append
from superclaude.cli.engine.state import locked
from superclaude.cli.review.decide import contract
from superclaude.cli.sweep import probes
from tests.asks import test_decision_consumers as consumers
from tests.asks import test_decision_decide_worker as workers
from tests.asks.test_decision_matching import ask_id, real_ask
from tests.asks.test_decision_rollup import FakeGit, porcelain
from tests.asks.test_decision_store import write_source

pytestmark = pytest.mark.usefixtures("every_depth")

# the ledger world of the decided-command tests: a Coordinator checkout and two worktrees
world = consumers.world
decided_lines = consumers.decided_lines

NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
REAL_PROVE = dw.prove  # the ``proof`` fixture stubs it
QUESTION = "Which store should hold the cache?"
OPTIONS = [
    {"label": "memory", "description": "fast, lost on restart"},
    {"label": "disk", "description": "slower, kept"},
    {"label": "both", "description": "keeps a copy in each"},
]


@pytest.fixture(autouse=True)
def pinned_clock(monkeypatch):
    monkeypatch.setattr(dcm, "utc_now", lambda: NOW)


@pytest.fixture(autouse=True)
def proof(monkeypatch):
    """Every asker is a proven worker; a test changes the returned dict to say otherwise."""
    held = {"dispatch": "ctx_proven", "terminal": "term_proven"}
    monkeypatch.setattr(dcm.decide_worker, "prove", lambda row: dw.Proof(**held))
    return held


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
        "config": "standard",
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


def test_the_group_lists_its_ten_subcommands_and_asks_lists_decide_once():
    from superclaude.cli.main import main

    code, out = run("--help")
    assert code == 0
    block = out.split("Commands:", 1)[1]
    names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
    assert names == [
        "build",
        "delivered",
        "reply-text",
        "route",
        "sent",
        "shadow-map",
        "shadow-pair",
        "shadow-record",
        "shadow-status",
        "type-answer",
    ]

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
    assert Path(run_dir).name == "20261218T100000Z-q-000001-standard"
    assert Path(run_dir).parent == (world.coord / ".dev" / "decide").resolve()
    request = json.loads((Path(run_dir) / "request.json").read_text())
    assert request == built["request"] and request["config"] == "standard"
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
        "standard",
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


def routed_live(world, tmp_path, ask: dict) -> dict:
    """Build and route ``ask`` with ``--live``; the printed object."""
    seeded(world, ask, classified(1))
    _, built = build(world, tmp_path)
    write_result(built["run_dir"], result_json())
    code, out = run_json("route", ask_id(1), "--run-dir", built["run_dir"], "--live")
    assert code == 0
    return out


def test_a_screen_ask_of_a_proven_worker_is_answered_by_typing(world, tmp_path):
    out = routed_live(world, tmp_path, real_ask(1, question=QUESTION, options=OPTIONS))
    assert (out["route"], out["delivery"], out["reply_text"]) == (
        "answer",
        "type",
        None,
    )


def test_a_dispatch_ask_is_answered_by_reply_without_a_stored_dispatch(world, tmp_path):
    out = routed_live(world, tmp_path, dispatch_ask(1, dispatch=None))
    assert (out["route"], out["delivery"]) == ("answer", "reply")
    assert out["reply_text"]


def test_a_stored_dispatch_without_a_proof_is_not_enough(world, tmp_path, proof):
    proof.clear()
    out = routed_live(world, tmp_path, dispatch_ask(1))
    assert (out["reason"], out["delivery"]) == ("not_dispatch", None)


@pytest.mark.parametrize(
    "who", ["owner-session", "other-project", "unknown-session", "no-run"]
)
def test_an_asker_the_real_proof_refuses_is_not_dispatch(
    world, tmp_path, monkeypatch, who
):
    seen = workers.World(tmp_path)
    rows = [workers.worker()]

    def resolve():
        if who == "no-run":
            raise probes.BindingError("no Run bound: pass --run <id>")
        return workers.RUN

    if who == "owner-session":
        seen.transcript(workers.user("please look at this"))
    elif who == "other-project":
        rows = [workers.worker(path="/home/u/worktrees/Other/issue-1220")]
    elif who == "unknown-session":
        seen.projects = tmp_path / "none"
    proofs = []

    def prove(row):
        fake = {**row, "ask_id": workers.ASK_ID, "worktree": "issue-1220"}
        proofs.append(
            REAL_PROVE(
                fake,
                resolve_run=resolve,
                runner=workers.Orca(rows),
                projects=seen.projects,
                tab_dir=seen.tabs,
            )
        )
        return proofs[-1]

    monkeypatch.setattr(dcm.decide_worker, "prove", prove)
    out = routed_live(world, tmp_path, real_ask(1, question=QUESTION, options=OPTIONS))
    assert (out["route"], out["reason"]) == ("escalate", "not_dispatch")
    assert proofs[0].why.startswith(
        {
            "owner-session": "no dispatch preamble",
            "other-project": "the conversation belongs to another checkout",
            "unknown-session": "no single saved conversation",
            "no-run": "no Run bound",
        }[who]
    )
    (line,) = decided_of(world)
    assert (line["reason"], line["pick"]) == ("not_dispatch", "disk")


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
    assert out["status"] == "not_ready"
    assert [d for d in decided_of(world) if d["ask_id"] == ask_id(2)] == []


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
    planted = tmp_path / "runs" / "20261218T100000Z-q-000001-standard"
    planted.parent.mkdir(parents=True)
    (tmp_path / "elsewhere").mkdir()
    planted.symlink_to(tmp_path / "elsewhere")
    code, out = run_json("build", ask_id(1), "--out-root", str(tmp_path / "runs"))
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert list((tmp_path / "elsewhere").iterdir()) == []


def question_folders(out_root: Path) -> list[str]:
    """The run folders of question 1 at the standard depth under ``out_root`` (issue 1646)."""
    return sorted(
        p.name for p in out_root.iterdir() if p.name.endswith("-q-000001-standard")
    )


def test_a_second_build_before_route_returns_the_first_run_folder(
    world, tmp_path, monkeypatch
):
    # issue 1646: a build in a later second made a second run folder for the same question
    seeded(world, dispatch_ask(1), classified(1))
    code, first = build(world, tmp_path)
    assert code == 0
    request_file = Path(first["run_dir"]) / "request.json"
    request_bytes = request_file.read_bytes()

    # a later second, then the same second as the first build again
    for now in (NOW + timedelta(seconds=2), NOW):
        monkeypatch.setattr(dcm, "utc_now", lambda now=now: now)
        code, again = build(world, tmp_path)
        assert code == 0
        assert again["run_dir"] == first["run_dir"]
        assert again["request"] == first["request"]
        assert request_file.read_bytes() == request_bytes
        assert len(question_folders(tmp_path / "runs")) == 1
        assert again["reused"] is True
        assert again["result_present"] is False


PATH_STEP = "Remove or rename that path, then run build again."
OTHER_STAMP = "20261218T095900Z-q-000001-standard"


def later(monkeypatch, seconds: int = 2):
    monkeypatch.setattr(dcm, "utc_now", lambda: NOW + timedelta(seconds=seconds))


def kept(root: Path) -> dict[str, object]:
    """Every file (its bytes) and link (its target) under ``root``, the lock file left out."""
    out: dict[str, object] = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            out[str(path)] = os.readlink(path)
        elif path.is_file() and path.name != "build.lock":
            out[str(path)] = path.read_bytes()
    return out


def rewrite_request(run_dir: Path, change) -> None:
    path = run_dir / "request.json"
    request = json.loads(path.read_text(encoding="utf-8"))
    change(request)
    path.write_text(json.dumps(request), encoding="utf-8")


def halve(path: Path) -> None:
    data = path.read_bytes()
    path.write_bytes(data[: len(data) // 2])


def as_link(run_dir: Path) -> None:
    moved = run_dir.parent.parent / "moved"
    run_dir.rename(moved)
    run_dir.symlink_to(moved)


def second_folder(run_dir: Path) -> None:
    """A second intact folder of the same question and depth under another stamp."""
    copy = run_dir.with_name(OTHER_STAMP)
    copy.mkdir()
    text = (run_dir / "request.json").read_text(encoding="utf-8")
    (copy / "request.json").write_text(
        text.replace(run_dir.name, OTHER_STAMP), encoding="utf-8"
    )


def half_result(run_dir: Path) -> None:
    write_result(str(run_dir), result_json())
    halve(run_dir / "result.json")


NOT_REUSABLE = {
    "request removed": lambda d: (d / "request.json").unlink(),
    "request half written": lambda d: halve(d / "request.json"),
    "request of another ask": lambda d: rewrite_request(
        d, lambda r: r["origin"].update(ask_id=ask_id(2))
    ),
    "request of another folder": lambda d: rewrite_request(
        d, lambda r: r.update(output_dir=str(d.parent / "another"))
    ),
    "folder is a link": as_link,
    "two folders": second_folder,
    "result half written": half_result,
    "result is a list": lambda d: (d / "result.json").write_text("[]"),
    "result is a dangling link": lambda d: (d / "result.json").symlink_to(
        d.parent.parent / "no-such-result.json"
    ),
    "run started, no result": lambda d: (d / "run-clock.json").write_text("{}"),
    "models written, no result": lambda d: (d / "models.jsonl").write_text("{}\n"),
}


@pytest.mark.parametrize("case", list(NOT_REUSABLE))
def test_a_run_folder_that_is_not_intact_is_reported_and_not_reused(
    world, tmp_path, monkeypatch, case
):
    seeded(world, dispatch_ask(1), classified(1))
    _, first = build(world, tmp_path)
    run_dir = Path(first["run_dir"])
    NOT_REUSABLE[case](run_dir)
    folders, files = question_folders(tmp_path / "runs"), kept(tmp_path)
    later(monkeypatch)
    code, out = build(world, tmp_path)
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert all(str(run_dir.with_name(name)) in out["detail"] for name in folders)
    assert "run build again" in out["detail"]
    assert question_folders(tmp_path / "runs") == folders  # no new run folder
    assert kept(tmp_path) == files  # no file changed, no request written


def test_a_stray_file_with_a_run_folder_name_does_not_block_the_folder(
    world, tmp_path, monkeypatch
):
    seeded(world, dispatch_ask(1), classified(1))
    _, first = build(world, tmp_path)
    stray = tmp_path / "runs" / OTHER_STAMP
    stray.write_bytes(b"keep")
    later(monkeypatch)
    code, out = build(world, tmp_path)
    assert (code, out.get("run_dir"), out.get("reused")) == (0, first["run_dir"], True)
    assert stray.read_bytes() == b"keep"  # a plain file is no run folder: left alone


def refused_path(world, tmp_path, path: Path) -> None:
    """``build`` refuses, names ``path`` and says what to do; no run folder is made."""
    code, out = build(world, tmp_path)
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert str(path) in out["detail"]
    assert out["detail"].endswith(PATH_STEP)
    runs = tmp_path / "runs"
    assert not runs.is_dir() or question_folders(runs) == []


def test_build_never_opens_a_linked_lock_file(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    (tmp_path / "runs").mkdir()
    lock = tmp_path / "runs" / "build.lock"
    lock.symlink_to(tmp_path / "outside.lock")
    refused_path(world, tmp_path, lock)
    assert not (tmp_path / "outside.lock").exists()


def test_build_never_follows_a_linked_out_root(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "runs").symlink_to(tmp_path / "elsewhere")
    refused_path(world, tmp_path, tmp_path / "runs")
    assert list((tmp_path / "elsewhere").iterdir()) == []


def test_build_never_makes_the_target_of_a_dangling_out_root(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    (tmp_path / "runs").symlink_to(tmp_path / "gone")
    refused_path(world, tmp_path, tmp_path / "runs")
    assert not (tmp_path / "gone").exists()


def test_build_refuses_an_out_root_that_is_a_file(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    (tmp_path / "runs").write_bytes(b"keep")
    refused_path(world, tmp_path, tmp_path / "runs")
    assert (tmp_path / "runs").read_bytes() == b"keep"


def test_build_refuses_a_lock_file_that_is_a_folder(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    lock = tmp_path / "runs" / "build.lock"
    lock.mkdir(parents=True)
    refused_path(world, tmp_path, lock)
    assert list(lock.iterdir()) == []


def test_build_never_follows_a_linked_folder_above_the_out_root(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    (tmp_path / "elsewhere").mkdir()
    (tmp_path / "linked").symlink_to(tmp_path / "elsewhere")
    code, out = run_json(
        "build", ask_id(1), "--out-root", str(tmp_path / "linked" / "runs")
    )
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert str(tmp_path / "linked") in out["detail"]
    assert out["detail"].endswith(PATH_STEP)
    assert (
        list((tmp_path / "elsewhere").iterdir()) == []
    )  # nothing made behind the link


def test_build_refuses_an_out_root_with_a_parent_step(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    root = tmp_path / "a" / ".." / "runs"
    code, out = run_json("build", ask_id(1), "--out-root", str(root))
    assert (code, out["reason"]) == (2, "run_dir_exists")
    assert str(root) in out["detail"]
    assert not (tmp_path / "a").exists() and not (tmp_path / "runs").exists()


def test_a_build_waits_for_the_lock_and_then_makes_one_folder(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    runs = tmp_path / "runs"
    runs.mkdir()
    got = []
    worker = threading.Thread(target=lambda: got.append(build(world, tmp_path)))
    with locked(runs / "build.lock", "build.lock"):
        worker.start()
        worker.join(0.5)
        assert worker.is_alive() and question_folders(runs) == []  # it waits
    worker.join(15)
    assert not worker.is_alive()
    code, first = got[0]
    assert code == 0 and question_folders(runs) == [Path(first["run_dir"]).name]
    code, second = build(world, tmp_path)
    assert (code, second["run_dir"], second["reused"]) == (0, first["run_dir"], True)
    assert len(question_folders(runs)) == 1


def test_a_folder_with_an_unrouted_result_is_returned_and_routed_once(
    world, tmp_path, monkeypatch
):
    seeded(world, dispatch_ask(1), classified(1))
    _, first = build(world, tmp_path)
    write_result(first["run_dir"], result_json())
    later(monkeypatch)
    code, again = build(world, tmp_path)
    assert (code, again["run_dir"]) == (0, first["run_dir"])
    assert (again["reused"], again["result_present"]) == (True, True)
    assert route_at(again["run_dir"])[0] == 0
    assert len(decided_of(world)) == 1


def test_folders_of_another_question_and_depth_do_not_stop_a_fresh_build(
    world, tmp_path, monkeypatch
):
    seeded(
        world,
        dispatch_ask(1),
        classified(1),
        dispatch_ask(2, question="Other question?"),
        classified(2, question="Other question?"),
    )
    assert build(world, tmp_path, 2)[0] == 0
    assert build_at(tmp_path, "--depth", "deep")[0] == 0
    later(monkeypatch)
    code, out = build(world, tmp_path)
    assert (code, out["status"]) == (0, "built")
    assert "reused" not in out
    assert question_folders(tmp_path / "runs") == [Path(out["run_dir"]).name]


def test_as_shipped_a_repeated_build_reuses_and_a_build_after_route_is_refused(
    world, tmp_path, monkeypatch
):
    as_shipped(monkeypatch)
    seeded(world, dispatch_ask(1), classified(1))
    _, first = build_at(tmp_path)
    later(monkeypatch)
    code, again = build_at(tmp_path)
    assert (code, again["run_dir"]) == (0, first["run_dir"])
    assert (again["reused"], again["request"]["config"]) == (True, "v0")
    write_result(again["run_dir"], result_at("standard", config="v0"))
    assert route_at(again["run_dir"])[0] == 0
    later(monkeypatch, 4)
    code, out = build_at(tmp_path)
    assert (code, out["reason"]) == (2, "already_decided")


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

UNSENT_LINE = (  # a screen row: ``real_ask`` makes a marker ask
    'Decide answered q-{n:06x} (Question {n}?) with "disk" on {date}, but no send is recorded, '
    "so the worker may still be waiting. Check the worker's terminal, type nothing again, and "
    "ask the person."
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


# ------------------------------------------------------- depth by category (issue 917)


def build_at(tmp_path, *flags: str, n: int = 1):
    return run_json("build", ask_id(n), "--out-root", str(tmp_path / "runs"), *flags)


def route_at(run_dir: str, *flags: str, n: int = 1):
    return run_json("route", ask_id(n), "--run-dir", run_dir, *flags)


def result_at(depth: str, config: str | None = None, **over) -> dict:
    """A result of a run built at ``depth``."""
    name = config or ("quick-t3" if depth == "quick" else depth)
    return {**result_json(), "config": name, "depth": depth, **over}


@pytest.mark.parametrize(
    "category,flags,depth,config",
    [
        ("open-decision", (), "standard", "standard"),
        ("prior-answer", (), "standard", "standard"),
        ("high-stakes", (), "deep", "deep"),
        ("two-option fact", (), "standard", "standard"),
        ("open-decision", ("--depth", "quick"), "quick", "quick-t3"),
    ],
)
def test_each_category_has_a_depth_and_the_request_passes_intake(
    world, tmp_path, category, flags, depth, config
):
    from superclaude.cli.main import main
    from superclaude.cli.review.decide import contract

    over: dict = {"category": category}
    if category == "two-option fact":
        two = [{"label": o["label"], "effect": o["description"]} for o in OPTIONS[:2]]
        over = {"category": "fact", "options": two}
    seeded(world, dispatch_ask(1), classified(1, **over))
    code, built = build_at(tmp_path, *flags)
    assert (code, built["request"]["config"]) == (0, config)
    assert Path(built["run_dir"]).name == f"20261218T100000Z-q-000001-{depth}"
    request = built["request"]
    for key in contract.FORBIDDEN_FIELDS:
        assert key not in request and key not in request["decisions"][0]
    path = str(Path(built["run_dir"]) / "request.json")
    args = ["review", "decide", "intake", "--request", path, "--expect-version", "1"]
    intake = CliRunner().invoke(main, args)
    assert intake.exit_code == 0, intake.output


def test_a_second_build_of_another_pipeline_is_accepted_and_of_the_same_is_not(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    write_result(built["run_dir"], result_at("standard"))
    assert route_at(built["run_dir"])[0] == 0
    code, out = build_at(tmp_path)
    assert (code, out["reason"]) == (2, "already_decided")
    code, deep = build_at(tmp_path, "--depth", "deep")
    assert (code, deep["status"]) == (0, "built")


def test_one_second_holds_two_run_folders_of_two_depths(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))  # the clock is pinned
    names = [
        Path(build_at(tmp_path, "--depth", depth)[1]["run_dir"]).name
        for depth in ("standard", "deep")
    ]
    assert names == [f"20261218T100000Z-q-000001-{d}" for d in ("standard", "deep")]


@pytest.mark.parametrize(
    "flags,route,reason",
    [((), "escalate", "shadow_phase"), (("--live",), "answer", "ok")],
)
def test_a_standard_result_is_answered_only_with_live(
    world, tmp_path, flags, route, reason
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    write_result(built["run_dir"], result_at("standard", verified=True))
    _, out = route_at(built["run_dir"], *flags)
    assert (out["route"], out["reason"]) == (route, reason)
    (line,) = decided_of(world)
    assert (line["pick"], line["pick_option_id"], line["state"]) == (
        "disk",
        "o2",
        "READY",
    )


@pytest.mark.parametrize(
    "depth,result,reason,pipeline",
    [
        (
            "standard",
            result_at("standard", config="deep"),
            "unknown_config",
            "standard",
        ),
        ("quick", result_at("quick", verified=False), "not_verified", "quick"),
    ],
)
def test_a_result_of_another_config_or_unverified_is_not_answered(
    world, tmp_path, depth, result, reason, pipeline
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path, "--depth", depth)
    write_result(built["run_dir"], result)
    _, out = route_at(built["run_dir"], "--live")
    assert (out["route"], out["reason"]) == ("escalate", reason)
    (line,) = decided_of(world)
    assert line["pipeline"] == pipeline


def test_a_v0_result_with_no_verified_field_routes_as_before(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    path = Path(built["run_dir"]) / "request.json"
    path.write_text(json.dumps({**built["request"], "config": "v0"}), encoding="utf-8")
    write_result(built["run_dir"], result_at("standard", config="v0"))
    _, out = route_at(built["run_dir"], "--live")
    assert (out["route"], out["reason"]) == ("answer", "ok")


def test_live_is_a_flag_that_is_off_and_no_module_of_asks_passes_it():
    import ast

    (live,) = [p for p in dcm.route_command.params if p.name == "live"]
    assert (live.opts, live.is_flag) == (["--live"], True)
    args = ["ask", "--run-dir", "folder"]
    assert dcm.route_command.make_context("route", args).params["live"] is False
    named = []
    for path in sorted(Path(dcm.__file__).parent.glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Constant) and node.value == "--live":
                named.append(path.name)
            elif isinstance(node, ast.keyword) and node.arg == "live":
                assert not isinstance(node.value, ast.Constant), path.name
    assert named == ["decide_commands.py"]  # the declaration of the option itself


def test_a_pipeline_models_row_counts_four_counters_and_wall_seconds(world, tmp_path):
    from superclaude.cli.review.decide.pipeline import models

    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    run_dir = built["run_dir"]
    write_result(run_dir, result_at("standard"))
    held = models.reserve(
        run_dir,
        run_id="r1",
        config="standard",
        depth="standard",
        stage="judge",
        panel_role="judge",
        card_ids=["d1"],
        input_digest="a",
        requested_model="m",
        picker_id="p",
        call_cap=1,
    )
    counters = ("tokens_in", "tokens_cache_read", "tokens_cache_write", "tokens_out")
    models.finish(
        run_dir,
        held["attempt_id"],
        outcome="ok",
        tokens=dict(zip(counters, (10, 20, 30, 40))),
        wall_s=2.5,
    )
    route_at(run_dir)
    (line,) = decided_of(world)
    assert (line["tokens"], line["seconds"]) == (100, 2.5)


def test_a_v0_models_row_counts_as_it_did(tmp_path):
    path = tmp_path / "models.jsonl"
    row = {"tokens_in": 5, "tokens_out": 7, "seconds": 3, "tokens_cache_read": 99}
    path.write_text(json.dumps({**row, "wall_s": 50}) + "\n", encoding="utf-8")
    assert dcm._models_totals(path) == (12, 3.0)


def test_runs_routed_after_the_owner_answered_are_drafts_that_say_so(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    runs = {d: build_at(tmp_path, "--depth", d)[1] for d in ("standard", "deep")}
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    for depth, built in runs.items():
        write_result(built["run_dir"], result_at(depth))
        code, out = route_at(built["run_dir"], "--live")
        assert (code, out["route"], out["reason"]) == (0, "escalate", "ask_closed")
        assert out["reply_text"] is None
    lines = decided_of(world)
    assert [(d["pipeline"], d["route"], d["reason"]) for d in lines] == [
        (d, "escalate", "ask_closed") for d in runs
    ]
    code, out = build_at(tmp_path)
    assert (code, out["reason"]) == (2, "not_open")


def test_a_folder_routed_before_the_owner_answered_adds_nothing_afterwards(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    write_result(built["run_dir"], result_at("standard"))
    assert route_at(built["run_dir"])[1]["reason"] == "shadow_phase"
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    before = world.coord_source.read_bytes()
    code, out = route_at(built["run_dir"], "--live")
    assert (code, out["status"], out["route"], out["reason"]) == (
        0,
        "applied",
        "escalate",
        "ask_closed",
    )
    assert out["reply_text"] is None and world.coord_source.read_bytes() == before


def test_a_drafted_folder_is_not_answered_later_but_another_depth_can_be(
    world, tmp_path
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    write_result(built["run_dir"], result_at("standard"))
    assert route_at(built["run_dir"])[1]["reason"] == "shadow_phase"
    code, out = route_at(built["run_dir"], "--live")
    assert (code, out["reason"]) == (2, "event_conflict")
    _, deep = build_at(tmp_path, "--depth", "deep")
    write_result(deep["run_dir"], result_at("deep"))
    assert route_at(deep["run_dir"], "--live")[1]["route"] == "answer"


def test_a_timed_out_run_of_a_closed_ask_is_a_draft(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    code, out = route_at(built["run_dir"], "--live")
    assert (code, out["reason"]) == (2, "not_open")  # no result and no --timed-out
    code, out = route_at(built["run_dir"], "--live", "--timed-out")
    assert (code, out["route"], out["reason"]) == (0, "escalate", "ask_closed")
    (line,) = decided_of(world)
    assert (line["status"], line["route"], line["pick"]) == (
        "timed_out",
        "escalate",
        None,
    )


@pytest.mark.parametrize("state", ["PARTIAL", "EMPTY", "BLOCKED"])
def test_the_results_state_is_recorded(world, tmp_path, state):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    write_result(built["run_dir"], result_at("standard", state=state))
    route_at(built["run_dir"])
    (line,) = decided_of(world)
    assert (line["state"], line["reason"], line["status"]) == (
        state,
        "not_ready",
        "failed",
    )


def test_a_result_with_no_depth_is_recorded_as_the_request_asked(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path)
    result = {**result_json(), "config": "deep"}
    del result["depth"]
    write_result(built["run_dir"], result)
    route_at(built["run_dir"])
    (line,) = decided_of(world)
    assert (line["pipeline"], line["config"]) == ("standard", "standard")


@pytest.mark.parametrize("depth,config", [("quick", "quick-t3"), ("deep", "deep")])
def test_a_timed_out_run_is_recorded_under_its_own_pipeline(
    world, tmp_path, depth, config
):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build_at(tmp_path, "--depth", depth)
    code, out = route_at(built["run_dir"], "--timed-out")
    assert (code, out["reason"]) == (0, "no_result")
    (line,) = decided_of(world)
    assert (line["pipeline"], line["config"], line["status"]) == (
        depth,
        config,
        "timed_out",
    )
    assert line["pick"] is None and "state" not in line
    code, out = build_at(tmp_path, "--depth", depth)
    assert (code, out["reason"]) == (2, "already_decided")
    assert build_at(tmp_path)[0] == 0  # the standard pipeline is still free


# ------------------------------------------- as shipped: only v0 runs (issue 917, q-095bec)

SHIPPED = (dd.DEPTHS_READY, contract.NOT_READY)  # read before any fixture changes them


def as_shipped(monkeypatch):
    monkeypatch.setattr(dd, "DEPTHS_READY", SHIPPED[0])
    monkeypatch.setattr(contract, "NOT_READY", SHIPPED[1])


@pytest.mark.parametrize(
    "category,would_route",
    [
        ("open-decision", "answer"),
        ("prior-answer", "escalate"),
        ("high-stakes", "escalate"),
    ],
)
def test_as_shipped_every_category_builds_v0_and_it_is_routed(
    world, tmp_path, monkeypatch, category, would_route
):
    from superclaude.cli.main import main

    as_shipped(monkeypatch)
    seeded(world, dispatch_ask(1), classified(1, category=category))
    code, built = build_at(tmp_path)
    assert (code, built["request"]["config"]) == (0, "v0")
    assert Path(built["run_dir"]).name == "20261218T100000Z-q-000001-standard"
    path = str(Path(built["run_dir"]) / "request.json")
    args = ["review", "decide", "intake", "--request", path, "--expect-version", "1"]
    intake = CliRunner().invoke(main, args)
    assert intake.exit_code == 0, intake.output
    write_result(built["run_dir"], result_at("standard", config="v0"))
    code, out = route_at(built["run_dir"])
    assert (code, out["would_route"]) == (0, would_route)
    line = decided_of(world)[-1]
    assert (line["pipeline"], line["config"]) == ("standard", "v0")
    code, again = build_at(tmp_path)
    assert (code, again["reason"]) == (2, "already_decided")


@pytest.mark.parametrize("depth", dd.DEPTHS)
def test_as_shipped_build_takes_no_depth(world, tmp_path, monkeypatch, depth):
    as_shipped(monkeypatch)
    seeded(world, dispatch_ask(1), classified(1, category="high-stakes"))
    code, out = build_at(tmp_path, "--depth", depth)
    assert (code, out["reason"]) == (2, "depth_not_ready")
    assert not (tmp_path / "runs").exists()


def test_as_shipped_both_switches_are_off():
    # Issue 1720: a request made by hand may run `quick-t3`, `standard` and `deep`, for their
    # real runs. `build` still writes `v0` for every question (`DEPTHS_READY`).
    assert SHIPPED[0] is False and SHIPPED[1] == (
        "quick-t4",
        "direct-t3",
        "direct-t4",
        "quick-worker-tier2",
        "quick-duo",
        "quick-trio",
        "deep-opus",
    )


# ------------------------------------------------- typing a screen answer (issue 1685)

HANDLE = "term_21a6c802-fac2-4e38-bb22-7de2847ca2ec"
ASKED_UUID = ask_id(1).split(":rec:")[1].split("#")[0]
SCREENS = Path(__file__).parent / "fixtures" / "decide_screen"


class Terminal:
    """A fake Orca CLI for one worker: it answers the screen read and records the sends."""

    def __init__(self, screen="idle-empty", send_code=0):
        self.screen, self.send_code = screen, send_code
        self.calls: list[list[str]] = []

    def __call__(self, argv):
        self.calls.append(argv)
        if argv[1] == "send":
            return self.send_code, "sent"
        if isinstance(self.screen, dict):
            return 0, json.dumps(self.screen)
        return 0, (SCREENS / f"{self.screen}.json").read_text(encoding="utf-8")

    def sends(self):
        return [argv for argv in self.calls if argv[1] == "send"]


def assistant(uuid: str) -> dict:
    return {
        "type": "assistant",
        "uuid": uuid,
        "timestamp": "2026-12-18T09:00:00Z",
        "message": {"content": [{"type": "text", "text": "DECISION NEEDED: x"}]},
    }


class Screen:
    """A routed screen question of a proven worker, its saved conversation and its terminal."""

    def __init__(self, run_dir: str, transcript: Path, terminal: Terminal, proof: dict):
        self.run_dir, self.transcript = Path(run_dir), transcript
        self.terminal, self.proof = terminal, proof
        self.said()

    def said(self, *records):
        lines = (assistant(ASKED_UUID), *records)
        self.transcript.write_text("".join(json.dumps(r) + "\n" for r in lines))

    def type(self):
        return run_json("type-answer", ask_id(1), "--run-dir", str(self.run_dir))

    def read_back(self):
        args = ["delivered", ask_id(1), "--run-dir", str(self.run_dir), "--read-back"]
        return run_json(*args)


@pytest.fixture
def screen_ask(world, tmp_path, monkeypatch, proof):
    seeded(world, real_ask(1, question=QUESTION, options=OPTIONS), classified(1))
    built = routed(world, tmp_path)
    (tmp_path / "project").mkdir()
    transcript = tmp_path / "project" / "session.jsonl"
    terminal = Terminal()
    monkeypatch.setattr(dcm, "orca_runner", terminal)
    proof.update(terminal=HANDLE, transcript=transcript)
    return Screen(built["run_dir"], transcript, terminal, proof)


def test_type_answer_types_one_line_once_with_an_argument_list(screen_ask):
    code, out = screen_ask.type()
    assert (code, out["status"]) == (0, "typed")
    (send,) = screen_ask.terminal.sends()
    assert send == [
        "terminal",
        "send",
        "--terminal",
        HANDLE,
        "--text",
        out["line"],
        "--enter",
    ]
    assert out["line"].startswith("[coordinator] For your question q-000001 (")
    assert [argv[1] for argv in screen_ask.terminal.calls] == ["read", "send"]
    note = json.loads((screen_ask.run_dir / "typed.json").read_text())
    assert (note["ask_id"], note["line"]) == (ask_id(1), out["line"])
    assert screen_ask.type()[1]["reason"] == "already_typed"
    assert len(screen_ask.terminal.sends()) == 1


@pytest.mark.parametrize(
    "screen",
    [
        "typed-unsent-text",
        "grey-suggestion",
        "busy-working",
        "permission-prompt",
        "bare-shell",
        "bare-shell-with-arrow-prompt",
        "shell-after-agent-exit",
        "box-left-above-a-shell",
        "empty",
        "no-terminal",
    ],
)
def test_type_answer_types_nothing_unless_the_prompt_is_idle_and_empty(
    screen_ask, screen
):
    if screen == "box-left-above-a-shell":  # hand-built: the idle box, then a shell
        held = json.loads((SCREENS / "idle-empty.json").read_text(encoding="utf-8"))
        held["result"]["terminal"]["tail"].append("user@host:~$")
        screen = held
    elif screen == "empty":
        screen = {"ok": True, "result": {"terminal": {"tail": []}}}
    elif screen == "no-terminal":
        screen = {"ok": False}
    screen_ask.terminal.screen = screen
    code, out = screen_ask.type()
    assert (code, out["reason"]) == (2, "not_idle")
    assert screen_ask.terminal.sends() == []
    assert not (screen_ask.run_dir / "typed.json").exists()


@pytest.mark.parametrize(
    "error", [subprocess.TimeoutExpired(["orca"], 30), FileNotFoundError("orca")]
)
def test_type_answer_types_nothing_when_the_screen_read_raises(
    screen_ask, monkeypatch, error
):
    calls = []

    def failing(argv):
        calls.append(argv)
        raise error

    monkeypatch.setattr(dcm, "orca_runner", failing)
    code, out = screen_ask.type()
    assert (code, out["reason"]) == (2, "not_idle")
    assert [argv[1] for argv in calls] == ["read"]
    assert not (screen_ask.run_dir / "typed.json").exists()


@pytest.mark.parametrize(
    "change, token",
    [
        ({"dispatch": None}, "not_dispatch"),
        ({"person_typed": True}, "person_typed"),
        ({"released": True}, "no_terminal"),
    ],
)
def test_type_answer_runs_the_proof_again(screen_ask, change, token):
    screen_ask.proof.update(change)
    assert screen_ask.type()[1]["reason"] == token
    assert screen_ask.terminal.calls == []


def test_type_answer_refuses_when_the_session_or_the_folder_moved_on(screen_ask):
    screen_ask.said(assistant("later"))
    assert screen_ask.type()[1]["reason"] == "moved_on"
    screen_ask.said(workers.user("and another thing"))
    assert screen_ask.type()[1]["reason"] == "moved_on"
    screen_ask.said()
    other = screen_ask.transcript.parent / "newer.jsonl"
    other.write_text("{}\n")
    os.utime(other, (4_000_000_000, 4_000_000_000))
    assert screen_ask.type()[1]["reason"] == "session_moved"
    assert screen_ask.terminal.calls == []


def test_type_answer_refuses_an_unrouted_a_closed_and_a_dispatch_ask(world, tmp_path):
    other = "Another question?"
    seeded(
        world,
        real_ask(1, question=QUESTION, options=OPTIONS),
        classified(1),
        dispatch_ask(2, question=other),
        classified(2, question=other),
    )
    draft = routed(world, tmp_path, 1, live=False)
    args = ("type-answer", ask_id(1), "--run-dir", draft["run_dir"])
    assert run_json(*args)[1]["reason"] == "not_routed_answer"
    dispatch = routed(world, tmp_path, 2)
    out = run_json("type-answer", ask_id(2), "--run-dir", dispatch["run_dir"])[1]
    assert out["reason"] == "not_screen_row"
    assert world.say("q-000001", "q-000001: memory")[0] == 0
    assert run_json(*args)[1]["reason"] == "ask_closed"


def test_a_failed_send_is_reported_and_never_typed_again(screen_ask):
    screen_ask.terminal.send_code = 1
    code, out = screen_ask.type()
    assert (code, out["reason"]) == (3, "send_failed")
    assert screen_ask.type()[1]["reason"] == "already_typed"
    assert len(screen_ask.terminal.sends()) == 1


@pytest.mark.parametrize("stored", ["plain", "pasted"])
def test_read_back_records_the_typed_line_and_sent_then_lists_it(screen_ask, stored):
    line = screen_ask.type()[1]["line"]
    assert screen_ask.read_back()[1]["reason"] == "not_read_back"
    text = line if stored == "plain" else workers.pasted(line)
    screen_ask.said(workers.user(text, "2026-12-18T10:00:01Z", uuid="typed-1"))
    code, out = screen_ask.read_back()
    assert (code, out["message_id"]) == (0, "readback:typed-1")
    (listed,) = sent()
    assert listed.startswith("Decide answered q-000001")


def test_a_line_from_before_the_send_is_not_read_back(screen_ask):
    line = screen_ask.type()[1]["line"]
    screen_ask.said(workers.user(line, "2026-12-18T09:59:00Z"))
    assert screen_ask.read_back()[1]["reason"] == "not_read_back"
    assert not (screen_ask.run_dir / "delivered.json").exists()


def test_delivered_takes_exactly_one_flag_and_a_screen_row_no_message_id(screen_ask):
    args = ("delivered", ask_id(1), "--run-dir", str(screen_ask.run_dir))
    assert run_json(*args)[1]["reason"] == "bad_flags"
    both = run_json(*args, "--read-back", "--message-id", "m")[1]
    assert both["reason"] == "bad_flags"
    assert run_json(*args, "--message-id", "m")[1]["reason"] == "bad_message_id"


def test_an_unsent_screen_answer_is_checked_by_a_person_not_typed_again(screen_ask):
    heading, line = sent()
    assert heading == dcm.UNSENT_HEADING
    assert line.endswith("terminal, type nothing again, and ask the person.")


def test_reply_text_decide_refuses_a_screen_row_and_reproves_a_dispatch_row(
    world, tmp_path, proof
):
    other = "Another question?"
    seeded(
        world,
        real_ask(1, question=QUESTION, options=OPTIONS),
        classified(1),
        dispatch_ask(2, question=other),
        classified(2, question=other),
    )
    screen = routed(world, tmp_path, 1)
    dispatch = routed(world, tmp_path, 2)
    args = ["reply-text", ask_id(1), "--kind", "decide", "--run-dir", screen["run_dir"]]
    assert run_json(*args)[1]["reason"] == "screen_row"
    args[1], args[-1] = ask_id(2), dispatch["run_dir"]
    proof.update(person_typed=True)
    assert run_json(*args)[1]["reason"] == "person_typed"
    proof.update(person_typed=False, dispatch=None)
    assert run_json(*args)[1]["reason"] == "not_dispatch"


@pytest.mark.usefixtures("every_depth")
def test_a_reply_that_cannot_be_built_records_nothing(world, tmp_path, monkeypatch):
    seeded(world, dispatch_ask(1), classified(1))
    _, built = build(world, tmp_path, 1)
    write_result(built["run_dir"], result_json())

    def refuse(*args, **kwargs):
        raise ValueError("no reply")

    monkeypatch.setattr(dcm.dd, "reply_text", refuse)
    code, _ = run("route", ask_id(1), "--run-dir", built["run_dir"], "--live")[:2]
    assert code != 0
    assert decided_of(world) == []
