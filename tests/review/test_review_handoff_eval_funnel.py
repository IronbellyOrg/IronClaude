"""Design 2 of the handoff eval: paged reviewers, facts found and named, shared replies,
token gates and rate limits. Fake models only."""

import json

import pytest

from superclaude.cli.review.decide.eval import evidence
from superclaude.cli.review.handoff.eval import cli as eval_cli
from superclaude.cli.review.handoff.eval import probes, runner, score

KEY = {
    "key_facts": [
        {"class": "DECISION", "marker": "otter-1", "ln": 10},
        {"class": "DECISION", "marker": "lynx-2", "ln": 20},
        {"class": "RULED_OUT", "marker": "heron-3", "ln": 30},
        {"class": "OPEN_PROBLEM", "marker": "stoat-4", "ln": 40},
        {"class": "GOAL", "marker": "marten-5", "ln": 1},
    ]
}


def _reply(*findings, prose=""):
    block = "".join(json.dumps(f) + "\n" for f in findings)
    return f"{prose}\n## Findings block\n\n```findings-v2\n{block}```\n"


def test_a_fact_counts_as_named_only_in_a_claim():
    reply = _reply(
        {"claim": "Add the decision otter-1 (L10)."},
        {"claim": "Add the decision at L20.", "refs": ["20"]},
        {
            "claim": "A ruled-out approach is missing.",
            "citations": [{"path": "frozen.jsonl", "line_start": 30, "line_end": 31}],
        },
        {
            "claim": "Something is missing somewhere.",
            "citations": [{"path": "frozen.jsonl", "line_start": 1, "line_end": 500}],
        },
        prose="stoat-4 is open too, at L40.",
    )

    found = score.review_facts(reply, KEY, "the draft holds marten-5")

    assert found["missing"] == ["heron-3", "lynx-2", "otter-1", "stoat-4"]
    assert found["named"] == ["otter-1"]
    assert found["line_only"] == ["heron-3", "lynx-2"]  # not stoat-4: prose only
    assert found["has_findings_block"] is True
    assert score.review_facts("no block", KEY, "")["has_findings_block"] is False


def _stream(tmp_path, **result):
    path = tmp_path / "stdout.jsonl"
    path.write_text(json.dumps({"type": "result", **result}) + "\n")
    return path


@pytest.mark.parametrize(
    ("log", "result", "hit"),
    [
        ("TIER tier2: T2 m -> next model (429 all accounts out of usage); x", {}, True),
        (
            "TIER tier2: T2 m -> next model (403 usage quota spent); kind=usage",
            {},
            True,
        ),
        ("", {"is_error": True, "api_error_status": 429, "result": "x"}, True),
        ("", {"is_error": True, "result": "API Error: rate limit reached"}, True),
        ("TIER tier2: T2 m -> m; answered status=200 count=0", {"result": "ok"}, False),
        ("", {"is_error": False, "result": "the log mentions a rate limit"}, False),
        ("", {"is_error": True, "result": "Prompt is too long"}, False),
        # the proxy says kind=usage for a busy provider too
        ("TIER t: T2 m -> next model (529 provider busy); kind=usage", {}, False),
        ("TIER t: m status=429 kind=server count=1; error=x", {}, True),
        ("TIER t: T2 m -> next model (400 prepaid balance empty); x", {}, True),
    ],
)
def test_a_rate_limit_or_quota_is_recognised(tmp_path, log, result, hit):
    (tmp_path / "proxy.log").write_text(log)

    assert score.quota_hit(_stream(tmp_path, **result), tmp_path / "proxy.log") is hit


def test_input_tokens_are_those_of_all_steps(tmp_path):
    usage = {
        "input_tokens": 4,
        "cache_creation_input_tokens": 9750,
        "cache_read_input_tokens": 5461,
        "output_tokens": 999,
    }

    assert score.input_tokens(_stream(tmp_path, usage=usage)) == 15215
    assert score.input_tokens(tmp_path / "none") == 0


