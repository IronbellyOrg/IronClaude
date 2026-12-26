"""D2 guard: openai_compat per-slot factory must fail loudly when the env
model pool is smaller than the worker count (instead of silently wrapping via
``pool[i % len(pool)]`` and reusing models).

Reflect finding D2 (post-perworker-models audit): INV-005 validates
``workers.count`` against ``spec.workers.models`` (lens placeholders), NOT the
live ``T2Model0N`` env pool the factory actually binds. So a job can pass
preflight yet have fewer real models than workers. The guard lives in
``_resolve_run_transport_factory`` and raises :class:`ModelPoolTooSmallError`
eagerly (before any slot dispatches), surfaced at the CLI as EXIT_INVALID via
the existing "cannot construct transport" path.

These tests are env-injected and network-free: the guard raises before any
``OpenAICompatTransport`` is constructed, so no proxy call is made.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.swarm import swarm_group
from superclaude.cli.swarm.commands import (
    EXIT_INVALID,
    ModelPoolTooSmallError,
    _resolve_run_transport_factory,
)

# A complete T2 env contract with a 2-model pool (read_env reads from this dict).
_ENV_2 = {
    "T2ProxyUrl": "http://proxy.example/cli/v1",
    "T2ProxyKey": "sk-test",
    "T2Model01": "model-a",
    "T2Model02": "model-b",
}


def test_factory_raises_when_pool_smaller_than_workers():
    """pool=2, workers=3 -> ModelPoolTooSmallError naming both counts."""
    with pytest.raises(ModelPoolTooSmallError) as excinfo:
        _resolve_run_transport_factory("openai_compat", env=_ENV_2, workers_requested=3)
    err = excinfo.value
    assert err.pool_size == 2
    assert err.workers_requested == 3
    assert "2 model(s)" in str(err) and "3 worker(s)" in str(err)


def test_factory_ok_when_pool_equals_workers():
    """pool=2, workers=2 -> returns a usable per-slot factory (no raise)."""
    factory = _resolve_run_transport_factory(
        "openai_compat", env=_ENV_2, workers_requested=2
    )
    assert callable(factory)
    # Slots 0 and 1 bind distinct models (no wraparound at the boundary).
    assert factory(0)._model == "model-a"
    assert factory(1)._model == "model-b"


def test_factory_ok_when_pool_larger_than_workers():
    """pool=2, workers=1 -> fine (a subset of the pool is used)."""
    factory = _resolve_run_transport_factory(
        "openai_compat", env=_ENV_2, workers_requested=1
    )
    assert callable(factory)
    assert factory(0)._model == "model-a"


def test_factory_skips_check_when_workers_requested_none():
    """Backward-compat: workers_requested=None disables the guard entirely."""
    factory = _resolve_run_transport_factory("openai_compat", env=_ENV_2)
    assert callable(factory)  # no raise even though we don't know the count


def test_stub_factory_unaffected_by_guard():
    """The guard is openai_compat-only; stub never raises on pool size."""
    factory = _resolve_run_transport_factory("stub", models=["x"], workers_requested=99)
    assert callable(factory)


def test_factory_forwards_temperature_to_transport():
    """The factory MUST forward the JobSpec temperature into OpenAICompatTransport.

    Closes the PR-219 review gap (discussion_r3533289712): the transport-level
    tests only asserted the constructor DEFAULT (0.2), so a regression where
    ``_resolve_run_transport_factory`` stopped forwarding ``temperature`` would
    still pass. This test exercises the actual forwarding path (factory -> ctor)
    with a non-default value and asserts the transport received EXACTLY that
    value -- not the constructor default.

    Note: this asserts the transport's resolved ``_temperature``; the request-
    payload-level behavior (Kimi omits, non-Kimi sends) is covered in
    test_openai_compat.py.
    """
    factory = _resolve_run_transport_factory(
        "openai_compat", env=_ENV_2, workers_requested=2, temperature=0.7
    )
    transport = factory(0)
    assert transport._temperature == 0.7, (
        "factory must forward the non-default temperature into the transport, "
        "not fall back to the 0.2 constructor default"
    )


def test_factory_omits_temperature_falls_back_to_default():
    """temperature=None (the run path when the JobSpec omits it) MUST leave the
    transport on its constructor default -- i.e. forwarding is opt-in, not
    forced. Guards against a regression that unconditionally injects None."""
    factory = _resolve_run_transport_factory(
        "openai_compat", env=_ENV_2, workers_requested=2
    )
    transport = factory(0)
    assert transport._temperature == 0.2  # constructor default preserved


def test_run_cmd_pool_too_small_exits_invalid(tmp_path: Path, monkeypatch):
    """End-to-end wiring: a 3-worker lens with a 1-model env pool exits
    EXIT_INVALID with the guard message, before any dispatch/network."""
    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example/cli/v1")
    monkeypatch.setenv("T2ProxyKey", "sk-test")
    monkeypatch.setenv("T2Model01", "only-one-model")
    for i in range(2, 10):
        monkeypatch.delenv(f"T2Model0{i}", raising=False)

    target = tmp_path / "t.py"
    target.write_text(
        "def calculate_total(items, rate):\n"
        "    total = 0\n"
        "    for it in items:\n"
        "        total = total - it.price\n"
        "    return total + total * rate\n"
    )
    out = tmp_path / "out"
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            "--lens",
            "bare-review",  # 3 workers
            "--target",
            str(target),
            "--output",
            str(out),
            "--transport",
            "openai_compat",
        ],
    )
    assert result.exit_code == EXIT_INVALID, result.output
    assert "cannot construct 'openai_compat' transport" in result.output
    assert "model pool has 1 model(s) but the job requests 3 worker(s)" in result.output


# ---------------------------------------------------------------------------
# Issue 1812 -- real model names in the job form the pool. No request is sent:
# the model bound to each slot is read from the built transport. The
# environment slots hold two other names (``_ENV_2``) in every test.
# ---------------------------------------------------------------------------


def _bound_models(models, *, slots, workers_requested=None):
    factory = _resolve_run_transport_factory(
        "openai_compat",
        env=_ENV_2,
        models=models,
        workers_requested=workers_requested,
    )
    return [factory(index)._model for index in range(slots)]


def test_factory_binds_the_job_model_names_in_order():
    bound = _bound_models(["real-b", "real-a"], slots=2, workers_requested=2)
    assert bound == ["real-b", "real-a"]


def test_factory_drops_placeholder_and_skipped_names():
    """The pool is ``real-a`` only, so every slot wraps onto it."""
    bound = _bound_models(["lens-default-model-0", "real-a", "GLM-5"], slots=3)
    assert bound == ["real-a", "real-a", "real-a"]


def test_factory_refuses_fewer_job_names_than_workers():
    with pytest.raises(ModelPoolTooSmallError) as excinfo:
        _bound_models(["real-a"], slots=0, workers_requested=2)
    assert (excinfo.value.pool_size, excinfo.value.workers_requested) == (1, 2)


def test_factory_strips_a_name_before_the_placeholder_test():
    bound = _bound_models([" lens-default-model-0", "real-a"], slots=2)
    assert bound == ["real-a", "real-a"]


def test_factory_with_only_placeholder_names_binds_the_environment_models():
    """Passes before and after the change: every --lens run is of this kind."""
    bound = _bound_models(["lens-default-model-0", "lens-default-model-1"], slots=2)
    assert bound == ["model-a", "model-b"]


def test_factory_with_placeholder_and_blank_names_binds_the_environment_models():
    """Passes before and after the change."""
    bound = _bound_models(["lens-default-model-0", " "], slots=2)
    assert bound == ["model-a", "model-b"]


# ---------------------------------------------------------------------------
# Issue 1812 -- the first checks count only the usable names of an
# ``openai_compat`` job (real names without the skipped ones).
# ---------------------------------------------------------------------------

_MIXED_NAMES = ["real-a", "lens-default-model-1", "GLM-5", "real-b"]
_ONLY_SKIPPED_NAMES = ["GLM-5", "glm-6"]


def _proxy_job(tmp_path: Path, models: list) -> dict:
    """A three-worker ``openai_compat`` job with the given model names."""
    from superclaude.cli.swarm.commands import _build_spec_from_lens

    target = tmp_path / "target.py"
    target.write_text("# accepted target with sufficient non-whitespace content\n" * 5)
    spec = _build_spec_from_lens("bare-review")
    spec["job_id"] = "usable-names"
    spec["target"]["path"] = str(target)
    spec["output"]["dir"] = str(tmp_path / "out")
    spec["transport"]["kind"] = "openai_compat"
    spec["workers"]["count"] = 3
    spec["workers"]["models"] = list(models)
    return spec


def test_first_checks_reduce_the_workers_to_the_usable_names(tmp_path, caplog):
    from superclaude.cli.swarm.preflight import run_preflight

    out = tmp_path / "out"
    with caplog.at_level("WARNING"):
        result = run_preflight(_proxy_job(tmp_path, _MIXED_NAMES), output_dir=out)
    assert result.manifest.preflight.workers_requested == 2
    assert any("clamping workers.count to 2" in r.getMessage() for r in caplog.records)
    assert (out / "manifest.json").is_file()


def test_first_checks_refuse_a_list_with_no_usable_name(tmp_path):
    from superclaude.cli.swarm.preflight import PreflightError, run_preflight

    out = tmp_path / "out"
    with pytest.raises(PreflightError) as excinfo:
        run_preflight(_proxy_job(tmp_path, _ONLY_SKIPPED_NAMES), output_dir=out)
    assert "inv007.env_missing" in [f.rule for f in excinfo.value.failures]
    assert not (out / "manifest.json").exists()


def test_first_checks_keep_the_count_of_a_placeholder_list(tmp_path, caplog):
    """Passes before and after the change: the environment supplies the models."""
    from superclaude.cli.swarm.preflight import run_preflight

    names = [f"lens-default-model-{i}" for i in range(3)]
    with caplog.at_level("WARNING"):
        result = run_preflight(_proxy_job(tmp_path, names), output_dir=tmp_path / "out")
    assert result.manifest.preflight.workers_requested == 3
    assert not [r for r in caplog.records if "clamping" in r.getMessage()]


def _run_proxy_job(tmp_path, monkeypatch, models):
    """Run the job through the command; the send step is a recording stand-in."""
    import json

    from superclaude.cli.swarm.models import WorkerResult

    monkeypatch.setenv("T2ProxyUrl", "http://proxy.example/cli/v1")
    monkeypatch.setenv("T2ProxyKey", "sk-test")
    sent: list[int] = []

    def dispatch(preflight_result, *args, **kwargs):
        count = preflight_result.manifest.preflight.workers_requested
        sent.append(count)
        workers = []
        for index in range(count):
            worker = WorkerResult(index=index, model_id="real", status="success")
            worker.body = "## Verdict\nRecorded review.\n"
            workers.append(worker)
        return workers

    monkeypatch.setattr("superclaude.cli.swarm.dispatch.dispatch_wave1", dispatch)
    path = tmp_path / "spec.json"
    # The job file says ``stub``: the option alone selects the proxy path.
    spec = _proxy_job(tmp_path, models)
    spec["transport"]["kind"] = "stub"
    path.write_text(json.dumps(spec))
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            str(path),
            "--output",
            str(tmp_path / "out"),
            "--transport",
            "openai_compat",
        ],
    )
    return result, sent


def test_run_cmd_runs_the_reduced_number_of_workers(tmp_path, monkeypatch):
    result, sent = _run_proxy_job(tmp_path, monkeypatch, _MIXED_NAMES)
    assert result.exit_code == 0, result.output
    assert sent == [2]


def test_run_cmd_refuses_a_list_with_no_usable_name(tmp_path, monkeypatch):
    result, sent = _run_proxy_job(tmp_path, monkeypatch, _ONLY_SKIPPED_NAMES)
    assert result.exit_code == 1, result.output
    assert sent == []
    assert not (tmp_path / "out" / "manifest.json").exists()
