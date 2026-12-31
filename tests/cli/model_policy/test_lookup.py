"""Both network reads of issue 1704, offline. All names and numbers are synthetic."""

from __future__ import annotations

import base64
import json
from urllib.parse import quote

import httpx
import pytest

from superclaude.cli.model_policy import lookup

SENTENCE = "Artificial Analysis Intelligence Index v5.1 incorporates 9 evaluations"


def model(slug, effort="max", **values):
    entry = {
        "slug": slug,
        "effort": {"label": effort},
        "intelligenceIndex": 60.5,
        "hleDiamond": 0.7591,
        "terminalBench40": None,
        "terminalBench41": 0.732,
        "contextWindowTokens": 1000000,
        "price1mInputTokens": 4,
        "price1mOutputTokens": 20,
        "cacheHitPrice": 0.2,
    }
    entry.update(values)
    return entry


def page(models, text=SENTENCE):
    """A page whose data is split over two script calls, as the real one is."""
    data = json.dumps({"x": 1, "initialModels": models})
    half = len(data) // 2
    chunks = "".join(
        f"<script>self.__next_f.push([1,{json.dumps(part)}])</script>"
        for part in (data[:half], data[half:])
    )
    return f"<html><p>{text}</p>{chunks}</html>"


def client(response, seen=None):
    def handle(request):
        if seen is not None:
            seen.append(request)
        if isinstance(response, Exception):
            raise response
        return response

    return httpx.Client(transport=httpx.MockTransport(handle))


def read(response, model_id="Example-1.5", seen=None):
    return lookup.fetch_model_page(client(response, seen), model_id, "2027-01-05")


def test_every_field_with_source_date_effort_and_edition():
    seen = []
    html = page(
        [
            model("example-1-5"),
            model("example-1-5-high", "high", intelligenceIndex=55.2),
            model("example-1-5-persistent", "persistent"),
            model("example-1-5-mini"),  # another model, not an effort variant
            model("other-1-5"),
        ]
    )
    result = read(httpx.Response(200, text=html), seen=seen)
    assert result.edition == "v5.1"
    assert result.read == "2027-01-05"
    assert result.source == "https://artificialanalysis.ai/models/example-1-5"
    assert str(seen[0].url) == result.source
    assert "authorization" not in seen[0].headers
    assert result.default.effort == "max"
    assert result.default.scores == {
        "intelligence_index": 61,
        "hle_diamond": 75.9,
        "terminal_bench_4_0": "n/a",
        "terminal_bench_4_1": 73.2,
    }
    assert result.default.price_per_million == {
        "input": 4,
        "cached_input": 0.2,
        "output": 20,
    }
    assert result.default.context_window_tokens == 1000000
    assert sorted(result.by_effort) == ["high", "max", "persistent"]
    assert result.by_effort["high"].scores["intelligence_index"] == 55


def test_unpublished_values_are_na_not_zero_and_not_a_failure():
    empty = dict.fromkeys(
        [
            "intelligenceIndex",
            "hleDiamond",
            "terminalBench41",
            "contextWindowTokens",
            "price1mInputTokens",
            "price1mOutputTokens",
            "cacheHitPrice",
        ]
    )
    html = page([model("example-1-5", **empty)])
    entry = read(httpx.Response(200, text=html)).default
    assert set(entry.scores.values()) == {"n/a"}
    assert set(entry.price_per_million.values()) == {"n/a"}
    assert entry.context_window_tokens == "n/a"


def test_page_without_intelligence_score_takes_the_newest_named_edition():
    html = page(
        [model("example-1-5", intelligenceIndex=None)],
        text="Intelligence Index v5.0.2 to Intelligence Index v5.1 changes",
    )
    result = read(httpx.Response(200, text=html))
    assert result.edition == "v5.1"
    assert result.default.scores["hle_diamond"] == 75.9


@pytest.mark.parametrize(
    "response",
    [
        httpx.ConnectError("down"),
        httpx.Response(404, text=""),
        httpx.Response(301, headers={"location": "https://elsewhere.invalid/"}),
        httpx.Response(200, text="<html>no data</html>"),
        httpx.Response(200, text=page([model("example-1-5")], text="no edition")),
        httpx.Response(200, text=page([model("another-model")])),
        httpx.Response(
            200, text=page([model("example-1-5", hleDiamond="seventy-five")])
        ),
        httpx.Response(
            200, text=page([model("example-1-5", contextWindowTokens=float("inf"))])
        ),
        httpx.Response(200, text=page([model("example-1-5", effort=["max"])])),
    ],
)
def test_failures_are_lookup_failures(response):
    with pytest.raises(lookup.LookupFailed):
        read(response)


def test_an_id_that_is_not_a_page_address_is_refused_without_a_request():
    seen = []
    with pytest.raises(lookup.LookupFailed):
        read(httpx.Response(200), model_id="../secrets", seen=seen)
    assert seen == []


GATEWAY = "https://gateway.invalid/base/"
KEY = "synthetic-key-value"
KNOWN = ("example-1.4",)


def ask(response, previous=None, gateway=GATEWAY, seen=None):
    return lookup.probe(
        client(response, seen),
        gateway,
        KEY,
        "example-1.5",
        previous,
        "2027-01-05T00:00:00Z",
        KNOWN,
    )


def reply(served):
    return httpx.Response(200, json={"model": served})


