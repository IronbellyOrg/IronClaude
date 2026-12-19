"""The Decide consumer of the outstanding-decision ledger: ``asks decided`` (issue 989, Task 21).

Requirements 10.1 and 10.4 and the "Recommendation after answer" row of section 13: a Decide
pipeline appends ``decided`` annotations beside the owner's answer, never in its place. The real
command, the real fold, the real view and real files under ``tmp_path``; only the git reads are the
canned ``FakeGit`` of the ``answer`` tests, whose fixture (``AnswerWorld``) is imported here. The
state home and the Run ledger are moved under ``tmp_path`` too. No test here builds a tool result, so
none carries ``stand_in``.

No claim is made about ``decide-request/1``, ``decide-card/1`` or ``decide-result/1``: they exist
only in the issue 917 worktree (requirements open item O-7). Only stable question identity, the
content hash and the versioned ``decided`` fields are used.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import decision_store as ds
from superclaude.cli.asks import decision_view as dv
from superclaude.cli.asks.commands import asks_group
from superclaude.cli.asks.decision_fold import fold
from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES
from superclaude.cli.asks.decision_store import Checkout, Source, read_source
from tests.asks.test_decision_matching import (
    NOW,
    AnswerWorld,
    ask_id,
    real_ask,
)
from tests.asks.test_decision_rollup import porcelain
from tests.asks.test_decision_view import decided as decided_line


def time_left() -> float:  # the seconds left of a mirror copy's time budget
    return 1000.0


@pytest.fixture
def world(tmp_path: Path, monkeypatch) -> AnswerWorld:
    """The Coordinator checkout of the ``answer`` tests, with the state home and Run ledger moved."""
    xdg, run_ledger = tmp_path / "xdg", tmp_path / "run-ledger.json"
    for writable in (xdg, run_ledger):
        assert tmp_path.resolve() in writable.resolve().parents  # M-7: temporary roots
    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(run_ledger))
    return AnswerWorld(tmp_path, monkeypatch)


# ------------------------------------------------------------------------------------ helpers


def recommendation(world: AnswerWorld, text: str, name: str = "rec.txt") -> Path:
    """A Decide recommendation file under ``tmp_path``."""
    path = world.projects / "decide" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    assert world.projects.parent.resolve() in path.resolve().parents
    path.write_bytes(text.encode("utf-8"))
    return path


def run_decide(world: AnswerWorld, *flags: str, ask: str | None = None):
    """``asks decided <ask>`` in the Coordinator checkout (ask 1 by default): exit code and JSON."""
    result = CliRunner().invoke(asks_group, ["decided", ask or ask_id(1), *flags])
    try:
        out = json.loads(result.output)
    except ValueError:  # a usage error prints text, not JSON
        out = {}
    return result.exit_code, out


def quick(world: AnswerWorld, text: str = "integration", *flags: str):
    """One succeeded ``quick`` result of ask 1 from config ``q1``, attempt ``a1``."""
    path = recommendation(world, text, "quick.txt")
    return run_decide(
        world,
        "--pipeline",
        "quick",
        "--config",
        "q1",
        "--attempt",
        "a1",
        "--answer-file",
        str(path),
        "--status",
        "succeeded",
        "--tokens",
        "18234",
        "--seconds",
        "95.2",
        *flags,
    )


def deep(world: AnswerWorld, text: str = "master", *flags: str):
    path = recommendation(world, text, "deep.txt")
    return run_decide(
        world,
        "--pipeline",
        "deep",
        "--config",
        "d1",
        "--attempt",
        "a1",
        "--answer-file",
        str(path),
        "--status",
        "succeeded",
        *flags,
    )


def decided_lines(world: AnswerWorld) -> list[dict]:
    return [line for line in world.lines() if line["event"] == "decided"]


def view(world: AnswerWorld, *flags: str) -> dict:
    result = CliRunner().invoke(asks_group, ["outstanding", "--json", *flags])
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


def item(world: AnswerWorld, ask: str, *flags: str) -> dict:
    return {i["ask_id"]: i for i in view(world, "--all", *flags)["items"]}[ask]


# ------------------------------------------------- two pipelines, a failure, a late result


def test_two_pipelines_on_one_ask_are_two_annotations_and_the_ask_stays_open(world):
    world.write_asks(real_ask(1))
    first, second = quick(world), deep(world)
    assert [(c, o["status"]) for c, o in (first, second)] == [
        (0, "applied"),
        (0, "applied"),
    ]
    one, two = decided_lines(world)
    assert one["event_id"] == f"decided:{ask_id(1)}:quick:q1:a1"
    assert two["event_id"] == f"decided:{ask_id(1)}:deep:d1:a1"
    assert (one["by"], two["by"]) == ("decide:q1", "decide:d1")
    assert (one["answer"], two["answer"]) == ("integration", "master")
    assert (one["status"], one["tokens"], one["seconds"]) == ("succeeded", 18234, 95.2)
    # a recommendation closes nothing: the entry is open and the owner's list still holds it
    assert world.folded().rows[0].status == "open"
    assert item(world, ask_id(1), "--with-decide")["answer"] is None
    listed = CliRunner().invoke(asks_group, ["outstanding"]).output
    assert "Question 1?" in listed and "No outstanding decisions." not in listed


def test_the_same_pipeline_with_another_config_or_attempt_is_a_line_of_its_own(world):
    world.write_asks(real_ask(1))
    assert quick(world)[0] == 0
    other = recommendation(world, "master", "other.txt")
    for config, attempt in (("q2", "a1"), ("q1", "a2")):
        code, out = run_decide(
            world,
            "--pipeline",
            "quick",
            "--config",
            config,
            "--attempt",
            attempt,
            "--answer-file",
            str(other),
        )
        assert (code, out["status"]) == (0, "applied")
    assert [d["event_id"] for d in decided_lines(world)] == [
        f"decided:{ask_id(1)}:quick:q1:a1",
        f"decided:{ask_id(1)}:quick:q2:a1",
        f"decided:{ask_id(1)}:quick:q1:a2",
    ]


def test_a_recommendation_is_recorded_beside_the_human_answer_never_in_its_place(world):
    world.write_asks(real_ask(1))
    assert (quick(world)[0], deep(world)[0]) == (0, 0)
    code, out = world.say("q-000001", "q-000001: master, then retest")
    assert (code, out["status"]) == (0, "applied")

    got = item(world, ask_id(1))
    assert got["status"] == "answered"
    assert (
        got["answer"]["answer"] == "master, then retest"
    )  # the owner's words, verbatim
    assert got["answer"]["channel"] == "chat"
    assert got["answer"]["by"] == "coordinator:COORD-IronClaude"
    assert [(d["pipeline"], d["answer"]) for d in got["decided"]] == [
        ("quick", "integration"),
        ("deep", "master"),
    ]  # carried for a closed entry without --with-decide, beside the answer
    assert all(d["by"].startswith("decide:") for d in got["decided"])
    # the closing line is the owner's; neither recommendation is a closing event
    closing = [e for e in world.lines() if e["event"] == "answered"]
    assert [e["answer"] for e in closing] == ["master, then retest"]


def test_a_failure_result_is_recorded_with_null_values_never_zero(world):
    world.write_asks(real_ask(1))
    code, out = run_decide(
        world,
        "--pipeline",
        "standard",
        "--config",
        "s1",
        "--attempt",
        "a1",
        "--status",
        "failed",
    )
    assert (code, out["status"]) == (0, "applied")
    (line,) = decided_lines(world)
    assert line["status"] == "failed"
    for key in ("answer", "tokens", "seconds", "result_ref"):
        assert key in line and line[key] is None, key  # present, and null
    # nothing was given for tokens or seconds, so none is zero; an explicit zero stays zero
    code, _ = run_decide(
        world,
        "--pipeline",
        "standard",
        "--config",
        "s1",
        "--attempt",
        "a2",
        "--status",
        "timed_out",
        "--tokens",
        "0",
        "--seconds",
        "0",
        "--result-ref",
        "/tmp/decide-result.json",
    )
    zero = decided_lines(world)[1]
    assert code == 0 and (zero["tokens"], zero["seconds"]) == (0, 0)
    assert zero["result_ref"] == "/tmp/decide-result.json" and zero["answer"] is None
    # the failed attempt does not stop another pipeline from landing its result
    assert deep(world)[0] == 0
    assert item(world, ask_id(1), "--with-decide")["status"] == "open"


def test_a_late_result_after_the_human_answered_never_reopens_or_settles_the_entry(
    world,
):
    world.write_asks(real_ask(1), real_ask(2))
    assert world.say("q-000001", "q-000001: master")[0] == 0
    before = item(world, ask_id(1))
    held = world.coord_source.read_bytes()

    code, out = quick(world, "integration")  # the pipeline lands after the owner spoke
    assert (code, out["status"]) == (0, "applied")
    after = item(world, ask_id(1))

    assert after["status"] == "answered" and after["flags"] == before["flags"]
    assert after["answer"] == before["answer"]  # nothing of the owner's answer moved
    assert [d["answer"] for d in after["decided"]] == [
        "integration"
    ]  # it disagrees: still there
    assert world.coord_source.read_bytes().startswith(held)  # append only
    assert len(world.coord_source.read_bytes()) > len(held)
    # it did not reopen the entry nor settle another one
    states = {r.ask_id: r.status for r in world.folded().rows}
    assert states == {ask_id(1): "answered", ask_id(2): "open"}
    assert not [f for f in world.folded().flags if f.name == "double_close"]


def test_a_decided_line_for_an_open_ask_changes_neither_the_list_nor_the_fingerprint(
    world,
):
    world.write_asks(real_ask(1))
    runner = CliRunner()
    first = runner.invoke(asks_group, ["outstanding", "--if-changed"])
    assert first.exit_code == 0 and "Question 1?" in first.output
    fingerprint = dv.fingerprint(view(world))

    assert (quick(world)[0], deep(world)[0]) == (0, 0)
    assert dv.fingerprint(view(world, "--all", "--with-decide")) == fingerprint
    again = runner.invoke(asks_group, ["outstanding", "--if-changed"])
    assert (again.exit_code, again.output) == (
        0,
        f"outstanding: unchanged {fingerprint[:8]}\n",
    )


# ------------------------------------------------------------ the human's time to answer


def test_the_humans_time_to_answer_is_computable_from_one_record_without_decide(world):
    world.write_asks(real_ask(1))
    assert world.say("q-000001", "q-000001: master")[0] == 0
    plain = item(world, ask_id(1))["answer"]
    # asked_at 2026-12-17T19:00:00Z to the owner's record time 2026-12-18T09:30:00Z
    assert plain["time_to_answer_s"] == 14 * 3600 + 30 * 60
    assert plain["evidence_at"] == "2026-12-18T09:30:00Z"

    assert (quick(world)[0], deep(world)[0]) == (0, 0)
    with_decide = item(world, ask_id(1), "--with-decide")
    assert with_decide["answer"] == plain  # the whole answer record, byte for byte
    assert json.dumps(with_decide["answer"], sort_keys=True) == json.dumps(
        plain, sort_keys=True
    )
    # Decide's own time is its own field, and never a proxy for the human's
    assert [d["seconds"] for d in with_decide["decided"]] == [95.2, None]
    assert plain["time_to_answer_s"] not in (95.2, None)
    assert plain["time_to_answer_reason"] is None


def test_the_human_time_does_not_wait_for_or_depend_on_the_decide_lines(world):
    world.write_asks(real_ask(1))
    first = world.say("q-000001", "q-000001: master")
    assert first[0] == 0
    only_human = item(world, ask_id(1))["answer"]["time_to_answer_s"]
    assert quick(world)[0] == 0 and deep(world)[0] == 0
    assert item(world, ask_id(1))["answer"]["time_to_answer_s"] == only_human


# ----------------------------------------------------------------------- byte-identical mirrors


def test_the_decided_command_never_touches_a_worktree_source_or_its_mirror(world):
    world.write_asks(real_ask(1))
    source, coordinator = Source("issue-989", world.wt), Checkout(world.coord)
    assert ds.copy_mirror(source, coordinator, time_left).status == "copied"
    mirror = coordinator.folder / "issue-989.jsonl"
    held = world.source.read_bytes()
    assert mirror.read_bytes() == held

    assert (quick(world)[0], deep(world)[0]) == (0, 0)
    assert (
        world.source.read_bytes() == held
    )  # the writes went to Coordinator.jsonl only
    assert mirror.read_bytes() == held
    assert ds.copy_mirror(source, coordinator, time_left).status == "current"


def test_a_source_that_holds_decided_lines_has_a_byte_identical_mirror(world):
    ask = real_ask(1)
    world.write_asks(
        ask,
        decided_line(1, "quick", "integration"),
        decided_line(1, "deep", "master", attempt="a2"),
    )
    source, coordinator = Source("issue-989", world.wt), Checkout(world.coord)
    result = ds.copy_mirror(source, coordinator, time_left)
    mirror = coordinator.folder / "issue-989.jsonl"
    assert (result.status, result.mirror) == ("copied", mirror)
    assert mirror.read_bytes() == world.source.read_bytes()  # byte for byte
    assert os.stat(mirror).st_mode & 0o777 == 0o600

    # the same view comes from the source and from its mirror, Decide results included
    def shown(path: Path) -> list[dict]:
        pairs = [("issue-989.jsonl", read_source(path))]
        built = dv.build_view(
            fold(pairs),
            NOW,
            history=True,
            decided=True,
            annotations=dv.annotations_of(pairs),
        )
        return built["items"]

    assert shown(mirror) == shown(world.source)
    assert [d["pipeline"] for d in shown(mirror)[0]["decided"]] == ["quick", "deep"]


# ------------------------------------------------------ hidden unless --with-decide is given


def test_decide_results_are_hidden_from_an_open_ask_without_with_decide(world):
    world.write_asks(real_ask(1), real_ask(2))
    plain_text = CliRunner().invoke(asks_group, ["outstanding"]).output
    assert (quick(world)[0], deep(world)[0]) == (0, 0)

    assert CliRunner().invoke(asks_group, ["outstanding"]).output == plain_text
    for word in ("integration", "master", "decide", "quick", "deep"):
        assert word not in plain_text.lower()
    assert item(world, ask_id(1))["decided"] == []  # --json --all, but no --with-decide
    plain = {i["ask_id"]: i for i in view(world)["items"]}
    assert plain[ask_id(1)]["decided"] == []
    asked_for = {i["ask_id"]: i for i in view(world, "--with-decide")["items"]}
    assert [d["pipeline"] for d in asked_for[ask_id(1)]["decided"]] == ["quick", "deep"]
    assert asked_for[ask_id(2)]["decided"] == []
    # the flag changes nothing but the carried list
    for key in ("status", "flags", "question", "options", "answer"):
        assert asked_for[ask_id(1)][key] == plain[ask_id(1)][key]


def test_json_all_gives_the_resolved_history_and_the_decided_list_and_plain_outstanding_neither(
    world,
):
    world.write_asks(real_ask(1), real_ask(2))
    assert quick(world)[0] == 0 and deep(world)[0] == 0
    assert world.say("q-000001", "q-000001: master")[0] == 0
    assert (
        run_decide(
            world,
            "--pipeline",
            "quick",
            "--config",
            "q1",
            "--attempt",
            "a1",
            "--status",
            "failed",
            ask=ask_id(2),
        )[0]
        == 0
    )

    everything = {i["ask_id"]: i for i in view(world, "--all")["items"]}
    assert {a: i["status"] for a, i in everything.items()} == {
        ask_id(1): "answered",
        ask_id(2): "open",
    }
    assert everything[ask_id(1)]["answer"]["answer"] == "master"
    assert [d["pipeline"] for d in everything[ask_id(1)]["decided"]] == [
        "quick",
        "deep",
    ]
    assert everything[ask_id(2)]["decided"] == []  # open: hidden without --with-decide

    open_only = view(world)["items"]  # no --all: no resolved history, no Decide result
    assert [i["ask_id"] for i in open_only] == [ask_id(2)]
    assert open_only[0]["decided"] == [] and open_only[0]["answer"] is None
    text = CliRunner().invoke(asks_group, ["outstanding"]).output
    assert "Question 2?" in text and "Question 1?" not in text
    assert "failed" not in text and "integration" not in text


# ------------------------------------------------ idempotent by attempt, conflict on a changed body


def test_a_repeated_call_with_the_same_attempt_adds_zero_lines(world):
    world.write_asks(real_ask(1))
    code, out = quick(world)
    assert (code, out["status"]) == (0, "applied")
    held = world.coord_source.read_bytes()

    for _ in range(2):
        code, again = quick(world)
        assert (code, again["status"], again["event_id"]) == (
            0,
            "duplicate",
            out["event_id"],
        )
        assert world.coord_source.read_bytes() == held  # zero lines added
    assert len(decided_lines(world)) == 1


def test_a_changed_body_under_one_event_id_is_refused_with_event_conflict(world):
    world.write_asks(real_ask(1))
    assert quick(world)[0] == 0
    original = world.coord_source.read_bytes()

    for text, extra in (("master", ()), ("integration", ("--tokens", "7"))):
        code, out = quick(world, text, *extra)
        assert (code, out["status"], out["reason"]) == (2, "refused", "event_conflict")
    kept = decided_lines(world)
    assert (
        len(kept) == 1 and kept[0]["answer"] == "integration"
    )  # the first line stands
    assert world.coord_source.read_bytes().startswith(original)
    # the ledger writer records each refused body once, as a flag, and never as a second decided
    flags = [
        e
        for e in world.lines()
        if e["event"] == "flagged" and e["reason"] == "event_conflict"
    ]
    assert len(flags) == 2 and all(f["ask_id"] == ask_id(1) for f in flags)
    held = world.coord_source.read_bytes()
    assert quick(world, "master")[0] == 2
    assert (
        world.coord_source.read_bytes() == held
    )  # the same refusal again adds nothing


# ----------------------------------------------------------------------------- refusals


def test_an_unknown_ask_id_is_unmatched_and_writes_nothing(world):
    world.write_asks(real_ask(1))
    code, out = run_decide(
        world,
        "--pipeline",
        "quick",
        "--config",
        "q1",
        "--attempt",
        "a1",
        ask="ask1:0000:rec:nothing#0",
    )
    assert (code, out["reason"]) == (2, "unmatched")
    assert world.coord_source.read_bytes() == b""


def test_an_answer_file_is_read_whole_verbatim_and_never_printed(world):
    world.write_asks(real_ask(1))
    text = "master \u2014 \u00fcber ok\nsecond line\n  "
    code, out = quick(world, text)
    assert code == 0
    assert decided_lines(world)[0]["answer"] == text  # exact bytes, newlines included
    assert "\u00fcber" not in json.dumps(out)  # the text is never echoed back


def test_an_answer_file_that_is_missing_a_link_a_folder_a_pipe_or_not_text_is_refused(
    world,
):
    world.write_asks(real_ask(1))
    good = recommendation(world, "master", "good.txt")
    link = world.projects / "decide" / "link.txt"
    link.symlink_to(good)
    not_text = world.projects / "decide" / "binary.bin"
    not_text.write_bytes(b"\xff\xfe\x00 not utf-8 \xc3\x28")
    pipe = world.projects / "decide" / "pipe"
    os.mkfifo(pipe)  # opened without blocking, then refused: it is not a regular file
    absent = world.projects / "decide" / "absent.txt"
    for path in (absent, link, good.parent, not_text, pipe):
        code, out = run_decide(
            world,
            "--pipeline",
            "quick",
            "--config",
            "q1",
            "--attempt",
            "a1",
            "--answer-file",
            str(path),
        )
        assert (code, out["status"], out["reason"]) == (
            2,
            "refused",
            "answer_file_invalid",
        ), path
    assert world.coord_source.read_bytes() == b""


def test_an_answer_file_over_the_event_limit_is_oversized_and_never_truncated(world):
    world.write_asks(real_ask(1))
    for size in (
        MAX_EVENT_BYTES + 1,
        MAX_EVENT_BYTES,
    ):  # the whole line would pass the cap
        path = recommendation(world, "x" * size, "big.txt")
        code, out = run_decide(
            world,
            "--pipeline",
            "deep",
            "--config",
            "d1",
            "--attempt",
            "a1",
            "--answer-file",
            str(path),
        )
        assert (code, out["reason"]) == (2, "oversized")
    assert world.coord_source.read_bytes() == b""


@pytest.mark.parametrize(
    "flags",
    [
        ["--pipeline", "slow", "--config", "c", "--attempt", "a"],
        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--status", "done"],
        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--tokens", "-1"],
        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--seconds", "nan"],
        ["--pipeline", "quick", "--config", "", "--attempt", "a"],
        ["--pipeline", "quick", "--config", "c", "--attempt", ""],
        ["--pipeline", "quick", "--config", "c"],
        ["--config", "c", "--attempt", "a"],
    ],
)
def test_a_bad_option_is_a_usage_error_that_writes_nothing(world, flags):
    world.write_asks(real_ask(1))
    result = CliRunner().invoke(asks_group, ["decided", ask_id(1), *flags])
    assert result.exit_code == 2
    assert world.coord_source.read_bytes() == b""


def test_a_missing_coordinator_checkout_is_a_failure_that_writes_nothing(world):
    world.write_asks(real_ask(1))
    world.git.listing = porcelain(
        (world.main, "master"), (world.wt, "ironbelly/issue-989")
    )
    code, out = quick(world)
    assert (code, out["status"], out["reason"]) == (
        3,
        "failed",
        "coordinator_checkout_missing",
    )
    assert world.coord_source.read_bytes() == b""


def test_damage_that_could_hide_the_ask_is_exit_3_and_other_damage_does_not_stop_it(
    world,
):
    world.write_asks(real_ask(1))
    with open(world.source, "ab") as handle:
        handle.write(b"{not json\n")
    code, out = run_decide(
        world, "--pipeline", "quick", "--config", "q1", "--attempt", "a1", ask=ask_id(2)
    )
    assert (code, out["reason"]) == (
        3,
        "damaged_source",
    )  # ask 2 may be on the damaged line
    assert world.coord_source.read_bytes() == b""
    code, out = quick(world)  # ask 1 is read, so the damage hides nothing it needs
    assert (code, out["status"]) == (0, "applied")
