"""T03.01 / FR-001 -- ``superclaude swarm run`` subcommand wiring.

Covers roadmap row R-060 (COMP-002). Pins the operator-visible
contract of ``cli/swarm/commands.py::run_cmd``:

1. Registered with ``swarm_group`` under the ``run`` name (replaces
   the T01.08 placeholder).
2. ``--help`` advertises the three input modes (spec-file argument,
   ``--stdin``, ``--lens``) plus the ``--target`` / ``--output`` /
   ``--transport`` overrides and the ``--auto-inject-guard`` flag.
3. Mutually-exclusive enforcement: more than one of (SPEC_PATH /
   ``--stdin`` / ``--lens``) -> :data:`EXIT_USAGE`.
4. Zero input modes -> :data:`EXIT_USAGE`.
5. Spec-file mode: a clean minimal JobSpec drives Wave 0 (preflight)
   succeed and Wave 1 (dispatch) is invoked end-to-end against the
   T03.01 reference dispatcher; the success line on stdout names the
   mode and worker count.
6. Preflight failure: structured rule diagnostics on stderr, exit
   :data:`EXIT_INVALID`. The INV-007 env-missing contract path is
   surfaced on stderr when written.
7. Dispatch wiring: :func:`dispatch_wave1` is invoked with the
   :class:`PreflightResult` returned from Wave 0 -- verified via a
   monkeypatched sentinel so the test does not depend on the M3
   concrete transports landing.

The fixture spec is the same minimal valid spec used by
``test_validate_cmd.py``; duplicated here so the CLI test does not
depend on schema-test internals.
"""

from __future__ import annotations

import json
import shlex
from pathlib import Path
from typing import Any

import pytest
import yaml
from click.testing import CliRunner

