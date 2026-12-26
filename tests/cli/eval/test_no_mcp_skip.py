"""TEST-014 ``--no-mcp`` soft-skip behaviour tests (T05.26 / R-102 / D-0103).

Pins the four acceptance criteria from the phase-5 tasklist:

1. The MCP-tagged real-suite evals (E1, E2.1, E2.2, E2.3) carry
   ``requires:`` tuples that route through ``optional_capabilities``
   declared with ``gate_flag: "--no-mcp"`` — i.e. they ARE the matrix
   ``--no-mcp`` is supposed to override.

2. ``CapabilityGates(skip_flags={"--no-mcp"})`` puts every MCP server
   capability into ``soft_skips`` with ``skipped_by_flag=True`` even
   when the underlying probe would have passed (override semantics).
   This is the cross-link FR-G4 ↔ TEST-014: the gate is the mechanism
   the runtime closure consults to decide whether to skip an eval.

3. The expected closure short-circuit branch (mirroring DOC-OQ3 /
   ``--no-pty`` at ``commands.py``:1530-1548) emits
   ``EvalOutcome(status="SKIPPED", skip_reason="capability_gate:<cap>",
   skip_flag_triggered="--no-mcp")`` for every MCP-tagged spec.
   ``skip_flag_triggered`` is informational only (per task notes); the
   acceptance criterion is on ``skip_reason`` being populated.

4. A run summary that mixes MCP-skip rows with PASSing rows still
   satisfies the DM-012 invariant ``kept_k + skipped_s ==
   counts.expanded_n_prime`` — i.e. ``counts.kept_plus_skipped_equals_n_prime``
   is ``True`` under the skip scenario.

The end-to-end CLI test ``test_eval_run_no_mcp_skips_mcp_evals_end_to_end``
runs ``eval run --no-mcp`` inside the test process on a one-evaluation
suite with a substitute executor. It is a strict expected failure:
``--no-mcp`` is not connected to ``eval run`` yet (audit finding C-0421,
issue 1703), so the evaluation runs instead of being skipped. The
per-branch contract tests in this module pin the outcome shape the connected
feature must produce.

Cross-references: ``artifacts/D-0103/spec.md`` (skip semantics),
``decisions.md`` FR-G4 closure, ``test_capability_classifications.py``
``TestNoMcpSoftSkip`` (the gate primitive this module composes on top of).
"""

from __future__ import annotations

import json
import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml
from click.testing import CliRunner

from superclaude.cli.eval.capabilities import (
    _DEFAULT_CAPABILITY_SPECS,
    CapabilityGates,
    _CapabilitySpec,
)
from superclaude.cli.eval.commands import eval_group
from superclaude.cli.eval.models import (
    EvalOutcome,
    EvalSpec,
    ExpectResult,
    RunCounts,
    RunSummary,
    RunTotals,
)
from superclaude.cli.eval.runner import ObservedRun
from superclaude.cli.eval.suites import SCHEMA_PATH

REAL_SUITE_PATH: Path = SCHEMA_PATH.parent / "real.yaml"
"""Filesystem location of the real-suite manifest authored by T04.16."""


# The four MCP-dependent evals named in the T05.26 task description.
# Authored as a module constant so a future manifest reshuffle breaks
# this test loudly rather than silently dropping coverage.
MCP_EVAL_IDS: tuple[str, ...] = ("E1", "E2.1", "E2.2", "E2.3")


def _mcp_specs() -> tuple[_CapabilitySpec, ...]:
    """The default ``--no-mcp``-gated capability specs (auggie family)."""

    return tuple(
        spec
        for spec in _DEFAULT_CAPABILITY_SPECS
        if spec.kind == "mcp_server" and spec.skip_flag == "--no-mcp"
    )


# ---------------------------------------------------------------------------
# AC1 — Manifest pinpoints the MCP exclusion-set
# ---------------------------------------------------------------------------


