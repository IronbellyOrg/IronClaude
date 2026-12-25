"""T03.05 -- OpenAICompatTransport (Phase-1 reference) test suite.

Covers R-064 (COMP-032) + R-068 (FR-022) + R-081 (AC-005) + R-085 (AC-017):

* Happy-path 200 parse populates ``status='success'`` with
  ``http_code=200`` / ``attempts=1`` / ``elapsed_ms>=0`` and stashes
  the extracted content on ``WorkerResult.body``.
* 4xx returns ``status='proxy_error'`` with the upstream status code
  surfaced on ``http_code``.
* 5xx returns ``status='proxy_error'`` with the upstream status code.
  (FR-017 5xx-retry-once is enforced by T03.09 ``retry_policy``
  wrapping this transport; this layer records the single-attempt
  outcome.)
* 200 with unparseable body returns ``status='parse_error'`` and
  retains the raw body on ``WorkerResult.body`` for §7.4 salvage.
* ``httpx.TimeoutException`` is converted to ``status='timeout'``
  with ``http_code=None`` and a non-negative elapsed_ms.
* :func:`read_env` happy path returns a dense ``TransportConfig``
  with models ordered by slot index.
* :func:`read_env` raises :class:`TransportEnvError` listing the
  missing variable names when the contract is incomplete.

An env-gated live lane skips when ``T2ProxyUrl`` / ``T2ProxyKey`` /
``T2Model01`` are absent (CI default). When the env is populated, the
test performs a single happy-path round-trip against the configured
proxy and asserts ``http_code==200`` plus non-empty body.
"""

from __future__ import annotations

import json
import os

import httpx
import pytest

from superclaude.cli.swarm.commands import (
    ModelPoolTooSmallError,
    _resolve_run_transport_factory,
)
from superclaude.cli.swarm.models import WorkerResult
from superclaude.cli.swarm.transports import Transport
from superclaude.cli.swarm.transports.openai_compat import (
    OpenAICompatTransport,
    TransportConfig,
    TransportEnvError,
    read_env,
    read_env_for_pool,
)

# ---------------------------------------------------------------------------
# Fixtures & helpers.
# ---------------------------------------------------------------------------


_BASE_URL = "https://proxy.example.test/v1"
_API_KEY = "test-key-xyz"
_MODEL = "test-model-01"


def _success_body(text: str = "hello world") -> bytes:
    return json.dumps(
        {
            "id": "chatcmpl-1",
            "object": "chat.completion",
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": text},
                    "finish_reason": "stop",
                }
            ],
        }
    ).encode("utf-8")


def _make_transport(handler) -> OpenAICompatTransport:
    """Construct a transport backed by a MockTransport-driven client."""
    client = httpx.Client(transport=httpx.MockTransport(handler))
    return OpenAICompatTransport(
        base_url=_BASE_URL,
        api_key=_API_KEY,
        model=_MODEL,
        client=client,
    )


# ---------------------------------------------------------------------------
# Module surface.
# ---------------------------------------------------------------------------


def test_openai_compat_uses_httpx() -> None:
    """AC-005 -- httpx is the underlying HTTP library."""
    import importlib

    module = importlib.import_module("superclaude.cli.swarm.transports.openai_compat")
    source = __import__("inspect").getsource(module)
    assert "import httpx" in source, "openai_compat.py must import httpx (AC-005)."


def test_openai_compat_satisfies_transport_protocol() -> None:
    """COMP-032 -- structural conformance with the Transport Protocol."""

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=_success_body())

    with _make_transport(handler) as transport:
        assert isinstance(transport, Transport)


# ---------------------------------------------------------------------------
# Outcome matrix (FR-017 / NFR-010 -- 4 status branches).
# ---------------------------------------------------------------------------


