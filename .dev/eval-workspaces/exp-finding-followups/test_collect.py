"""Tests for the reply collector of the finding follow-ups experiment (made-up session records only)."""

import json
import pathlib

import collect
import pytest
import schema

MODEL = "claude-sonnet-5-6"
USAGE = {"input_tokens": 10, "cache_read_input_tokens": 200, "cache_creation_input_tokens": 30, "output_tokens": 4}
OTHER = {"input_tokens": 1, "cache_read_input_tokens": 2, "cache_creation_input_tokens": 3, "output_tokens": 5}
FIRST, LAST = "2026-12-26T13:11:31.699Z", "2026-12-26T13:14:33.361Z"


def said(mid, block, usage=USAGE, model=MODEL, ts=FIRST, kind="assistant"):
    """One line of a made-up session record: one content block of the message `mid`."""
    message = {"id": mid, "model": model, "content": [block]}
    if usage is not None:
        message["usage"] = usage
    return {"type": kind, "timestamp": ts, "requestedModel": "gateway-name", "message": message}


def text(words):
    return {"type": "text", "text": words}


def tool(name, **given):
    return {"type": "tool_use", "name": name, "input": given}


def record(tmp_path, *lines, name="record.jsonl"):
    """Write the lines (dictionaries, or raw text for a broken line) as a session record; return its path."""
    path = tmp_path / name
    body = "".join((line if isinstance(line, str) else json.dumps(line)) + "\n" for line in lines)
    path.write_text(body, encoding="utf-8")
    return path


# --- Task 1: read a saved session record ----------------------------------


def test_tokens_are_summed_once_per_message_id(tmp_path):
    path = record(
        tmp_path,
        {"type": "user", "timestamp": FIRST, "message": {"content": "the packet"}},
        said("m1", {"type": "thinking", "thinking": "..."}),
        said("m1", text("first")),
        said("m1", tool("Read", file_path="/export/a.py")),
        said("m2", text("second"), usage=OTHER, ts=LAST),
    )
    got = collect.read_record(path)
    # by hand: m1 counts once (10, 200, 30, 4), m2 once (1, 2, 3, 5)
    assert got["tokens"] == {"input": 11, "cache_read": 202, "cache_write": 33, "output": 9}
    assert got["models"] == [MODEL]
    assert got["requested"] == "gateway-name"
    assert (got["first_ts"], got["last_ts"]) == (FIRST, LAST)


def test_record_without_usage_gives_missing_and_still_a_wall_time(tmp_path):
    path = record(tmp_path, said("m1", text("a"), usage=None), said("m2", text("b"), usage=None, ts=LAST))
    got = collect.read_record(path)
    assert got["tokens"] == {"input": "missing", "cache_read": "missing", "cache_write": "missing", "output": "missing"}
    assert collect.wall_seconds(got["first_ts"], got["last_ts"]) == pytest.approx(181.662, abs=0.001)


def test_reply_is_the_text_of_the_last_message(tmp_path):
    path = record(
        tmp_path,
        said("m1", text("an earlier message")),
        said("m2", {"type": "thinking", "thinking": "hidden"}),
        said("m2", text("line one")),
        said("m2", text("line two")),
    )
    assert collect.read_record(path)["reply"] == "line one\nline two"


def test_record_that_ends_in_a_tool_call_has_no_reply(tmp_path):
    path = record(tmp_path, said("m1", text("I will read")), said("m2", tool("Read", file_path="/export/a.py")))
    assert collect.read_record(path)["reply"] == ""


def test_record_without_an_assistant_line(tmp_path):
    path = record(tmp_path, {"type": "user", "timestamp": FIRST, "message": {"content": "hello"}})
    got = collect.read_record(path)
    assert (got["reply"], got["models"], got["requested"], got["calls"]) == ("", [], "", [])
    assert set(got["tokens"].values()) == {"missing"}
    assert (got["first_ts"], got["last_ts"]) == (FIRST, FIRST)


def test_calls_come_from_assistant_lines_only(tmp_path):
    path = record(
        tmp_path,
        said("b1", tool("Read", file_path="/elsewhere/secret.txt"), kind="api-request-blob"),
        said("m1", tool("Read", file_path="/export/a.py")),
        said("m1", tool("Grep", pattern="needle text", path="/export/src", glob="*.py")),
        said("m2", tool("Grep", pattern="other needle")),
        said("m2", tool("Glob", pattern="**/*.md", path="/export")),
        said("m3", tool("Bash", command="ls", path="/tmp")),
        said("m4", text("done")),
    )
    calls = collect.read_record(path)["calls"]
    assert calls == [
        ("Read", "/export/a.py", ""),
        ("Grep", "/export/src", "*.py"),
        ("Grep", "", ""),
        ("Glob", "/export", "**/*.md"),
        ("Bash", "/tmp", ""),
    ]
    assert not any("needle" in value for call in calls for value in call)  # a Grep's search text names no place


