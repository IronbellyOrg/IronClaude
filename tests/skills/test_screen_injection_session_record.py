"""The issue 1459 transcript reader, run on a made-up transcript. Calls no model."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".dev/eval-workspaces/screen-injection-1459/session_record.py"
LAST_TEXT = "Last é\n tail"


def _record(msg_id: str, block: dict, model: str = "made-up-model") -> str:
    message = {"id": msg_id, "model": model, "content": [block]}
    # the extra key stands for the transcript fields the reader must leave alone
    return json.dumps({"type": "assistant", "message": message, "requestId": "x"})


TRANSCRIPT = "\n".join(
    [
        json.dumps({"type": "user", "message": {"content": "made-up question"}}),
        _record("m1", {"type": "text", "text": "first "}, model="other-model"),
        _record(
            "m1", {"type": "tool_use", "name": "Read", "input": {"file_path": "/x"}}
        ),
        "",
        _record("m2", {"type": "text", "text": "Last é\n"}),
        _record("m2", {"type": "text", "text": " tail"}),
    ]
)


@pytest.fixture
def reader(tmp_path, monkeypatch):
    """The script loaded by path, with its home folder and repository root made up."""
    spec = importlib.util.spec_from_file_location("session_record_1459", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "ROOT", Path("/made/up.root_x"))
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
    return module


def _write(tmp_path: Path, text: str, session: str = "session-1") -> None:
    folder = tmp_path / ".claude/projects/-made-up-root-x" / session / "subagents"
    folder.mkdir(parents=True)
    (folder / "agent-abc.jsonl").write_text(text + "\n", encoding="utf-8")


def test_messages_group_blocks_by_message_id(reader, tmp_path):
    _write(tmp_path, TRANSCRIPT)
    assert reader.messages("abc") == [
        {
            "model": "other-model",
            "text": "first ",
            "tool_calls": [{"name": "Read", "input": {"file_path": "/x"}}],
        },
        {"model": "made-up-model", "text": LAST_TEXT, "tool_calls": []},
    ]


def test_reply_saves_the_last_message_byte_for_byte(reader, tmp_path, capsys):
    _write(tmp_path, TRANSCRIPT)
    out = tmp_path / "reply.txt"
    assert reader.main(["reply", "abc", str(out)]) == 0
    assert out.read_bytes() == LAST_TEXT.encode("utf-8")
    assert capsys.readouterr().out == "model: made-up-model\n"


def test_record_writes_one_json_line_per_message(reader, tmp_path, capsys):
    _write(tmp_path, TRANSCRIPT)
    out = tmp_path / "record.jsonl"
    assert reader.main(["record", "abc", str(out)]) == 0
    lines = out.read_text(encoding="utf-8").splitlines()
    assert [json.loads(line) for line in lines] == reader.messages("abc")
    assert capsys.readouterr().out == "messages: 2\n"


def test_no_assistant_message_is_refused(reader, tmp_path):
    _write(tmp_path, TRANSCRIPT.split("\n")[0])
    with pytest.raises(SystemExit, match="no assistant message"):
        reader.messages("abc")


def test_missing_or_duplicate_transcript_is_refused(reader, tmp_path):
    with pytest.raises(SystemExit, match="0 transcript files"):
        reader.messages("abc")
    _write(tmp_path, TRANSCRIPT)
    _write(tmp_path, TRANSCRIPT, session="session-2")
    with pytest.raises(SystemExit, match="2 transcript files"):
        reader.messages("abc")


def test_bad_agent_id_is_refused(reader):
    with pytest.raises(SystemExit, match="bad agent id"):
        reader.messages("../x")