def test_send_happy_path_populates_success() -> None:
    captured: dict[str, httpx.Request] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["request"] = request
        return httpx.Response(200, content=_success_body("hello"))

    with _make_transport(handler) as transport:
        result = transport.send("user prompt", timeout=180)

    assert isinstance(result, WorkerResult)
    assert result.status == "success"
    assert result.http_code == 200
    assert result.attempts == 1
    assert result.elapsed_ms >= 0
    assert result.model_id == _MODEL
    assert result.model_label == _MODEL
    assert result.bytes == len(b"hello")
    # body is stashed on the result so dispatch can materialise raw_path
    assert getattr(result, "body", "") == "hello"

    # Request shape -- POST to base + /chat/completions with bearer auth
    req = captured["request"]
    assert req.method == "POST"
    assert str(req.url) == f"{_BASE_URL}/chat/completions"
    assert req.headers["Authorization"] == f"Bearer {_API_KEY}"
    body = json.loads(req.content)
    assert body["model"] == _MODEL
    assert body["messages"] == [{"role": "user", "content": "user prompt"}]
    # Non-Kimi models forward the configured temperature (constructor default 0.2).
    assert body["temperature"] == 0.2


def test_send_non_kimi_model_includes_temperature() -> None:
    """A non-Kimi model's request payload MUST carry the configured temperature.

    Guards the temperature-forwarding fix in commands.py: a future refactor that
    drops the field would silently regress to the transport's no-temperature
    path for models that DO accept it. Uses a NON-default temperature (0.7) so a
    regression to the constructor default (0.2) also fails this test.
    """
    captured: dict[str, httpx.Request] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        captured["request"] = request
        return httpx.Response(200, content=_success_body("ok"))

    # Context-manager the injected client: OpenAICompatTransport does not close
    # clients it did not create (openai_compat.py:302-304), so the test owns the
    # close to avoid a resource leak (PR-219 review r3533289716).
    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        with OpenAICompatTransport(
            base_url=_BASE_URL,
            api_key=_API_KEY,
            model="qwen-latest",
            temperature=0.7,
            client=client,
        ) as transport:
            transport.send("prompt", timeout=180)

    body = json.loads(captured["request"].content)
    assert body["model"] == "qwen-latest"
    assert "temperature" in body, "non-Kimi models must carry temperature"
    assert body["temperature"] == 0.7


def test_send_kimi_model_omits_temperature() -> None:
    """A Kimi model's request payload MUST OMIT temperature entirely.

    Kimi reasoning models 400 on any temperature != 1 ("only 1 is allowed") and
    emit EMPTY output if forced to 1 (reasoning burns the budget). Only full
    omission yields real content. This test pins the _omits_temperature contract
    so a future refactor cannot reintroduce the 400/empty-output regression
    (Augment review PR-219 finding: request-shape for Kimi was untested).
    """
    for kimi_model in ("kimi-k2.7-code", "kimi", "kimi-k2-thinking", "kimi-k2.6"):
        captured: dict[str, httpx.Request] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            captured["request"] = request
            return httpx.Response(200, content=_success_body("ok"))

        with httpx.Client(transport=httpx.MockTransport(handler)) as client:
            with OpenAICompatTransport(
                base_url=_BASE_URL, api_key=_API_KEY, model=kimi_model, client=client
            ) as transport:
                transport.send("prompt", timeout=180)

        body = json.loads(captured["request"].content)
        assert body["model"] == kimi_model
        assert "temperature" not in body, (
            f"{kimi_model} must NOT carry temperature (400s / empties output)"
        )


def test_send_4xx_maps_to_proxy_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, content=b'{"error":"unauthorized"}')

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=30)

    assert result.status == "proxy_error"
    assert result.http_code == 401
    assert result.attempts == 1
    # 4xx body preserved verbatim for salvage / diagnostics
    assert getattr(result, "body", "") == '{"error":"unauthorized"}'


def test_send_5xx_maps_to_proxy_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(503, content=b"upstream down")

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=30)

    assert result.status == "proxy_error"
    assert result.http_code == 503
    # FR-017 retry policy is T03.09's surface; this layer records a
    # single attempt.
    assert result.attempts == 1


def test_send_200_unparseable_body_maps_to_parse_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=b"not json {")

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=30)

    assert result.status == "parse_error"
    assert result.http_code == 200
    # Raw body preserved so §7.4 salvage (M4) can act on it.
    assert getattr(result, "body", "") == "not json {"