from superclaude.cli.swarm import swarm_group
from superclaude.cli.swarm.commands import (
    EXIT_INVALID,
    EXIT_OK,
    EXIT_USAGE,
    _build_spec_from_lens,
    run_cmd,
)
from superclaude.cli.swarm.lenses import LENSES
from superclaude.cli.swarm.schema import (
    CANONICAL_INJECTION_GUARD_SENTENCE,
    CURRENT_SPEC_VERSION,
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def _minimal_valid_spec() -> dict[str, Any]:
    """Return a freshly-allocated minimal valid JobSpec dict.

    Mirrors ``tests/swarm/test_validate_cmd.py::_minimal_valid_spec``
    so the CLI test is decoupled from the schema-test fixtures.
    """
    return {
        "spec_version": CURRENT_SPEC_VERSION,
        "job_id": "job-run-cmd",
        "created": "2026-06-01T00:00:00Z",
        "caller": {
            "skill": "sc-bare-review",
            "skill_version": "1.0.0",
            "invocation_label": "run-cmd-test",
            "kind": "claude",
        },
        "lens": "bare-review",
        "custom_prompt_dir": None,
        "workers": {
            "count": 3,
            "models": ["gpt-5-codex", "claude-haiku-4.5", "gemini-1.5-pro"],
            "timeout_sec": 180,
            "temperature": 0.2,
            "retry": {
                "on_5xx": True,
                "on_5xx_backoff_sec": 2,
                "on_4xx": False,
                "on_timeout": False,
            },
        },
        "transport": {
            "kind": "openai_compat",
            "base_url_env": "T2ProxyUrl",
            "api_key_env": "T2ProxyKey",
        },
        "prompt": {
            "system": (
                "You are a code reviewer. " + CANONICAL_INJECTION_GUARD_SENTENCE
            ),
            "user_template": "Review: {{target}}",
            "variables": {},
        },
        "target": {
            "kind": "file",
            "path": "/abs/path/to/target.py",
            "truncation": {"line_cap": 4000, "byte_floor": 50},
            "delimiters": {"open": "<<<TARGET>>>", "close": "<<<END TARGET>>>"},
            "injection_guard": {
                "enabled": True,
                "required_substring": CANONICAL_INJECTION_GUARD_SENTENCE,
            },
        },
        "normalization": {
            "recipe": "bare-review-v1",
            "template_path": "/abs/path/to/template.j2",
            "schema_version": "1.0",
            "recipe_args": {},
            "on_parse_error": {"salvage": True, "retain_raw": True},
        },
        "output": {
            "dir": "/abs/path/to/output",
            "filename_template": "{lens}-{index:02d}-{model_slug}.md",
            "lens_name": "bare-review",
            "atomic_write": True,
            "emit_meta_sidecar": True,
        },
        "amalgamation_mode": "normalize+merge",
        "status_policy": {
            "floor": 2,
            "success_first": True,
            "partial_threshold": 2,
        },
        "recommended_next_command_template": "sc:reflect on {job_id}",
        "recommended_next_command_substitutions": {"job_id": "job-run-cmd"},
        "runtime": {
            "mode": "inline",
            "log_level": "info",
            "on_completion": {
                "write_done_sentinel": True,
                "print_contract_to_stdout": True,
            },
        },
    }


def _write_spec(tmp_path: Path, spec: Any, name: str = "spec.json") -> Path:
    """Serialize ``spec`` to ``tmp_path/<name>`` and return the path."""
    path = tmp_path / name
    path.write_text(json.dumps(spec), encoding="utf-8")
    return path


def _runnable_spec(tmp_path: Path) -> dict[str, Any]:
    """Minimal spec with target/output paths resolvable under ``tmp_path``.

    Preflight loads ``target.path`` via the default file reader, so the
    spec-file integration test needs a real on-disk target. The byte
    floor (default 50) requires a non-trivial payload; the body is a
    fixed string so the test is deterministic.
    """
    spec = _minimal_valid_spec()
    target = tmp_path / "target.py"
    target.write_text(
        "# T03.01 swarm-run smoke target\n"
        + "def hello() -> str:\n    return 'hello world from a target'\n"
        + "# padding to clear the IMM-4 byte-floor guard\n" * 4,
        encoding="utf-8",
    )
    spec["target"]["path"] = str(target)
    spec["output"]["dir"] = str(tmp_path / "out")
    # F-P3-1 -- the run-dispatch wiring path uses the deterministic,
    # network-free ``stub`` transport so the concrete-transport resolver
    # (which replaced the historical ``transport=None`` no-op) constructs
    # without requiring the live T2 proxy env contract. The openai_compat
    # transport surface is covered directly in ``test_openai_compat.py``.
    spec["transport"]["kind"] = "stub"
    return spec


def _successful_workers(preflight_result: Any) -> list[Any]:
    """One successful worker per requested worker, for a fake dispatch.

    Issue 1765, part 05: a run exits 0 only when its status is ``success``,
    so a fake dispatch that returned no workers would now end the run as
    ``failed``.
    """
    from superclaude.cli.swarm.models import WorkerResult

    workers = []
    for index in range(preflight_result.manifest.preflight.workers_requested):
        worker = WorkerResult(index=index, model_id=f"model-{index}", status="success")
        worker.body = "## Verdict\nNo findings.\n"
        workers.append(worker)
    return workers


# ---------------------------------------------------------------------------
# Registration -- run_cmd resolves on swarm_group
# ---------------------------------------------------------------------------


def test_run_cmd_registered_on_swarm_group() -> None:
    """AC: ``run_cmd`` is registered under the ``run`` name (T03.01)."""
    assert "run" in swarm_group.commands, (
        "run subcommand missing from swarm_group; "
        f"registered: {sorted(swarm_group.commands)}"
    )
    assert swarm_group.commands["run"] is run_cmd, (
        "swarm run must resolve to commands.run_cmd, not the T01.08 placeholder"
    )


def test_run_cmd_help_lists_all_input_modes() -> None:
    """AC: ``--help`` advertises every input mode + override option."""
    runner = CliRunner()
    result = runner.invoke(run_cmd, ["--help"])
    assert result.exit_code == 0, result.output
    for token in (
        "SPEC_PATH",
        "--stdin",
        "--lens",
        "--target",
        "--output",
        "--transport",
        "--auto-inject-guard",
    ):
        assert token in result.output, f"--help missing {token!r}:\n{result.output}"


def test_run_cmd_help_via_main_swarm_group() -> None:
    """End-to-end: ``superclaude swarm run --help`` exits 0."""
    from superclaude.cli.main import main

    runner = CliRunner()
    result = runner.invoke(main, ["swarm", "run", "--help"])
    assert result.exit_code == 0, result.output
    assert "Run a swarm job" in result.output or "preflight" in result.output


# ---------------------------------------------------------------------------
# Input-mode resolution -- mutually exclusive + zero-mode rejection
# ---------------------------------------------------------------------------


def test_run_cmd_no_input_mode_exits_usage() -> None:
    """AC: zero input modes -> EXIT_USAGE with actionable diagnostic."""
    runner = CliRunner()
    result = runner.invoke(run_cmd, [])
    assert result.exit_code == EXIT_USAGE, (
        f"expected EXIT_USAGE ({EXIT_USAGE}); got {result.exit_code}\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
    assert "SPEC_PATH" in result.stderr or "--stdin" in result.stderr


def test_run_cmd_conflicting_modes_exits_usage(tmp_path: Path) -> None:
    """AC: SPEC_PATH + --lens together -> EXIT_USAGE."""
    spec_path = _write_spec(tmp_path, _minimal_valid_spec())
    runner = CliRunner()
    result = runner.invoke(run_cmd, [str(spec_path), "--lens", "bare-review"])
    assert result.exit_code == EXIT_USAGE, (
        f"expected EXIT_USAGE on conflicting modes; got {result.exit_code}\n"
        f"stderr:\n{result.stderr}"
    )
    assert "mutually exclusive" in result.stderr


def test_run_cmd_stdin_plus_lens_exits_usage() -> None:
    """AC: --stdin + --lens together -> EXIT_USAGE."""
    runner = CliRunner()
    result = runner.invoke(run_cmd, ["--stdin", "--lens", "bare-review"], input="{}")
    assert result.exit_code == EXIT_USAGE
    assert "mutually exclusive" in result.stderr


def test_run_cmd_invalid_json_exits_usage(tmp_path: Path) -> None:
    """AC: a non-JSON spec file -> EXIT_USAGE with json error diagnostic."""
    bad = tmp_path / "bad.json"
    bad.write_text("not-json{", encoding="utf-8")
    runner = CliRunner()
    result = runner.invoke(run_cmd, [str(bad)])
    assert result.exit_code == EXIT_USAGE
    assert "not valid JSON" in result.stderr


def test_run_cmd_stdin_mode_parses_json() -> None:
    """AC: ``--stdin`` reads the JobSpec dict from stdin.

    Even though preflight will reject this fixture (the default
    target.path does not exist), the test only asserts that the
    stdin reader resolved the input mode -- preflight diagnostics
    on stderr prove the dict was parsed.
    """
    runner = CliRunner()
    spec_json = json.dumps(_minimal_valid_spec())
    result = runner.invoke(run_cmd, ["--stdin"], input=spec_json)
    # The fixture target path does not exist on disk, so preflight
    # surfaces RULE_TARGET_UNREADABLE rather than a usage error.
    # Either EXIT_INVALID or EXIT_OK is acceptable depending on the
    # target reader; the assertion below is that stdin was consumed.
    assert result.exit_code in (EXIT_INVALID, EXIT_OK), (
        f"stdin parse failure surfaced before preflight; "
        f"exit_code={result.exit_code}\nstderr:\n{result.stderr}"
    )


# ---------------------------------------------------------------------------
# Preflight -> Dispatch end-to-end wiring (T03.01 smoke path)
# ---------------------------------------------------------------------------


def test_run_cmd_spec_file_mode_invokes_preflight_and_dispatch(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """AC: spec-file mode runs Wave 0 then Wave 1 end-to-end.

    Patches ``dispatch_wave1`` to a sentinel so the test asserts on
    the handshake (the preflight result is forwarded into dispatch)
    without depending on the M3 concrete transports landing
    (T03.05 / T03.07). The success line on stdout names the input
    mode and the worker count.
    """
    spec = _runnable_spec(tmp_path)
    spec_path = _write_spec(tmp_path, spec)

    captured: dict[str, Any] = {}

    def _fake_dispatch(
        preflight_result: Any,
        transport: Any = None,
        *,
        transport_for_slot: Any = None,
        **kwargs: Any,
    ) -> list[Any]:
        captured["preflight_result"] = preflight_result
        captured["transport"] = transport
        captured["transport_for_slot"] = transport_for_slot
        return _successful_workers(preflight_result)

    # The run_cmd body does a lazy import; patch the source module so
    # the lazy import inside the function picks up the fake.
    import superclaude.cli.swarm.dispatch as dispatch_mod

    monkeypatch.setattr(dispatch_mod, "dispatch_wave1", _fake_dispatch)

    runner = CliRunner()
    result = runner.invoke(run_cmd, [str(spec_path)])

    assert result.exit_code == EXIT_OK, (
        f"clean spec should exit {EXIT_OK}; got {result.exit_code}\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
    assert "preflight_result" in captured, (
        "dispatch_wave1 was not invoked; preflight->dispatch handshake broken"
    )
    # Manifest is the INV-001 source-of-truth and must reach dispatch.
    preflight_result = captured["preflight_result"]
    assert preflight_result.manifest.job_id == "job-run-cmd"
    assert preflight_result.manifest.preflight.workers_requested == 3
    # F-P3-1 + per-slot fan-out -- run_cmd now passes a CONCRETE per-slot
    # transport factory (``transport_for_slot``) so dispatch binds each worker
    # to a model; the historical ``transport=None`` made dispatch a no-op. The
    # fixture uses ``stub`` so every slot resolves to a StubTransport.
    from superclaude.cli.swarm.transports.stub import StubTransport

    factory = captured["transport_for_slot"]
    assert factory is not None and callable(factory), (
        "run_cmd must pass a per-slot transport factory to dispatch_wave1 "
        "(F-P3-1); transport_for_slot=None is the no-op that dispatched zero "
        "workers"
    )
    # Exercise every slot the wave will fan out (not just slot 0), so the test
    # proves cross-slot fan-out, not a single-slot happy path. The stub branch
    # shares one StubTransport across all slots (single-model behaviour
    # preserved); each slot must still resolve to a concrete StubTransport.
    slot_transports = [factory(i) for i in range(3)]
    assert all(isinstance(t, StubTransport) for t in slot_transports)
    assert all(t is slot_transports[0] for t in slot_transports), (
        "stub branch must share one transport across slots (single-model "
        "behaviour preserved)"
    )

    # Stdout success line names the input mode and worker count.
    assert "mode=spec-file" in result.stdout
    assert "workers=3" in result.stdout


def test_run_cmd_emits_failed_diagnostics_on_preflight_error(
    tmp_path: Path,
) -> None:
    """AC: preflight failure surfaces structured rule block on stderr."""
    spec = _runnable_spec(tmp_path)
    # Corrupt the spec so preflight rejects it. Drop the §11.5
    # required substring -- a deterministic cross-field rule that
    # fires under :data:`RULE_INJECTION_SUBSTRING`.
    spec["prompt"]["system"] = "You are a reviewer with no guard sentence."
    spec_path = _write_spec(tmp_path, spec)

    runner = CliRunner()
    result = runner.invoke(run_cmd, [str(spec_path)])

    assert result.exit_code == EXIT_INVALID, (
        f"preflight failure should exit {EXIT_INVALID}; "
        f"got {result.exit_code}\nstdout:\n{result.stdout}\n"
        f"stderr:\n{result.stderr}"
    )
    assert "preflight FAILED" in result.stderr, (
        f"missing structured failure header; got stderr:\n{result.stderr}"
    )


def test_run_cmd_target_override_propagates_to_preflight(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """AC: ``--target`` override flows into the resolved JobSpec dict."""
    spec = _runnable_spec(tmp_path)
    # Wipe target.path so the override is the only source.
    override_target = tmp_path / "override-target.py"
    override_target.write_text(
        "# T03.01 override target -- padded to clear the byte floor\n"
        + "value = 42\n" * 20,
        encoding="utf-8",
    )
    # Original spec target points elsewhere; override should win.
    spec["target"]["path"] = "/nonexistent/original.py"
    spec_path = _write_spec(tmp_path, spec)

    captured: dict[str, Any] = {}

    def _fake_dispatch(
        preflight_result: Any, transport: Any = None, **kwargs: Any
    ) -> list[Any]:
        captured["ok"] = True
        return _successful_workers(preflight_result)

    import superclaude.cli.swarm.dispatch as dispatch_mod

    monkeypatch.setattr(dispatch_mod, "dispatch_wave1", _fake_dispatch)

    runner = CliRunner()
    result = runner.invoke(
        run_cmd,
        [str(spec_path), "--target", str(override_target)],
    )
    assert result.exit_code == EXIT_OK, (
        f"--target override should yield clean preflight; "
        f"got exit_code={result.exit_code}\nstderr:\n{result.stderr}"
    )
    assert captured.get("ok") is True


# ---------------------------------------------------------------------------
# Dispatch stub contract -- T03.01 reference body
# ---------------------------------------------------------------------------


def test_dispatch_wave1_transport_none_returns_empty() -> None:
    """T03.01 contract: ``transport=None`` -> empty result list."""
    from superclaude.cli.swarm.dispatch import dispatch_wave1
    from superclaude.cli.swarm.models import Manifest, PreflightSummary, SwarmState
    from superclaude.cli.swarm.preflight import PreflightResult

    manifest = Manifest(
        contract_version="1.0",
        job_id="job-dispatch-stub",
        preflight=PreflightSummary(
            target_checksum="deadbeef",
            workers_requested=2,
            transport_kind="stub",
        ),
    )
    state = SwarmState(state="preflight_ok", job_id="job-dispatch-stub")
    result = dispatch_wave1(PreflightResult(manifest=manifest, state=state))
    assert result == []


def test_dispatch_wave1_with_transport_calls_send_per_worker() -> None:
    """T03.01 contract: N workers -> N transport.send calls.

    Sequential reference body; T03.02 replaces with ParallelExecutor
    fan-out but keeps the contract: one ``WorkerResult`` per worker,
    in slot-index order.
    """
    from superclaude.cli.swarm.dispatch import dispatch_wave1
    from superclaude.cli.swarm.models import (
        Manifest,
        PreflightSummary,
        SwarmState,
        WorkerResult,
    )
    from superclaude.cli.swarm.preflight import PreflightResult

    manifest = Manifest(
        contract_version="1.0",
        job_id="job-dispatch-stub",
        preflight=PreflightSummary(
            target_checksum="deadbeef",
            workers_requested=3,
            transport_kind="stub",
        ),
    )
    state = SwarmState(state="preflight_ok", job_id="job-dispatch-stub")

    call_count = {"n": 0}

    class _RecordingTransport:
        def send(self, prompt: str, timeout: int) -> WorkerResult:
            call_count["n"] += 1
            return WorkerResult(status="success")

    results = dispatch_wave1(
        PreflightResult(manifest=manifest, state=state),
        transport=_RecordingTransport(),
    )
    assert call_count["n"] == 3
    assert len(results) == 3
    # Worker indices are stamped in slot order.
    assert [r.index for r in results] == [0, 1, 2]


@pytest.mark.parametrize("output_name", ["out", "reports with spaces"])
def test_refactor_find_default_handoff(tmp_path: Path, output_name: str) -> None:
    """Exercise real dispatch through emission, then check the complete suggestion."""
    spec = _runnable_spec(tmp_path)
    output = tmp_path / output_name
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            "--lens",
            "refactor-find",
            "--transport",
            "stub",
            "--target",
            spec["target"]["path"],
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    reports = [
        worker["final_path"]
        for worker in contract["output_files"]
        if worker["status"] == "success"
    ]
    assert len(reports) == 3
    assert all(Path(path).is_file() and Path(path).read_text() for path in reports)
    tokens = shlex.split(contract["recommended_next_command"])
    assert tokens[:2] == ["/sc:adversarial", "--compare"]
    assert len(tokens) == 3
    assert tokens[2].split(",") == reports
    assert 2 <= len(reports) <= 10


@pytest.mark.parametrize(
    "successful_slots,expected_status",
    [((), "failed"), ((1,), "failed"), ((0, 2), "partial")],
)
def test_refactor_find_partial_handoff(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    successful_slots: tuple[int, ...],
    expected_status: str,
) -> None:
    import superclaude.cli.swarm.dispatch as dispatch_mod

    original_dispatch = dispatch_mod.dispatch_wave1

    def controlled_dispatch(*args: Any, **kwargs: Any) -> list[Any]:
        workers = original_dispatch(*args, **kwargs)
        for worker in workers:
            if worker.index not in successful_slots:
                worker.status = "timeout"
        return workers

    monkeypatch.setattr(dispatch_mod, "dispatch_wave1", controlled_dispatch)
    spec = _runnable_spec(tmp_path)
    output = Path(spec["output"]["dir"])
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            "--lens",
            "refactor-find",
            "--transport",
            "stub",
            "--target",
            spec["target"]["path"],
            "--output",
            str(output),
        ],
    )
    # Issue 1765, part 05: the exit code follows the run's status.
    assert result.exit_code == {"failed": 1, "partial": 3}[expected_status], (
        result.output
    )
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    assert contract["status"] == expected_status
    assert contract["workers_succeeded"] == len(successful_slots)
    assert contract["workers_failed"] == 3 - len(successful_slots)
    assert len(contract["output_files"]) == 3
    reports = [
        w["final_path"] for w in contract["output_files"] if w["status"] == "success"
    ]
    if len(successful_slots) < 2:
        assert contract["recommended_next_command"] == ""
    else:
        assert all(Path(path).is_file() for path in reports)
        assert shlex.split(contract["recommended_next_command"]) == [
            "/sc:adversarial",
            "--compare",
            ",".join(reports),
        ]


@pytest.mark.parametrize(
    "worker_count,output_name,expected_count",
    [(3, "out", 3), (10, "out", 10), (11, "out", 0), (3, "reports,comma", 0)],
)
def test_refactor_find_spec_default_inputs(
    tmp_path: Path,
    worker_count: int,
    output_name: str,
    expected_count: int,
) -> None:
    target = _runnable_spec(tmp_path)["target"]["path"]
    spec = _build_spec_from_lens("refactor-find")
    spec["target"]["path"] = target
    spec["workers"]["count"] = worker_count
    spec["workers"]["models"] = [f"stub-{i}" for i in range(worker_count)]
    output = tmp_path / output_name
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            str(_write_spec(tmp_path, spec)),
            "--transport",
            "stub",
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    assert contract["status"] == "success"
    assert contract["workers_succeeded"] == worker_count
    reports = [w["final_path"] for w in contract["output_files"]]
    assert len(reports) == worker_count
    assert all(Path(path).is_file() for path in reports)
    if expected_count:
        assert shlex.split(contract["recommended_next_command"]) == [
            "/sc:adversarial",
            "--compare",
            ",".join(reports),
        ]
        assert (
            len(shlex.split(contract["recommended_next_command"])[2].split(","))
            == expected_count
        )
    else:
        assert contract["recommended_next_command"] == ""


@pytest.mark.parametrize(
    "template,substitutions",
    [
        (
            "/sc:adversarial --compare {compare_files}",
            {"compare_files": "caller one,caller two"},
        ),
        ("/sc:adversarial --compare {compare_files}", {"compare_files": ""}),
        ("caller command {compare_files}", {}),
        ("", {}),
    ],
)
def test_refactor_find_caller_handoff_overrides(
    tmp_path: Path,
    template: str,
    substitutions: dict[str, str],
) -> None:
    target = _runnable_spec(tmp_path)["target"]["path"]
    spec = _build_spec_from_lens("refactor-find")
    spec["target"]["path"] = target
    spec["workers"]["count"] = 1
    spec["workers"]["models"] = ["stub-0"]
    spec["recommended_next_command_template"] = template
    spec["recommended_next_command_substitutions"] = substitutions
    output = tmp_path / "caller reports,with comma"
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            str(_write_spec(tmp_path, spec)),
            "--transport",
            "stub",
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    reports = [
        w["final_path"] for w in contract["output_files"] if w["status"] == "success"
    ]
    assert len(reports) == 1
    # Caller-owned values are neither quoted, validated nor suppressed by default guards.
    values = {
        "compare_files": ",".join(["<existing-review>", *reports]),
        **substitutions,
    }
    assert contract["recommended_next_command"] == template.format_map(values)


@pytest.mark.parametrize(
    "template,substitutions",
    [
        ("accepted {compare_files}", {"compare_files": "accepted-a,accepted-b"}),
        (
            "/sc:adversarial --compare {compare_files}",
            {"compare_files": "accepted-a,accepted-b"},
        ),
        ("", {}),
    ],
)
def test_refactor_find_uses_accepted_preflight_context(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    template: str,
    substitutions: dict[str, str],
) -> None:
    from dataclasses import replace

    from superclaude.cli.swarm import preflight as preflight_mod

    spec = _build_spec_from_lens("refactor-find")
    spec["target"]["path"] = _runnable_spec(tmp_path)["target"]["path"]
    output = tmp_path / "accepted-context"
    original = preflight_mod.run_preflight

    def accepted_context(*args, **kwargs):
        result = original(*args, **kwargs)
        result.manifest = replace(
            result.manifest,
            recommended_next_command_template=template,
            recommended_next_command_substitutions=substitutions,
        )
        return result

    monkeypatch.setattr(preflight_mod, "run_preflight", accepted_context)
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            str(_write_spec(tmp_path, spec)),
            "--transport",
            "stub",
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    # Reduction must use accepted context, including explicit empty values.
    assert contract["recommended_next_command"] == template.format_map(substitutions)


@pytest.mark.parametrize(
    "lens_name", ["bare-review", "edge-case-hunt", "reflect-review"]
)
def test_sibling_default_handoff_unchanged(tmp_path: Path, lens_name: str) -> None:
    spec = _runnable_spec(tmp_path)
    output = Path(spec["output"]["dir"])
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            "--lens",
            lens_name,
            "--transport",
            "stub",
            "--target",
            spec["target"]["path"],
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    reports = [
        w["final_path"] for w in contract["output_files"] if w["status"] == "success"
    ]
    assert contract["recommended_next_command"] == LENSES[
        lens_name
    ].recommended_next_command_template.format(
        compare_files=",".join(["<existing-review>", *reports]),
        suspect_files=",".join(reports),
    )


@pytest.mark.parametrize("problem", ["missing", "unreadable"])
def test_refactor_find_unusable_report_suppresses_suggestion(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    problem: str,
) -> None:
    original_is_file = Path.is_file
    original_open = Path.open

    def is_file(path: Path) -> bool:
        if problem == "missing" and path.name.endswith(".final.md"):
            return False
        return original_is_file(path)

    def open_report(path: Path, mode: str = "r", *args: Any, **kwargs: Any) -> Any:
        if problem == "unreadable" and mode == "rb" and path.name.endswith(".final.md"):
            raise PermissionError("report cannot be read")
        return original_open(path, mode, *args, **kwargs)

    monkeypatch.setattr(Path, "is_file", is_file)
    monkeypatch.setattr(Path, "open", open_report)
    spec = _runnable_spec(tmp_path)
    output = Path(spec["output"]["dir"])
    result = CliRunner().invoke(
        swarm_group,
        [
            "run",
            "--lens",
            "refactor-find",
            "--transport",
            "stub",
            "--target",
            spec["target"]["path"],
            "--output",
            str(output),
        ],
    )
    assert result.exit_code == EXIT_OK, result.output
    contract = yaml.safe_load((output / "return-contract.yaml").read_text())
    assert contract["status"] == "success"
    assert contract["workers_succeeded"] == 3
    assert len(contract["output_files"]) == 3
    assert all(
        original_is_file(Path(w["final_path"])) for w in contract["output_files"]
    )
    assert contract["recommended_next_command"] == ""


# ---------------------------------------------------------------------------
# F-P3-1 regression -- real stub dispatch is NOT a no-op
# ---------------------------------------------------------------------------


def test_run_cmd_stub_transport_dispatches_workers_not_noop(
    tmp_path: Path,
) -> None:
    """F-P3-1: ``swarm run --transport stub`` dispatches N workers, not zero.

    This is the critical regression: before the fix, ``run_cmd`` recorded
    ``transport.kind`` on the manifest but passed ``transport=None`` to
    :func:`dispatch_wave1`, which short-circuits to an empty list -- so a
    real ``swarm run`` produced ``results=0`` with no worker artifacts or
    dispatch log events. This test runs the REAL dispatch (no monkeypatch)
    against the deterministic stub transport and asserts results == workers
    and that dispatch log events were emitted.
    """
    target = tmp_path / "target.py"
    target.write_text(
        "# F-P3-1 stub-dispatch regression target\n"
        + "def hello() -> str:\n    return 'real stub dispatch, not a no-op'\n"
        + "# padding to clear the IMM-4 non-whitespace byte floor\n" * 6,
        encoding="utf-8",
    )
    output_dir = tmp_path / "out"

    runner = CliRunner()
    result = runner.invoke(
        run_cmd,
        [
            "--lens",
            "bare-review",
            "--transport",
            "stub",
            "--target",
            str(target),
            "--output",
            str(output_dir),
        ],
    )

    assert result.exit_code == EXIT_OK, (
        f"stub-transport run must succeed; got {result.exit_code}\n"
        f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
    # bare-review default_workers=3 -> results must equal worker count,
    # NOT zero (the F-P3-1 no-op signature was ``results=0``).
    assert "workers=3" in result.stdout, result.stdout
    assert "results=3" in result.stdout, (
        "F-P3-1 regression: stub dispatch produced a non-3 result count; "
        f"the transport may still be a no-op:\n{result.stdout}"
    )

    # Dispatch log events must be present (the logger is wired when an
    # output dir is supplied; dispatch emits wave_transition +
    # worker_start / worker_done events).
    jsonl = output_dir / "execution-log.jsonl"
    assert jsonl.is_file(), f"execution-log.jsonl missing under {output_dir}"
    log_body = jsonl.read_text(encoding="utf-8")
    assert "worker_done" in log_body, (
        "no worker_done events in the execution log -- dispatch did not "
        f"fan out workers:\n{log_body}"
    )
    assert log_body.count("worker_done") == 3, (
        f"expected exactly 3 worker_done events (one per worker slot); log:\n{log_body}"
    )


@pytest.mark.parametrize("stdin", [False, True])
@pytest.mark.parametrize("enabled", [False, True])
def test_completion_policy_input_modes(tmp_path, monkeypatch, stdin, enabled):
    """Spec/stdin honor opt-out, including relative output roots."""
    import yaml

    spec = _runnable_spec(tmp_path)
    spec["runtime"]["on_completion"]["write_done_sentinel"] = enabled
    spec["output"]["dir"] = "out"
    path = _write_spec(tmp_path, spec)
    monkeypatch.chdir(tmp_path)
    args = ["--stdin"] if stdin else [str(path)]
    result = CliRunner().invoke(
        swarm_group,
        ["run", *args, "--output", "out"],
        input=json.dumps(spec) if stdin else None,
    )
    assert result.exit_code == EXIT_OK, result.output
    out = tmp_path / "out"
    assert json.loads((out / ".swarm-state.json").read_text())["state"] == "terminal"
    contract = yaml.safe_load((out / "return-contract.yaml").read_text())
    for field, filename in {
        "manifest_path": "manifest.json",
        "state_path": ".swarm-state.json",
        "event_log_jsonl": "execution-log.jsonl",
        "event_log_md": "execution-log.md",
    }.items():
        expected = (out / filename).resolve()
        assert expected.is_file()
        assert contract["artifacts"][field] == str(expected)
        assert Path(contract["artifacts"][field]).is_relative_to(out.resolve())
    assert contract["artifacts"]["done_sentinel"] == ""
    assert (out / "done.json").exists() is enabled
    if enabled:
        assert json.loads((out / "done.json").read_text()) == {
            "atomic_write": True,
            "terminal_status": contract["status"],
            "contract_path": str(out / "return-contract.yaml"),
        }


@pytest.mark.parametrize(
    "successes,expected", [(3, "success"), (2, "partial"), (0, "failed")]
)
def test_completion_uses_reduced_status_and_order(
    tmp_path, monkeypatch, successes, expected
):
    """Real reduction and writer publish actual verdict only after terminal persistence."""
    import yaml

    import superclaude.cli.swarm.commands as commands
    import superclaude.cli.swarm.dispatch as dispatch
    import superclaude.cli.swarm.reduce as reducer

    spec = _runnable_spec(tmp_path)
    spec["amalgamation_mode"] = "normalize"
    out = tmp_path / "out"
    real_dispatch = dispatch.dispatch_wave1

    def workers(*args, **kwargs):
        results = real_dispatch(*args, **kwargs)
        for worker in results[successes:]:
            worker.status = "timeout"
        return results

    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
    events = []
    real_state, real_marker = commands._write_swarm_state, reducer.emit_done_sentinel

    def state(root, value, job_id):
        if value == "terminal":
            assert (root / "return-contract.yaml").is_file()
            assert not (root / "done.json").exists()
            contract = yaml.safe_load((root / "return-contract.yaml").read_text())
            for field, filename in {
                "manifest_path": "manifest.json",
                "state_path": ".swarm-state.json",
                "event_log_jsonl": "execution-log.jsonl",
                "event_log_md": "execution-log.md",
            }.items():
                expected = (root / filename).resolve()
                assert expected.is_file()
                assert contract["artifacts"][field] == str(expected)
            assert contract["artifacts"]["done_sentinel"] == ""
            events.append("terminal")
        return real_state(root, value, job_id)

    def marker(status, contract_path):
        assert (
            json.loads((out / ".swarm-state.json").read_text())["state"] == "terminal"
        )
        assert yaml.safe_load(Path(contract_path).read_text())["status"] == status
        events.append("marker")
        return real_marker(status, contract_path)

    monkeypatch.setattr(commands, "_write_swarm_state", state)
    monkeypatch.setattr(reducer, "emit_done_sentinel", marker)
    result = CliRunner().invoke(
        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
    )
    # Issue 1765, part 05: the exit code follows the run's status.
    assert result.exit_code == {"success": 0, "partial": 3, "failed": 1}[expected], (
        result.output
    )
    assert json.loads((out / "done.json").read_text())["terminal_status"] == expected
    assert events == ["terminal", "marker"]


@pytest.mark.parametrize("failure", ["reduce", "contract", "terminal"])
def test_completion_not_published_when_persistence_fails(
    tmp_path, monkeypatch, failure
):
    import superclaude.cli.swarm.commands as commands
    import superclaude.cli.swarm.reduce as reducer

    spec = _runnable_spec(tmp_path)
    out = tmp_path / "out"
    real_state = commands._write_swarm_state

    def fail(*a, **kw):
        raise OSError("injected persistence failure")

    if failure == "reduce":
        monkeypatch.setattr(reducer, "reduce_wave3", fail)
    elif failure == "contract":
        monkeypatch.setattr(reducer, "emit_contract", fail)
    else:

        def state(root, value, job_id):
            if value == "terminal":
                fail()
            return real_state(root, value, job_id)

        monkeypatch.setattr(commands, "_write_swarm_state", state)
    result = CliRunner().invoke(
        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
    )
    assert result.exit_code != EXIT_OK
    assert isinstance(result.exception, OSError)
    assert not (out / "done.json").exists()


@pytest.mark.parametrize("branch", ["no-output", "no-recipe", "preflight", "transport"])
def test_completion_not_fabricated_without_terminal_reduction(
    tmp_path, monkeypatch, branch
):
    import superclaude.cli.swarm.commands as commands

    spec = _runnable_spec(tmp_path)
    out = tmp_path / "out"
    args = [] if branch == "no-output" else ["--output", str(out)]
    if branch == "no-output":
        # Issue 1765, part 04: a run with no folder at all is refused.
        spec["output"]["dir"] = ""
    elif branch == "no-recipe":
        # Issue 1765, part 04: an empty recipe is refused in the first checks.
        spec["normalization"]["recipe"] = ""
    elif branch == "preflight":
        Path(spec["target"]["path"]).write_text("tiny")
    elif branch == "transport":
        from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

        def fail(*a, **kw):
            raise TransportEnvError("injected missing environment")

        monkeypatch.setattr(commands, "_resolve_run_transport_factory", fail)
    result = CliRunner().invoke(
        swarm_group, ["run", str(_write_spec(tmp_path, spec)), *args]
    )
    assert result.exit_code == (
        EXIT_USAGE if branch == "no-output" else EXIT_INVALID
    ), result.output
    if branch == "no-recipe":
        assert "normalization.recipe" in result.output
    if branch == "transport":
        # Issue 1765, part 04: an accepted run that cannot build its
        # transport ends with a failed result and says so in done.json.
        marker = json.loads((out / "done.json").read_text())
        assert marker["terminal_status"] == "failed"
        assert Path(marker["contract_path"]).is_file()
    else:
        assert not (out / "done.json").exists()


# ---------------------------------------------------------------------------
# Issue 1765, part 05 -- the exit code reports the run's status
# ---------------------------------------------------------------------------


def _run_with_successes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    successes: int,
    *,
    policy: dict[str, Any] | None = None,
    older: bool = False,
):
    """Run the three-worker stub job; the first ``successes`` workers succeed.

    ``older`` first leaves the result file and ``done.json`` of another,
    successful job in the output folder.
    """
    import superclaude.cli.swarm.dispatch as dispatch

    spec = _runnable_spec(tmp_path)
    spec["job_id"] = "exit-code-job"
    spec["amalgamation_mode"] = "normalize"
    spec["status_policy"].update(policy or {})
    out = tmp_path / "out"
    if older:
        out.mkdir()
        (out / "return-contract.yaml").write_text(
            "job_id: older-job\nstatus: success\n"
        )
        (out / "done.json").write_text(
            json.dumps(
                {
                    "atomic_write": True,
                    "terminal_status": "success",
                    "contract_path": str(out / "return-contract.yaml"),
                }
            )
        )
    real_dispatch = dispatch.dispatch_wave1

    def workers(*args: Any, **kwargs: Any) -> list[Any]:
        results = real_dispatch(*args, **kwargs)
        for worker in results[successes:]:
            worker.status = "timeout"
            worker.body = ""  # as the proxy transport reports a timeout
        return results

    monkeypatch.setattr(dispatch, "dispatch_wave1", workers)
    result = CliRunner().invoke(
        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
    )
    return result, out


def _assert_status_line(result: Any, out: Path, status: str, succeeded: int) -> None:
    """The one error-output line, and the result file it names is this run's."""
    contract_path = (out / "return-contract.yaml").resolve()
    line = f"swarm run: status={status} succeeded={succeeded}/3; see {contract_path}"
    assert line in result.stderr.splitlines(), result.stderr
    contract = yaml.safe_load(contract_path.read_text())
    assert contract["job_id"] == "exit-code-job"
    assert contract["status"] == status


def test_run_with_every_worker_succeeded_exits_0_without_a_status_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    result, out = _run_with_successes(tmp_path, monkeypatch, 3)
    assert result.exit_code == 0, result.output
    assert "status=" not in result.stderr
    assert "swarm run: dispatched job (" in result.stdout
    assert yaml.safe_load((out / "return-contract.yaml").read_text())["status"] == (
        "success"
    )


@pytest.mark.parametrize(
    "successes,status,code", [(2, "partial", 3), (1, "failed", 1), (0, "failed", 1)]
)
def test_run_that_did_not_succeed_exits_non_zero_with_one_status_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, successes, status, code
) -> None:
    result, out = _run_with_successes(tmp_path, monkeypatch, successes)
    assert result.exit_code == code, result.output
    _assert_status_line(result, out, status, successes)
    assert "swarm run: dispatched job (" in result.stdout


def test_run_status_exit_code_table_has_one_code_per_status() -> None:
    import typing

    import superclaude.cli.swarm.commands as commands
    from superclaude.cli.swarm.models import ResultStatus

    assert commands.EXIT_PARTIAL == 3
    assert set(commands.RUN_STATUS_EXIT_CODES) == set(typing.get_args(ResultStatus))
    assert commands.RUN_STATUS_EXIT_CODES == {"success": 0, "partial": 3, "failed": 1}


def test_run_exit_code_follows_the_jobs_own_status_rule(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """One of three succeeded: partial under a floor of 1, failed by default."""
    result, out = _run_with_successes(
        tmp_path, monkeypatch, 1, policy={"floor": 1, "partial_threshold": 1}
    )
    assert result.exit_code == 3, result.output
    _assert_status_line(result, out, "partial", 1)


def test_new_run_in_a_reused_folder_that_succeeds_exits_0_without_a_status_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    result, out = _run_with_successes(tmp_path, monkeypatch, 3, older=True)
    assert result.exit_code == 0, result.output
    assert "status=" not in result.stderr
    contract = yaml.safe_load((out / "return-contract.yaml").read_text())
    assert contract["job_id"] == "exit-code-job"
    assert json.loads((out / "done.json").read_text())["terminal_status"] == "success"


@pytest.mark.parametrize("successes,status,code", [(2, "partial", 3), (0, "failed", 1)])
def test_new_run_in_a_reused_folder_reports_its_own_status(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, successes, status, code
) -> None:
    """The line names the result file of this run, not the older job's."""
    result, out = _run_with_successes(tmp_path, monkeypatch, successes, older=True)
    assert result.exit_code == code, result.output
    _assert_status_line(result, out, status, successes)
    assert json.loads((out / "done.json").read_text())["terminal_status"] == status


def test_refused_new_run_in_a_reused_folder_prints_no_status_line(
    tmp_path: Path,
) -> None:
    """A refusal has its own message; the older result file is not reported."""
    spec = _runnable_spec(tmp_path)
    Path(spec["target"]["path"]).write_text("tiny")  # too small: refused
    out = tmp_path / "out"
    out.mkdir()
    older = out / "return-contract.yaml"
    older.write_text("job_id: older-job\nstatus: success\n")
    result = CliRunner().invoke(
        swarm_group, ["run", str(_write_spec(tmp_path, spec)), "--output", str(out)]
    )
    assert result.exit_code in (EXIT_INVALID, EXIT_USAGE), result.output
    assert "preflight FAILED" in result.stderr
    assert "status=" not in result.stderr
    assert older.read_text() == "job_id: older-job\nstatus: success\n"