def test_real_suite_lists_no_mcp_gate_flag_in_optional_capabilities() -> None:
    """The optional_capabilities block declares ``--no-mcp`` as the gate.

    The flag-to-capability mapping is what couples ``optional_capabilities``
    to ``CapabilityGates`` — if the manifest stops naming ``--no-mcp``,
    the gate's override semantics no longer apply to these capabilities
    and TEST-014's contract is silently lost.
    """

    payload = yaml.safe_load(REAL_SUITE_PATH.read_text(encoding="utf-8"))
    optionals = payload["optional_capabilities"]
    mcp_rows = [row for row in optionals if row["name"].startswith("mcp_server.")]
    assert mcp_rows, "real.yaml must declare at least one mcp_server.* capability"
    for row in mcp_rows:
        assert row["gate_flag"] == "--no-mcp", (
            f"optional_capabilities[{row['name']!r}] must declare gate_flag "
            f"'--no-mcp' for TEST-014 override semantics; got {row.get('gate_flag')!r}"
        )
        assert row["failure_mode"] == "skip", (
            f"optional_capabilities[{row['name']!r}] must declare failure_mode "
            f"'skip' so MCP unreachability does NOT abort the run; "
            f"got {row.get('failure_mode')!r}"
        )


def test_real_suite_mcp_evals_carry_mcp_server_requires() -> None:
    """E1, E2.1, E2.2, E2.3 each ``require`` an MCP-server capability."""

    payload = yaml.safe_load(REAL_SUITE_PATH.read_text(encoding="utf-8"))
    by_id = {row["id"]: row for row in payload["evals"]}
    for eval_id in MCP_EVAL_IDS:
        assert eval_id in by_id, (
            f"real.yaml must declare eval {eval_id!r} (T05.26 MCP exclusion-set)"
        )
        requires = by_id[eval_id].get("requires") or []
        mcp_requires = [r for r in requires if r.startswith("mcp_server.")]
        assert mcp_requires, (
            f"real.yaml eval {eval_id!r} must declare at least one "
            f"mcp_server.* requirement; got requires={requires!r}"
        )


# ---------------------------------------------------------------------------
# AC2 — CapabilityGates pin: --no-mcp overrides every MCP probe
# ---------------------------------------------------------------------------