def test_send_200_missing_choices_maps_to_parse_error() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=b'{"id":"x","choices":[]}')

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=30)

    assert result.status == "parse_error"
    assert result.http_code == 200


def test_send_200_empty_content_maps_to_parse_error() -> None:
    body = json.dumps(
        {"choices": [{"message": {"role": "assistant", "content": ""}}]}
    ).encode("utf-8")

    def handler(_request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=body)

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=30)

    assert result.status == "parse_error"


def test_send_timeout_maps_to_timeout_status() -> None:
    def handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("simulated read timeout")

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=5)

    assert result.status == "timeout"
    assert result.http_code is None
    assert result.attempts == 1
    assert result.elapsed_ms >= 0


def test_send_request_error_maps_to_proxy_error_preserving_model_identity() -> None:
    """F-P3-5: a non-timeout ``httpx.RequestError`` does not escape ``send``.

    Connection / DNS / read errors (``httpx.ConnectError`` here, a
    ``RequestError`` subclass that is NOT a ``TimeoutException``) must be
    converted to a ``proxy_error`` WorkerResult built through
    ``_build_result`` so the failed slot keeps this transport's ``model_id`` /
    ``model_label``. If the error escaped, the dispatch ``except Exception``
    fallback would build a bare ``proxy_error`` with no model identity.
    """

    def handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("simulated connection refused")

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=5)

    assert result.status == "proxy_error"
    assert result.http_code is None
    assert result.attempts == 1
    assert result.elapsed_ms >= 0
    # Model identity preserved through the error path (the F-P3-5 fix).
    assert result.model_id == _MODEL
    assert result.model_label == _MODEL


# ---------------------------------------------------------------------------
# Constructor guards.
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "base_url,api_key,model",
    [
        ("", _API_KEY, _MODEL),
        (_BASE_URL, "", _MODEL),
        (_BASE_URL, _API_KEY, ""),
    ],
)
def test_constructor_rejects_empty_fields(
    base_url: str, api_key: str, model: str
) -> None:
    with pytest.raises(ValueError):
        OpenAICompatTransport(base_url=base_url, api_key=api_key, model=model)


def test_endpoint_strips_trailing_slash() -> None:
    def handler(_r: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=_success_body())

    client = httpx.Client(transport=httpx.MockTransport(handler))
    transport = OpenAICompatTransport(
        base_url=_BASE_URL + "/",
        api_key=_API_KEY,
        model=_MODEL,
        client=client,
    )
    try:
        assert transport.endpoint == f"{_BASE_URL}/chat/completions"
    finally:
        client.close()


# ---------------------------------------------------------------------------
# read_env -- T2 env contract (AC-017).
# ---------------------------------------------------------------------------


def test_read_env_happy_path() -> None:
    env = {
        "T2ProxyUrl": "https://proxy.example/v1",
        "T2ProxyKey": "k",
        "T2Model01": "m-alpha",
        "T2Model02": "m-beta",
        "T2Model03": "",  # empty slot skipped
        "T2Model04": "m-delta",
    }
    config = read_env(env)
    assert isinstance(config, TransportConfig)
    assert config.base_url == "https://proxy.example/v1"
    assert config.api_key == "k"
    # Empty slot 3 is skipped; order preserved by slot index.
    assert config.models == ("m-alpha", "m-beta", "m-delta")


def test_read_env_strips_whitespace() -> None:
    env = {
        "T2ProxyUrl": "  https://proxy.example/v1  ",
        "T2ProxyKey": "  k  ",
        "T2Model01": "  m  ",
    }
    config = read_env(env)
    assert config.base_url == "https://proxy.example/v1"
    assert config.api_key == "k"
    assert config.models == ("m",)


def test_read_env_missing_url_raises() -> None:
    env = {"T2ProxyKey": "k", "T2Model01": "m"}
    with pytest.raises(TransportEnvError) as exc:
        read_env(env)
    assert "T2ProxyUrl" in exc.value.missing


