"""Reading one call of the runner back into its call entry (`ftd/calls.py`), from hand-written attempt folders."""

import json

import pytest
from ftd import calls, formats
from test_verdict import baseline

MODEL = "model-a"
STAMP = "2026-12-27T10:00:00"
USAGE = {"input_tokens": 2, "cache_read_input_tokens": 3000, "cache_creation_input_tokens": 2000, "output_tokens": 7}


def served(model=MODEL):
    return f"{STAMP} RESPONSE backend served model={model}\n"


def stream(text="reply", usage=USAGE, message_id="msg-1", result=True, error=None):
    message = {"model": MODEL, "content": []} | ({"id": message_id} if message_id is not None else {})
    events = [{"type": "system", "subtype": "init", "model": MODEL}, {"type": "assistant", "message": message}]
    if result:
        done = {"type": "result", "subtype": "success", "is_error": error is not None, "result": error or text}
        events.append(done | ({} if usage is None else {"usage": usage}))
    return "".join(json.dumps(event) + "\n" for event in events)


def attempt(tmp_path, text=None, log=None, record=None, number=1, name="stdout.jsonl"):
    folder = tmp_path / f"attempt-{number}"
    folder.mkdir(parents=True)
    if text is not None:
        (folder / name).write_text(text)
    (folder / "proxy.log").write_text(served() if log is None else log)
    if record != {}:
        (folder / "complete.json").write_text(json.dumps({"returncode": 0, "seconds": 1.5, **(record or {})}))
    return folder


def entry(folder):
    return calls.attempt_entry(folder, "review", 1, MODEL)


def test_the_four_counters_are_read_and_add_up(tmp_path):
    found = entry(attempt(tmp_path, stream()))
    assert found == {
        "step": "review", "ask": 1, "attempt": 1, "timed_out": False, "requested_model": MODEL,
        "served_model": MODEL, "tokens": {"input": 2, "cache_read": 3000, "cache_write": 2000, "output": 7},
        "seconds": 1.5, "reply_id": "msg-1",
    }
    assert found["tokens"]["input"] + found["tokens"]["cache_read"] + found["tokens"]["cache_write"] == 5002


@pytest.mark.parametrize("bad", [None, -1, 1.5, True, "3"])
def test_an_absent_or_wrong_counter_is_null_and_never_zero(tmp_path, bad):
    usage = {key: value for key, value in USAGE.items() if key != "output_tokens"}
    if bad is not None:
        usage["output_tokens"] = bad
    assert entry(attempt(tmp_path, stream(usage=usage)))["tokens"] == {
        "input": 2, "cache_read": 3000, "cache_write": 2000, "output": None,
    }


def test_a_stream_with_no_usage_no_identifier_or_no_file_gives_nulls(tmp_path):
    nothing = dict.fromkeys(("input", "cache_read", "cache_write", "output"))
    assert entry(attempt(tmp_path / "a", stream(usage=None, message_id=None)))["tokens"] == nothing
    assert entry(attempt(tmp_path / "b", stream(message_id=None)))["reply_id"] is None
    absent = entry(attempt(tmp_path / "c"))
    assert (absent["tokens"], absent["reply_id"]) == (nothing, None)


@pytest.mark.parametrize(
    ("log", "expected"),
    [("", None), (served(), MODEL), (served(f"{MODEL}[1m]") + served(), MODEL), (served() + served("other"), "other")],
)
def test_the_served_model_comes_only_from_the_proxy_log(tmp_path, log, expected):
    assert entry(attempt(tmp_path, stream(), log=log))["served_model"] == expected


@pytest.mark.parametrize(("record", "timed_out"), [({"returncode": 124}, True), ({"seconds": 600.0}, True)])
def test_a_call_at_the_time_limit_is_timed_out(tmp_path, record, timed_out):
    assert entry(attempt(tmp_path, stream(), record=record))["timed_out"] is timed_out


def test_a_stopped_attempt_is_read_from_its_partial_stream(tmp_path):
    folder = attempt(tmp_path, stream(result=False), record={}, number=2, name="stdout.jsonl.part")
    found = entry(folder)
    assert (found["attempt"], found["timed_out"], found["seconds"], found["reply_id"]) == (2, False, None, "msg-1")


def test_every_entry_passes_the_repeat_row_check(tmp_path):
    row = baseline().records()[1][0]
    entries = [entry(attempt(tmp_path, stream())), entry(attempt(tmp_path, record={}, number=2, log=""))]
    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": entries}])


@pytest.mark.parametrize("blank", ["", "  "])
def test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written(tmp_path, blank):
    found = entry(attempt(tmp_path, stream(message_id=blank), log=served() + served(blank)))
    assert (found["reply_id"], found["served_model"]) == (None, None)
    row = baseline().records()[1][0]
    formats.write_records(tmp_path / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": [found]}])
