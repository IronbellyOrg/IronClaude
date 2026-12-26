"""Checks of size-probe.py: uv run pytest <this file>. No model is called."""

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "size_probe", Path(__file__).with_name("size-probe.py")
)
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def _tried(**over):
    """A try as ``one_try`` records it when the account of the model is used up: the
    server answers with another model and a full, good-looking reply."""
    return {
        "status": "substituted",
        "error": False,
        "ran": True,
        "complete": False,
        "seconds": 15.0,
        "held_by_scanner": False,
        "api_retries": 0,
        "marker_found": True,
        "input_tokens": 320000,
        "said": "a full reply that mentions the context window and error 429",
    } | over


def test_another_models_reply_is_not_measured(monkeypatch):
    asked = []
    monkeypatch.setattr(probe, "one_try", lambda *a: asked.append(a) or _tried())
    tries = []

    said = probe.ask_model(None, None, "muse", "prompt", "m", 120, tries)

    assert (said, len(asked), len(tries)) == (probe.UNMEASURED, 1, 1)


def test_only_the_models_answered_by_another_are_asked_again():
    results = {
        "muse-a": {"outcome": probe.REFUSED, "tries": [_tried()] * 3},
        "muse-b": {"outcome": probe.REFUSED, "tries": [_tried()] * 3},
        "grok": {"outcome": probe.SLOW, "tries": [_tried(status="served")]},
        "luna": {"outcome": probe.USABLE, "tries": [_tried(status="served")]},
        # an error reply is judged by its text, not by the name it came under
        "too-big": {"outcome": probe.REFUSED, "tries": [_tried(error=True)]},
    }
    models = sorted(results)

    assert probe.to_ask(results, models) == ["muse-a", "muse-b"]
    assert results["muse-a"]["outcome"] == probe.UNMEASURED
    assert results["grok"]["outcome"] == probe.SLOW


def test_a_second_ask_is_one_call(monkeypatch):
    asked = []
    fault = _tried(status="unserved", error=True, said="429 rate limit")
    monkeypatch.setattr(probe, "one_try", lambda *a: asked.append(a) or fault)

    said = probe.ask_model(None, None, "muse", "prompt", "m", 120, [], calls=1)

    assert (said, len(asked)) == (probe.UNMEASURED, 1)
