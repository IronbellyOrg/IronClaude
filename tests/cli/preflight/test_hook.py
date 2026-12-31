"""``--hook``: which events get a reply, what is sent and what comes back."""

from __future__ import annotations

import json

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.preflight import hook, runner, transport

TYPES = ["bug", "build", "performance", "deployment", "security", "test"]
KEY = "test-key"


def reply() -> bytes:
    return json.dumps(
        {
            "model": "jev-1.14.0",
            "answers": {
                "problem_type": {
                    "type": "choice",
                    "choice": "performance",
                    "probabilities": {
                        t: 0.93 if t == "performance" else 0.014 for t in TYPES
                    },
                },
                "any_type_fits": {"type": "noul", "noul": 0.9},
            },
        }
    ).encode()


@pytest.fixture
def sends(monkeypatch) -> list:
    calls: list = []

    def send(url, key, body, timeout):
        calls.append(json.loads(body)["state"]["prompt"])
        return reply()

    monkeypatch.setattr(transport, "post", send)
    monkeypatch.setenv("JEV_API_URL", "https://gateway.invalid/decide")
    monkeypatch.setenv("JEV_API_KEY", KEY)
    return calls


def event(args: object = "the page is slow", **changes) -> dict:
    data = {
        "hook_event_name": "UserPromptExpansion",
        "expansion_type": "slash_command",
        "command_name": "sc:troubleshoot",
        "command_args": args,
        "prompt": "/sc:troubleshoot " + str(args),
    }
    data.update(changes)
    return data


def run_hook(data: object):
    raw = data if isinstance(data, (str, bytes)) else json.dumps(data)
    result = CliRunner().invoke(
        main, ["preflight", "troubleshoot", "--hook"], input=raw
    )
    assert result.exit_code == 0
    assert result.stderr == ""
    return result


def answer(result) -> dict:
    """The ten-key object inside the reply."""
    (line,) = result.stdout.splitlines()
    output = json.loads(line)
    assert set(output) == {"hookSpecificOutput"}
    inner = output["hookSpecificOutput"]
    assert set(inner) == {"hookEventName", "additionalContext"}
    assert inner["hookEventName"] == "UserPromptExpansion"
    context = inner["additionalContext"]
    assert context.startswith("SC:PREFLIGHT ")
    assert "\n" not in context
    found = json.loads(context.removeprefix("SC:PREFLIGHT "))
    assert len(found) == 10
    return found


def test_a_typed_command_gets_the_answer(sends) -> None:
    found = answer(run_hook(event()))
    assert (found["status"], found["type"]) == ("answered", "performance")
    assert sends == ["the page is slow"]


@pytest.mark.parametrize(
    ("args", "reason"),
    [
        ("slow page --type bug", "type_given"),
        ("--type=test slow page", "type_given"),
        ("slow page --no-mcp", "no_mcp"),
        ("slow page --unattended", "unattended"),
        ("--unattended --no-mcp --type bug x", "type_given"),
        ("--unattended --no-mcp x", "no_mcp"),
        ("the log says --type is unknown", "type_given"),
    ],
    ids=[
        "--type",
        "--type=",
        "--no-mcp",
        "--unattended",
        "type first",
        "no-mcp next",
        "word in a log",
    ],
)
def test_each_gate_row_sends_nothing(sends, args, reason) -> None:
    found = answer(run_hook(event(args)))
    assert (found["status"], found["reason"], found["sent"]) == (
        "fallback",
        reason,
        "no",
    )
    assert sends == []


def test_an_input_over_the_limit_is_too_long_and_is_not_parsed(sends) -> None:
    found = answer(run_hook(b"x" * (hook.MAX_INPUT_BYTES + 1)))
    assert (found["status"], found["reason"]) == ("fallback", "too_long")
    assert sends == []


@pytest.mark.parametrize(
    "data",
    [
        event(hook_event_name="UserPromptSubmit"),
        event(expansion_type="mcp_prompt"),
        event(command_name="sc:analyze"),
        event(command_args=None),
        event(command_args=["a"]),
        "not json",
        "[1, 2]",
        '"text"',
        "",
        "[" * 100000,
    ],
    ids=[
        "wrong event",
        "wrong expansion type",
        "wrong command",
        "no args",
        "args not a string",
        "not JSON",
        "a list",
        "a string",
        "empty",
        "nested too deep",
    ],
)
def test_anything_else_prints_nothing(sends, data) -> None:
    assert run_hook(data).stdout == ""
    assert sends == []


def test_the_reply_holds_none_of_the_typed_text_and_never_blocks(sends) -> None:
    marker = "marker" + "Hd26"
    result = run_hook(event(f"the {marker} page is slow"))
    assert marker not in result.stdout + result.stderr
    assert "decision" not in result.stdout
    answer(result)


def test_the_text_reaches_the_sender_unchanged_apart_from_trimming(sends) -> None:
    text = """--depth deep --scope src/a.py "quoted  words" /tmp/x 'y'\n second line"""
    answer(run_hook(event(f"  \n{text}  \n")))
    assert sends == [text]


def _status(monkeypatch, status: str) -> None:
    if status == "error":

        def broken(*args):
            raise TimeoutError

        monkeypatch.setattr(transport, "post", broken)
    elif status == "fallback":
        monkeypatch.delenv("JEV_API_KEY")
    elif status == "abstained":
        low = reply().replace(b'"noul": 0.9', b'"noul": 0.1')
        monkeypatch.setattr(transport, "post", lambda *args: low)


@pytest.mark.parametrize("status", ["answered", "abstained", "fallback", "error"])
def test_every_status_exits_0_with_an_empty_standard_error(
    sends, monkeypatch, status
) -> None:
    _status(monkeypatch, status)
    assert answer(run_hook(event()))["status"] == status


@pytest.mark.parametrize("where", ["inside the runner", "the runner itself"])
def test_a_fault_after_the_gate_is_reported(sends, monkeypatch, where) -> None:
    def broken(*args, **kwargs):
        raise RuntimeError("injected")

    name = "_load_spec" if where == "inside the runner" else "run"
    monkeypatch.setattr(runner, name, broken)
    found = answer(run_hook(event()))
    assert (found["status"], found["reason"]) == ("error", "internal")
    assert sends == []


def test_a_fault_before_the_gate_prints_nothing(sends, monkeypatch) -> None:
    def broken(*args, **kwargs):
        raise RuntimeError("injected")

    monkeypatch.setattr(hook, "reply", broken)
    assert run_hook(event()).stdout == ""


@pytest.mark.parametrize(
    "extra", [["some text"], ["--type", "bug"]], ids=["a prompt", "a type"]
)
def test_hook_takes_no_prompt_and_no_type(sends, extra) -> None:
    result = CliRunner().invoke(
        main, ["preflight", "troubleshoot", "--hook", *extra], input=""
    )
    assert result.exit_code == 2
    assert "wrong usage" in result.stderr
    assert sends == []