def test_read_env_missing_key_raises() -> None:
    env = {"T2ProxyUrl": "u", "T2Model01": "m"}
    with pytest.raises(TransportEnvError) as exc:
        read_env(env)
    assert "T2ProxyKey" in exc.value.missing


def test_read_env_missing_all_models_raises() -> None:
    env = {"T2ProxyUrl": "u", "T2ProxyKey": "k"}
    with pytest.raises(TransportEnvError) as exc:
        read_env(env)
    # The model-slot entry uses the prefix+range format documented on
    # the SwarmConfig contract.
    assert any("T2Model0" in name for name in exc.value.missing)


def test_read_env_missing_all_three_raises() -> None:
    with pytest.raises(TransportEnvError) as exc:
        read_env({})
    assert "T2ProxyUrl" in exc.value.missing
    assert "T2ProxyKey" in exc.value.missing


# ---------------------------------------------------------------------------
# read_env_for_pool -- generalized pool reader (F3). read_env is now a thin
# T2-bound wrapper over this; the T2 body above remains the regression harness.
# ---------------------------------------------------------------------------


def test_read_env_for_pool_reads_t1_pool() -> None:
    env = {
        "T1ProxyUrl": "http://p",
        "T1ProxyKey": "k",
        "T1Model01": "m-a",
        "T1Model02": "m-b",
    }
    config = read_env_for_pool(
        model_prefix="T1Model0",
        max_slots=9,
        proxy_url_env="T1ProxyUrl",
        proxy_key_env="T1ProxyKey",
        env=env,
    )
    assert isinstance(config, TransportConfig)
    assert config.base_url == "http://p"
    assert config.api_key == "k"
    assert config.models == ("m-a", "m-b")


def test_read_env_for_pool_skips_empty_and_strips() -> None:
    env = {
        "T1ProxyUrl": "  http://p  ",
        "T1ProxyKey": "  k  ",
        "T1Model01": "  m-a  ",
        "T1Model02": "",  # empty -> skip
        "T1Model03": "m-c",
    }
    config = read_env_for_pool(
        model_prefix="T1Model0",
        max_slots=9,
        proxy_url_env="T1ProxyUrl",
        proxy_key_env="T1ProxyKey",
        env=env,
    )
    assert config.base_url == "http://p"
    assert config.api_key == "k"
    assert config.models == ("m-a", "m-c")


def test_read_env_for_pool_missing_t1_vars_raise_with_t1_names() -> None:
    with pytest.raises(TransportEnvError) as exc:
        read_env_for_pool(
            model_prefix="T1Model0",
            max_slots=9,
            proxy_url_env="T1ProxyUrl",
            proxy_key_env="T1ProxyKey",
            env={},
        )
    assert "T1ProxyUrl" in exc.value.missing
    assert "T1ProxyKey" in exc.value.missing
    assert any("T1Model0" in name for name in exc.value.missing)


def test_read_env_wrapper_delegates_to_pool_reader() -> None:
    """The thin read_env(env) wrapper produces the identical T2 TransportConfig."""
    env = {
        "T2ProxyUrl": "https://proxy.example/v1",
        "T2ProxyKey": "k",
        "T2Model01": "m-alpha",
        "T2Model02": "m-beta",
    }
    via_wrapper = read_env(env)
    via_pool = read_env_for_pool(
        model_prefix="T2Model0",
        max_slots=9,
        proxy_url_env="T2ProxyUrl",
        proxy_key_env="T2ProxyKey",
        env=env,
    )
    assert via_wrapper == via_pool


