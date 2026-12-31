"""The side-by-side commands on the ask ledger (issue 917). Invented text only."""

from __future__ import annotations

import contextlib
import json
import threading
from datetime import datetime, timezone
from pathlib import Path

import pytest

from superclaude.cli.asks import decide_commands as dcm
from superclaude.cli.asks import decision_shadow as shadow
from tests.asks import test_decision_consumers as consumers
from tests.asks.test_decision_decide_commands import (
    OPTIONS,
    QUESTION,
    build_at,
    classified,
    dispatch_ask,
    proof,  # noqa: F401 - autouse: every asker is a proven worker
    result_at,
    route_at,
    run,
    run_json,
    seeded,
    write_result,
)
from tests.asks.test_decision_matching import ask_id

pytestmark = pytest.mark.usefixtures("every_depth")

world = consumers.world
NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)

PAIRS = {
    "fact": ("F", "fact", ["standard", "quick"]),
    "prior-answer": ("P", "routine", ["standard", "quick"]),
    "open-decision": ("D", "open", ["standard", "quick"]),
    "high-stakes": ("H", "high-stakes", ["deep", "quick"]),
    "owner-only": ("N", "owner-only", []),
}


@pytest.fixture(autouse=True)
def pinned_clock(monkeypatch):
    monkeypatch.setattr(dcm, "utc_now", lambda: NOW)


def answered(world) -> None:
    assert world.say("q-000001", "q-000001: memory")[0] == 0


def record(world, tmp_path, *flags: str, login: str = "invented"):
    args = ["shadow-record", ask_id(1), "--worktree", str(world.wt)]
    args += ["--login", login, "--out-root", str(tmp_path / "runs"), *flags]
    return run_json(*args)


def results(world, login: str = "invented") -> Path:
    return world.wt / ".dev/decide/shadow" / login / "989-issue-989.jsonl"


def lines(world) -> list[dict]:
    return [json.loads(x) for x in results(world).read_text().splitlines()]


def routed(tmp_path, depth: str, *flags: str, result: dict | None = None, **over):
    """A run of one depth, built and routed."""
    _, built = build_at(tmp_path, "--depth", depth)
    if "--timed-out" not in flags and result is not False:
        write_result(built["run_dir"], result or result_at(depth, **over))
    assert route_at(built["run_dir"], *flags)[0] == 0
    return built["run_dir"]


# ------------------------------------------------------------------------------ the pair


def check_pair(category: str) -> None:
    kind = shadow.pair_of(category)
    assert (kind["class"], kind["complexity"], kind["pair"]) == PAIRS[category]


@pytest.mark.parametrize("category", sorted(PAIRS))
def test_shadow_pair_gives_the_pair_of_each_category(world, category):
    seeded(world, dispatch_ask(1), classified(1, category=category))
    code, out = run_json("shadow-pair", ask_id(1))
    assert code == 0
    assert (out["class"], out["complexity"], out["pair"]) == PAIRS[category]


@pytest.mark.parametrize(
    "category,changed",
    [
        ("fact", ("F", "fact", ("standard",))),
        ("owner-only", ("N", "owner-only", ("standard", "quick"))),
    ],
)
def test_a_changed_pair_is_caught(monkeypatch, category, changed):
    monkeypatch.setitem(shadow.PAIRS, category, changed)
    with pytest.raises(AssertionError):
        check_pair(category)


def test_an_ask_with_no_category_is_refused(world):
    seeded(world, dispatch_ask(1))
    code, out = run_json("shadow-pair", ask_id(1))
    assert (code, out["reason"]) == (2, "no_category")


# ------------------------------------------------------------------------- the mapping


