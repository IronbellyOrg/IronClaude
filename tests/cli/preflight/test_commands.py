"""``superclaude preflight troubleshoot``: the printed result, exit codes and no echo."""

from __future__ import annotations

import io
import json
import urllib.error

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.preflight import transport

TYPES = ["bug", "build", "performance", "deployment", "security", "test"]
PROMPT = "the report page takes forty seconds to open"
KEY = "test-key"
ADDRESS = "https://gateway.invalid/decide"


def reply(choice: str = "performance", fit: float = 0.9) -> bytes:
    probabilities = {t: 0.93 if t == choice else 0.014 for t in TYPES}
    return json.dumps(
        {
            "model": "jev-1.14.0",
            "answers": {
                "problem_type": {
                    "type": "choice",
                    "choice": choice,
                    "probabilities": probabilities,
                },
                "any_type_fits": {"type": "noul", "noul": fit},
            },
        }
    ).encode()


@pytest.fixture
def sends(monkeypatch) -> list:
    """A stand-in sender; settings are present so a send can happen."""
    calls: list = []

    def send(url, key, body, timeout):
        calls.append(body)
        return reply()

    monkeypatch.setattr(transport, "post", send)
    monkeypatch.setenv("JEV_API_URL", ADDRESS)
    monkeypatch.setenv("JEV_API_KEY", KEY)
    return calls


def invoke(*args: str):
    return CliRunner().invoke(main, ["preflight", *args])


def test_prints_type_probability_and_abstain_flag(sends) -> None:
    result = invoke("troubleshoot", PROMPT)
    assert result.exit_code == 0
    assert result.stderr == ""
    (line,) = result.stdout.splitlines()
    printed = json.loads(line)
    assert printed["type"] == "performance"
    assert printed["probability"] == 0.93
    assert printed["abstain"] is False
    assert len(sends) == 1


def test_the_user_type_wins_with_no_send(sends) -> None:
    result = invoke("troubleshoot", PROMPT, "--type", "bug")
    assert result.exit_code == 0
    assert result.stderr == ""
    printed = json.loads(result.stdout)
    assert (printed["type"], printed["status"]) == ("bug", "overridden")
    assert sends == []


def test_an_error_exits_1_with_the_fixed_line(sends, monkeypatch) -> None:
    def refused(*args):
        raise urllib.error.URLError(OSError("refused"))

    monkeypatch.setattr(transport, "post", refused)
    result = invoke("troubleshoot", PROMPT)
    assert result.exit_code == 1
    assert json.loads(result.stdout)["status"] == "error"
    assert result.stderr == "preflight error: connection_failed; use the keyword list\n"


def test_a_fallback_exits_0_with_the_fixed_line(sends, monkeypatch) -> None:
    monkeypatch.delenv("JEV_API_KEY")
    result = invoke("troubleshoot", PROMPT)
    assert result.exit_code == 0
    assert json.loads(result.stdout)["status"] == "fallback"
    assert result.stderr == "preflight fallback: no_key; use the keyword list\n"
    assert sends == []


MARKER = "marker" + "Wn58"


@pytest.mark.parametrize(
    "args",
    [
        ["troubleshoot", PROMPT, MARKER],
        ["troubleshoot", PROMPT, "--" + MARKER],
        ["troubleshoot", "--" + MARKER + "=1", PROMPT],
        [MARKER],
        ["--" + MARKER],
        ["troubleshoot", PROMPT, "--type", MARKER],
        ["troubleshoot", PROMPT, "--type=" + MARKER],
        ["troubleshoot"],
    ],
    ids=[
        "extra argument",
        "unknown option",
        "unknown option with value",
        "unknown subcommand",
        "unknown group option",
        "bad type",
        "bad type with =",
        "missing prompt",
    ],
)
def test_usage_errors_never_quote_what_was_typed(sends, args) -> None:
    result = invoke(*args)
    assert result.exit_code == 2
    assert MARKER not in result.stdout
    assert MARKER not in result.stderr
    assert "wrong usage" in result.stderr
    assert sends == []


@pytest.mark.parametrize(
    "outcome", ["answered", "http error", "bad reply", "key ends in a newline"]
)
def test_no_stream_holds_the_prompt_key_address_or_reply(monkeypatch, outcome) -> None:
    address = f"https://{MARKER}.invalid/x"
    monkeypatch.setenv("JEV_API_URL", address)
    monkeypatch.setenv("JEV_API_KEY", MARKER)

    def send(url, key, body, timeout):
        if outcome == "http error":
            stream = io.BytesIO(MARKER.encode())
            raise urllib.error.HTTPError(url, 500, MARKER, {}, stream)
        return MARKER.encode() if outcome == "bad reply" else reply()

    if outcome == "key ends in a newline":
        # The real sender, which refuses the header before any connection.
        monkeypatch.setenv("JEV_API_KEY", MARKER + "\n")
        monkeypatch.setenv("JEV_API_URL", "http://127.0.0.1:9/x")
    else:
        monkeypatch.setattr(transport, "post", send)
    result = invoke("troubleshoot", f"the {MARKER} page is slow")
    assert result.exit_code in (0, 1)
    assert MARKER not in result.stdout
    assert MARKER not in result.stderr