def test_read_env_wrapper_delegates_with_dense_skip_and_slot_count() -> None:
    """P4-ACT-M2 -- wrapper==pool also certifies dense-skip / slot-count parity.

    The 2-model happy path proves value equality but cannot detect a
    slot-count or dense-skip divergence on its own. This env has an empty
    interior slot (``T2Model03=""``) that must be skipped and a later slot
    (``T2Model04="m-d"``) that must still be collected, so ``read_env`` and
    ``read_env_for_pool`` agreeing here certifies identical slot enumeration,
    empty-skip, and resulting model-tuple length -- not merely the happy path.
    """
    env = {
        "T2ProxyUrl": "https://proxy.example/v1",
        "T2ProxyKey": "k",
        "T2Model01": "m-alpha",
        "T2Model02": "m-beta",
        "T2Model03": "",  # empty interior slot -> dense-skip
        "T2Model04": "m-d",  # later slot survives the skip
    }
    via_wrapper = read_env(env)
    via_pool = read_env_for_pool(
        model_prefix="T2Model0",
        max_slots=9,
        proxy_url_env="T2ProxyUrl",
        proxy_key_env="T2ProxyKey",
        env=env,
    )
    assert via_wrapper == via_pool
    # Slot-count / dense-skip is load-bearing here (not just value equality).
    assert via_wrapper.models == ("m-alpha", "m-beta", "m-d")
    assert len(via_wrapper.models) == 3


def test_read_env_for_pool_partial_absence_t1_missing_key() -> None:
    """P4-ACT-M1 -- partial-absence T1 read surfaces only the absent var.

    Symmetric with the T2 per-var missing tests: with ``T1ProxyUrl`` and
    ``T1Model01`` present but ``T1ProxyKey`` absent, the ``TransportEnvError``
    ``.missing`` tuple must name ``T1ProxyKey`` and must NOT name the present
    ``T1ProxyUrl`` -- proving the pool reader reports the specific gap, not an
    all-or-nothing failure.
    """
    env = {"T1ProxyUrl": "http://p", "T1Model01": "m-a"}
    with pytest.raises(TransportEnvError) as exc:
        read_env_for_pool(
            model_prefix="T1Model0",
            max_slots=9,
            proxy_url_env="T1ProxyUrl",
            proxy_key_env="T1ProxyKey",
            env=env,
        )
    assert "T1ProxyKey" in exc.value.missing
    assert "T1ProxyUrl" not in exc.value.missing


# ---------------------------------------------------------------------------
# _resolve_run_transport_factory -- parameterized T1 branch (P4-COMP-F1).
#
# The Step 4.3 parameterization added model_prefix / max_slots / proxy_url_env /
# proxy_key_env pass-through so the reflect T1 fallback resolver reads the
# ``T1Model0N`` / ``T1ProxyUrl`` / ``T1ProxyKey`` pool through the SAME builder
# (and the SAME ModelPoolTooSmallError / TransportEnvError guards) as T2 --
# without forking the builder. These tests exercise that non-default T1 path
# directly. Network-free: env dicts drive read_env_for_pool and the returned
# OpenAICompatTransport instances are constructed but never ``.send()``-called.
# ---------------------------------------------------------------------------


def test_resolve_factory_t1_branch_binds_per_slot_models() -> None:
    """P4-COMP-F1 -- the parameterized T1 pool drives per-slot model binding."""
    env = {
        "T1ProxyUrl": "http://p",
        "T1ProxyKey": "k",
        "T1Model01": "m-a",
        "T1Model02": "m-b",
    }
    factory = _resolve_run_transport_factory(
        "openai_compat",
        env=env,
        workers_requested=2,
        model_prefix="T1Model0",
        max_slots=9,
        proxy_url_env="T1ProxyUrl",
        proxy_key_env="T1ProxyKey",
    )
    # Slot i binds pool[i % len]; the T1 pool is [m-a, m-b]. Each factory(i) builds
    # a live OpenAICompatTransport owning an httpx.Client -- close every constructed
    # transport in finally so the client never leaks (ResourceWarning at GC).
    opened: list[OpenAICompatTransport] = []
    try:
        transport_0 = factory(0)
        opened.append(transport_0)
        assert transport_0.model == "m-a"
        transport_1 = factory(1)
        opened.append(transport_1)
        assert transport_1.model == "m-b"
    finally:
        for transport in opened:
            transport.close()


