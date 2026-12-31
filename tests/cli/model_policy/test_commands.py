"""``superclaude model-policy decide`` end to end, offline. All data is synthetic."""

from __future__ import annotations

import functools
import json

import httpx
import pytest
from click.testing import CliRunner

from superclaude.cli.main import main

GATEWAY = "https://gateway.example.test"
PARENT = "https://github.com/IronbellyOrg/IronClaude/issues/1455"

TIERS = """
## 1. Tiers at a glance

| Tier | Role | Models in failover order (gateway id) | Intelligence | Price | Tier window | profile |
|---|---|---|---|---|---|---|
| **Tier 1a** | r | Opus (`ex-opus-5.5`), Sonnet (`ex-sonnet-5.5`) | 1 | 2 | 850K | none |

## 2. Full scoreboard

### 2a. Scoreboard, Intelligence Index v5.1

| Model | Provider | Status | Intelligence (v5.1) |
|---|---|---|---|
| Opus | p | **Tier 1a** | 55 |

## 4. Removed and excluded models

| Model | Decision | Why |
|---|---|---|
| Old (`ex-opus-4`) | Removed | replaced |
"""


def model_html(slug, intelligence):
    model = {
        "slug": slug,
        "effort": {"label": "max"},
        "intelligenceIndex": intelligence,
        "contextWindowTokens": 1000000,
        "price1mInputTokens": 2,
        "price1mOutputTokens": 10,
        "cacheHitPrice": 0.1,
    }
    data = json.dumps({"initialModels": [model]})
    text = "Artificial Analysis Intelligence Index v5.1 incorporates 9 evaluations"
    return f"<p>{text}</p><script>self.__next_f.push([1,{json.dumps(data)}])</script>"


SCORES = {"ex-opus-5-5": 55, "ex-sonnet-5-5": 50, "ex-opus-5-6": 65}


class Network:
    """One mock transport for the gateway and the public pages."""

    def __init__(self):
        self.asked: list[httpx.Request] = []
        self.pages: list[str] = []
        self.status: dict[str, int] = {}

    def __call__(self, request):
        if request.method == "POST":
            self.asked.append(request)
            model_id = json.loads(request.content)["model"]
            return httpx.Response(
                self.status.get(model_id, 200), json={"model": model_id}
            )
        slug = request.url.path.rsplit("/", 1)[-1]
        self.pages.append(slug)
        if slug not in SCORES:
            return httpx.Response(404)
        return httpx.Response(200, text=model_html(slug, SCORES[slug]))


@pytest.fixture
def network(monkeypatch):
    network = Network()
    client = functools.partial(httpx.Client, transport=httpx.MockTransport(network))
    monkeypatch.setattr(httpx, "Client", client)
    monkeypatch.setenv("MODEL_WATCH_GATEWAY_URL", GATEWAY)
    monkeypatch.setenv("MODEL_WATCH_API_KEY", "synthetic-key")
    return network


def run(tmp_path, ids, *extra, out="out.json", held=()):
    candidates = tmp_path / "candidates.json"
    candidates.write_text(
        json.dumps(
            {
                "schema": "gateway-model-candidates/1",
                "candidates": [
                    {"candidate_id": f"gateway-model:{i}", "upstream_id": i}
                    for i in ids
                ],
                "held": [{"upstream_id": i} for i in held],
            }
        )
    )
    tiers = tmp_path / "tiers.md"
    tiers.write_text(TIERS)
    args = ["model-policy", "decide", "--candidates", str(candidates)]
    args += ["--tiers-page", str(tiers), "--out", str(tmp_path / out), *extra]
    return CliRunner().invoke(main, args)


def output(tmp_path, name="out.json"):
    return json.loads((tmp_path / name).read_text())


def test_end_to_end_replacement_and_ignored_candidate(tmp_path, network):
    result = run(tmp_path, ["ex-opus-5.6", "ex-opus-4"], held=["ex-held-1"])
    assert result.exit_code == 0, result.output
    data = output(tmp_path)
    assert set(data) == {"schema", "parent", "results"}
    assert (data["schema"], data["parent"]) == ("model-decisions/1", PARENT)
    new, old = data["results"]
    assert [r["upstream_id"] for r in data["results"]] == ["ex-opus-5.6", "ex-opus-4"]
    assert (new["action"], new["reason"]) == ("replace", "higher_version")
    assert (old["action"], old["reason"]) == ("ignore", "not_eligible")
    keys = {
        "candidate_id",
        "upstream_id",
        "parent",
        "group",
        "action",
        "reason",
        "predecessor",
        "availability",
        "placements",
        "settings",
        "evidence",
        "open_questions",
    }
    assert set(new) == set(old) == keys
    assert set(new["availability"]) == {
        "requested_id",
        "served_id",
        "matches_candidate",
        "outcome",
        "at",
        "route",
        "settings",
        "attempt",
    }
    assert set(new["placements"][0]) == {
        "tier",
        "index",
        "before",
        "after",
        "tier_window",
        "slot_window",
    }
    assert new["placements"][0]["tier"] == "tier1a"
    assert set(new["settings"]) == {"source", "tier_window", "effort"}
    assert set(new["evidence"]) == {
        "edition",
        "predecessor_edition",
        "effort",
        "read",
        "source",
        "scores",
        "predecessor_scores",
        "price_per_million",
        "predecessor_price_per_million",
        "price_increase",
        "context_window_tokens",
        "predecessor_context_window_tokens",
    }
    assert [json.loads(r.content)["model"] for r in network.asked] == ["ex-opus-5.6"]
    assert sorted(network.pages) == sorted(SCORES)