@pytest.mark.parametrize(
    ("served", "status"),
    [(["m-1", "m-1", "m-1"], "served"), (["m-1", "m-2"], "unknown"), ([], "unknown")],
)
def test_a_call_with_steps_counts_when_each_was_served_right(tmp_path, served, status):
    log = tmp_path / "proxy.log"
    stamp = "2026-12-24T01:00:00 RESPONSE backend served model="
    log.write_text("".join(f"{stamp}{m}\n" for m in served))
    row = {
        "status": "unknown",
        "proof": "gateway",
        "requested_model": "m-1",
        "served_model": None,
        "outcome": "ok",
    }
    reasons = ["I1: status is unknown"]
    before = evidence.Capture(row, False, ["I1"], reasons, False)

    after = score.count_every_turn(before, log)

    assert (after.row["status"], after.valid) == (status, status == "served")


def test_a_captured_call_with_three_served_lines_is_valid(tmp_path):
    log, stream = tmp_path / "proxy.log", tmp_path / "stdout.jsonl"
    stamp = "2026-12-24T01:00:00 RESPONSE backend served model=claude-haiku-5-5\n"
    log.write_text(stamp * 3)
    result = {"type": "result", "subtype": "success", "is_error": False, "result": "ok"}
    stream.write_text(json.dumps(result) + "\n")
    capture = evidence.capture(
        tmp_path / "row.jsonl", run_id="r", config="c", role="seat", call_id="r-1",
        requested_model="claude-haiku-5-5", launched_model="claude-haiku-5-5",
        effort=None, proxy_slot=1, log_path=log, stream_path=stream, returncode=0,
        seconds=1.0, evidence_ref=tmp_path,
    )  # fmt: skip

    after = score.count_every_turn(capture, log)

    assert (after.valid, after.rules, after.row["status"]) == (True, [], "served")


def test_a_reviewer_out_of_steps_is_its_own_result(tmp_path):
    reasons = ["A3: the stream-json result is not complete", "I8: exit code 1"]
    capture = evidence.Capture(
        {"outcome": "exit-nonzero"}, False, ["A3", "I8"], reasons, True
    )
    stream = _stream(tmp_path, subtype="error_max_turns", is_error=True)

    after = score.count_out_of_steps(capture, stream)

    assert (after.valid, after.retryable, after.row["outcome"]) == (True, False, "ok")

    wrong = evidence.Capture(
        {"outcome": "exit-nonzero", "status": "substituted"}, False,
        ["I1", "A3", "I8"], ["I1: status is substituted", *reasons], True,
    )  # fmt: skip

    after = score.count_out_of_steps(wrong, stream)

    assert (after.rules, after.retryable) == (["I1"], True)


def test_a_killed_call_still_counts_its_steps(tmp_path):
    step = {"type": "assistant", "message": {"id": "a", "usage": {"input_tokens": 7}}}
    other = {"type": "assistant", "message": {"id": "b", "usage": {"input_tokens": 9}}}
    path = tmp_path / "stdout.jsonl"
    path.write_text("".join(json.dumps(e) + "\n" for e in (step, step, other)))

    assert score.input_tokens(path) == 16


@pytest.mark.parametrize(
    ("first", "count", "whole"), [(0, 3, True), (0, 2, False), (2, 1, False)]
)
def test_a_page_is_read_only_when_all_its_lines_came_back(
    tmp_path, first, count, whole
):
    lines = ['{"ln": 1, "text": "a \\"b\\""}', '{"ln": 2}', '{"ln": 3, "text": "é"}']
    page = "".join(line + "\n" for line in lines)
    read = {"type": "tool_use", "id": "t", "name": "Read",
            "input": {"file_path": "/x/c01.p1.txt"}}  # fmt: skip
    shown = lines[first : first + count]
    result = {
        "type": "tool_result",
        "tool_use_id": "t",
        "content": "".join(f"{n}\t{x}\n" for n, x in enumerate(shown, 1)),
    }
    events = [{"message": {"content": [read]}}, {"message": {"content": [result]}}]
    (tmp_path / "stdout.jsonl").write_text(
        "".join(json.dumps(e) + "\n" for e in events)
    )

    said = probes.files_read(str(tmp_path))

    assert probes.read_whole(said["c01.p1.txt"], page) is whole