def test_resolve_factory_t1_pool_too_small_raises() -> None:
    """P4-COMP-F1 -- a T1 pool smaller than workers_requested fails loudly.

    No httpx-client cleanup is needed here: the ``ModelPoolTooSmallError`` D2 guard
    raises at factory-BUILD time (before ``_factory`` is returned and before any
    ``OpenAICompatTransport`` is constructed), so no transport / client is ever
    opened.
    """
    env = {
        "T1ProxyUrl": "http://p",
        "T1ProxyKey": "k",
        "T1Model01": "m-a",  # single-model pool
    }
    with pytest.raises(ModelPoolTooSmallError):
        _resolve_run_transport_factory(
            "openai_compat",
            env=env,
            workers_requested=2,
            model_prefix="T1Model0",
            max_slots=9,
            proxy_url_env="T1ProxyUrl",
            proxy_key_env="T1ProxyKey",
        )


# ---------------------------------------------------------------------------
# Env-gated live lane.
# ---------------------------------------------------------------------------


_LIVE_ENV_PRESENT = bool(
    os.environ.get("T2ProxyUrl")
    and os.environ.get("T2ProxyKey")
    and os.environ.get("T2Model01")
)


@pytest.mark.skipif(
    not _LIVE_ENV_PRESENT,
    reason="T2 proxy env vars not set; skipping live transport probe.",
)
def test_live_proxy_smoke() -> None:  # pragma: no cover -- env-gated
    """One round-trip against the live T2 proxy when env is populated.

    Verifies the transport reaches the proxy and produces a populated
    :class:`WorkerResult` (http_code stamped, elapsed_ms recorded). The
    proxy's deployment-specific routing (whether the base URL already
    includes a path prefix, whether the configured model is enabled,
    etc.) is out of scope for the transport-contract test -- a 404 or
    401 still proves the httpx/transport machinery works end-to-end.
    """
    config = read_env()
    transport = OpenAICompatTransport(
        base_url=config.base_url,
        api_key=config.api_key,
        model=config.models[0],
    )
    try:
        result = transport.send("Reply with the single word ok.", timeout=60)
    finally:
        transport.close()
    # Transport machinery is exercised end-to-end: a populated http_code
    # proves we reached the HTTP layer (vs. raising a connection error)
    # and elapsed_ms records the round-trip wall-clock.
    assert isinstance(result, WorkerResult)
    assert result.http_code is not None
    assert 100 <= result.http_code < 600
    assert result.elapsed_ms >= 0
    assert result.status in {"success", "parse_error", "proxy_error"}


# ---------------------------------------------------------------------------
# Issue 1812 -- the job's own proxy variable names reach the transport build,
# a value in a name field is refused, and a network error is saved by its
# class name. No request is sent in any of these tests.
# ---------------------------------------------------------------------------

_MY_ENV = {
    "MyUrl": "https://my.example.test/v1",
    "MyKey": "my-key-value",
    "T2Model01": "m-one",
    "T2Model02": "m-two",
    "T2Model03": "m-three",
}


def test_builder_reads_the_named_proxy_variables() -> None:
    """Passes before and after the change: the builder already takes names."""
    factory = _resolve_run_transport_factory(
        "openai_compat", env=_MY_ENV, proxy_url_env="MyUrl", proxy_key_env="MyKey"
    )
    transport = factory(0)
    assert transport._base_url == "https://my.example.test/v1"
    assert transport._api_key == "my-key-value"


def _names_job(tmp_path, change=None):
    """Write an ``openai_compat`` job file that names its own proxy variables."""
    from superclaude.cli.swarm.commands import _build_spec_from_lens

    target = tmp_path / "target.py"
    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
    spec = _build_spec_from_lens("bare-review")
    spec["job_id"] = "names-job"
    spec["target"]["path"] = str(target)
    spec["output"]["dir"] = str(tmp_path / "out")
    spec["transport"] = {
        "kind": "openai_compat",
        "base_url_env": "MyUrl",
        "api_key_env": "MyKey",
    }
    spec["workers"]["models"] = ["real-one", "real-two", "real-three"]
    if change is not None:
        change(spec)
    path = tmp_path / "spec.json"
    path.write_text(json.dumps(spec))
    return path, tmp_path / "out"