def test_shadow_map_stores_one_option_and_record_writes_it(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1, category="owner-only"))
    code, out = run_json("shadow-map", ask_id(1), "--option", "o2")
    assert (code, out["status"]) == (0, "applied")
    (line,) = [x for x in world.lines() if x["event"] == "human_option"]
    assert (line["event_id"], line["option"]) == (f"human_option:{ask_id(1)}", "o2")
    held = world.coord_source.read_bytes()
    assert (
        run_json("shadow-map", ask_id(1), "--option", "o2")[1]["status"] == "duplicate"
    )
    assert world.coord_source.read_bytes() == held
    code, out = run_json("shadow-map", ask_id(1), "--option", "o1")
    assert (code, out["reason"]) == (2, "event_conflict")
    answered(world)
    assert record(world, tmp_path)[0] == 0
    assert lines(world)[0]["human"] == "o2"


@pytest.mark.parametrize("option", ["o4", "memory"])
def test_shadow_map_refuses_an_id_the_ask_does_not_have(world, option):
    seeded(world, dispatch_ask(1), classified(1))
    code, out = run_json("shadow-map", ask_id(1), "--option", option)
    assert (code, out["reason"]) == (2, "bad_option")


# -------------------------------------------------------------------------- the line


def test_a_line_holds_hashes_and_ids_only_and_is_written_once(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    routed(tmp_path, "standard")
    routed(tmp_path, "quick", verified=False)
    answered(world)
    code, out = record(world, tmp_path)
    assert (code, out["status"]) == (0, "applied")
    text = results(world).read_text()
    words = [QUESTION, *QUESTION.rstrip("?").split()]
    words += [o[k] for o in OPTIONS for k in ("label", "description")]
    for word in words:
        assert word.lower() not in text.lower(), word
    (line,) = lines(world)
    assert line["human"] is None and line["answered_at"] and line["human_s"] >= 0
    assert [len(line[k]) for k in ("ask_hash", "question_hash", "options_hash")] == [
        16,
        16,
        16,
    ]
    assert [(r["pipeline"], r["pick_option_id"]) for r in line["runs"]] == [
        ("standard", "o2"),
        ("quick", "o2"),
    ]
    code, out = record(world, tmp_path)
    assert (code, out["status"]) == (0, "duplicate")
    assert results(world).read_text() == text


def test_a_symbolic_link_on_the_path_is_refused(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1, category="owner-only"))
    answered(world)
    (tmp_path / "elsewhere").mkdir()
    (world.wt / ".dev/decide").mkdir(parents=True)
    (world.wt / ".dev/decide/shadow").symlink_to(tmp_path / "elsewhere")
    code, out = record(world, tmp_path)
    assert (code, out["reason"]) == (2, "symlink")
    assert list((tmp_path / "elsewhere").iterdir()) == []


@pytest.mark.parametrize(
    "flags,reason",
    [
        (["--worktree", "{other}", "--login", "invented"], "unknown_worktree"),
        (["--worktree", "{wt}", "--login", "../up"], "bad_login"),
    ],
)
def test_a_folder_git_does_not_list_and_a_bad_login_are_refused(
    world, tmp_path, flags, reason
):
    seeded(world, dispatch_ask(1), classified(1, category="owner-only"))
    answered(world)
    (tmp_path / "other").mkdir()
    named = [f.format(other=tmp_path / "other", wt=world.wt) for f in flags]
    code, out = run_json("shadow-record", ask_id(1), *named)
    assert (code, out["reason"]) == (2, reason)
    assert not (tmp_path / "other/.dev").exists()