def expected(outcome, served, attempt=1):
    return {
        "requested_id": "example-1.5",
        "served_id": served,
        "matches_candidate": outcome == "answered",
        "outcome": outcome,
        "at": "2027-01-05T00:00:00Z",
        "route": "gateway-direct",
        "settings": {"max_tokens": 16},
        "attempt": attempt,
    }


@pytest.mark.parametrize(
    ("response", "outcome", "served"),
    [
        (reply("example-1.5"), "answered", "example-1.5"),
        (reply("example-1.4"), "substituted", "example-1.4"),
        (reply("example-9"), "substituted", None),
        (reply("Example-1.5"), "substituted", None),
        (reply("Example-1.4"), "substituted", None),
        (reply(KEY), "substituted", None),
        (reply("gateway.invalid:4000"), "substituted", None),
        (reply(""), "no_served_id", None),
        (reply(7), "no_served_id", None),
        (httpx.Response(200, json={}), "no_served_id", None),
        (httpx.Response(200, text="not json"), "no_served_id", None),
        (httpx.Response(401), "refused", None),
        (httpx.Response(302, headers={"location": GATEWAY}), "refused", None),
        (httpx.Response(429), "too_many_requests", None),
        (httpx.Response(503), "server_error", None),
        (httpx.ReadTimeout("slow"), "timeout", None),
        (httpx.ConnectError("down"), "connection_error", None),
    ],
)
def test_each_outcome(response, outcome, served):
    seen = []
    assert ask(response, seen=seen) == expected(outcome, served)
    assert len(seen) == 1


@pytest.mark.parametrize(
    "text",
    [
        "gateway.invalid",
        "gateway.invalid.",
        "gateway%2Einvalid",
        base64.b64encode(KEY.encode()).decode(),
        quote(KEY, safe=""),
        KEY.upper(),
    ],
)
def test_echoed_or_unknown_text_is_never_recorded(text):
    gateway = "https://gateway.invalid./base/"
    assert ask(reply(text), gateway=gateway) == expected("substituted", None)


def test_the_request_is_tiny_and_goes_to_the_given_gateway():
    seen = []
    ask(reply("example-1.5"), seen=seen)
    assert str(seen[0].url) == "https://gateway.invalid/base/v1/chat/completions"
    assert seen[0].headers["authorization"] == f"Bearer {KEY}"
    body = json.loads(seen[0].content)
    assert body["model"] == "example-1.5" and body["max_tokens"] == 16
    assert len(body["messages"]) == 1


def test_final_results_are_reused_without_a_request():
    seen = []
    for response in (reply("example-1.5"), httpx.Response(401), reply("example-1.4")):
        earlier = ask(response)
        assert ask(reply("example-1.5"), previous=earlier, seen=seen) == earlier
    assert seen == []


def test_a_reused_result_is_rebuilt_from_trusted_values_only():
    seen = []
    address = "https://gateway.invalid/base"
    stored = {**expected("answered", "example-1.4"), "route": address, "x": address}
    assert ask(reply("x"), stored, seen=seen) == expected("substituted", "example-1.4")
    for outcome, served, becomes in (
        ("answered", address, "substituted"),
        ("answered", None, "no_served_id"),
        ("substituted", address, "substituted"),
        ("substituted", "example-1.5", "substituted"),
        ("refused", address, "refused"),
    ):
        stale = {**expected(outcome, served), "settings": address}
        assert ask(reply("x"), stale, seen=seen) == expected(becomes, None)
    assert seen == []


@pytest.mark.parametrize(
    "damage",
    [
        {"outcome": "https://gateway.invalid"},
        {"at": "https://gateway.invalid"},
        {"at": None},
        {"attempt": "1"},
        {"attempt": 9},
    ],
)
def test_a_malformed_earlier_result_sends_nothing(damage):
    seen = []
    stored = {**expected("answered", "example-1.5"), **damage}
    with pytest.raises(ValueError, match="malformed"):
        ask(reply("example-1.5"), stored, seen=seen)
    assert seen == []


def test_a_passing_failure_is_retried_until_attempt_three():
    seen, earlier = [], None
    for _ in range(5):
        earlier = ask(httpx.Response(503), previous=earlier, seen=seen)
    assert earlier["attempt"] == 3 and len(seen) == 3


@pytest.mark.parametrize(
    "gateway",
    [
        "http://localhost:4000",
        "http://api.localhost",
        "http://127.0.0.1:4000",
        "http://127.1",
        "http://2130706433",
        "http://[::1]:4000",
        "http://[::ffff:127.0.0.1]",
        "http://0.0.0.0",
        "gateway.invalid",
        "",
    ],
)
def test_loopback_or_bad_gateway_is_refused_without_a_request(gateway):
    seen = []
    with pytest.raises(ValueError):
        ask(reply("example-1.5"), gateway=gateway, seen=seen)
    assert seen == []


@pytest.mark.parametrize(
    ("model_id", "slug"),
    [
        ("muse-wonder-1.0", "muse-wonder"),
        ("muse-wonder-full-1.0", "muse-wonder-full"),
        ("example-wonder-1.0", "example-wonder-1-0"),  # no entry, no stripping
    ],
)
def test_a_proven_page_address_wins_over_the_derived_one(model_id, slug):
    assert lookup.page_slug(model_id) == slug


def test_the_address_file_has_one_entry_per_model_name():
    assert all(set(e) == {"name", "model_id", "slug"} for e in lookup.ADDRESSES)
    for key in ("name", "slug"):
        values = [e[key] for e in lookup.ADDRESSES]
        assert len(values) == len(set(values))