def _record_builder(monkeypatch) -> list[dict]:
    """Replace the transport builder; return the keyword arguments it gets.

    Also sets the two variables the names job names: the first checks refuse
    a proxy job whose own variable name is not set.
    """
    from superclaude.cli.swarm import commands as commands_mod

    for name, value in _MY_ENV.items():
        if name.startswith("My"):
            monkeypatch.setenv(name, value)

    calls: list[dict] = []

    class _Recorded:
        def __init__(self, index: int) -> None:
            self.index = index

        def send(self, prompt: str, timeout_sec: int) -> WorkerResult:
            del prompt, timeout_sec
            worker = WorkerResult(
                index=self.index, model_id=f"real-{self.index}", status="success"
            )
            worker.body = "## Verdict\nRecorded review.\n"  # type: ignore[attr-defined]
            return worker

    def builder(kind: str, **kwargs):
        calls.append(dict(kwargs, kind=kind))
        return _Recorded

    monkeypatch.setattr(commands_mod, "_resolve_run_transport_factory", builder)
    return calls


def _run(args: list[str]):
    from click.testing import CliRunner

    from superclaude.cli.swarm.commands import run_cmd

    result = CliRunner().invoke(run_cmd, args)
    if result.exception and not isinstance(result.exception, SystemExit):
        raise result.exception
    return result


def _proxy_names(call: dict) -> tuple:
    return call.get("proxy_url_env"), call.get("proxy_key_env")


def _run_then_resume(tmp_path, monkeypatch, *, old_record: bool) -> dict:
    """Run the names job, remove one worker's files, resume; return the
    keyword arguments the builder got on the resume."""
    from .test_resume_context import _drop_saved_settings

    calls = _record_builder(monkeypatch)
    path, output = _names_job(tmp_path)
    first = _run([str(path), "--output", str(output)])
    assert first.exit_code == 0, first.output
    removed = [p for p in output.iterdir() if "-01-" in p.name]
    assert removed
    for item in removed:
        item.unlink()
    if old_record:
        _drop_saved_settings(output)
    del calls[:]
    resumed = _run(["--resume", "names-job", "--output", str(output)])
    assert resumed.exit_code == 0, resumed.output
    assert len(calls) == 1, "the resume must build its transports"
    return calls[0]


def test_run_passes_the_job_proxy_variable_names_to_the_builder(
    tmp_path, monkeypatch
) -> None:
    calls = _record_builder(monkeypatch)
    path, output = _names_job(tmp_path)
    result = _run([str(path), "--output", str(output)])
    assert result.exit_code == 0, result.output
    assert _proxy_names(calls[0]) == ("MyUrl", "MyKey")


