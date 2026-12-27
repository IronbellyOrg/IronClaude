"""The real reader caller with the proxy and the process replaced: no proxy and no model is started."""

import json
import sys

import live
import pytest

TOKEN = "made-up-gateway-value"
RECORD = {"type": "result", "result": f"ok {TOKEN}", "total_cost_usd": 0.01,
          "usage": {"input_tokens": 3, "output_tokens": 4}}


def made_up(tmp_path, monkeypatch, record, served=("gpt-6-luna",), boom=""):
    log = tmp_path / "proxy.log"
    log.write_text("RESPONSE backend served model=old-call\n")

    class Process:
        def __init__(self, output_file, model, **kwargs):
            assert kwargs["extra_args"][-2:] == ["--tools", ""] and not list(kwargs["cwd"].iterdir())
            self.stream = output_file

        def start(self):
            if boom:
                raise OSError(boom)

        def wait(self):
            self.stream.write_text(json.dumps(record) + "\n")
            with log.open("a") as handle:
                handle.writelines(f"RESPONSE backend served model={name}\n" for name in served)
            return 0

    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setattr(live, "ClaudeProcess", Process)
    monkeypatch.setattr(live.proxy, "start", lambda slot, upstream: ("http://127.0.0.1:1", log))
    monkeypatch.setattr(live.proxy, "stop", lambda slot: None)
    monkeypatch.setattr(live, "resolve_upstream", lambda *args: "https://gateway.invalid")
    monkeypatch.setattr(live, "_gateway", lambda environ: {"ANTHROPIC_AUTH_TOKEN": TOKEN})
    return live.live_caller({})


def test_a_call_returns_text_served_tokens_and_cost(tmp_path, monkeypatch):
    with made_up(tmp_path, monkeypatch, RECORD) as call:
        reply = call("gpt-6-luna", "question")
    assert reply == {"text": "ok [REDACTED]", "served": "gpt-6-luna", "tokens_in": 3, "tokens_out": 4, "usd": 0.01}


@pytest.mark.parametrize("record, served, usd", [
    ({**RECORD, "total_cost_usd": None}, ("m",), None),
    ({**RECORD, "usage": {}}, ("m",), 0.01),
    ({**RECORD, "is_error": True}, ("m",), 0.01),
    (RECORD, (), 0.01),
    (RECORD, ("m", "n"), 0.01),
])
def test_an_incomplete_call_raises_and_keeps_its_cost(tmp_path, monkeypatch, record, served, usd):
    with made_up(tmp_path, monkeypatch, record, served) as call, pytest.raises(live.CallError) as caught:
        call("m", "question")
    assert caught.value.usd == usd


def test_an_error_text_never_holds_the_token(tmp_path, monkeypatch):
    with made_up(tmp_path, monkeypatch, RECORD, boom=f"refused {TOKEN}") as call, \
            pytest.raises(live.CallError) as caught:
        call("m", "question")
    assert TOKEN not in str(caught.value) and "refused" in str(caught.value)