def test_the_request_goes_to_the_monitor_gateway_and_pages_get_no_key(
    tmp_path, network
):
    assert run(tmp_path, ["ex-opus-5.6"]).exit_code == 0
    (request,) = network.asked
    assert str(request.url) == f"{GATEWAY}/v1/chat/completions"
    assert request.headers["authorization"] == "Bearer synthetic-key"
    assert "synthetic-key" not in (tmp_path / "out.json").read_text()


def test_a_second_run_reuses_answers_counts_retries_and_carries(tmp_path, network):
    network.status["ex-opus-5.7"] = 500
    assert run(tmp_path, ["ex-opus-5.6", "ex-opus-5.7", "ex-opus-4"]).exit_code == 0
    network.asked.clear()
    previous = ["--previous", str(tmp_path / "out.json")]
    result = run(tmp_path, ["ex-opus-5.7", "ex-opus-5.6"], *previous, out="two.json")
    assert result.exit_code == 0, result.output
    data = output(tmp_path, "two.json")
    retried, answered = data["results"]
    assert [json.loads(r.content)["model"] for r in network.asked] == ["ex-opus-5.7"]
    assert (retried["action"], retried["availability"]["attempt"]) == ("retry", 2)
    assert answered["action"] == "replace"  # decided again from the pages
    assert [r["upstream_id"] for r in data["carried"]] == ["ex-opus-4"]
    # A carried record survives a later run too.
    again = ["--previous", str(tmp_path / "two.json")]
    assert run(tmp_path, ["ex-opus-5.6"], *again, out="three.json").exit_code == 0
    carried = output(tmp_path, "three.json")["carried"]
    assert sorted(r["upstream_id"] for r in carried) == ["ex-opus-4", "ex-opus-5.7"]


@pytest.mark.parametrize(
    "environment",
    [
        {"MODEL_WATCH_GATEWAY_URL": None},
        {"MODEL_WATCH_API_KEY": None},
        {"MODEL_WATCH_GATEWAY_URL": "http://127.0.0.1:4000"},
        {
            "MODEL_WATCH_GATEWAY_URL": None,
            "MODEL_WATCH_API_KEY": None,
            "LITELLM_BASE_URL": GATEWAY,
            "LITELLM_API_KEY": "other-key",
        },
    ],
)
def test_a_missing_or_loopback_gateway_sends_and_writes_nothing(
    tmp_path, network, monkeypatch, environment
):
    for name, value in environment.items():
        if value is None:
            monkeypatch.delenv(name)
        else:
            monkeypatch.setenv(name, value)
    assert run(tmp_path, ["ex-opus-5.6"]).exit_code != 0
    assert network.asked == [] and network.pages == []
    assert not (tmp_path / "out.json").exists()


@pytest.mark.parametrize(
    "text",
    [
        "not json",
        json.dumps({"schema": "other/1", "candidates": []}),
        json.dumps({"schema": "gateway-model-candidates/1", "candidates": [{}]}),
    ],
)
def test_bad_input_writes_nothing(tmp_path, network, text):
    bad = tmp_path / "bad.json"
    bad.write_text(text)
    out = tmp_path / "out.json"
    args = ["model-policy", "decide", "--candidates", str(bad), "--out", str(out)]
    assert CliRunner().invoke(main, args).exit_code != 0
    assert network.asked == [] and not out.exists()


def test_a_bad_previous_file_writes_nothing(tmp_path, network):
    bad = tmp_path / "previous.json"
    bad.write_text(json.dumps({"schema": "model-decisions/1", "results": [{}]}))
    assert run(tmp_path, ["ex-opus-5.6"], "--previous", str(bad)).exit_code != 0
    assert network.asked == [] and not (tmp_path / "out.json").exists()