def test_run_refuses_a_job_variable_that_is_not_set_by_its_field(
    tmp_path, monkeypatch
) -> None:
    """The job's own name is not shown: it may be a key typed as a name."""
    for name in ("MyUrl", "T2ProxyUrl", "T2ProxyKey"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("MyKey", "my-key-value")
    path, output = _names_job(tmp_path)
    result = _run([str(path), "--output", str(output)])
    assert result.exit_code == 1, result.output
    assert "transport.base_url_env" in result.output
    assert "transport.api_key_env" not in result.output
    assert "MyUrl" not in result.output
    assert not (output / "manifest.json").exists()


@pytest.mark.parametrize("field", ["base_url_env", "api_key_env"])
def test_run_refuses_a_key_shaped_like_a_name(tmp_path, monkeypatch, field) -> None:
    """A key of letters and digits passes the shape check; no variable of
    that name is set, so the proxy job is refused with nothing written."""
    key = "skMARKER123value"
    monkeypatch.delenv(key, raising=False)
    for name, value in _MY_ENV.items():
        monkeypatch.setenv(name, value)

    def change(spec: dict) -> None:
        spec["transport"][field] = key

    path, output = _names_job(tmp_path, change)
    result = _run([str(path), "--output", str(output)])
    assert result.exit_code == 1, result.output
    assert key not in result.output
    assert f"transport.{field}" in result.output
    assert not output.exists() or not any(output.iterdir())


def test_resume_shows_the_field_of_a_saved_name_that_is_not_set(
    tmp_path, monkeypatch
) -> None:
    """A practice record keeps the text as given; resumed on the proxy, the
    missing-variable message names the fields, not the saved text."""
    from superclaude.cli.swarm import preflight as preflight_mod

    key = "skMARKER123value"
    for name in (key, "MyUrl", "T2ProxyUrl", "T2ProxyKey"):
        monkeypatch.delenv(name, raising=False)

    def change(spec: dict) -> None:
        spec["transport"]["kind"] = "stub"
        spec["transport"]["api_key_env"] = key

    path, output = _names_job(tmp_path, change)
    preflight_mod.run_preflight(json.loads(path.read_text()), output_dir=output)
    result = _run(
        [
            "--resume",
            "names-job",
            "--output",
            str(output),
            "--transport",
            "openai_compat",
        ]
    )
    assert result.exit_code != 0, result.output
    assert key not in result.output
    assert "MyUrl" not in result.output
    assert "transport.api_key_env" in result.output
    assert "transport.base_url_env" in result.output


def test_resume_passes_the_saved_proxy_variable_names_to_the_builder(
    tmp_path, monkeypatch
) -> None:
    call = _run_then_resume(tmp_path, monkeypatch, old_record=False)
    assert _proxy_names(call) == ("MyUrl", "MyKey")


def test_resume_of_an_old_record_reads_the_default_proxy_variables(
    tmp_path, monkeypatch
) -> None:
    """Passes before and after the change: an old record holds no names."""
    call = _run_then_resume(tmp_path, monkeypatch, old_record=True)
    assert _proxy_names(call) in {("T2ProxyUrl", "T2ProxyKey"), (None, None)}


def test_send_saves_a_network_error_by_its_class_name() -> None:
    """The text of such an error can hold the key or part of the address."""
    marker = "marker-inside-error-text"

    def handler(_request: httpx.Request) -> httpx.Response:
        raise httpx.LocalProtocolError(f"Illegal header value b'Bearer {marker}'")

    with _make_transport(handler) as transport:
        result = transport.send("p", timeout=5)

    assert result.status == "proxy_error"
    assert result.http_code is None
    assert result.model_id == _MODEL
    assert result.body == "LocalProtocolError"  # type: ignore[attr-defined]
    assert marker not in result.body  # type: ignore[attr-defined]


@pytest.mark.parametrize("field", ["base_url_env", "api_key_env"])
def test_run_refuses_a_proxy_variable_name_that_is_not_a_name(tmp_path, field) -> None:
    """A key typed into a name field is refused, not saved and not printed."""

    def change(spec: dict) -> None:
        spec["transport"]["kind"] = "stub"
        spec["transport"][field] = "sk-marker-value"

    path, output = _names_job(tmp_path, change)
    result = _run([str(path), "--output", str(output)])
    assert result.exit_code == 1, result.output
    assert "sk-marker-value" not in result.output
    assert f"transport.{field}" in result.output
    assert not (output / "manifest.json").exists()


# ---------------------------------------------------------------------------
# Issue 1812 -- model names given by the job form the pool (``pool_models``).
# The environment slots hold other names in every test.
# ---------------------------------------------------------------------------


def _read_pool(**kwargs) -> TransportConfig:
    return read_env_for_pool(
        model_prefix="T2Model0",
        max_slots=9,
        proxy_url_env="MyUrl",
        proxy_key_env="MyKey",
        env=_MY_ENV,
        **kwargs,
    )


def test_read_env_for_pool_uses_the_given_model_names_in_order() -> None:
    config = _read_pool(pool_models=["b-model", " a-model ", ""])
    assert config.models == ("b-model", "a-model")
    assert config.base_url == "https://my.example.test/v1"
    assert config.api_key == "my-key-value"


def test_read_env_for_pool_names_the_job_list_when_no_name_is_usable() -> None:
    with pytest.raises(TransportEnvError) as excinfo:
        _read_pool(pool_models=["glm-x"])
    assert excinfo.value.missing == ("workers.models",)
    assert "workers.models" in str(excinfo.value)


def test_read_env_for_pool_without_the_keyword_reads_the_slots() -> None:
    """Passes before and after the change."""
    assert _read_pool().models == ("m-one", "m-two", "m-three")