# no real secret, and split so that the guard over tracked files does not see one
MADE_UP = "pass" + "word=Zx9kQw7rLm2p"


def _call_folder(tmp_path, *blocks, result="ok"):
    adir = tmp_path / "calls" / "1"
    adir.mkdir(parents=True)
    events = [{"type": "assistant", "message": {"content": list(blocks)}}]
    events.append({"type": "result", "result": result})
    (adir / "stdout.jsonl").write_text("".join(json.dumps(e) + "\n" for e in events))
    return adir


def _quarantined(tmp_path, adir):
    one = runner.Runner.__new__(runner.Runner)
    one.private = tmp_path
    return one._quarantine(adir, "call")


@pytest.mark.parametrize(
    "where",
    [
        {"result": MADE_UP},
        {"block": {"type": "tool_use", "input": {"pattern": MADE_UP}}},
        {"block": {"type": "tool_use", "input": {MADE_UP: "a field name"}}},
        {"block": {"type": "tool_result", "content": f"a\n{MADE_UP}\nb"}},
    ],
)
def test_a_secret_in_reply_tool_call_or_result_is_caught(tmp_path, where):
    blocks = [where["block"]] if "block" in where else []
    adir = _call_folder(tmp_path, *blocks, result=where.get("result", "ok"))

    assert _quarantined(tmp_path, adir) is True
    assert not (adir / "stdout.jsonl").exists()


def test_a_secret_in_hidden_reasoning_is_not_kept_on_disk(tmp_path):
    think = {"type": "thinking", "thinking": f"{MADE_UP} is refused", "signature": "s"}
    adir = _call_folder(tmp_path, think)

    assert _quarantined(tmp_path, adir) is False
    assert MADE_UP not in (adir / "stdout.jsonl").read_text()


def test_the_false_alarm_of_study_d_passes(tmp_path):
    # a line break after a short word made the raw text look like a long password
    said = "no pass" + "word: yet.\n\nNow."
    adir = _call_folder(tmp_path, {"type": "text", "text": said})

    assert _quarantined(tmp_path, adir) is False


def test_a_child_with_file_tools_is_denied_the_study_folder(tmp_path):
    settings = tmp_path / "settings.json"
    settings.write_text(json.dumps({"env": {"ANTHROPIC_BASE_URL": "u"}}))

    runner.guard_reads(settings, tmp_path / "private")

    body = json.loads(settings.read_text())
    assert body["env"] == {"ANTHROPIC_BASE_URL": "u"}
    assert body["permissions"]["blockReadsOutsideWorkingDirectories"] is True
    [rule] = body["permissions"]["deny"]
    assert rule == f"Read(//{str(tmp_path / 'private').lstrip('/')}/**)"


M = 1_000_000


@pytest.mark.parametrize(
    ("stage", "table", "word", "allowed"),
    [
        ("A", 5 * M, 0, True),
        ("A", 41 * M, 0, False),  # above 40 million
        ("A", 41 * M, 41, True),
        ("C", 5 * M, 0, False),  # C and the full size never start by themselves
        ("F", 5 * M, 4, False),
        ("C", 83 * M, 90, True),
        ("A", 5 * M, 4, False),  # a word below what the step plans
    ],
)
def test_a_step_needs_the_coordinators_word(stage, table, word, allowed):
    if allowed:
        eval_cli._may_start(stage, table, word)
    else:
        with pytest.raises(runner.RunnerError, match="coordinator's word"):
            eval_cli._may_start(stage, table, word)


@pytest.mark.parametrize(
    ("table", "projected", "word", "said"),
    [
        (5 * M, 9 * M, 0, ""),
        (5 * M, 11 * M, 0, "more than twice"),
        (30 * M, 45 * M, 0, "above 40 million"),
        (30 * M, 45 * M, 50, ""),
        (16 * M, 18 * M, 17, "above 17 million"),  # the word is the limit
    ],
)
def test_the_first_case_stops_a_step_that_projects_too_high(
    table, projected, word, said
):
    why = eval_cli._must_stop("A", table, projected, word)

    assert (said in why) if said else why == ""
