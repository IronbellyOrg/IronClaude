"""The canary probe of candidate grader models: no test here starts a model or a proxy."""

import hashlib
import json

import probe_grader
import pytest


def reply(batch, *, flip=None, why="short reason"):
    """A grader reply with the right answer on every claim, except a wrong one on `flip`."""
    lines = []
    for cid, item in batch["map"].items():
        blocking = item["answer"] if cid != flip else not item["answer"]
        lines.append(
            json.dumps({"cid": cid, "blocking": blocking, "q2": "na", "why": why})
        )
    return "\n".join(lines)


class FakeCall:
    def __init__(self, text):
        self.text, self.asked = text, []

    def __call__(self, candidate, prompt):
        self.asked.append(candidate)
        return {
            "text": self.text,
            "served": [candidate],
            "result_models": [candidate],
            "usd": 0.01,
            "exit": 0,
        }


def test_the_batch_holds_all_eight_canaries_four_of_each_answer():
    batch = probe_grader.build_batch()
    answers = [item["answer"] for item in batch["map"].values()]
    assert list(batch["map"]) == [f"C{n}" for n in range(1, 9)]
    assert answers.count(True) == 4 and answers.count(False) == 4
    assert sorted(item["index"] for item in batch["map"].values()) == list(range(8))
    prompt = probe_grader.build_prompt()
    assert (
        prompt.startswith("# Finding Grader")
        and "=== BATCH B1 ===" in prompt
        and "\nC8\n" in prompt
    )
    for item in batch[
        "map"
    ].values():  # the rendered claim is the one the item's file index names
        data = json.loads(probe_grader.FROZEN_FILES["canaries.json"].read_text())
        assert data[item["index"]]["answer"] is item["answer"]


def test_the_prompt_is_the_same_on_two_builds():
    first, second = probe_grader.build_prompt(), probe_grader.build_prompt()
    assert (
        hashlib.sha256(first.encode()).hexdigest()
        == hashlib.sha256(second.encode()).hexdigest()
    )


def test_scoring_follows_the_review_script():
    batch = probe_grader.build_batch()
    assert probe_grader.score(batch, reply(batch))["outcome"] == "accepted"
    wrong = probe_grader.score(batch, reply(batch, flip="C3"))
    assert wrong["outcome"] == "rejected" and wrong["reason"].startswith(
        "wrong canary answer on"
    )
    assert wrong["wrong"] == [batch["map"]["C3"]["index"]]
    long = probe_grader.score(batch, reply(batch, why=" ".join(["word"] * 40)))
    assert long["outcome"] == "accepted" and long["why_words"]["C1"] == 40
    assert probe_grader.score(batch, "")["outcome"] == "call-failed"
    prose = probe_grader.score(batch, "I think all of them are fine.")
    assert prose["outcome"] == "rejected" and prose["why_words"] == {}


def test_run_refuses_without_a_freeze_and_after_a_frozen_file_changed(
    tmp_path, monkeypatch
):
    call = FakeCall("")
    with pytest.raises(probe_grader.Refused, match="not frozen"):
        probe_grader.run_calls(tmp_path, call, smoke=True)
    probe_grader.freeze(tmp_path)
    with pytest.raises(probe_grader.Refused, match="already frozen"):
        probe_grader.freeze(tmp_path)
    changed = tmp_path / "rubric.md"
    changed.write_text("another rubric\n")
    monkeypatch.setitem(probe_grader.FROZEN_FILES, "rubric.md", changed)
    with pytest.raises(probe_grader.Refused, match="rubric.md"):
        probe_grader.run_calls(tmp_path, call, smoke=True)
    assert call.asked == []


def test_a_glm_candidate_is_refused(tmp_path, monkeypatch):
    with pytest.raises(probe_grader.Refused, match="GLM"):
        probe_grader.check_candidates(["claude-haiku-5-5", "glm-5.4"])
    monkeypatch.setattr(probe_grader, "CANDIDATES", ("GLM-5.4",))
    with pytest.raises(probe_grader.Refused, match="GLM"):
        probe_grader.freeze(tmp_path)
    assert not (tmp_path / "freeze.json").exists()