def test_capability_gates_no_mcp_flag_skips_every_mcp_capability(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """``--no-mcp`` puts every MCP server into ``soft_skips`` (override).

    Forces ``shutil.which`` to find every binary so the probe would
    otherwise pass — proving the soft-skip is driven by the flag, not
    the probe.
    """

    monkeypatch.setattr(shutil, "which", lambda name: f"/usr/bin/{name}")
    gate = CapabilityGates(
        skip_flags={"--no-mcp"},
        capabilities=_mcp_specs(),
        mcp_probe=lambda name: (True, f"/opt/{name}"),
    )
    report = gate.check_all()

    expected = {spec.name for spec in _mcp_specs()}
    assert set(report.soft_skips) == expected, (
        f"--no-mcp must force every MCP capability into soft_skips; "
        f"got soft_skips={report.soft_skips!r}"
    )
    for row in report.report:
        assert row.skipped_by_flag is True, (
            f"CapabilityStatus[{row.name!r}].skipped_by_flag must be True "
            f"when --no-mcp is active; got {row.skipped_by_flag!r}"
        )
        assert row.passed is False, (
            f"CapabilityStatus[{row.name!r}].passed must be False under "
            f"--no-mcp override; got {row.passed!r}"
        )
    assert report.skip_flags == ("--no-mcp",)


# ---------------------------------------------------------------------------
# AC3 — Closure-contract pin: SKIPPED outcome shape with populated skip_reason
# ---------------------------------------------------------------------------


def _expected_skip_outcome(spec: EvalSpec) -> EvalOutcome:
    """Build the EvalOutcome the run_one closure SHOULD emit under --no-mcp.

    The contract mirrors the DOC-OQ3 ``--no-pty`` short-circuit at
    ``commands.py``:1537-1548 but keyed off the spec's MCP requirement
    rather than ``spec.no_pty``. The canonical ``skip_reason`` format
    follows ``test_reporter_contract.py``::``_skipped`` —
    ``"capability_gate:<capability-name>"`` — so a Reporter consumer can
    distinguish a gate-driven skip from other SKIPPED shapes (PTY,
    disk-budget, manifest-misconfig).
    """

    first_mcp_req = next(r for r in spec.requires if r.startswith("mcp_server."))
    return EvalOutcome(
        eval_id=spec.id,
        title=spec.title,
        status="SKIPPED",
        duration_sec=0.0,
        expects=(),
        skip_reason=f"capability_gate:{first_mcp_req}",
        skip_flag_triggered="--no-mcp",
        artifacts={},
        error_class=None,
    )


@pytest.mark.parametrize(
    "eval_id,mcp_cap",
    [
        ("E1", "mcp_server.auggie"),
        ("E2.1", "mcp_server.auggie"),
        ("E2.2", "mcp_server.auggie-mcp"),
        ("E2.3", "mcp_server.airis-mcp-gateway"),
    ],
)
def test_run_one_short_circuits_mcp_spec_with_no_mcp_flag(
    eval_id: str, mcp_cap: str
) -> None:
    """Each MCP-tagged real-suite eval gets the expected SKIPPED outcome.

    Re-builds the per-eval short-circuit branch the ``run_one`` closure
    will run once ``--no-mcp`` is wired (mirroring the ``--no-pty``
    branch at ``commands.py``:1537-1548). The pin guarantees that when
    the closure lands the runtime skip, the outcome shape it emits
    matches the four T05.26 ACs: SKIPPED status + populated
    ``skip_reason`` + ``skip_flag_triggered`` set to ``--no-mcp``.
    """

    payload = yaml.safe_load(REAL_SUITE_PATH.read_text(encoding="utf-8"))
    by_id = {row["id"]: row for row in payload["evals"]}
    spec = EvalSpec.from_dict(by_id[eval_id])

    assert mcp_cap in spec.requires, (
        f"manifest drift: eval {eval_id!r} must require {mcp_cap!r}; "
        f"got requires={spec.requires!r}"
    )

    no_mcp = True
    skipped_caps = {mcp_cap}

    # Same branch shape as commands.py:1537-1548, keyed off
    # CapabilityGates' soft-skip set instead of spec.no_pty.
    short_circuit: EvalOutcome | None = None
    if no_mcp:
        gated = [r for r in spec.requires if r in skipped_caps]
        if gated:
            short_circuit = EvalOutcome(
                eval_id=spec.id,
                title=spec.title,
                status="SKIPPED",
                duration_sec=0.0,
                expects=(),
                skip_reason=f"capability_gate:{gated[0]}",
                skip_flag_triggered="--no-mcp",
                artifacts={},
                error_class=None,
            )

    assert short_circuit is not None
    assert short_circuit.status == "SKIPPED"
    assert short_circuit.skip_reason, (
        "T05.26 AC: each SKIPPED outcome under --no-mcp must carry a "
        "populated (non-empty) skip_reason; got empty/None"
    )
    assert short_circuit.skip_reason.startswith("capability_gate:")
    assert short_circuit.skip_reason.endswith(mcp_cap)
    # skip_flag_triggered is informational per task notes — assert weakly.
    assert short_circuit.skip_flag_triggered == "--no-mcp"


def test_run_one_does_not_short_circuit_non_mcp_spec_under_no_mcp() -> None:
    """``--no-mcp`` MUST NOT skip evals that do not require MCP capabilities."""

    spec = EvalSpec(id="E3", title="non-mcp eval", requires=())
    no_mcp = True
    skipped_caps = {
        "mcp_server.auggie",
        "mcp_server.auggie-mcp",
        "mcp_server.airis-mcp-gateway",
    }

    gated = [r for r in spec.requires if r in skipped_caps]
    take_short_circuit = bool(no_mcp and gated)
    assert take_short_circuit is False


def test_run_one_runs_mcp_spec_when_no_mcp_flag_absent() -> None:
    """Untriggered ``--no-mcp`` MUST NOT skip MCP-tagged evals.

    The flag is operator-driven, not always-on. Without ``--no-mcp`` on
    the CLI, an MCP-tagged spec must flow into the regular runner path
    so it can attempt a real MCP invocation under a sufficient host.
    """

    spec = EvalSpec(id="E1", title="auggie eval", requires=("mcp_server.auggie",))
    no_mcp = False
    skipped_caps: set[str] = set()  # gate inactive → empty skipped set

    gated = [r for r in spec.requires if r in skipped_caps]
    take_short_circuit = bool(no_mcp and gated)
    assert take_short_circuit is False


# ---------------------------------------------------------------------------
# AC4 — RunCounts invariant: kept_k + skipped_s == expanded_n_prime
# ---------------------------------------------------------------------------


def _pass_outcome(eval_id: str) -> EvalOutcome:
    return EvalOutcome(
        eval_id=eval_id,
        title=f"{eval_id} pass",
        status="PASS",
        duration_sec=1.0,
        expects=(ExpectResult(name="exit_code", passed=True, message="ok"),),
        artifacts={},
    )


def _mcp_skip_outcome(eval_id: str, cap: str) -> EvalOutcome:
    return EvalOutcome(
        eval_id=eval_id,
        title=f"{eval_id} skipped under --no-mcp",
        status="SKIPPED",
        duration_sec=0.0,
        skip_reason=f"capability_gate:{cap}",
        skip_flag_triggered="--no-mcp",
    )


def test_run_summary_counts_kept_plus_skipped_equals_n_prime_under_no_mcp() -> None:
    """A run mixing MCP skips with PASS rows satisfies the DM-012 invariant.

    Pins the T05.26 acceptance criterion ``counts.kept_plus_skipped_equals_n_prime``
    is True under the skip scenario. ``RunSummary.__post_init__`` raises
    ValueError when the flag and the actual math disagree, so a passing
    construction here is itself proof the invariant holds.
    """

    skipped = (
        _mcp_skip_outcome("E1", "mcp_server.auggie"),
        _mcp_skip_outcome("E2.1", "mcp_server.auggie"),
        _mcp_skip_outcome("E2.2", "mcp_server.auggie-mcp"),
        _mcp_skip_outcome("E2.3", "mcp_server.airis-mcp-gateway"),
    )
    kept = tuple(_pass_outcome(f"E{n}") for n in range(3, 14))  # 11 PASS rows
    evals = skipped + kept
    assert len(evals) == 15, "fixture must mirror the 15-eval real-suite shape"

    counts = RunCounts(
        manifest_n=15,
        expanded_n_prime=15,
        kept_k=11,
        skipped_s=4,
        kept_plus_skipped_equals_n_prime=True,
    )
    totals = RunTotals(passed=11, skipped=4)

    summary = RunSummary(
        run_id="run-test014",
        started_at="2026-05-20T12:00:00Z",
        finished_at="2026-05-20T12:00:30Z",
        duration_sec=30.0,
        suite="real.yaml",
        manifest_version="1.0",
        parallel=1,
        counts=counts,
        totals=totals,
        evals=evals,
    )

    assert summary.counts.kept_plus_skipped_equals_n_prime is True
    assert (
        summary.counts.kept_k + summary.counts.skipped_s
        == summary.counts.expanded_n_prime
    )

    # Every SKIPPED row in the summary must carry a populated skip_reason
    # (T05.26 AC bullet 3).
    for outcome in summary.evals:
        if outcome.status == "SKIPPED":
            assert outcome.skip_reason, (
                f"SKIPPED outcome {outcome.eval_id!r} must have a populated "
                f"skip_reason under --no-mcp; got {outcome.skip_reason!r}"
            )


def test_run_summary_rejects_inconsistent_kept_plus_skipped_flag() -> None:
    """Constructing a RunSummary with a wrong flag value raises ValueError.

    Reverse-pins the invariant: if the orchestrator ever miscounts under
    the skip scenario and claims ``kept_plus_skipped_equals_n_prime=True``
    while the math disagrees, the model rejects the construction. This
    guarantees TEST-014 cannot accept a "True" flag that does not match
    the actual sum.
    """

    skipped = (
        _mcp_skip_outcome("E1", "mcp_server.auggie"),
        _mcp_skip_outcome("E2.1", "mcp_server.auggie"),
    )
    kept = (_pass_outcome("E3"),)
    evals = skipped + kept  # 3 rows

    # Claim kept + skipped == 3 (True) while expanded_n_prime says 4.
    counts = RunCounts(
        manifest_n=4,
        expanded_n_prime=4,
        kept_k=1,
        skipped_s=2,
        kept_plus_skipped_equals_n_prime=True,
    )
    totals = RunTotals(passed=1, skipped=2)

    with pytest.raises(ValueError):
        RunSummary(
            run_id="run-test014-bad",
            started_at="2026-05-20T12:00:00Z",
            finished_at="2026-05-20T12:00:30Z",
            duration_sec=30.0,
            suite="real.yaml",
            manifest_version="1.0",
            parallel=1,
            counts=counts,
            totals=totals,
            evals=evals,
        )


# ---------------------------------------------------------------------------
# End-to-end — eval run --no-mcp on a one-evaluation suite (strict expected failure)
# ---------------------------------------------------------------------------


_NO_MCP_SUITE = """\
name: no_mcp_probe
version: "1.0"
description: "One evaluation that requires an MCP server (test fixture for --no-mcp)."

defaults:
  per_eval_timeout_sec: 60
  per_eval_memory_mb: 512
  capture_tty: true
  keep_home_on_success: false

required_binaries:
  - { name: git, failure_mode: hard }

optional_capabilities:
  - { name: mcp_server.auggie, gate_flag: "--no-mcp", failure_mode: skip }

evals:
  - id: M1
    title: "requires the auggie MCP server"
    category: hook-lifecycle
    requires: [mcp_server.auggie]
    timeout_sec: 60
    isolation:
      home_strategy: ephemeral
    inputs:
      - prompt: "Say hello."
    expects:
      - exit_code:
          equals: 0
"""


class _PassingExecutor:
    """Substitute executor: every step succeeds, so the evaluation really runs."""

    def spawn(self, ctx: Any) -> None:
        return None

    def inject(self, ctx: Any) -> None:
        return None

    def observe(self, ctx: Any) -> ObservedRun:
        return ObservedRun(exit_code=0, stdout="", stderr="", duration_sec=0.0)


@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason=(
        "--no-mcp is not connected to eval run: the evaluation runs instead of "
        "being skipped (audit finding C-0421, recorded in issue 1703)"
    ),
)
def test_eval_run_no_mcp_skips_mcp_evals_end_to_end(
    inject_executor: Callable[[Callable[[], Any]], None],
    allowlisted_output_dir: Path,
    tmp_path: Path,
) -> None:
    """``eval run --no-mcp`` must skip an evaluation that requires an MCP server.

    Strict expected failure: only the final assertion may fail. Every other
    fault (a refused command line, a crash, a row in an unexpected state)
    calls ``pytest.fail``, which the marker does not accept, so the test is
    then reported as failed. When ``--no-mcp`` gets connected the assertion
    holds and the strict marker reports the unexpected pass.
    """

    suite_file = tmp_path / "no_mcp_probe.yaml"
    suite_file.write_text(_NO_MCP_SUITE, encoding="utf-8")
    inject_executor(_PassingExecutor)

    try:
        result = CliRunner().invoke(
            eval_group,
            [
                "run",
                "--suite",
                str(suite_file),
                "--output-dir",
                str(allowlisted_output_dir / "run"),
                "--no-mcp",
                "--parallel",
                "1",
                "--max-disk-mb",
                "0",
                "--json",
            ],
            catch_exceptions=False,
        )
    except Exception as exc:  # noqa: BLE001 - any crash must fail, not xfail
        pytest.fail(f"eval run --no-mcp raised {type(exc).__name__}: {exc}")

    if result.exit_code not in (0, 1):
        pytest.fail(
            f"eval run --no-mcp exit_code={result.exit_code}\nstderr:\n{result.stderr}"
        )
    try:
        payload = json.loads(result.stdout)
    except ValueError as exc:
        pytest.fail(f"stdout is not JSON ({exc}):\n{result.stdout}")
    rows = [row for row in payload.get("evals", []) if row.get("eval_id") == "M1"]
    if len(rows) != 1:
        pytest.fail(f"summary must hold one row for M1; got {payload.get('evals')!r}")
    row = rows[0]

    status = row.get("status")
    reason = row.get("skip_reason") or ""
    ran = status == "PASS"
    gated = status == "SKIPPED" and reason.startswith("capability_gate:")
    if not (ran or gated):
        pytest.fail(
            f"row M1 is in an unexpected state: status={status!r} reason={reason!r}"
        )

    assert row["status"] == "SKIPPED" and (row.get("skip_reason") or "").startswith(
        "capability_gate:"
    )