def test_an_open_ask_is_not_recorded(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    code, out = record(world, tmp_path)
    assert (code, out["reason"]) == (2, "not_answered")


def test_two_appends_of_one_ask_hash_at_once_leave_one_line(tmp_path, monkeypatch):
    real = json.loads
    both = threading.Barrier(2, timeout=0.5)

    def slow(text, *args, **kwargs):
        with contextlib.suppress(threading.BrokenBarrierError):
            both.wait()  # without the lock both readers meet here and both append
        return real(text, *args, **kwargs)

    target = tmp_path / ".dev/decide/shadow/invented"
    target.mkdir(parents=True)
    path = target / shadow.results_name(tmp_path.name)
    path.write_text('{"ask_hash": "other"}\n')
    monkeypatch.setattr(dcm.json, "loads", slow)
    args = (tmp_path, "invented", {"ask_hash": "h1"})
    threads = [threading.Thread(target=dcm._append_result, args=args) for _ in "ab"]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    monkeypatch.undo()
    assert [json.loads(x)["ask_hash"] for x in path.read_text().splitlines()] == [
        "other",
        "h1",
    ]


# --------------------------------------------------------------- states, route to record


@pytest.mark.parametrize("state", ["PARTIAL", "EMPTY", "BLOCKED", "timeout"])
def test_each_state_reaches_the_line_through_route(world, tmp_path, state):
    seeded(world, dispatch_ask(1), classified(1))
    if state == "timeout":
        routed(tmp_path, "standard", "--timed-out")
    else:
        routed(tmp_path, "standard", state=state)
    routed(tmp_path, "quick", verified=False)
    answered(world)
    assert record(world, tmp_path)[0] == 0
    runs = lines(world)[0]["runs"]
    assert [(r["pipeline"], r["state"]) for r in runs] == [
        ("standard", state),
        ("quick", "READY"),
    ]


def test_a_run_with_no_model_rows_has_null_counts_and_failed(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    routed(tmp_path, "standard", "--timed-out")  # no result.json, no models.jsonl
    routed(tmp_path, "quick", "--timed-out")
    answered(world)
    assert record(world, tmp_path)[0] == 0
    for row in lines(world)[0]["runs"]:
        assert (row["state"], row["tokens"], row["seconds"]) == ("timeout", None, None)


@pytest.mark.parametrize(
    "category,over,reason",
    [
        ("owner-only", {}, "owner_only"),
        (
            "fact",
            {"options": [{"label": "one", "effect": "x"}]},
            "fewer_than_two_options",
        ),
    ],
)
def test_an_ask_with_no_run_says_why(world, tmp_path, category, over, reason):
    seeded(world, dispatch_ask(1), classified(1, category=category, **over))
    answered(world)
    assert record(world, tmp_path)[0] == 0
    line = lines(world)[0]
    assert (line["runs"], line["reason"]) == ([], reason)


def test_an_ask_answered_before_any_build_says_so(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    answered(world)
    assert record(world, tmp_path)[0] == 0
    line = lines(world)[0]
    assert (line["runs"], line["reason"]) == ([], "answered_before_build")


def test_a_missing_member_waits_until_the_coordinator_gives_up(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    routed(tmp_path, "standard", "--timed-out")
    answered(world)
    code, out = record(world, tmp_path)
    assert (code, out["reason"]) == (2, "runs_pending")
    assert not results(world).exists()
    code, out = record(world, tmp_path, "--give-up")
    assert code == 0
    runs = out["line"]["runs"]
    assert [(r["pipeline"], r["state"], r.get("reason")) for r in runs] == [
        ("standard", "timeout", None),
        ("quick", "failed", "not_built"),
    ]


def test_giving_up_does_not_skip_a_run_that_was_built(world, tmp_path):
    seeded(world, dispatch_ask(1), classified(1))
    routed(tmp_path, "standard")
    build_at(tmp_path, "--depth", "quick")  # built, never routed
    answered(world)
    code, out = record(world, tmp_path, "--give-up")
    assert (code, out["reason"]) == (2, "runs_pending")
    assert not results(world).exists()


def test_shadow_status_is_off_as_shipped(monkeypatch):
    monkeypatch.delenv("SUPERCLAUDE_DECIDE_SHADOW", raising=False)
    code, out = run("shadow-status")
    assert (code, out.strip()) == (0, "off")


@pytest.mark.parametrize("value", ["off", "0"])
def test_shadow_status_is_off_when_the_variable_says_so(monkeypatch, value):
    monkeypatch.setenv("SUPERCLAUDE_DECIDE_SHADOW", value)
    code, out = run("shadow-status")
    assert (code, out.strip()) == (0, "off")