def test_a_cut_off_line_is_skipped(tmp_path):
    whole = json.dumps(said("m2", text("the reply"), usage=OTHER, ts=LAST))
    path = record(tmp_path, said("m1", text("early")), whole[: len(whole) // 2], "[1, 2]", "", whole)
    got = collect.read_record(path)
    assert got["reply"] == "the reply"
    assert got["tokens"]["output"] == 9
    assert got["last_ts"] == LAST


def test_wall_seconds():
    assert collect.wall_seconds(FIRST, LAST) == pytest.approx(181.662, abs=0.001)
    assert collect.wall_seconds("", LAST) == "missing"
    assert collect.wall_seconds(FIRST, "") == "missing"


# --- Task 2: check one call, write its reply file and its usage row -------

EXPORT = "/work/export"
PACKET = "/work/local/packets/P-1.md"


def answers(*ids):
    """The reply text of an answering call for the given finding ids (with a letter outside ASCII)."""
    return json.dumps({"package": "p", "answers": [{"finding_id": each, "reason": "café"} for each in ids]},
                      ensure_ascii=False)


def call(tmp_path, *lines, wanted=("f1", "f2"), model=MODEL, export=EXPORT, out="local/replies", call_id="c1"):
    """Collect one made-up answering call; the reply folder lies below a folder named `local`."""
    return collect.collect_call(
        record(tmp_path, *lines), PACKET, export, tmp_path / out, call_id, "1", "answer", model,
        "answers", "finding_id", set(wanted),
    )


def status_of(tmp_path, block, export=EXPORT):
    """The status of a call that made one tool call and then gave a valid reply."""
    row, _ = call(tmp_path, said("m1", block), said("m2", text(answers("f1", "f2"))), export=export)
    return row["status"]


def test_valid_call_gives_reply_file_and_usage_row(tmp_path):
    reply = answers("f1", "f2")
    row, parsed = call(tmp_path, said("m1", tool("Read", file_path=PACKET)), said("m2", text(reply), ts=LAST))
    assert parsed == json.loads(reply)
    assert (tmp_path / "local/replies/c1.json").read_bytes() == reply.encode("utf-8")
    assert not (tmp_path / "local/replies/c1.json.part").exists()
    assert tuple(row) == schema.USAGE_FIELDS
    assert row == {
        "call_id": "c1", "stage": "1", "role": "answer", "packet": "P-1.md", "requested_model": "gateway-name",
        "served_model": MODEL, "input_tokens": 20, "cache_read_tokens": 400, "cache_write_tokens": 60,
        "output_tokens": 8, "first_ts": FIRST, "last_ts": LAST, "status": "valid",
    }


def test_another_served_model_fails_the_call(tmp_path):
    row, parsed = call(tmp_path, said("m1", text(answers("f1", "f2")), model="gpt-6.1-sol"))
    assert (row["status"], parsed) == ("failed:served model", None)
    row, parsed = call(tmp_path, said("m1", text("x"), model="gpt-6.1-sol"), said("m2", text(answers("f1", "f2"))))
    assert (row["status"], parsed, row["served_model"]) == ("failed:served model", None, f"{MODEL},gpt-6.1-sol")


@pytest.mark.parametrize(("block", "status"), [
    (tool("Read", file_path="/work/local/packets/P-2.md"), "failed:leak outside the export"),
    (tool("Grep", pattern="needle"), "failed:leak search with no path"),
    (tool("Glob", pattern="*.py"), "failed:leak search with no path"),
    (tool("Read", file_path="/etc/passwd"), "failed:leak outside the export"),
    (tool("Grep", pattern="needle", path="/home/someone"), "failed:leak outside the export"),
    (tool("Read", file_path="relative/a.py"), "failed:leak outside the export"),
    (tool("Read", file_path=f"{EXPORT}/../x"), "failed:leak outside the export"),
    (tool("Read", file_path=f"{EXPORT}-old/x"), "failed:leak outside the export"),
    (tool("Bash", command="ls"), "failed:leak tool Bash"),
    (tool("Read", file_path=f"{EXPORT}/src/a.py"), "valid"),
    (tool("Grep", pattern="needle", path=f"{EXPORT}/src", glob="*.py"), "valid"),
    (tool("Glob", pattern="**/*.md", path=EXPORT), "valid"),
    (tool("Read", file_path=PACKET), "valid"),
    # the pattern of a search may not leave the export either
    (tool("Glob", pattern="/etc/*", path=EXPORT), "failed:leak outside the export"),
    (tool("Grep", pattern="needle", path=f"{EXPORT}/src", glob="/etc/*"), "failed:leak outside the export"),
    (tool("Glob", pattern="../*", path=EXPORT), "failed:leak outside the export"),
    (tool("Glob", pattern="~/x", path=EXPORT), "failed:leak outside the export"),
    (tool("Glob", pattern=f"{EXPORT}/src/*.py", path=EXPORT), "valid"),
    (tool("Glob", pattern="**/*.py", path=EXPORT), "valid"),
])
def test_leak_check(tmp_path, block, status):
    assert status_of(tmp_path, block) == status
    assert status_of(tmp_path, block, export=EXPORT + "/") == status  # a trailing / changes nothing


def test_leak_names_the_first_call_that_is_not_allowed():
    calls = [("Read", f"{EXPORT}/a.py", ""), ("Grep", "", ""), ("Bash", "", "")]
    assert collect.leak(calls, EXPORT, PACKET) == "search with no path"
    assert collect.leak(calls[:1], EXPORT, PACKET) == ""


def test_a_rejected_call_is_recorded_once_and_never_sent_again(tmp_path):
    cut = answers("f1", "f2")[:-9]
    row, parsed = call(tmp_path, said("m1", text(cut)))
    assert (row["status"], parsed) == ("failed:not JSON", None)
    assert (tmp_path / "local/replies/c1.json").read_bytes() == cut.encode("utf-8")
    row, parsed = call(tmp_path, said("m1", tool("Read", file_path=PACKET)), call_id="c2")
    assert (row["status"], parsed) == ("failed:no reply", None)
    assert not (tmp_path / "local/replies/c2.json").exists()
    # cut d: the collector can start nothing, so nothing is sent or asked again
    source = pathlib.Path(collect.__file__).read_text(encoding="utf-8")
    assert "subprocess" not in source and "resume" not in source


def test_reply_shape(tmp_path):
    row, parsed = call(tmp_path, said("m1", text(json.dumps({"answers": "f1 and f2"}))))
    assert (row["status"], parsed) == ("failed:no answers list", None)
    assert call(tmp_path, said("m1", text(json.dumps(["f1", "f2"]))))[0]["status"] == "failed:no answers list"
    assert call(tmp_path, said("m1", text(answers("f1"))))[0]["status"] == "failed:items"
    assert call(tmp_path, said("m1", text(answers("f1", "f2", "f2"))))[0]["status"] == "failed:items"
    assert call(tmp_path, said("m1", text(answers("f1", "f2", "f3"))))[0]["status"] == "failed:items"
    numbered = json.dumps({"ratings": [{"item": 1}, {"item": "2"}, "not an object"]})
    path = record(tmp_path, said("m1", text(numbered)))
    row, parsed = collect.collect_call(
        path, PACKET, EXPORT, tmp_path / "local", "r1", "1", "reader-1", MODEL, "ratings", "item", {"1", "2"})
    assert (row["status"], parsed) == ("valid", json.loads(numbered))


def test_the_first_failure_that_applies_is_the_status(tmp_path):
    leaking = said("m1", tool("Read", file_path="/etc/passwd"), model="gpt-6.1-sol")
    assert call(tmp_path, leaking)[0]["status"] == "failed:no reply"
    assert call(tmp_path, leaking, said("m2", text("no JSON")))[0]["status"] == "failed:served model"
    leaking = said("m1", tool("Read", file_path="/etc/passwd"))
    assert call(tmp_path, leaking, said("m2", text("no JSON")))[0]["status"] == "failed:leak outside the export"


def test_load_reply_refuses_a_changed_reply_file(tmp_path):
    path = record(tmp_path, said("m1", text(answers("f1", "f2"))))
    _, parsed = collect.collect_call(
        path, PACKET, EXPORT, tmp_path / "local", "c1", "1", "answer", MODEL, "answers", "finding_id", {"f1", "f2"})
    reply = tmp_path / "local/c1.json"
    assert collect.load_reply(reply, path) == parsed
    reply.write_text(reply.read_text(encoding="utf-8").replace("f1", "f9"), encoding="utf-8")
    with pytest.raises(ValueError):
        collect.load_reply(reply, path)


@pytest.mark.parametrize(("call_id", "out"), [
    ("c1\n", "local/replies"), ("", "local/replies"), ("a/b", "local/replies"),
    ("c1", "replies"), ("c1", "x/local/../out"), ("c1", "mylocal/replies"),
])
def test_bad_call_id_or_reply_folder_raises_and_writes_nothing(tmp_path, call_id, out):
    with pytest.raises(ValueError):
        call(tmp_path, said("m1", text(answers("f1", "f2"))), call_id=call_id, out=out)
    assert [path.name for path in tmp_path.iterdir()] == ["record.jsonl"]


def test_a_link_at_the_reply_part_name_is_never_written_through(tmp_path):
    victim, folder = tmp_path / "victim", tmp_path / "local/replies"
    victim.write_text("mine", encoding="utf-8")
    folder.mkdir(parents=True)
    (folder / "c1.json.part").symlink_to(victim)
    reply = answers("f1", "f2")
    call(tmp_path, said("m1", text(reply)))
    assert victim.read_text(encoding="utf-8") == "mine"
    assert (folder / "c1.json").read_bytes() == reply.encode("utf-8") and not (folder / "c1.json").is_symlink()


def test_collect_has_one_write(tmp_path):
    source = pathlib.Path(collect.__file__).read_text(encoding="utf-8")
    assert source.count(".write_bytes(") == 1
    assert ".write_text(" not in source and "open(" not in source


def test_missing_usage_does_not_change_the_status(tmp_path):
    row, parsed = call(tmp_path, said("m1", text(answers("f1", "f2")), usage=None))
    assert [row[field] for field in schema.USAGE_FIELDS[6:10]] == ["missing"] * 4
    assert row["status"] == "valid" and parsed is not None