def test_smoke_then_run_makes_twenty_replies_and_repeats_none(tmp_path):
    probe_grader.freeze(tmp_path)
    call = FakeCall(reply(probe_grader.build_batch()))
    with pytest.raises(probe_grader.Refused, match="smoke"):
        probe_grader.run_calls(tmp_path, call, smoke=False)
    assert probe_grader.run_calls(tmp_path, call, smoke=True) == 4
    assert call.asked == list(probe_grader.CANDIDATES)
    assert (
        probe_grader.run_calls(tmp_path, call, smoke=True) == 0
    )  # an existing reply file is not requested again
    assert probe_grader.run_calls(tmp_path, call, smoke=False) == 16
    assert probe_grader.run_calls(tmp_path, call, smoke=False) == 0
    rows = probe_grader.read_results(tmp_path)
    assert len(rows) == 20 and len(call.asked) == 20
    assert {row["outcome"] for row in rows} == {"accepted"}
    table = probe_grader.report(tmp_path)
    assert "| claude-haiku-5-5 | 5 of 5 | claude-haiku-5-5 |" in table


def test_the_run_stops_after_a_smoke_step_that_cost_too_much(tmp_path):
    probe_grader.freeze(tmp_path)
    call = FakeCall("")
    probe_grader.run_calls(tmp_path, call, smoke=True)
    rows = [dict(row, usd=1.0) for row in probe_grader.read_results(tmp_path)]
    (tmp_path / "results.jsonl").write_text(
        "".join(json.dumps(row) + "\n" for row in rows)
    )
    with pytest.raises(probe_grader.Refused, match="not under 10 USD"):
        probe_grader.run_calls(tmp_path, call, smoke=False)


def test_the_run_stops_when_a_smoke_call_has_no_reported_cost(tmp_path):
    probe_grader.freeze(tmp_path)
    call = FakeCall("")
    probe_grader.run_calls(tmp_path, call, smoke=True)
    rows = probe_grader.read_results(tmp_path)
    unpriced = dict(rows[0], usd=None)
    cases = [  # no cost, no row, an extra row with no cost, an extra costly row
        ([unpriced, *rows[1:]], "no reported cost"),
        (rows[1:], "no reported cost"),
        ([unpriced, *rows], "no reported cost"),
        ([dict(rows[0], usd=3.0), *rows], "not under 10 USD"),
    ]
    for broken, message in cases:
        (tmp_path / "results.jsonl").write_text(
            "".join(json.dumps(row) + "\n" for row in broken)
        )
        with pytest.raises(probe_grader.Refused, match=message):
            probe_grader.run_calls(tmp_path, call, smoke=False)
    assert len(call.asked) == 4


def test_a_call_has_no_tools_and_no_permission_bypass(tmp_path):
    command = probe_grader.build_process(
        "gpt-6-luna", "prompt", tmp_path, {}
    ).build_command()
    assert command.count("--tools") == 1 and command[command.index("--tools") + 1] == ""
    assert "--dangerously-skip-permissions" not in command
    assert command[command.index("--model") + 1] == "gpt-6-luna"
    assert command[command.index("--setting-sources") + 1] == "user"


def test_the_result_record_of_a_stream_is_read(tmp_path):
    stream = tmp_path / "stream.jsonl"
    stream.write_text(
        'not json\n{"type": "result", "result": "text", "total_cost_usd": 0.5, "modelUsage": {"m-b": {}, "m-a": {}}}\n'
    )
    assert probe_grader.read_stream(stream) == {
        "text": "text",
        "result_models": ["m-a", "m-b"],
        "usd": 0.5,
    }
    assert probe_grader.read_stream(tmp_path / "missing") == {
        "text": "",
        "result_models": [],
        "usd": None,
    }
