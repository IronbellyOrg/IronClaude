"""Swarm CLI commands -- concrete subcommand implementations.

This module hosts the real Click subcommands that replace the
``__init__.py`` placeholders one at a time as the Phase 2 / Phase 3
tasks land. The ``swarm_group`` itself remains in
``cli/swarm/__init__.py``;
this file only declares the per-subcommand callables and lets
``__init__.py`` register them with ``swarm_group.add_command(...)`` so
the import order stays acyclic:

    ``__init__.py`` -> ``commands.py`` (one-way).

Currently implemented:

    * ``validate_cmd`` -- FR-007 / T02.19. Schema-checks a JobSpec JSON
      file against the DM-001 schema (``cli/swarm/schema.py``). Exits 0
      on a clean spec; exits non-zero with structured per-rule
      diagnostics on stderr otherwise. Supports a future-proofing
      ``--strict`` flag (current behavior identical -- the schema
      module is already strict; the flag is reserved for upcoming
      rule extensions that will gate on it).
    * ``validate_lenses_cmd`` -- FR-008 / T02.20. Runs the COMP-023
      lens validator (``cli/swarm/lenses/_validate.py::validate_all``)
      over the bundled :data:`LENSES` registry. Exits 0 when every
      non-custom entry passes its five assertions; exits non-zero with
      structured per-entry diagnostics on stderr otherwise. The
      ``--warning-mode`` flag flips the failure exit code to 0 (still
      printing warnings) for the OQ-010 warn-mode branch (pre-commit
      hooks and similar non-blocking callers).
"""

from __future__ import annotations

import copy
import json
import re
import sys
import time
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from typing import TYPE_CHECKING, Any, Callable, Mapping, Optional

import click

from superclaude.cli.swarm.config import LENS_PLACEHOLDER_MODEL_PREFIX
from superclaude.cli.swarm.lenses import LENS_NAMES, LENSES
from superclaude.cli.swarm.lenses._validate import (
    LensValidationFailure,
    validate_all,
)
from superclaude.cli.swarm.models import (
    EventRecord,
    JobSpec,
    LensEntry,
    SwarmState,
    SwarmStateValue,
    WorkerResult,
)
from superclaude.cli.swarm.schema import (
    CURRENT_SPEC_VERSION,
    SchemaValidationFailure,
    validate,
)
from superclaude.cli.swarm.state import _utc_now_iso

if TYPE_CHECKING:
    from superclaude.cli.swarm.logging_ import Logger

__all__ = [
    "attach_cmd",
    "auto_inject_guard_option",
    "discover_succeeded_slots",
    "kill_cmd",
    "logs_cmd",
    "run_cmd",
    "scaffold_cmd",
    "status_cmd",
    "validate_cmd",
    "validate_lenses_cmd",
]


# ---------------------------------------------------------------------------
# T07.04 / FR-002 -- ``swarm status`` subcommand state-file constant.
#
# The state filename is fixed by COMP-011 / DM-014; defining it as a
# module-level constant here (rather than importing from ``state.py``)
# keeps ``status_cmd`` lazy-import-light and lets the test suite assert
# on the named value without pulling in the full state module.
# ---------------------------------------------------------------------------
SWARM_STATE_FILENAME: str = ".swarm-state.json"
RESULT_CONTRACT_FILENAME: str = "return-contract.yaml"
TERMINAL_STATE_VALUE: str = "terminal"

# Live ownership only: a persisted dispatching snapshot may instead be a crash.
# These claims deliberately do not provide cross-process exclusion.
_ACTIVE_OUTPUTS: set[Path] = set()
_ACTIVE_OUTPUTS_LOCK = Lock()


@contextmanager
def _claim_active_output(output_dir):
    if not output_dir:
        yield
        return
    root = Path(output_dir).resolve()
    with _ACTIVE_OUTPUTS_LOCK:
        if root in _ACTIVE_OUTPUTS:
            click.echo(
                "swarm run: output directory already active in this process", err=True
            )
            raise click.exceptions.Exit(EXIT_INVALID)
        _ACTIVE_OUTPUTS.add(root)
    try:
        yield
    finally:
        with _ACTIVE_OUTPUTS_LOCK:
            _ACTIVE_OUTPUTS.remove(root)


# T07.05 / FR-003 -- ``swarm logs`` subcommand log-file constants.
#
# The dual-format Logger (COMP-012 / T03.04) writes its JSONL canonical
# surface and Markdown human-readable surface to ``execution-log.jsonl``
# and ``execution-log.md`` siblings of ``manifest.json`` inside the
# job's ``--output`` directory (see ``run_cmd``'s Logger instantiation).
# Defining the filenames as module-level constants here -- rather than
# importing from ``logging_.py`` -- keeps ``logs_cmd`` lazy-import-light
# and lets the test suite assert on the named values without pulling in
# the full logger module.
EXECUTION_LOG_JSONL_FILENAME: str = "execution-log.jsonl"
EXECUTION_LOG_MD_FILENAME: str = "execution-log.md"

# T07.08 / FR-005 -- ``swarm kill`` done-sentinel constants.
#
# DM-017 fixes ``done.json`` as the terminal marker filename. The kill
# path writes a sentinel carrying ``terminal_status="killed"`` -- a
# value that is intentionally NOT in :data:`models.ResultStatus`
# (locked to ``success`` / ``partial`` / ``failed`` by T01.25). A kill
# is operator-initiated termination, not an IMM-5 reduction outcome,
# so the kill writer bypasses the :class:`DoneSentinel` dataclass and
# emits the JSON shape directly. The dataclass docstring still
# describes the per-DM-017 field set; this constant simply names the
# additional terminal value the M7 kill flow needs.
DONE_SENTINEL_FILENAME: str = "done.json"
KILLED_TERMINAL_STATUS: str = "killed"


# ---------------------------------------------------------------------------
# T02.22 / FR-024 -- reusable ``--auto-inject-guard`` Click option.
#
# The option is defined as a module-level callable decorator so any
# future ``swarm`` subcommand that consumes ``--custom-prompt-dir``
# (notably the M3-M4 ``run`` command, currently a T01.08 placeholder)
# can attach it without duplicating the option definition. Defining the
# decorator here -- rather than inline on a specific subcommand -- keeps
# the operator-facing help text single-sourced and makes the flag
# discoverable from one location when the ``run`` command lands.
#
# Default ``False``: the absent-flag path preserves the full §11.5
# substring enforcement on the custom-prompt-dir reader. Setting the
# flag opts the caller into the
# :func:`preflight.read_custom_prompt_dir` backward-compat path that
# prepends :data:`schema.CANONICAL_INJECTION_GUARD_SENTENCE` to
# ``system.txt`` before the substring check fires.
#
# Subcommand wiring pattern::
#
#     @swarm_group.command("run")
#     @auto_inject_guard_option
#     def swarm_run(..., auto_inject_guard: bool) -> None:
#         system, user, meta = read_custom_prompt_dir(
#             custom_prompt_dir,
#             required_substring=spec.target.injection_guard.required_substring,
#             auto_inject_guard=auto_inject_guard,
#         )
#         ...
#
# The Click parameter name is ``auto_inject_guard`` so the bound
# subcommand keyword argument lines up byte-identically with the
# :func:`preflight.read_custom_prompt_dir` keyword, removing any
# rename hazard at the call site.
# ---------------------------------------------------------------------------


auto_inject_guard_option = click.option(
    "--auto-inject-guard",
    "auto_inject_guard",
    is_flag=True,
    default=False,
    show_default=True,
    help=(
        "FR-024 backward-compat: prepend the canonical §11.5 sentence to "
        "<custom-prompt-dir>/system.txt before the injection-guard "
        "substring check runs. Default is off so the §11.5 required-substring "
        "enforcement is preserved (no silent bypass). Use during migration "
        "from legacy custom-prompt-dir layouts that predate §11.5 framing."
    ),
)
"""FR-024 -- reusable ``--auto-inject-guard`` Click option.

Attach via ``@auto_inject_guard_option`` on any subcommand that calls
:func:`preflight.read_custom_prompt_dir`; the bound keyword argument
is ``auto_inject_guard: bool`` so it can be threaded straight through
to the reader (same parameter name, no rename hazard).
"""


# Exit codes for ``validate_cmd``. Lifted to module constants so the
# test suite can assert against named values rather than magic numbers
# and so the documented contract (FR-007) survives accidental edits.
#
# ``EXIT_OK``         -- spec passed every rule.
# ``EXIT_INVALID``    -- spec parsed but failed one or more schema /
#                        cross-field rules. Diagnostics printed on stderr.
# ``EXIT_USAGE``      -- spec file unreadable or not valid JSON. The
#                        2 code matches Click's convention for usage
#                        errors so shell scripts can distinguish
#                        "operator typo" (2) from "spec is wrong" (1).
EXIT_OK: int = 0
EXIT_INVALID: int = 1
EXIT_USAGE: int = 2
# Issue 1765, part 05 -- ``swarm run`` only: enough workers succeeded, not all.
EXIT_PARTIAL: int = 3

# The one table that maps the status of a ``swarm run`` result to an exit
# code (read by ``_exit_run``); one entry per ``ResultStatus`` value.
RUN_STATUS_EXIT_CODES: dict[str, int] = {
    "success": EXIT_OK,
    "partial": EXIT_PARTIAL,
    "failed": EXIT_INVALID,
}

# INV-012 / FR-1 / FR-4 -- ``swarm run --tui`` render poll-loop tunables.
#
# The main-thread dashboard poll loop renders at ``1 / _TUI_POLL_INTERVAL_SEC``
# Hz (2/s by default) while the non-daemon Wave 1 dispatch worker runs.
# ``_TUI_POLL_MAX_ITERATIONS`` is a concrete anti-spin ceiling on the RENDER
# loop only: ``None`` means unbounded in production (the loop exits when the
# worker thread is no longer alive), while the test suite injects a small int
# to prove the render spin is bounded. The ceiling guards ONLY the render
# loop -- the subsequent ``join()`` still runs the non-daemon worker to
# completion so ``execution-log.jsonl`` is never truncated (FR-5); the ceiling
# NEVER truncates the worker.
_TUI_POLL_INTERVAL_SEC: float = 0.5
_TUI_POLL_MAX_ITERATIONS: Optional[int] = None


def _format_failure(failure: SchemaValidationFailure) -> str:
    """Render one structured failure on a single human-readable line.

    The format is deliberately grep-friendly and stable so operators
    and CI scripts can pattern-match on it: ``- <rule> @ <path>: <msg>``.
    ``rule`` is the stable identifier from ``schema.RULE_*`` constants,
    not the human-facing message, so test fixtures assert on the rule
    name rather than on prose that may evolve.
    """
    path = failure.path or "<root>"
    return f"  - {failure.rule} @ {path}: {failure.message}"


def _emit_failures(
    jobspec_path: Path,
    failures: list[SchemaValidationFailure],
) -> None:
    """Print the FR-007 structured diagnostics block on stderr.

    Separated from ``validate_cmd`` so future commands (preflight CLI
    wrapper, scaffold-then-validate) can reuse the exact same render
    surface without duplicating the format string.
    """
    click.echo(
        f"validate: {jobspec_path} FAILED ({len(failures)} rule(s))",
        err=True,
    )
    for failure in failures:
        click.echo(_format_failure(failure), err=True)


@click.command("validate")
@click.argument(
    "jobspec_path",
    type=click.Path(
        exists=True,
        dir_okay=False,
        readable=True,
        path_type=Path,
    ),
)
@click.option(
    "--strict",
    is_flag=True,
    default=False,
    help=(
        "Reserved for future stricter rule sets (FR-007 future-proofing). "
        "Currently a no-op: the bundled schema module is already strict."
    ),
)
def validate_cmd(jobspec_path: Path, strict: bool) -> None:
    """Schema-check a JobSpec JSON file (FR-007 / T02.19).

    Loads ``JOBSPEC_PATH`` as JSON and runs the DM-001 schema +
    cross-field validators from ``cli/swarm/schema.py``. Exits 0 with
    a one-line OK summary on stdout when the spec passes; exits 1 with
    a structured per-rule diagnostic block on stderr when it fails;
    exits 2 when the file is unreadable or not valid JSON.

    The ``--strict`` flag is accepted but currently a no-op. It exists
    so the operator surface is stable when later tasks add opt-in
    stricter rule sets (e.g., warn-only rules promoted to errors).
    """
    # ``strict`` is intentionally accepted-but-unused; document the
    # intent at call time so the linter doesn't drop the parameter and
    # so the operator-facing help string remains the source of truth.
    del strict

    try:
        raw_text = jobspec_path.read_text(encoding="utf-8")
    except OSError as exc:  # pragma: no cover -- click.Path(exists=True) catches most
        click.echo(
            f"validate: cannot read {jobspec_path}: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    try:
        spec: Any = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        click.echo(
            f"validate: {jobspec_path} is not valid JSON "
            f"(line {exc.lineno}, col {exc.colno}): {exc.msg}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    failures = validate(spec)
    if not failures:
        click.echo(f"validate: {jobspec_path} OK")
        raise click.exceptions.Exit(EXIT_OK)

    _emit_failures(jobspec_path, failures)
    raise click.exceptions.Exit(EXIT_INVALID)


# ---------------------------------------------------------------------------
# validate-lenses (FR-008 / T02.20)
# ---------------------------------------------------------------------------
#
# OQ-010 resolution -- ``swarm validate-lenses`` failure semantics.
#
# Branch chosen: **BLOCKING by default with selectable WARNING mode**.
#
#   - Default (no flag): exit 0 when every non-custom entry passes its
#     five COMP-023 assertions; exit ``EXIT_INVALID`` (1) when one or
#     more entries fail, with structured per-entry diagnostics printed
#     to stderr. This is the CI-gate default — a registry regression
#     hard-fails the pipeline, matching ``validate``'s blocking
#     behavior so operators learn one set of exit-code semantics for
#     both schema-time and registry-time validation surfaces.
#
#   - ``--warning-mode``: exit 0 even when failures exist, but still
#     emit the diagnostic block on stderr prefixed with ``WARNING:``.
#     This is the OQ-001 / OQ-010 pre-commit-hook opt-in: contributors
#     iterating on lens entries get the warnings without a hard block,
#     and CI gates that want a non-blocking advisory mode (e.g., a
#     "registry health" check that should not stop a release) can opt
#     in by flag rather than parsing exit codes.
#
# Rationale (recorded in docs/swarm/oq-resolutions.md OQ-010 section):
#
#   - The roadmap row (R-046 / FR-008) wires this gate into CI as the
#     authoritative lens-registry check. Defaulting to blocking matches
#     the spirit of the FR-008 acceptance criterion "exits 0 when
#     registry passes; reports first failure otherwise" -- "reports"
#     in a CI context means a non-zero exit so the pipeline stops.
#   - The flag is required by the T02.20 acceptance criterion
#     "Supports ``--warning-mode`` flag if OQ-010 resolves to
#     warning-mode" -- making warning-mode opt-in honors that wording
#     literally while keeping the strict default operators expect.
#   - Exit code 2 remains reserved for usage errors (Click convention),
#     matching the validate_cmd surface so operators have one mental
#     model for both subcommands.
#
# The command surface intentionally takes no positional argument: the
# bundled :data:`LENSES` registry is the validation subject by design
# (FR-008 -- "Validate bundled lens registry"). Callers that want to
# validate a fixture or experimental registry should call
# :func:`validate_all` directly; exposing a registry-path argument is
# tracked under a future task (no roadmap row yet) and is intentionally
# out of scope for T02.20.


def _format_lens_failure(failure: LensValidationFailure) -> str:
    """Render one structured lens failure on a single human-readable line.

    Format mirrors :func:`_format_failure` for schema diagnostics so
    operators learn one parsing convention for both subcommands:
    ``- <rule> @ <path>: <message> (lens=<lens_name>)``. The
    ``lens=<name>`` suffix is the FR-008-required entry-name identifier
    (the AC says "reports first failure with entry name otherwise").
    Tests assert on the rule identifier (the stable
    ``_validate.RULE_*`` constants), not on the prose, so message
    phrasing can evolve.
    """
    path = failure.path or "<root>"
    return f"  - {failure.rule} @ {path}: {failure.message} (lens={failure.lens_name})"


def _emit_lens_failures(
    failures: list[LensValidationFailure],
    warning_mode: bool,
) -> None:
    """Print the FR-008 structured diagnostics block on stderr.

    Header prefix flips between ``validate-lenses:`` (blocking default)
    and ``validate-lenses: WARNING:`` (warning-mode opt-in) so log
    consumers can grep one or the other without inspecting exit codes.
    Failure lines themselves are identical in both modes -- only the
    header tone changes -- so the diagnostic surface is structurally
    stable across the two OQ-010 branches.
    """
    prefix = "validate-lenses: WARNING:" if warning_mode else "validate-lenses:"
    click.echo(
        f"{prefix} {len(failures)} lens entry/entries failed validation",
        err=True,
    )
    for failure in failures:
        click.echo(_format_lens_failure(failure), err=True)


def _run_validate_lenses(
    registry: Mapping[str, LensEntry],
    warning_mode: bool,
) -> int:
    """Run :func:`validate_all` over ``registry`` and return an exit code.

    Pulled out of :func:`validate_lenses_cmd` so the exit-code policy
    (OQ-010 blocking vs warning-mode) is testable without invoking the
    Click runner. Returns the integer exit code so the caller can
    ``raise click.exceptions.Exit(code)``; tests can assert on the
    integer directly.

    Both branches print the success summary on stdout when the registry
    is clean; only the failure branch differs by mode (blocking ->
    EXIT_INVALID, warning -> EXIT_OK with warnings on stderr).
    """
    failures = validate_all(registry)
    if not failures:
        click.echo(
            f"validate-lenses: registry OK ({len(registry)} entries inspected, "
            f"{sum(1 for e in registry.values() if e.name != 'custom')} validated)"
        )
        return EXIT_OK
    _emit_lens_failures(failures, warning_mode=warning_mode)
    return EXIT_OK if warning_mode else EXIT_INVALID


@click.command("validate-lenses")
@click.option(
    "--warning-mode",
    is_flag=True,
    default=False,
    help=(
        "OQ-010 warning branch: emit per-entry diagnostics on stderr but "
        "exit 0 even when entries fail. Use for pre-commit hooks and "
        "non-blocking CI advisories. Default is blocking (exit 1 on any "
        "failure)."
    ),
)
def validate_lenses_cmd(warning_mode: bool) -> None:
    """Validate the bundled LENSES registry (FR-008 / T02.20).

    Runs the COMP-023 five-assertion lens validator over every entry in
    :data:`superclaude.cli.swarm.lenses.LENSES`. The ``custom`` escape
    hatch (COMP-026) is intentionally skipped. Directory-backed custom
    prompts use the JobSpec ``custom_prompt_dir`` field with ``lens: custom``
    and are loaded and validated at preflight (T02.05 / T02.07). Custom
    specs may also supply inline prompts without a directory.

    Exit codes (OQ-010 resolution -- see module docstring):

        * 0 -- every non-custom entry passes its five COMP-023
          assertions, OR ``--warning-mode`` is set and failures are
          emitted as warnings rather than errors.
        * 1 -- one or more entries failed validation and
          ``--warning-mode`` is not set (default blocking branch).
        * 2 -- reserved for future usage errors (no path argument
          accepted today, but kept consistent with :func:`validate_cmd`
          for a future ``--registry-path`` opt-in).

    Output:

        * Success: one-line OK summary on stdout naming the registry
          size and the count of inspected (non-custom) entries.
        * Failure: structured per-entry diagnostic block on stderr,
          one line per failing entry, format
          ``- <rule> @ <path>: <message> (lens=<lens_name>)``.
    """
    exit_code = _run_validate_lenses(LENSES, warning_mode=warning_mode)
    raise click.exceptions.Exit(exit_code)


# ---------------------------------------------------------------------------
# T03.01 / FR-001 -- ``superclaude swarm run`` subcommand.
#
# ``run_cmd`` is the COMP-002 ``run`` subcommand wiring. It accepts a
# JobSpec via three mutually-exclusive input modes (spec file argument,
# ``--stdin``, ``--lens`` shortcut), runs Wave 0 (preflight) via
# :func:`run_preflight`, then dispatches Wave 1 via
# :func:`dispatch_wave1`, and emits a return-contract stub on stdout.
#
# Scope split with downstream tasks:
#
#     * T03.02 replaces the T03.01 sequential reference body of
#       :func:`dispatch_wave1` with the real
#       :class:`ParallelExecutor`-driven fan-out (AC-004 / IMM-3).
#       :func:`run_cmd` does not change.
#     * T03.05 / T03.07 land the concrete ``openai_compat`` and
#       ``stub`` :class:`Transport` implementations consumed via
#       ``--transport``.
#     * T03.08 (FR-001) deepens the ``--lens`` shortcut path with
#       lens-driven defaults (FR-020) so the spec is preflight-valid
#       without a separate spec file. T03.01 leaves the ``--lens``
#       path as a minimal stub that builds a ``{"lens": NAME}`` dict
#       -- preflight will reject it on the other required fields, but
#       the input-mode resolution surface is in place for T03.08 to
#       extend.
#     * M5 replaces the return-contract emission stub with the full
#       :class:`ResultContract` writer (DM-012 + ``return-contract.yaml``).
#
# OQ-008 / INV-007 -- the env-missing failure branch is already wired
# end-to-end by :func:`run_preflight`: when the configured model pool
# is empty, preflight writes ``return-contract.yaml`` and raises
# :class:`PreflightError` with ``env_missing_contract_path`` populated.
# :func:`run_cmd` surfaces the contract path on stderr so operators
# can locate the structured failure envelope without parsing the
# diagnostic block.
# ---------------------------------------------------------------------------


# Transport ``kind`` choices accepted on ``--transport``. The literal
# pair mirrors :data:`superclaude.cli.swarm.models.TransportKind`
# (Phase-1 reference transports per FR-022 / FR-023). Listed here as a
# tuple so :func:`click.Choice` and the help text stay in sync without
# importing the typing.Literal at module load.
_TRANSPORT_KINDS: tuple[str, ...] = ("openai_compat", "stub")


def _resolve_run_transport(
    transport_kind: str,
    *,
    models: Any = (),
    env: Any = None,
) -> Any:
    """F-P3-1 -- construct the concrete :class:`Transport` for a run.

    Historically ``run_cmd`` (and the resume redispatch path) passed
    ``transport=None`` into :func:`dispatch_wave1`, which short-circuits to
    an empty result list -- so ``swarm run`` recorded ``transport.kind`` on
    the manifest but dispatched **zero** workers (the F-P3-1 critical no-op:
    ``swarm run --transport stub`` produced ``results=0`` with no worker
    artifacts or dispatch log events). This resolver constructs the concrete
    transport so dispatch actually fans out.

    Resolution:

    * ``stub``          -- a deterministic, network-free :class:`StubTransport`
      bound to the first configured model id (falling back to the stub
      default when no model is supplied). No env contract is consulted.
    * ``openai_compat`` -- reads the T2 proxy env contract (AC-017) via
      :func:`read_env` and binds a single :class:`OpenAICompatTransport` to
      the first configured model. ``read_env`` raises :class:`TransportEnvError`
      when the contract is incomplete; callers surface that as a structured
      env-missing failure (``EXIT_INVALID``) rather than dispatching nothing.

    This builds a SINGLE transport bound to the first configured model. For
    heterogeneous per-slot model fan-out (one ``OpenAICompatTransport`` per
    ``T2Model0N`` slot), use :func:`_resolve_run_transport_factory`, which
    ``run_cmd`` and the resume path call to pass ``transport_for_slot`` into
    :func:`dispatch_wave1`. This single-transport helper is retained as the
    stub-branch builder that the factory delegates to (stub differentiation
    adds no value -- see the factory docstring).

    Args:
        transport_kind: the resolved ``transport.kind`` (one of
            :data:`_TRANSPORT_KINDS`). Taken from
            ``manifest.preflight.transport_kind`` on the inline run path and
            from the manifest / ``--transport`` override on resume.
        models: optional iterable of model identifiers. For ``stub`` the
            first non-empty entry becomes the stub ``model_id`` so per-worker
            results carry a stable model label; for ``openai_compat`` the
            wire models come from the env contract, so this is ignored.
        env: optional environment mapping forwarded to :func:`read_env`
            (defaults to ``os.environ``). Exposed for deterministic tests.

    Returns:
        A concrete object satisfying the ``Transport`` protocol
        (``send(prompt, timeout) -> WorkerResult``).

    Raises:
        TransportEnvError: ``openai_compat`` selected but the T2 env contract
            is incomplete.
        ValueError: ``transport_kind`` is not a recognised kind.
    """
    if transport_kind == "stub":
        from superclaude.cli.swarm.transports.stub import StubTransport

        model_id = next((m for m in (models or ()) if m), None) or "stub-model-00"
        return StubTransport(model_id=model_id)
    if transport_kind == "openai_compat":
        from superclaude.cli.swarm.transports.openai_compat import (
            OpenAICompatTransport,
            read_env,
        )

        config = read_env(env)
        return OpenAICompatTransport(
            base_url=config.base_url,
            api_key=config.api_key,
            model=config.models[0],
        )
    raise ValueError(
        f"swarm run: unknown transport kind {transport_kind!r}; "
        f"expected one of {_TRANSPORT_KINDS}"
    )


def _without_custom_env_names(
    exc: Exception, proxy_url_env: Optional[str], proxy_key_env: Optional[str]
) -> Exception:
    """Return ``exc`` with a job-chosen variable name replaced by its field.

    A name other than the default one may be a key typed into the name field
    (shape cannot tell them apart), so a missing-variable error names the job
    field instead of the text. Default names and other errors are unchanged.
    """
    from superclaude.cli.swarm.config import T2_PROXY_KEY_ENV, T2_PROXY_URL_ENV
    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

    if not isinstance(exc, TransportEnvError):
        return exc
    fields = {}
    if proxy_key_env and proxy_key_env != T2_PROXY_KEY_ENV:
        fields[proxy_key_env] = "transport.api_key_env"
    if proxy_url_env and proxy_url_env != T2_PROXY_URL_ENV:
        fields[proxy_url_env] = "transport.base_url_env"
    return TransportEnvError(tuple(fields.get(name, name) for name in exc.missing))


class ModelPoolTooSmallError(RuntimeError):
    """Raised when the openai_compat model pool is smaller than the worker count.

    The per-slot factory binds worker slot ``i`` to model ``pool[i % len]``.
    The pool is the job's real model names when ``workers.models`` holds at
    least one, otherwise the ``T2Model0N`` env slots (a ``--lens`` run names
    only placeholders). The first checks do not see the env slots, and for a
    job written for the ``stub`` transport they reduce the worker count only to
    the number of listed names, not to the usable ones, so a job can pass them
    yet have fewer usable models than workers. Without this guard those extra
    slots would silently wrap and *reuse* a model (D2). We fail loudly instead.
    """

    def __init__(self, pool_size: int, workers_requested: int) -> None:
        self.pool_size = pool_size
        self.workers_requested = workers_requested
        super().__init__(
            f"T2 model pool has {pool_size} model(s) but the job requests "
            f"{workers_requested} worker(s); each worker binds a distinct "
            f"T2Model0N slot. Set at least {workers_requested} T2Model0N "
            f"slot(s), or reduce workers.count to <= {pool_size}. "
            "GLM slots are not counted."
        )


def _resolve_run_transport_factory(
    transport_kind: str,
    *,
    models: Optional[list[str]] = None,
    env: Optional[Mapping[str, str]] = None,
    workers_requested: Optional[int] = None,
    temperature: Optional[float] = None,
    model_prefix: Optional[str] = None,
    max_slots: Optional[int] = None,
    proxy_url_env: Optional[str] = None,
    proxy_key_env: Optional[str] = None,
) -> Callable[[int], Any]:
    """Build a per-slot transport factory ``(slot_index) -> Transport``.

    This is the heterogeneous-fan-out generalisation of
    :func:`_resolve_run_transport`. ``dispatch_wave1`` calls the returned
    factory once per worker slot, so each slot can be bound to a *different*
    model -- the actual "MultiModelSwarm" behaviour:

    * ``stub``          -- delegates to :func:`_resolve_run_transport` for a
      single deterministic :class:`StubTransport` shared across all slots.
      Stub output is a pure function of ``(model_id, prompt)`` and the stub
      pool carries only lens placeholder ids, so per-slot differentiation
      adds no value here; the single-model behaviour is preserved verbatim.
    * ``openai_compat`` -- reads the T2 proxy env contract (AC-017) **once**
      via :func:`read_env` (raising :class:`TransportEnvError` here, at
      build time, so the caller surfaces env-missing before dispatch). The
      pool is the real names in ``models`` when there is at least one,
      otherwise the ``T2Model0N`` env slots; slot ``i`` is bound to the pool
      entry at index ``i % len(pool)``.
      When ``workers_requested`` is supplied, the builder raises
      :class:`ModelPoolTooSmallError` if that pool is smaller than the
      worker count (D2 guard), so extra slots never silently
      wrap and reuse a model. With a sufficient pool each slot gets a
      *distinct* model. One :class:`OpenAICompatTransport` is built per unique
      model and cached, so repeated slots on the same model reuse the client.

    Args:
        transport_kind: resolved ``transport.kind`` (one of
            :data:`_TRANSPORT_KINDS`).
        models: model identifiers. For ``stub`` the first non-empty entry
            becomes the stub ``model_id``. For ``openai_compat`` the real
            names (stripped, not empty, not a ``--lens`` placeholder) form the
            pool in the given order, GLM names left out; when there is no real
            name the pool comes from the env contract (``T2Model0N``).
        env: optional environment mapping forwarded to :func:`read_env`
            (defaults to ``os.environ``). Exposed for deterministic tests.
        workers_requested: the number of worker slots that will be dispatched.
            When provided (the run/resume paths always do), ``openai_compat``
            raises :class:`ModelPoolTooSmallError` if the chosen pool has fewer
            models than this, preventing silent model reuse via wraparound (D2).
            ``None`` skips the check (e.g. direct unit construction).
        model_prefix / max_slots / proxy_url_env / proxy_key_env: optional
            ``openai_compat`` pool parameters (F3). When any is None they
            default to the T2 constants. The run and resume paths pass the
            job's own proxy variable names; unit tests also pass the T1 names.
            NOTE: this builder serves the SWARM RUN path. The reflect T1 fallback
            resolver (``reflect.ensemble.resolve_t1_fallback_factory``) does NOT
            route through this builder -- it calls :func:`read_env_for_pool` +
            ``reflect.fallback.make_fallback_slot_factory`` DIRECTLY, because the
            reflect ladder needs a slot-NAME-keyed factory (``(slot_name) ->
            Transport``) whereas this builder returns a positional
            ``(slot_index) -> Transport`` factory unusable for slot-NAME binding.
            Both paths share the same ``read_env_for_pool`` /
            ``ModelPoolTooSmallError`` / ``TransportEnvError`` primitives, but the
            reflect fallback path composes them itself rather than reusing this
            builder.

    Returns:
        A callable ``(slot_index: int) -> Transport``.

    Raises:
        TransportEnvError: ``openai_compat`` selected but the proxy env
            contract is incomplete (raised eagerly, before any slot is
            dispatched).
        ModelPoolTooSmallError: ``openai_compat`` pool smaller than
            ``workers_requested`` (raised eagerly, before any slot is dispatched).
        ValueError: ``transport_kind`` is not a recognised kind.
    """
    if transport_kind == "stub":
        # Single shared stub for every slot (single-model behaviour preserved).
        shared = _resolve_run_transport("stub", models=models, env=env)
        return lambda _slot: shared
    if transport_kind == "openai_compat":
        from superclaude.cli.swarm.config import (
            T2_MODEL_ENV_PREFIX,
            T2_MODEL_MAX_SLOTS,
            T2_PROXY_KEY_ENV,
            T2_PROXY_URL_ENV,
        )
        from superclaude.cli.swarm.transports.openai_compat import (
            OpenAICompatTransport,
            read_env_for_pool,
            real_model_names,
        )

        # Default to the T2 pool contract (unchanged primary behaviour). The T1
        # pool names can be passed here (unit tests do so directly), but the
        # production reflect T1 fallback resolver reads its own pool via
        # read_env_for_pool + make_fallback_slot_factory rather than this builder.
        config = read_env_for_pool(
            model_prefix=(
                model_prefix if model_prefix is not None else T2_MODEL_ENV_PREFIX
            ),
            max_slots=(max_slots if max_slots is not None else T2_MODEL_MAX_SLOTS),
            proxy_url_env=(
                proxy_url_env if proxy_url_env is not None else T2_PROXY_URL_ENV
            ),
            proxy_key_env=(
                proxy_key_env if proxy_key_env is not None else T2_PROXY_KEY_ENV
            ),
            env=env,
            # Real names in the job form the pool; none means the env slots.
            pool_models=real_model_names(models or []) or None,
        )  # eager: raises TransportEnvError if incomplete
        pool = [m for m in config.models if m]
        if not pool:  # defensive -- read_env raises before reaching here
            raise ValueError("swarm run: openai_compat model pool is empty")
        # D2 guard: fail loudly when the chosen pool is smaller than the
        # worker count instead of silently wrapping (pool[i % len]) and reusing
        # models.
        if workers_requested is not None and len(pool) < workers_requested:
            raise ModelPoolTooSmallError(len(pool), workers_requested)
        cache: dict[str, Any] = {}

        def _factory(slot_index: int) -> Any:
            model = pool[slot_index % len(pool)]
            transport = cache.get(model)
            if transport is None:
                # Forward JobSpec-level temperature when the caller resolved it
                # from spec.workers; otherwise fall back to the transport
                # constructor default (temperature=0.2). Without this forwarding
                # the schema-validated workers.temperature field is dead config
                # (kimi-k2.7-code requires temperature=1 and 400s on the 0.2
                # default). NOTE: the transport itself omits temperature for Kimi
                # models (_omits_temperature) regardless of what is forwarded.
                kwargs: dict[str, Any] = {
                    "base_url": config.base_url,
                    "api_key": config.api_key,
                    "model": model,
                }
                if temperature is not None:
                    kwargs["temperature"] = temperature
                transport = OpenAICompatTransport(**kwargs)
                cache[model] = transport
            return transport

        return _factory
    raise ValueError(
        f"swarm run: unknown transport kind {transport_kind!r}; "
        f"expected one of {_TRANSPORT_KINDS}"
    )


def _write_swarm_state(
    output_dir: Path,
    state_value: SwarmStateValue,
    job_id: str,
) -> None:
    """F-P3-3 -- persist ``.swarm-state.json`` for a lifecycle transition.

    Writes ``<output_dir>/.swarm-state.json`` via the atomic COMP-011
    :func:`~superclaude.cli.swarm.state.write_state` writer (tmp-file +
    :func:`os.replace`), confined to ``output_dir`` (NFR-013 / AC-014) so a
    target outside the ``--output`` root raises
    :class:`OutputConfinementError` before any side effect.

    Before F-P3-3 the production ``swarm run`` path built an in-memory
    :class:`SwarmState` in preflight but never wrote it to disk, so a real
    run left no ``.swarm-state.json`` and ``swarm status`` reported
    ``EXIT_USAGE`` ("no state file") even though the job had run. This helper
    is invoked at each wave-level transition (``preflight_ok`` ->
    ``dispatching`` -> ``terminal``) on the inline run path and at resume
    terminal, so ``swarm status`` and the resume reader observe the live
    phase. Detached runs re-enter ``swarm run`` inline inside the tmux
    session (the child argv carries no ``--detached``), so they inherit the
    identical state behaviour without a separate write site.

    Each call constructs a fresh :class:`SwarmState`; ``updated`` is stamped
    by the writer, so callers do not manage the timestamp.
    """
    from superclaude.cli.swarm.state import write_state as _write_state

    _write_state(
        output_dir / SWARM_STATE_FILENAME,
        SwarmState(state=state_value, job_id=job_id),
        output_dir=output_dir,
    )


def _finish_run(
    contract: Any,
    output_dir: Path,
    job_id: str,
    on_completion: Any,
) -> None:
    """The one ending of a run: write the ``terminal`` state, then ``done.json``.

    The completion file is written only after the state is durable, only when
    the job's ``on_completion.write_done_sentinel`` is true, and only when
    there is a result (``contract`` is not ``None``): a run without a result
    must not manufacture completion.
    """
    _write_swarm_state(output_dir, "terminal", job_id)
    if contract is not None and on_completion.write_done_sentinel:
        from superclaude.cli.swarm.reduce import emit_done_sentinel

        emit_done_sentinel(
            contract.status,
            (output_dir / RESULT_CONTRACT_FILENAME).resolve(),
        )


# Issue 1765, part 05 -- the steady clock behind ``elapsed_ms``. Only
# ``_attempt_times`` and the two places that record a start read it and
# ``_utc_now_iso``, so a test can replace both without touching dispatch.
_monotonic = time.monotonic


def _attempt_times(started: str, started_clock: float) -> tuple[str, str, int]:
    """``(started, finished, elapsed_ms)`` of the attempt that ends now.

    ``finished`` is never earlier than ``started`` (a wall clock that went
    back gives ``started``) and ``elapsed_ms`` is whole milliseconds of the
    steady clock, never below 0.
    """
    finished = max(started, _utc_now_iso())  # same fixed-width UTC text form
    elapsed_ms = max(0, int((_monotonic() - started_clock) * 1000))
    return started, finished, elapsed_ms


def _exit_run(contract: Any, output_dir: Path) -> None:
    """Exit ``swarm run`` with the code of its status (issue 1765, part 05).

    For a code other than 0, one line on the error output first names the
    status, the counts and the result file this run wrote. With no result
    nothing is printed and the exit is 0: an accepted run always
    has a result, and no file that was not written is ever named.
    """
    if contract is None:
        raise click.exceptions.Exit(EXIT_OK)
    code = RUN_STATUS_EXIT_CODES[contract.status]
    if code != EXIT_OK:
        click.echo(
            f"swarm run: status={contract.status} "
            f"succeeded={contract.workers_succeeded}/{contract.workers_requested}; "
            f"see {(output_dir / RESULT_CONTRACT_FILENAME).resolve()}",
            err=True,
        )
    raise click.exceptions.Exit(code)


def _finish_failed_start(
    *,
    workers_requested: int,
    mode: Any,
    status_policy: Any,
    output_dir: Path,
    job_id: str,
    lens: str,
    lens_source: str,
    caller: Any,
    target: Any,
    caller_metadata: Any,
    on_completion: Any,
    run_files: list[Path],
    started: str,
    started_clock: float,
    extra: Optional[Mapping[str, Any]] = None,
) -> Any:
    """End a run that was accepted but can call no model (issue 1765, part 04).

    Writes a ``failed`` result with one ``proxy_error`` record (0 attempts)
    per requested worker, then the ``terminal`` state and ``done.json``
    through :func:`_finish_run`, and returns that result so the caller can
    exit through :func:`_exit_run`. ``run_files`` are the files of THIS run the
    result may name (job record, state file, logs); without the list the
    result builder would name whatever an older job left in the folder.
    ``extra`` adds top-level keys to the result file before the run is finished.
    """
    from superclaude.cli.swarm.models import Artifacts, WorkerResult
    from superclaude.cli.swarm.reduce import _atomic_write_bytes, reduce_wave3

    fields = {
        "manifest.json": "manifest_path",
        SWARM_STATE_FILENAME: "state_path",
        "execution-log.jsonl": "event_log_jsonl",
        "execution-log.md": "event_log_md",
    }
    started, finished, elapsed_ms = _attempt_times(started, started_clock)
    contract = reduce_wave3(
        [
            WorkerResult(index=index, status="proxy_error", attempts=0)
            for index in range(workers_requested)
        ],
        mode=mode,
        output_dir=output_dir,
        workers_requested=workers_requested,
        status_policy=status_policy,
        job_id=job_id,
        lens=lens,
        lens_source=lens_source,
        caller=caller,
        target=target,
        caller_metadata=caller_metadata,
        artifacts=Artifacts(
            **{fields[path.name]: str(path.resolve()) for path in run_files}
        ),
        recommended_next_command_template="",
        resume=False,
        started=started,
        finished=finished,
        elapsed_ms=elapsed_ms,
    )
    if extra:
        import yaml

        result_file = output_dir / RESULT_CONTRACT_FILENAME
        payload = yaml.safe_load(result_file.read_text(encoding="utf-8"))
        payload.update(extra)
        _atomic_write_bytes(
            result_file,
            yaml.safe_dump(payload, sort_keys=False, allow_unicode=True).encode(
                "utf-8"
            ),
        )
    _finish_run(contract, output_dir, job_id, on_completion)
    return contract


def _build_spec_from_lens(lens_name: str) -> dict[str, Any]:
    """Expand a ``--lens NAME`` shortcut into a full JobSpec dict (FR-020).

    T03.08 -- promotes the T03.01 minimal stub (``{"lens": NAME}``) into
    a fully populated JobSpec dict so a bare ``--lens NAME`` invocation
    plus ``--target`` / ``--output`` is preflight-valid without a
    companion JSON spec file. Every field the DM-001 schema marks as
    required is populated either:

        * from the :class:`LensEntry` registry entry (``prompt.system``,
          ``prompt.user_template``, ``normalization.recipe``,
          ``normalization.template_path``, ``workers.count``,
          ``target.truncation.line_cap``,
          ``recommended_next_command_template``, ``output.lens_name``);
        * from sensible static defaults that match the parent-spec
          §4.2 lens-defaulting table (``transport.kind=stub`` for
          lens-shortcut quick dispatch, ``runtime.mode=inline``,
          ``status_policy`` floor/threshold values from the M3
          reference fixture in ``test_commands_run.py``); or
        * left as a placeholder that the operator MUST override via
          the CLI (``target.path`` and ``output.dir``) -- if neither
          override is supplied, preflight surfaces the structured
          target/output rule on stderr so the failure mode is the same
          actionable diagnostic operators see for spec-file mode.

    The transport defaults to ``stub`` because the lens shortcut is the
    quick-dispatch surface (FR-001 / FR-020 framing); operators who want
    to drive the T2 proxy via the shortcut must pass
    ``--transport openai_compat`` explicitly. The ``base_url_env`` /
    ``api_key_env`` placeholders match the AC-017 contract regardless of
    transport kind so schema validation passes on either branch.

    Unknown lens names are not resolved here: the caller
    (:func:`_resolve_input_mode`) filters out ``custom`` (escape hatch,
    no defaults to expand from) and unknown names before invoking this
    helper, so reaching this function implies ``lens_name`` is a
    well-known non-custom entry.
    """
    entry = LENSES[lens_name]
    workers_count = max(1, int(entry.default_workers or 1))
    return {
        "spec_version": CURRENT_SPEC_VERSION,
        "job_id": f"lens-{lens_name}-{uuid.uuid4().hex[:8]}",
        "created": datetime.now(timezone.utc).isoformat(),
        "caller": {
            "skill": None,
            "skill_version": None,
            "invocation_label": f"swarm-run-lens-{lens_name}",
            "kind": "cli",
        },
        "lens": lens_name,
        "custom_prompt_dir": None,
        "workers": {
            "count": workers_count,
            # Models is required by the schema; supply per-slot
            # placeholders so the spec passes schema validation. When
            # the operator wants real model IDs they should provide a
            # spec file. The openai_compat transport reads the
            # ``T2Model0N`` env contract at Wave 0 (T03.05 / T03.21)
            # so these placeholder strings never reach the wire.
            "models": [
                f"{LENS_PLACEHOLDER_MODEL_PREFIX}{i}" for i in range(workers_count)
            ],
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
            # Default to stub so the lens shortcut path is a safe
            # quick-dispatch surface that never reaches the wire by
            # accident. ``--transport openai_compat`` opts in.
            "kind": "stub",
            "base_url_env": "T2ProxyUrl",
            "api_key_env": "T2ProxyKey",
        },
        "prompt": {
            "system": entry.system_prompt_fragment,
            "user_template": entry.user_template,
            "variables": {},
        },
        "target": {
            "kind": "file",
            # Placeholder; operator MUST override via ``--target``.
            # An empty/unreadable path surfaces the schema/preflight
            # target rule on stderr -- same diagnostic as spec-file mode.
            "path": "",
            "truncation": {
                "line_cap": entry.default_target_line_cap,
                "byte_floor": 50,
            },
            "delimiters": {
                "open": "<<<TARGET>>>",
                "close": "<<<END TARGET>>>",
            },
            "injection_guard": {
                "enabled": True,
                # The §11.5 substring is embedded in the lens
                # ``system_prompt_fragment`` (COMP-023 assertion 5),
                # so the required_substring mirror is set to the same
                # canonical sentence carried by the lens entry. Reading
                # the substring back off the lens body keeps the two
                # surfaces byte-identical without duplicating the
                # canonical constant here.
                "required_substring": _lens_injection_substring(entry),
            },
        },
        "normalization": {
            "recipe": entry.recipe_name,
            "template_path": entry.output_template_path,
            "schema_version": "1.0",
            "recipe_args": {},
            "on_parse_error": {"salvage": True, "retain_raw": True},
        },
        "output": {
            # Placeholder; operator MUST override via ``--output``.
            "dir": "",
            "filename_template": "{lens}-{index:02d}-{model_slug}.md",
            "lens_name": lens_name,
            "atomic_write": True,
            "emit_meta_sidecar": True,
        },
        "amalgamation_mode": "normalize+merge",
        "status_policy": {
            "floor": 2,
            "success_first": True,
            "partial_threshold": 2,
        },
        "recommended_next_command_template": (entry.recommended_next_command_template),
        "recommended_next_command_substitutions": {},
        "runtime": {
            "mode": "inline",
            "log_level": "info",
            "on_completion": {
                "write_done_sentinel": True,
                "print_contract_to_stdout": True,
            },
        },
    }


def _lens_injection_substring(entry: LensEntry) -> str:
    """Return the §11.5 canonical sentence to mirror into ``injection_guard``.

    The lens entry is required (by COMP-023 assertion 5) to carry the
    canonical sentence in ``system_prompt_fragment``. Importing the
    constant directly from :mod:`schema` would couple this helper to
    the schema module's exact phrasing; instead we keep the lens body
    as the single source of truth and import the canonical constant on
    demand. The two surfaces stay in sync because they originate from
    the same canonical string in :mod:`schema`.
    """
    from superclaude.cli.swarm.schema import CANONICAL_INJECTION_GUARD_SENTENCE

    # The lens fragment always contains the canonical sentence; the
    # injection_guard.required_substring field demands the canonical
    # form so the schema's RULE_INJECTION_SUBSTRING enforcement matches
    # byte-for-byte regardless of which prompt path produced the spec.
    if CANONICAL_INJECTION_GUARD_SENTENCE in entry.system_prompt_fragment:
        return CANONICAL_INJECTION_GUARD_SENTENCE
    # Fallback: even if a future lens variant elides the canonical
    # sentence, the required_substring field still has to be a string;
    # surface the canonical constant so preflight can produce a
    # well-formed diagnostic instead of an opaque schema error.
    return CANONICAL_INJECTION_GUARD_SENTENCE


# ---------------------------------------------------------------------------
# WS-0 (M8/M9 corrective migration) -- inline-path Wave 1->2->3 helpers.
#
# The pre-WS-0 inline ``run_cmd`` body was the T03.01 stub: it dispatched
# Wave 1 then emitted a grep-friendly stdout line and exited, with NO
# normalize/reduce -- so a fresh ``swarm run --lens bare-review`` produced
# neither ``return-contract.yaml`` nor normalized per-reviewer bodies (only
# ``--resume`` ran the full pipeline). These helpers let the inline path
# mirror the resume branch's dispatch -> normalize_wave2 -> reduce_wave3 flow,
# plus the NET-NEW per-reviewer path-stamping that nothing else performs on a
# fresh run (dispatch sets only ``WorkerResult.index``; the resume reader
# ``discover_succeeded_slots`` only recovers paths from sidecars a prior run
# wrote -- there is no prior run for a first dispatch).
# ---------------------------------------------------------------------------


def _slugify_model(value: str, fallback: str) -> str:
    """Filesystem-safe model slug for the per-reviewer output filename.

    Mirrors the ``{model_slug}`` segment the resume reader recovers from the
    ``{lens}-{index:02d}-{model_slug}`` filename. Collapses runs of
    non-``[A-Za-z0-9._-]`` characters to a single dash so the slug never
    introduces a spurious ``-NN-`` segment that the slot-index regex could
    mis-parse, and falls back to a stable ``slotNN`` when the model id/label
    is empty (e.g. a proxy_error worker the transport could not attribute).
    """
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", (value or "").strip()).strip("-._")
    return slug or fallback


def _normalization_recipe_args(job: "JobSpec", target_checksum: str) -> dict[str, Any]:
    """Apply accepted provenance defaults identically on fresh and resumed jobs."""
    args = dict(job.normalization.recipe_args or {})
    args.setdefault("target", job.target.path)
    args.setdefault("target_checksum", target_checksum)
    return args


def _read_truncated_target(job: "JobSpec") -> str:
    """Return the truncated target body for inline prompt assembly (B-5).

    Re-derives the same truncated block preflight fed the checksum (IMM-4):
    reads ``job.target.path`` and applies the Wave-0 ``_truncate_target``
    policy with ``job.target.truncation.line_cap``. Preflight has already
    validated readability, so an OSError here is defensive only -- it returns
    an empty string rather than crashing the run, and the stub transport
    (which ignores the prompt) is unaffected either way.
    """
    from superclaude.cli.swarm.preflight import _truncate_target

    try:
        raw_bytes = Path(job.target.path).read_bytes()
    except OSError:
        return ""
    truncated, _was_truncated = _truncate_target(
        raw_bytes, job.target.truncation.line_cap
    )
    return truncated.decode("utf-8", errors="replace")


def _assemble_inline_prompt(job: "JobSpec", target_text: str) -> str:
    """Assemble the inline worker prompt from the resolved lens spec (B-5).

    The pre-WS-0 inline path dispatched with the default empty ``prompt=""``,
    so workers received no review instruction (cosmetic under ``--transport
    stub``, which returns canned bodies regardless; wrong for ``openai_compat``).
    Fresh runs and verified provider resumes assemble from ``job.prompt``
    (accepted system fragment + user template), injecting the truncated target
    between the lens
    ``<<<TARGET>>>`` / ``<<<END TARGET>>>`` delimiters. ``str.replace`` (not
    ``str.format``) is used because the target body routinely contains literal
    braces (code) that would break ``format``.
    """
    system_fragment = job.prompt.system or ""
    user_template = job.prompt.user_template or ""
    # Guard on every run path, whatever ``injection_guard.enabled`` says:
    # the target text must not be able to end its own data block.
    from superclaude.cli.swarm.preflight import neutralize_target_markers

    target_text = neutralize_target_markers(target_text, job.target.delimiters)
    user_prompt = user_template.replace("{target_content}", target_text)
    if system_fragment and user_prompt:
        return f"{system_fragment}\n\n{user_prompt}"
    return system_fragment or user_prompt


def _stamp_inline_worker_paths(
    workers: list[WorkerResult],
    output_dir: Path,
    lens_name: str,
    filename_template: str,
    retain_raw: bool = True,
) -> list[WorkerResult]:
    """Populate ``final_path`` / ``meta_path`` / ``raw_path`` on fresh workers.

    NET-NEW for WS-0: nothing else stamps these on a first dispatch
    (``dispatch_wave1`` sets only ``index``; transports set ``body`` /
    ``model_id`` / ``model_label``; the resume reader only recovers paths from
    sidecars a prior run wrote). ``normalize_wave2`` writes each normalized
    body to ``final_path``, so without this stamping no per-reviewer ``.md``
    body lands on disk. The naming mirrors the resume reader contract
    (``discover_succeeded_slots``): the canonical ``{lens}-{index:02d}-
    {model_slug}`` base with sibling ``.final.md`` / ``.raw.md`` /
    ``.meta.json`` suffixes. ``dataclasses.replace`` drops the non-dataclass
    ``.body`` attribute the transport stashed, so it is re-attached.
    """
    import dataclasses

    from superclaude.cli.swarm.atomic import write_prepared_bytes
    from superclaude.cli.swarm.state import confine_path

    template = filename_template or "{lens}-{index:02d}-{model_slug}.md"
    stamped: list[WorkerResult] = []
    for worker in workers:
        slug = _slugify_model(
            worker.model_label or worker.model_id, f"slot{worker.index:02d}"
        )
        rendered = template.format(lens=lens_name, index=worker.index, model_slug=slug)
        base = rendered[:-3] if rendered.endswith(".md") else rendered
        final_path = confine_path(output_dir / f"{base}.final.md", output_dir)
        meta_path = confine_path(output_dir / f"{base}.meta.json", output_dir)
        raw_path = confine_path(output_dir / f"{base}.raw.md", output_dir)
        body = getattr(worker, "body", None)
        if retain_raw and isinstance(body, str):
            raw_path.parent.mkdir(parents=True, exist_ok=True)
            write_prepared_bytes(raw_path, body.encode("utf-8"))
        replaced = dataclasses.replace(
            worker,
            final_path=str(final_path),
            meta_path=str(meta_path),
            raw_path=(
                str(raw_path)
                if retain_raw and isinstance(body, str) and raw_path.is_file()
                else ""
            ),
        )
        if body is not None:
            replaced.body = body
        stamped.append(replaced)
    return stamped


def _resolve_input_mode(
    spec_path: Optional[Path],
    stdin_mode: bool,
    lens: Optional[str],
) -> tuple[str, Any]:
    """Resolve the three input modes into a (mode_label, spec_dict) pair.

    Returns the parsed JobSpec dict alongside a short identifier for
    the chosen mode (``"spec-file"`` / ``"stdin"`` / ``"lens"``); the
    label feeds into the operator-facing error messages so a wrong
    input shape is grep-friendly. Exits with :data:`EXIT_USAGE` on
    mutually-exclusive option conflicts and on invalid JSON.

    Mode precedence (highest first; mutually exclusive):
        1. Positional ``SPEC_PATH`` argument (spec-file mode).
        2. ``--stdin`` flag (stdin mode -- reads ``sys.stdin``).
        3. ``--lens NAME`` shortcut (lens mode -- T03.08 extends).

    The mutually-exclusive enforcement raises a Click usage error when
    more than one mode is requested so operators see a single
    actionable diagnostic instead of a cascade of downstream
    PreflightFailure rules.
    """
    modes_set = [
        bool(spec_path is not None),
        bool(stdin_mode),
        bool(lens),
    ]
    if sum(modes_set) > 1:
        click.echo(
            "swarm run: SPEC_PATH, --stdin, and --lens are mutually exclusive",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)
    if sum(modes_set) == 0:
        click.echo(
            "swarm run: provide a SPEC_PATH argument, --stdin, or --lens NAME",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    if spec_path is not None:
        try:
            raw_text = spec_path.read_text(encoding="utf-8")
        except OSError as exc:  # pragma: no cover -- click.Path(exists) covers most
            click.echo(
                f"swarm run: cannot read {spec_path}: {exc}",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        try:
            return "spec-file", json.loads(raw_text)
        except json.JSONDecodeError as exc:
            click.echo(
                f"swarm run: {spec_path} is not valid JSON "
                f"(line {exc.lineno}, col {exc.colno}): {exc.msg}",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)

    if stdin_mode:
        raw_text = sys.stdin.read()
        try:
            return "stdin", json.loads(raw_text)
        except json.JSONDecodeError as exc:
            click.echo(
                f"swarm run: stdin is not valid JSON "
                f"(line {exc.lineno}, col {exc.colno}): {exc.msg}",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)

    # lens mode -- T03.08 (FR-020) expands the shortcut into a fully
    # lens-defaulted JobSpec so a bare ``--lens NAME`` invocation plus
    # ``--target`` / ``--output`` is preflight-valid without a
    # companion spec file. ``custom`` is rejected here -- its prompt
    # body flows in from ``--custom-prompt-dir`` at preflight per
    # FR-021 / INV-003, so the shortcut path has nothing to expand and
    # the operator must use spec-file mode (or supply ``--stdin``).
    assert lens is not None  # exhaustive: covered by the count guard above
    if lens == "custom":
        click.echo(
            "swarm run: --lens custom is not a shortcut (FR-021 escape "
            "hatch); supply a spec file with custom_prompt_dir set instead",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)
    if lens not in LENSES:
        known = ", ".join(n for n in LENS_NAMES if n != "custom")
        click.echo(
            f"swarm run: unknown lens {lens!r}; known lenses: {known}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)
    return "lens", _build_spec_from_lens(lens)


# ---------------------------------------------------------------------------
# T07.11 / FR-014 -- detached-launch staging helper.
#
# ``_launch_detached_run`` factors the tmux launch out of :func:`run_cmd`
# so the body of the detached branch is a single well-typed call. The
# helper:
#
#     1. Probes :func:`tmux.is_tmux_available` -- absence is EXIT_USAGE,
#        not a silent fallback to inline (operators who passed --detached
#        explicitly opted in; surfacing the missing-tmux diagnostic up
#        front beats a confusing inline run that contradicts the flag).
#     2. Validates the resolved ``job_id`` against the tmux session-name
#        rules so a malformed id surfaces as a clear CLI diagnostic
#        instead of a downstream tmux complaint.
#     3. Resolves ``output.dir`` (which holds the staged snapshot AND
#        the eventual three-layer durable monitoring set per NFR-004)
#        and writes the resolved spec atomically to
#        ``<output_dir>/.swarm-detached-spec.json`` via tmp+os.replace
#        (mirrors the IMM-6 / NFR-002 atomic-write discipline used by
#        the rest of the swarm surface).
#     4. Builds the child argv via ``sys.executable -m superclaude.cli.main`` running ``swarm
#        run <snapshot>`` so the launch works regardless of whether the
#        ``superclaude`` console script is on PATH inside the tmux
#        session. Operators who customize the launcher path should
#        monkeypatch :func:`tmux.launch_detached` -- this helper does
#        not expose a launcher override because the canonical
#        re-invocation surface is the same for every operator.
#     5. Delegates to :func:`tmux.launch_detached` and surfaces the
#        deterministic ``swarm-<job_id>`` session name on stdout next to
#        the job_id so the operator can pipe both into a follow-up
#        ``swarm attach`` / ``swarm status`` / ``swarm kill`` call.
# ---------------------------------------------------------------------------


DETACHED_SPEC_SNAPSHOT_FILENAME: str = ".swarm-detached-spec.json"


def _launch_detached_run(
    *,
    spec_dict: dict[str, Any],
    input_mode: str,
    auto_inject_guard: bool = False,
) -> None:
    """T07.11 -- stage a snapshot and launch ``swarm run`` inside tmux.

    See the module-level T07.11 block above for the staged contract.
    Raises ``click.exceptions.Exit`` on every terminal branch so the
    calling subcommand never needs to inspect the return value.
    """
    from superclaude.cli.swarm import tmux as swarm_tmux

    if not swarm_tmux.is_tmux_available():
        click.echo(
            "swarm run --detached: tmux is not available "
            "(missing on PATH or already nested inside a tmux session); "
            "detached mode requires tmux",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    job_id_value = spec_dict.get("job_id")
    if not isinstance(job_id_value, str) or not job_id_value:
        click.echo(
            "swarm run --detached: resolved spec is missing a non-empty "
            "job_id; supply ``job_id`` in the spec or use --lens to "
            "synthesize one",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    try:
        target_session = swarm_tmux.session_name(job_id_value)
    except ValueError as exc:
        click.echo(
            f"swarm run --detached: invalid job_id for tmux: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    output_section = spec_dict.get("output", {}) or {}
    output_dir_value = (
        output_section.get("dir", "") if isinstance(output_section, dict) else ""
    )
    if not isinstance(output_dir_value, str) or not output_dir_value:
        click.echo(
            "swarm run --detached: output.dir is required to stage the "
            "detached spec snapshot; set --output <dir> or output.dir in "
            "the spec",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # Run the schema check and first checks the background job would run,
    # before anything is created, so a job it would refuse is refused here
    # and leaves no file, no folder and no session. The check works on a
    # copy (run_preflight fills prompt fields from custom_prompt_dir) with
    # an empty output.dir (so no env-missing contract is written). Missing
    # server settings are still seen only by the background job.
    from superclaude.cli.swarm.preflight import PreflightError, run_preflight

    check_copy = copy.deepcopy(spec_dict)
    check_copy["output"]["dir"] = ""
    try:
        run_preflight(check_copy, auto_inject_guard=auto_inject_guard)
    except PreflightError as err:
        _emit_preflight_failures(
            list(err.failures),
            env_missing_contract_path=err.env_missing_contract_path,
        )
        raise click.exceptions.Exit(EXIT_INVALID)

    output_path = Path(output_dir_value)
    try:
        output_path.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        click.echo(
            f"swarm run --detached: cannot create output dir {output_path}: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    snapshot_path = output_path / DETACHED_SPEC_SNAPSHOT_FILENAME
    body = json.dumps(spec_dict, indent=2, sort_keys=False) + "\n"
    tmp_path = snapshot_path.with_suffix(snapshot_path.suffix + ".tmp")
    try:
        tmp_path.write_text(body, encoding="utf-8")
        import os as _os

        _os.replace(tmp_path, snapshot_path)
    except OSError as exc:
        click.echo(
            f"swarm run --detached: cannot stage spec snapshot {snapshot_path}: {exc}",
            err=True,
        )
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise click.exceptions.Exit(EXIT_USAGE)

    child_argv: list[str] = [
        sys.executable,
        "-m",
        "superclaude.cli.main",
        "swarm",
        "run",
        "--output",
        str(output_path.resolve()),
        # The job schema refuses unknown fields, so this option travels as a
        # flag: after the output value, with the staged job file still last.
        *(["--auto-inject-guard"] if auto_inject_guard else []),
        str(snapshot_path.resolve()),
    ]

    import subprocess as _subprocess

    try:
        session = swarm_tmux.launch_detached(job_id_value, child_argv, cwd=output_path)
    except swarm_tmux.TmuxUnavailableError as exc:
        # Race: tmux disappeared between availability check and launch.
        click.echo(f"swarm run --detached: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)
    except ValueError as exc:
        # Empty command argv (defensive -- argv is always non-empty here).
        click.echo(f"swarm run --detached: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)
    except RuntimeError as exc:
        # A live session with this job_id already exists -- refusing to
        # clobber is the launcher's job (idempotency belongs to kill).
        click.echo(
            f"swarm run --detached: cannot launch session {target_session!r}: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_INVALID)
    except _subprocess.CalledProcessError as exc:
        click.echo(
            f"swarm run --detached: tmux launch failed (exit {exc.returncode}): {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_INVALID)

    click.echo(
        f"swarm run: detached job_id={job_id_value} session={session} mode={input_mode}"
    )
    raise click.exceptions.Exit(EXIT_OK)


def _emit_preflight_failures(
    failures: list[Any],  # list[PreflightFailure] but typed loosely for import locality
    env_missing_contract_path: Optional[str],
) -> None:
    """Print the FR-007-shaped structured diagnostics for preflight failures.

    Mirrors the :func:`_emit_failures` shape from ``validate`` so
    operators learn one diagnostic format for both Wave-0 surfaces
    (``swarm validate`` and ``swarm run`` preflight). When the
    env-missing contract was written, the path is surfaced as the
    last line so callers can locate the structured envelope without
    parsing.
    """
    click.echo(
        f"swarm run: preflight FAILED ({len(failures)} rule(s))",
        err=True,
    )
    for failure in failures:
        path = getattr(failure, "path", "") or "<root>"
        rule = getattr(failure, "rule", "<unknown>")
        message = getattr(failure, "message", "")
        click.echo(f"  - {rule} @ {path}: {message}", err=True)
    if env_missing_contract_path:
        click.echo(
            f"swarm run: env-missing return-contract: {env_missing_contract_path}",
            err=True,
        )


@click.command("run")
@click.argument(
    "spec_path",
    required=False,
    type=click.Path(
        exists=True,
        dir_okay=False,
        readable=True,
        path_type=Path,
    ),
)
@click.option(
    "--stdin",
    "stdin_mode",
    is_flag=True,
    default=False,
    help="Consume the JobSpec JSON document from stdin instead of a file.",
)
@click.option(
    "--lens",
    "lens",
    type=str,
    default=None,
    help=(
        "Shortcut: dispatch with the named lens (e.g. bare-review). "
        "Expands lens defaults (system/user prompts, recipe, workers, "
        "line_cap, next-command template) into a full JobSpec per "
        "FR-020. Requires --target and --output to point at concrete "
        "files. Pass --transport openai_compat to drive the T2 proxy; "
        "the default is stub for safe quick-dispatch. ``custom`` and "
        "unknown lens names are rejected with EXIT_USAGE."
    ),
)
@click.option(
    "--resume",
    "resume_job_id",
    type=str,
    default=None,
    help=(
        "T06.04 / FR-015 -- resume a prior swarm job from its manifest. "
        "Requires --output <dir> pointing at the original job's output "
        "directory (the one carrying manifest.json). Skips workers whose "
        "*.meta.json sidecar reports status=success, re-dispatches the "
        "remainder, re-runs Wave 2 normalize on the redispatched slots, "
        "and regenerates merged.md when amalgamation_mode==normalize+merge "
        "via reduce_wave3(resume=True). Mutually exclusive with SPEC_PATH "
        "/ --stdin / --lens. INV-001 / INV-016: the lens snapshot is "
        "rehydrated verbatim from manifest.resolved_lens_entry; live "
        "LENSES edits between runs are ignored unless --force-relens "
        "(T06.07) is passed."
    ),
)
@click.option(
    "--target",
    "target_path",
    type=click.Path(path_type=Path),
    default=None,
    help=(
        "Override target.path on the resolved JobSpec. Useful with "
        "--lens to point a shortcut invocation at a specific file."
    ),
)
@click.option(
    "--output",
    "output_dir",
    type=click.Path(path_type=Path, file_okay=False),
    default=None,
    help=(
        "Override output.dir on the resolved JobSpec. The preflight "
        "manifest and (eventually) the M5 return-contract are written "
        "under this directory. Required when --resume is set: the "
        "resume branch locates the prior job's manifest under this dir."
    ),
)
@click.option(
    "--transport",
    "transport_kind",
    type=click.Choice(list(_TRANSPORT_KINDS)),
    default=None,
    help=(
        "Override transport.kind on the resolved JobSpec. "
        "``openai_compat`` (default, FR-022) routes through the T2 "
        "proxy; ``stub`` (FR-023) is the deterministic in-process "
        "transport used by tests and dry runs."
    ),
)
@click.option(
    "--reviewers",
    "reviewers",
    type=int,
    default=None,
    help=(
        "B-1 -- override the bare-review reviewer (worker) count. "
        "Integer in the inclusive range [2, 4] (legacy t2_preflight.sh "
        "AC-1.4 invariant). When omitted, the lens default (3 for "
        "bare-review) is preserved. workers.models is resized to match "
        "so the INV-005 model-pool guard admits the requested count."
    ),
)
@click.option(
    "--target-line-cap",
    "target_line_cap",
    type=int,
    default=None,
    help=(
        "B-2 -- override the target truncation line cap (legacy "
        "t2_preflight.sh --target-line-cap, default 4000). When omitted, "
        "the lens default (4000 for bare-review) is preserved. The value "
        "threads through to target.truncation.line_cap."
    ),
)
@click.option(
    "--timeout-sec",
    "timeout_sec",
    type=int,
    default=None,
    help=(
        "B-3 -- override the per-worker timeout in seconds (legacy "
        "t2_preflight.sh --timeout-sec / T2Timeout, default 180). When "
        "omitted, the 180s default is preserved. Applied to "
        "workers.timeout_sec and threaded into dispatch via worker_spec."
    ),
)
@click.option(
    "--label",
    "label",
    type=str,
    default=None,
    help=(
        "B-4 -- override the caller invocation label (legacy "
        "t2_preflight.sh --label), stamped onto per-reviewer output "
        "frontmatter via the recipe caller_label. When omitted, the "
        "default ``swarm-run-lens-<lens>`` label is preserved."
    ),
)
@click.option(
    "--force-relens",
    "force_relens",
    is_flag=True,
    default=False,
    help=(
        "T06.07 / FR-025 -- on resume, re-resolve the lens from the "
        "current LENSES registry instead of consuming the manifest's "
        "resolved_lens_entry snapshot. The default resume path is "
        "manifest-driven (INV-001 / INV-016) so registry edits made "
        "between runs are silently ignored; this flag is the opt-in "
        "override for operators who explicitly want the live lens "
        "values applied to the redispatched workers. The lens name + "
        "workers.count + transport.kind still come from the manifest; "
        "only the lens body (system prompt, user template, recipe, "
        "next-command template) is re-resolved. Requires --resume."
    ),
)
@click.option(
    "--detached",
    "detached",
    is_flag=True,
    default=False,
    help=(
        "T07.11 / FR-014 -- launch the run inside a detached tmux "
        "session named ``swarm-<job_id>`` so it survives caller exit "
        "(AC-008). Returns immediately after the session is launched, "
        "printing the job_id on stdout. The resolved JobSpec (with "
        "CLI overrides applied) is staged to "
        "``<output_dir>/.swarm-detached-spec.json`` and the child "
        "tmux process re-invokes ``swarm run`` against that snapshot. "
        "A job the first checks refuse is refused here with exit 1 "
        "and nothing is launched. "
        "Requires tmux on PATH and a resolvable output.dir; mutually "
        "exclusive with --resume. Use ``swarm attach <job_id>`` to "
        "re-attach and ``swarm kill <job_id>`` to terminate."
    ),
)
@click.option(
    "--tui",
    "tui",
    is_flag=True,
    default=False,
    help=(
        "INV-012 / FR-1 -- render a live Rich progress dashboard while "
        "Wave 1 dispatch runs on a non-daemon background thread. The main "
        "thread is the SOLE console writer (FR-1 single-writer topology): "
        "it tails ``execution-log.jsonl`` + ``.swarm-state.json`` from the "
        "``--output`` directory at 2/s and feeds the dashboard, while the "
        "dispatch worker routes ALL output through the filesystem logger. "
        "Fresh-run only (NOT supported with --resume) and requires a TTY "
        "(silently no-ops to the plain synchronous run on a non-TTY pipe). "
        "Mutually exclusive with --detached (the dashboard requires a "
        "foreground run)."
    ),
)
@auto_inject_guard_option
def run_cmd(
    spec_path: Optional[Path],
    stdin_mode: bool,
    lens: Optional[str],
    resume_job_id: Optional[str],
    target_path: Optional[Path],
    output_dir: Optional[Path],
    transport_kind: Optional[str],
    reviewers: Optional[int],
    target_line_cap: Optional[int],
    timeout_sec: Optional[int],
    label: Optional[str],
    force_relens: bool,
    detached: bool,
    tui: bool,
    auto_inject_guard: bool,
) -> None:
    """Run a swarm job: Wave 0 preflight -> Wave 1 dispatch (T03.01 / FR-001).

    Four mutually-exclusive input modes:

        * Positional ``SPEC_PATH`` -- a JobSpec JSON file on disk.
        * ``--stdin`` -- read the JobSpec JSON document from stdin.
        * ``--lens NAME`` -- shortcut for a single bundled lens.
          T03.08 / FR-020 expands the shortcut into a fully
          lens-defaulted JobSpec so a bare ``--lens NAME --target ...
          --output ...`` is preflight-valid without a spec file.
        * ``--resume JOB_ID`` -- T06.04 / FR-015 resume mode. Loads
          ``manifest.json`` from ``--output``, rehydrates the JobSpec
          via :func:`preflight.resume_mode` (lens snapshot taken
          verbatim per INV-001 / INV-016), skips succeeded workers via
          their on-disk meta sidecars, re-dispatches the remainder,
          re-runs Wave 2 normalize on the redispatched slots, and
          regenerates ``merged.md`` via :func:`reduce_wave3` with
          ``resume=True``.

    Flow (non-resume modes):

        1. Resolve the input mode into a JobSpec dict.
        2. Apply ``--target`` / ``--output`` / ``--transport``
           overrides on the dict in place.
        3. Run :func:`run_preflight` (Wave 0). On failure, emit the
           structured rule block on stderr and exit with
           :data:`EXIT_INVALID`. The INV-007 env-missing contract
           path (when written) is surfaced as the last stderr line.
        4. Run :func:`dispatch_wave1` (Wave 1) with the selected
           :class:`Transport`. The T03.01 path is a sequential
           reference body; T03.02 swaps in the real
           :class:`ParallelExecutor`-driven fan-out. With ``--tui`` on a
           TTY, this dispatch runs on a non-daemon background thread while
           the main thread renders a live progress dashboard by tailing
           ``execution-log.jsonl`` (fresh-run only; mutually exclusive
           with ``--detached``).
        5. Emit a return-contract stub on stdout (M5 replaces this
           with the full :class:`ResultContract` writer).
    """
    # Imports are deferred so the module load surface stays light and
    # circular-import-free; preflight + dispatch both pull in many
    # downstream pieces (schema, lenses, transports) that are not
    # needed for ``validate`` / ``validate-lenses`` invocations.
    from superclaude.cli.swarm.dispatch import dispatch_wave1
    from superclaude.cli.swarm.preflight import PreflightError, run_preflight

    # F-P2-1 -- ``--auto-inject-guard`` is threaded into ``run_preflight``
    # below so the FR-021 custom-prompt-dir reader can auto-prepend the
    # canonical §11.5 sentence to a legacy ``system.txt`` that lacks it.
    # The flag is a no-op on the lens-driven / inline-prompt paths.

    # T06.04 / FR-015 -- resume branch. Mutually exclusive with the
    # three preflight-driven input modes (spec_path / stdin / lens).
    # When --resume is set, the resume orchestrator owns the full
    # pipeline; preflight does not re-run (INV-001 / INV-016 -- the
    # manifest is the durable source-of-truth).
    if resume_job_id is not None:
        if any([spec_path is not None, stdin_mode, lens is not None]):
            click.echo(
                "swarm run --resume: --resume is mutually exclusive with "
                "SPEC_PATH, --stdin, and --lens",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        if detached:
            click.echo(
                "swarm run --resume: --resume is mutually exclusive with "
                "--detached (resume orchestrates its own pipeline inline)",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        # INV-012 / FR-3 -- --tui is not supported on the resume path in v1
        # (TUI wiring is fresh-run only). Reject the combination loudly here,
        # BEFORE _run_resume_branch runs, so the resume path never enters the
        # TUI poll loop and --tui is not silently ignored on a resume run.
        if tui:
            click.echo(
                "swarm run --tui: --tui is not supported with --resume "
                "(v1 scope = fresh-run only; resume does not enter the TUI loop)",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        if output_dir is None:
            click.echo(
                "swarm run --resume: --output <dir> is required to locate "
                "the prior job's manifest.json",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        click.get_current_context().with_resource(_claim_active_output(output_dir))
        _run_resume_branch(
            job_id=resume_job_id,
            output_dir=output_dir,
            transport_kind_override=transport_kind,
            force_relens=force_relens,
        )
        return  # _run_resume_branch raises click.exceptions.Exit on terminal status.

    # T06.07 / FR-025 -- --force-relens only has meaning under --resume;
    # outside that branch the manifest snapshot does not exist yet so the
    # flag is a no-op trap. Surface that as EXIT_USAGE with an actionable
    # diagnostic instead of silently ignoring the operator's intent.
    if force_relens:
        click.echo(
            "swarm run: --force-relens requires --resume; it re-resolves "
            "the lens from the current registry on the resume path only",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    mode, spec_dict = _resolve_input_mode(spec_path, stdin_mode, lens)

    # INV-012 / FR-3 -- --tui and --detached are mutually exclusive: the live
    # dashboard requires a foreground process to own the terminal, while
    # --detached returns immediately after launching a background tmux session.
    # This guard MUST fire BEFORE the ``if detached:`` branch (below the
    # option blocks, where it ``return``s before dispatch), so the
    # combination errors instead of silently launching detached and
    # ignoring --tui.
    if tui and detached:
        click.echo(
            "swarm run --tui: --tui is mutually exclusive with "
            "--detached (the live dashboard requires a foreground run)",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # Apply CLI overrides on the spec dict so the same internal
    # JobSpec is produced regardless of input mode. ``--target`` /
    # ``--output`` / ``--transport`` are operator ergonomics; the
    # canonical source-of-truth remains the spec dict feeding
    # preflight. Each override is no-op when not supplied.
    if not isinstance(spec_dict, dict):
        click.echo(
            f"swarm run: resolved spec must be a JSON object, got {type(spec_dict).__name__}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)
    if target_path is not None:
        spec_dict.setdefault("target", {})["path"] = str(target_path)
    if output_dir is not None:
        spec_dict.setdefault("output", {})["dir"] = str(output_dir)
    if transport_kind is not None:
        spec_dict.setdefault("transport", {})["kind"] = transport_kind

    # B-1 / AC-1.4 -- --reviewers overrides the worker (reviewer) count.
    # Legacy ``t2_preflight.sh`` required an integer in [2, 4]; mirror that
    # invariant here. ``workers.count`` is overridden in every input mode
    # (a legitimate operator ergonomic). ``workers.models``, however, is
    # resized to N placeholder slots ONLY in lens mode: there
    # ``_build_spec_from_lens`` already seeds ``workers.models`` with
    # ``lens-default-model-{i}`` placeholders (they never reach the wire),
    # so growing them to N slots is what lets the INV-005 model-pool guard
    # (preflight.py) admit ``count == 4`` instead of clamping it back to the
    # lens-default pool size of 3. In spec-file / --stdin mode the caller
    # supplies ``workers.models`` themselves (often REAL model IDs);
    # overwriting those with placeholders silently clobbered caller models
    # (Augment PR #178 MEDIUM), so we leave them intact and let the INV-005
    # warn-with-defaults guard clamp ``count`` to the real pool size if
    # ``--reviewers`` exceeds it. NOTE: the ``expand_lens_defaults``
    # ``count == 4`` reset (preflight.py:523) is test-only -- never invoked
    # on this inline ``run_preflight`` path (which calls
    # ``materialize_lens_defaults``), so no preflight tweak is needed.
    if reviewers is not None:
        if reviewers < 2 or reviewers > 4:
            click.echo(
                f"swarm run: --reviewers must be an integer in [2, 4] (got "
                f"{reviewers}); legacy AC-1.4 invariant",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_USAGE)
        workers_override = spec_dict.setdefault("workers", {})
        workers_override["count"] = reviewers
        if mode == "lens":
            workers_override["models"] = [
                f"{LENS_PLACEHOLDER_MODEL_PREFIX}{i}" for i in range(reviewers)
            ]

    # B-2 -- --target-line-cap overrides target truncation line_cap (legacy
    # ``t2_preflight.sh --target-line-cap``, default 4000). The value threads
    # straight through to ``target.truncation.line_cap`` and is NOT silently
    # overwritten: the preflight ``line_cap == 4000`` default-substitution
    # (preflight.py:527) lives in ``expand_lens_defaults``, which is test-only
    # and never runs on this inline ``run_preflight`` path, so a non-4000 user
    # value survives unchanged. ``materialize_lens_defaults`` does not touch
    # line_cap. (R2 B-2 honored; no accompanying preflight tweak required.)
    if target_line_cap is not None:
        spec_dict.setdefault("target", {}).setdefault("truncation", {})["line_cap"] = (
            target_line_cap
        )

    # B-3 -- --timeout-sec overrides the per-worker timeout (legacy
    # ``t2_preflight.sh --timeout-sec`` / ``T2Timeout``, default 180). Applied
    # to ``workers.timeout_sec`` here; Step 2.7 builds the inline ``worker_spec``
    # from this field and threads it into ``dispatch_wave1(worker_spec=...)`` so
    # the timeout actually reaches the §7 retry/timeout matrix (the pre-WS-0
    # inline dispatch passed no worker_spec, so the timeout was never honored).
    if timeout_sec is not None:
        spec_dict.setdefault("workers", {})["timeout_sec"] = timeout_sec

    # B-4 -- --label overrides the caller invocation label (legacy
    # ``t2_preflight.sh --label``), stamped onto per-reviewer output
    # frontmatter. It is applied to ``caller.invocation_label`` (the
    # canonical caller field) AND surfaced as ``normalization.recipe_args
    # .caller_label`` so the bare-review-v1 recipe (which reads
    # ``args.get("caller_label")`` at recipes/bare_review_v1.py:255) stamps it
    # when Step 2.7 threads ``recipe_args`` into ``normalize_wave2``. Only set
    # when supplied so the legacy empty-label default is preserved on omission.
    if label is not None:
        spec_dict.setdefault("caller", {})["invocation_label"] = label
        spec_dict.setdefault("normalization", {}).setdefault("recipe_args", {})[
            "caller_label"
        ] = label

    # A run needs a place for its results before any model is called: the
    # --output value (already copied into the job above), else the job's
    # output.dir. Trimmed only for this test; a valid name keeps its spaces.
    output_section = spec_dict.get("output")
    run_output_dir = (
        output_section.get("dir") if isinstance(output_section, dict) else None
    )
    if not isinstance(run_output_dir, str) or not run_output_dir.strip():
        click.echo(
            "swarm run: no output folder; pass --output <dir> or set "
            "output.dir in the job file",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # T07.11 / FR-014 -- detached branch. It sits below the option blocks
    # above, so the staged snapshot holds the same effective spec as an
    # inline run (overrides, --reviewers, --target-line-cap, --timeout-sec,
    # --label) and an out-of-range --reviewers is refused before launch.
    # The parent does not claim the output folder and runs no Wave 1: the
    # operator gets the job_id at once and the pipeline executes inside
    # the detached tmux session.
    if detached:
        # Stamp runtime.mode so the staged snapshot, manifest, and any
        # downstream consumer agree on the detached lifecycle.
        spec_dict.setdefault("runtime", {})["mode"] = "detached"
        # The child starts in the output folder, so a relative target or
        # prompt folder is made absolute here, against the caller's folder.
        # A missing, empty, absolute or non-string value is left as it is
        # (the schema check reports a malformed one).
        for holder, key in (
            (spec_dict.get("target"), "path"),
            (spec_dict, "custom_prompt_dir"),
        ):
            if isinstance(holder, dict):
                value = holder.get(key)
                if isinstance(value, str) and value and not Path(value).is_absolute():
                    holder[key] = str(Path.cwd() / value)
        _launch_detached_run(
            spec_dict=spec_dict,
            input_mode=mode,
            auto_inject_guard=auto_inject_guard,
        )
        return  # _launch_detached_run raises click.exceptions.Exit.

    # Acquire before preflight can create a manifest or failure contract. Click's
    # resource stack releases on every exit, after the TUI worker is joined.
    click.get_current_context().with_resource(_claim_active_output(run_output_dir))
    # Issue 1765, part 05 -- the start of this attempt, shared by the normal
    # ending and the two failed-start endings.
    run_started, run_started_clock = _utc_now_iso(), _monotonic()
    # An older done.json that is a folder can never be retired below, and by
    # then the checks have replaced the older job record or result file: so
    # refuse here, before anything in the folder is written.
    # shortcut: only the folder case is caught (not a file the system refuses
    # to delete, nor a swap after this test); upgrade when the checks of
    # run_preflight are split from its writes.
    stuck_done = Path(run_output_dir) / DONE_SENTINEL_FILENAME
    try:
        # Inside the try: a folder that may not be looked into raises here.
        if stuck_done.is_dir() and not stuck_done.is_symlink():
            click.echo(
                f"swarm run: cannot remove {stuck_done}: it is a folder", err=True
            )
            raise click.exceptions.Exit(EXIT_INVALID)
        preflight_result = run_preflight(
            spec_dict,
            output_dir=run_output_dir,
            auto_inject_guard=auto_inject_guard,
        )
    except PreflightError as err:
        _emit_preflight_failures(
            list(err.failures),
            env_missing_contract_path=err.env_missing_contract_path,
        )
        from superclaude.cli.swarm.preflight import ENV_MISSING_REASON, RULE_EMPTY_POOL

        empty_job = err.env_missing_job
        if (
            empty_job is not None
            and err.env_missing_contract_path
            and all(f.rule == RULE_EMPTY_POOL for f in err.failures)
        ):
            # Issue 1765, part 04 -- an empty model list alone is an accepted
            # ending: a failed result that counts every requested worker, the
            # final state and the completion file replace the hand-written
            # file. With any other failed rule the plain refusal above stays.
            from superclaude.cli.swarm.models import CallerMetadata, ContractTarget

            ended_dir = Path(err.env_missing_contract_path).parent
            try:
                (ended_dir / DONE_SENTINEL_FILENAME).unlink()
            except FileNotFoundError:
                pass
            except OSError as exc:
                click.echo(
                    f"swarm run: cannot remove {ended_dir / DONE_SENTINEL_FILENAME}: "
                    f"{exc}",
                    err=True,
                )
                raise click.exceptions.Exit(EXIT_INVALID)
            lens_name = empty_job.lens or ""
            failed_result = _finish_failed_start(
                workers_requested=int(empty_job.workers.count or 0),
                mode=empty_job.amalgamation_mode,
                status_policy=empty_job.status_policy,
                output_dir=ended_dir,
                job_id=empty_job.job_id,
                lens=lens_name,
                lens_source=(
                    ("custom" if lens_name == "custom" else "registry")
                    if lens_name
                    else ""
                ),
                caller=empty_job.caller,
                target=ContractTarget(
                    path=empty_job.target.path,
                    checksum="",
                    truncated=False,
                    truncation_line_cap=empty_job.target.truncation.line_cap,
                ),
                caller_metadata=CallerMetadata(),
                on_completion=empty_job.runtime.on_completion,
                # Raised before the job record and the logs exist: only the
                # state file is this run's, so no older job's file is named.
                run_files=[ended_dir / SWARM_STATE_FILENAME],
                started=run_started,
                started_clock=run_started_clock,
                extra={
                    "reason": ENV_MISSING_REASON,
                    "preflight_failures": [
                        {
                            "rule": f.rule,
                            "path": f.path,
                            "message": f.message,
                            "reason": f.reason,
                        }
                        for f in err.failures
                    ],
                },
            )
            # Issue 1765, part 05 -- exit 1 as before, after the status line.
            _exit_run(failed_result, ended_dir)
        raise click.exceptions.Exit(EXIT_INVALID)
    except OSError as err:
        # output.dir of a job file can name an existing file (--output cannot).
        click.echo(
            f"swarm run: cannot use output folder {run_output_dir}: {err}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_INVALID)

    # Issue 1765, part 04 -- the job is accepted: an older done.json in the
    # folder is retired before any state is written, as resume does. The new
    # job record is already written by then. A refused run never gets here.
    if preflight_result.manifest_path:
        older_done = (
            Path(preflight_result.manifest_path).parent / DONE_SENTINEL_FILENAME
        )
        try:
            older_done.unlink()
        except FileNotFoundError:
            pass
        except OSError as exc:
            click.echo(f"swarm run: cannot remove {older_done}: {exc}", err=True)
            raise click.exceptions.Exit(EXIT_INVALID)

    # Wave 1 -- dispatch. The transport selector is the resolved
    # JobSpec ``transport.kind``; T03.05 / T03.07 land the concrete
    # implementations. The T03.01 wiring path passes ``transport=None``
    # so the dispatch wave is a no-op while the call site is in place;
    # tests inject a real :class:`Transport` via ``--transport stub``
    # once T03.07 lands.
    #
    # T03.10 / FR-045 -- when an output directory is in play, instantiate
    # the dual-format Logger so dispatch emits ``execution-log.jsonl``
    # (canonical, append-only) and ``execution-log.md`` (human-readable)
    # side-by-side. The two files are siblings of ``manifest.json``
    # inside ``--output``; preflight has already mkdir'd the directory.
    logger: Optional["Logger"] = None
    # F-P3-3 -- the output root for the durable ``.swarm-state.json``: the
    # folder of the job record (``--output``, else the job's ``output.dir``;
    # same gate as the manifest / logger). A run without a folder is refused
    # above, so ``None`` is only the value before the job record is read.
    state_output_dir: Optional[Path] = None
    if preflight_result.manifest_path:
        from superclaude.cli.swarm.logging_ import Logger as _Logger

        manifest_dir = Path(preflight_result.manifest_path).parent
        state_output_dir = manifest_dir
        logger = _Logger(
            jsonl_path=manifest_dir / "execution-log.jsonl",
            md_path=manifest_dir / "execution-log.md",
            # F-P3-6 -- pass the ``--output`` root so the logger confines both
            # log paths via ``confine_path`` at construction (NFR-013 / AC-014);
            # the production path previously omitted ``output_dir``, bypassing
            # the confinement branch entirely.
            output_dir=manifest_dir,
        )
        # F-P3-3 -- persist the post-preflight state so ``swarm status`` and
        # the resume reader observe ``preflight_ok`` immediately after Wave 0,
        # even if the process dies before dispatch. The in-memory
        # ``preflight_result.state`` is already stamped ``preflight_ok``.
        _write_swarm_state(
            state_output_dir,
            preflight_result.state.state,
            preflight_result.manifest.job_id,
        )

    # F-P3-1 -- construct the concrete transport before dispatch. Passing
    # ``transport=None`` here is the historical no-op (dispatch returns an
    # empty list, so ``swarm run`` recorded the transport kind but never
    # fanned out a single worker). The resolver builds a deterministic
    # ``StubTransport`` for ``stub`` and, for ``openai_compat``, transports
    # bound to the proxy variables the job names and to the job's real model
    # names (the ``T2Model0N`` env slots when the job names none).
    from superclaude.cli.swarm.models import from_dict as _from_dict
    from superclaude.cli.swarm.transports.openai_compat import TransportEnvError

    # Built before the transport: a start that cannot build its transport
    # still needs the job's merge mode, status rule and completion switch.
    inline_job = _from_dict(JobSpec, spec_dict)

    resolved_transport_kind = preflight_result.manifest.preflight.transport_kind
    workers_section = (
        spec_dict.get("workers", {}) if isinstance(spec_dict, dict) else {}
    )
    resolved_models = (
        workers_section.get("models", []) if isinstance(workers_section, dict) else []
    )
    # Resolve sampling params from the JobSpec workers section so they actually
    # reach the transport (previously the schema-validated workers.temperature was
    # never forwarded -- the transport always used its 0.2 constructor default,
    # which 400s for temperature=1-only models like kimi-k2.7-code).
    resolved_temperature = (
        workers_section.get("temperature")
        if isinstance(workers_section, dict)
        else None
    )
    try:
        # Per-slot factory enables heterogeneous multi-model fan-out: each
        # worker slot binds to a distinct model of the pool (openai_compat).
        # ``read_env`` runs eagerly inside the factory builder, so an
        # incomplete env contract still surfaces here (before dispatch).
        run_transport_factory = _resolve_run_transport_factory(
            resolved_transport_kind,
            models=resolved_models,
            workers_requested=preflight_result.manifest.preflight.workers_requested,
            temperature=resolved_temperature,
            # The job's own variable names, as the first checks saved them.
            proxy_url_env=preflight_result.manifest.accepted_base_url_env,
            proxy_key_env=preflight_result.manifest.accepted_api_key_env,
        )
    except (TransportEnvError, ModelPoolTooSmallError) as exc:
        shown = _without_custom_env_names(
            exc,
            preflight_result.manifest.accepted_base_url_env,
            preflight_result.manifest.accepted_api_key_env,
        )
        click.echo(
            f"swarm run: cannot construct {resolved_transport_kind!r} "
            f"transport -- {shown}",
            err=True,
        )
        # Issue 1765, part 04 -- the run was accepted, so it gets an ending:
        # a failed result, the final state and (when the job allows it) the
        # completion file. No worker file is written and nothing is sent.
        if state_output_dir is not None:
            manifest = preflight_result.manifest
            failed_result = _finish_failed_start(
                workers_requested=manifest.preflight.workers_requested,
                mode=inline_job.amalgamation_mode,
                status_policy=inline_job.status_policy,
                output_dir=state_output_dir,
                job_id=manifest.job_id,
                lens=manifest.resolved_lens_entry.name,
                lens_source=manifest.lens_source or "",
                caller=manifest.caller,
                target=manifest.target,
                caller_metadata=preflight_result.caller_metadata,
                on_completion=inline_job.runtime.on_completion,
                run_files=[
                    Path(preflight_result.manifest_path),
                    state_output_dir / SWARM_STATE_FILENAME,
                ],
                started=run_started,
                started_clock=run_started_clock,
                # The printed line is gone with a background session: keep
                # the cause (already free of job-chosen names) in the result.
                extra={"reason": "transport-unavailable", "detail": str(shown)},
            )
            # Issue 1765, part 05 -- exit 1 as before, after the status line.
            _exit_run(failed_result, state_output_dir)
        raise click.exceptions.Exit(EXIT_INVALID)

    # F-P3-3 -- transition to ``dispatching`` before Wave 1 fans out, so a
    # crash mid-dispatch leaves the state file at ``dispatching`` (not the
    # stale ``preflight_ok``) for resume / status triage.
    if state_output_dir is not None:
        _write_swarm_state(
            state_output_dir,
            "dispatching",
            preflight_result.manifest.job_id,
        )

    # WS-0 (B-5) -- assemble the worker prompt + worker_spec from the resolved
    # spec so the inline path feeds workers the real review instruction and the
    # --timeout-sec budget (the pre-WS-0 stub dispatched with prompt="" and
    # worker_spec=None). For --transport stub the prompt is ignored (canned
    # bodies); for openai_compat it carries the lens system fragment + the
    # truncated target between the <<<TARGET>>> delimiters.
    assembled_prompt = _assemble_inline_prompt(
        inline_job, _read_truncated_target(inline_job)
    )

    # INV-012 / FR-1 / FR-2 / FR-5 / FR-6 -- Approach A: when --tui is active on
    # a TTY AND an --output directory exists (so there is an execution-log.jsonl
    # + .swarm-state.json to tail), run the blocking dispatch_wave1 call on a
    # NON-DAEMON background thread while the MAIN thread renders the live
    # dashboard. The worker routes ALL output through the filesystem Logger;
    # only the main thread touches the Console (FR-1 single-writer topology).
    # When the gate is closed (no --tui, non-TTY, or no --output) the existing
    # fully-synchronous call runs BYTE-IDENTICALLY -- no thread, no tail loop,
    # no Rich/TUI import side effects (FR-2). dispatch_wave1's signature is
    # unchanged (C3 / AC-004 / NFR-001); the poll loop lives here in the caller.
    from superclaude.cli.swarm.tui import TUI, should_enable_tui

    _tui_active = should_enable_tui(tui, sys.stdout) and state_output_dir is not None
    if not _tui_active:
        # FR-2 byte-identical fallback: the pre-existing synchronous dispatch.
        worker_results = dispatch_wave1(
            preflight_result,
            transport_for_slot=run_transport_factory,
            prompt=assembled_prompt,
            worker_spec=inline_job.workers,
            logger=logger,
        )
    else:
        import threading

        from superclaude.cli.swarm.state import read_state

        # Result-box + exception-box: the non-daemon worker writes its return
        # value (or captured BaseException) into these single-key dicts; the
        # main thread reads them AFTER join() (mirrors the pipeline executor
        # result-box pattern, with daemon flipped to False per FR-5).
        result_box: dict = {}
        exc_box: dict = {}

        def _dispatch_worker() -> None:
            # FR-1: the worker NEVER touches the Console -- it writes solely
            # through the filesystem Logger. Any BaseException is captured and
            # re-raised on the main thread AFTER tui.stop() (FR-5), preserving
            # the existing PreflightError / Exit / EXIT_* semantics.
            try:
                result_box["v"] = dispatch_wave1(
                    preflight_result,
                    transport_for_slot=run_transport_factory,
                    prompt=assembled_prompt,
                    worker_spec=inline_job.workers,
                    logger=logger,
                )
            except BaseException as exc:  # noqa: BLE001 -- re-raised on main thread
                exc_box["e"] = exc

        dispatch_thread = threading.Thread(
            target=_dispatch_worker, name="swarm-wave1", daemon=False
        )
        tui_obj: Optional[TUI] = None
        interrupted = False
        tui_exc: Optional[BaseException] = None
        dispatch_thread.start()
        try:
            tui_obj = TUI()
            tui_obj.start()
            offset = 0
            state = None
            events = []
            iterations = 0
            # FR-4 anti-spin ceiling: None = unbounded in production (exit when
            # the worker dies); a small injected int in tests proves the render
            # spin is bounded. Guards ONLY the render loop -- join() below still
            # drains the non-daemon worker (ceiling never truncates the worker).
            max_iterations = _TUI_POLL_MAX_ITERATIONS
            # FR-1: capture the main thread identity once so each poll iteration
            # can assert tui.update is invoked on the main thread (single-writer
            # Console topology) -- caller-side, keeping tui.py unchanged (G4).
            main_ident = threading.get_ident()
            # Do-while render: always render at least once (even if the worker
            # finishes before the first poll), then re-check liveness AFTER the
            # render so the terminal frame is drawn before the loop exits.
            while True:
                try:
                    state = read_state(state_output_dir / SWARM_STATE_FILENAME)
                    events, offset = _tail_events(
                        state_output_dir / EXECUTION_LOG_JSONL_FILENAME, offset
                    )
                except Exception:
                    # FR-5: reader glitches must not bypass the post-loop worker
                    # exception re-raise. Keep the last-good snapshot and still
                    # run liveness / sleep below (no busy-spin continue).
                    pass
                # FR-1: assert the single-writer invariant immediately before
                # EACH tui.update so any regression that drove rendering off the
                # main thread fails loudly. Runs outside the render-glitch guard
                # below so the AssertionError is never silently swallowed.
                assert threading.get_ident() == main_ident, (
                    "FR-1 violation: tui.update must run on the main thread "
                    "(single-writer Console topology)"
                )
                try:
                    tui_obj.update(state, events)
                except Exception:
                    # FR-1 render-glitch latch: a render error must never abort
                    # the run. (KeyboardInterrupt is BaseException, not Exception,
                    # so SIGINT still propagates through to the finally / FR-6.)
                    pass
                if not dispatch_thread.is_alive():
                    break
                iterations += 1
                if max_iterations is not None and iterations >= max_iterations:
                    break
                time.sleep(_TUI_POLL_INTERVAL_SEC)
        except KeyboardInterrupt:
            # FR-6 SIGINT path: record it so we can surface a DETERMINISTIC
            # SIGINT exit (128+2=130) AFTER the finally restores the terminal
            # and drains the worker. We do NOT swallow it silently (unlike the
            # read-only status --watch loop) -- a mutating run must reflect the
            # interruption in its exit code.
            interrupted = True
        except Exception as exc:  # noqa: BLE001 -- surfaced AFTER the worker check
            # FR-5: a TUI-side error (e.g. Rich Live startup failing on an odd
            # terminal, or the FR-1 main-thread AssertionError) must NOT mask a
            # concurrent worker crash. Capture it and let the post-loop block
            # apply the precedence worker-crash -> SIGINT -> TUI-error below, so
            # exc_box still dominates and this error is re-raised (never
            # swallowed) only when no worker crash / interrupt occurred.
            tui_exc = exc
        finally:
            # FR-6: tui.stop() ALWAYS runs first (idempotent, tui.py:230-234) so
            # the terminal is restored on the clean / exception / SIGINT paths.
            # Then join() the non-daemon worker so execution-log.jsonl is fully
            # flushed before the process can exit (FR-5 anti-truncation).
            try:
                if tui_obj is not None:
                    tui_obj.stop()
            finally:
                dispatch_thread.join()
        # FR-5: re-raise any captured worker exception AFTER tui.stop(), so the
        # ORIGINAL exception/traceback reaches Click (unmasked) with the
        # terminal already restored. This dominates a concurrent SIGINT.
        if "e" in exc_box:
            raise exc_box["e"]
        if interrupted:
            # tui.stop() + join() have already run; surface SIGINT as exit 130.
            raise click.exceptions.Exit(130)
        if tui_exc is not None:
            # FR-5: no worker crash and no SIGINT -> surface the TUI-side error
            # unmasked (it was deferred behind the exc_box check above so a
            # worker crash would have dominated).
            raise tui_exc
        # No exception: re-bind worker_results VERBATIM from the result-box so
        # the downstream normalize/reduce/len(worker_results) continuation is
        # byte-equivalent to the synchronous path.
        worker_results = result_box["v"]

    # WS-0 (B-5 HEADLINE) -- replace the T03.01 dispatch-only stub with the full
    # post-dispatch pipeline, mirroring the resume branch: stamp the NET-NEW
    # per-reviewer output paths (nothing else does on a fresh run), run
    # normalize_wave2 (recipe ``bare-review-v1``) to write the normalized
    # per-reviewer bodies to ``final_path``, then reduce_wave3 -- which emits
    # ``return-contract.yaml`` via its INTERNAL emit_contract (reduce.py:722).
    # We do NOT add a separate emit_contract call: the resume branch we mirror
    # calls only reduce_wave3, and a redundant explicit call would double-emit.
    # The contract is enriched with the lens ``suspect``/``tier`` (caller_metadata)
    # and the ``--suspect-source`` recommended-next-command so the bare-review
    # return contract is complete (closing the R3 §1.4 inline-vs-resume asymmetry).
    recipe_name = inline_job.normalization.recipe
    result_contract = None
    if state_output_dir is not None and recipe_name:
        from superclaude.cli.swarm.normalize import normalize_wave2
        from superclaude.cli.swarm.reduce import reduce_wave3

        stamped_workers = _stamp_inline_worker_paths(
            worker_results,
            state_output_dir,
            inline_job.output.lens_name or (lens or ""),
            inline_job.output.filename_template,
            retain_raw=inline_job.normalization.on_parse_error.retain_raw,
        )
        # normalize_wave2 forwards a single recipe_args dict to every worker; the
        # bare-review-v1 recipe reads target / target_checksum / caller_label from
        # it (per-worker model_id is uniform on the single-model stub / parity
        # path). caller_label arrives via spec ``normalization.recipe_args`` (the
        # --label override); target + checksum are supplied here from preflight.
        recipe_args = _normalization_recipe_args(
            inline_job, preflight_result.manifest.preflight.target_checksum
        )
        normalized_workers = normalize_wave2(
            stamped_workers,
            recipe_name=recipe_name,
            recipe_args=recipe_args,
            schema_version=inline_job.normalization.schema_version,
            salvage_enabled=inline_job.normalization.on_parse_error.salvage,
        )
        # PG2 C1 -- populate the recommended-next-command substitutions from the
        # succeeded reviewers' final_paths so the contract carries a COPY-PASTEABLE
        # ``/sc:adversarial --compare ... --suspect-source ...`` (the bare-review
        # hand-off purpose). Mirrors legacy ``t2_normalize.py:293-295``: compare =
        # ``<existing-review>`` + the success paths; suspect = the success paths (or
        # ``<no-bare-files>`` when none succeeded). Any caller-supplied substitution
        # in the spec still wins (setdefault). Without this the lens template's
        # ``{compare_files}``/``{suspect_files}`` placeholders render unsubstituted.
        succeeded_final_paths = [
            w.final_path
            for w in normalized_workers
            if w.status == "success" and w.final_path
        ]
        next_cmd_subs = dict(
            preflight_result.manifest.recommended_next_command_substitutions or {}
        )
        next_cmd_subs.setdefault(
            "suspect_files",
            ",".join(succeeded_final_paths)
            if succeeded_final_paths
            else "<no-bare-files>",
        )
        next_cmd_subs.setdefault(
            "compare_files",
            ",".join(["<existing-review>", *succeeded_final_paths]),
        )
        next_cmd_template = (
            preflight_result.manifest.recommended_next_command_template or ""
        )
        if (
            preflight_result.manifest.resolved_lens_entry.name == "refactor-find"
            and next_cmd_template
            == LENSES["refactor-find"].recommended_next_command_template
            and "compare_files"
            not in (
                preflight_result.manifest.recommended_next_command_substitutions or {}
            )
        ):
            # Only the bundled refactor-find handoff compares generated reports
            # alone. Caller templates/substitutions and sibling lenses stay intact.
            from shlex import quote

            usable = (
                2 <= len(succeeded_final_paths) <= 10
                and len(succeeded_final_paths)
                == sum(w.status == "success" for w in normalized_workers)
                and all(
                    "," not in path and Path(path).is_file()
                    for path in succeeded_final_paths
                )
            )
            if usable:
                try:
                    for path in succeeded_final_paths:
                        with Path(path).open("rb") as report:
                            report.read(1)
                except OSError:
                    usable = False
            if usable:
                next_cmd_subs["compare_files"] = quote(",".join(succeeded_final_paths))
            else:
                # An invalid suggestion must not change status or discard reports.
                next_cmd_template = ""
        started, finished, elapsed_ms = _attempt_times(run_started, run_started_clock)
        result_contract = reduce_wave3(
            normalized_workers,
            mode=inline_job.amalgamation_mode,
            output_dir=state_output_dir,
            workers_requested=(preflight_result.manifest.preflight.workers_requested),
            status_policy=inline_job.status_policy,
            job_id=preflight_result.manifest.job_id,
            lens=preflight_result.manifest.resolved_lens_entry.name,
            lens_source=preflight_result.manifest.lens_source or "",
            caller=preflight_result.manifest.caller,
            target=preflight_result.manifest.target,
            caller_metadata=preflight_result.caller_metadata,
            recommended_next_command_template=next_cmd_template,
            recommended_next_command_substitutions=next_cmd_subs,
            resume=False,
            started=started,
            finished=finished,
            elapsed_ms=elapsed_ms,
        )

    # F-P3-3 -- flip ``terminal`` AFTER the reduce wave (the stub flipped it
    # immediately after dispatch). ``swarm status`` / ``swarm kill`` see
    # completion only once the contract + normalized bodies are on disk.
    # ``done.json`` is published only after both the result and the terminal
    # state are durable; the no-reduction path has no contract and must not
    # manufacture completion (``_finish_run`` keeps both rules).
    if state_output_dir is not None:
        _finish_run(
            result_contract,
            state_output_dir,
            preflight_result.manifest.job_id,
            inline_job.runtime.on_completion,
        )

    # Single grep-friendly success line -- preserved verbatim so the documented
    # stdout signature (and the e2e tests pinning it) stays stable.
    click.echo(
        f"swarm run: dispatched job (mode={mode}, "
        f"workers={preflight_result.manifest.preflight.workers_requested}, "
        f"results={len(worker_results)})"
    )
    _exit_run(result_contract, state_output_dir)


# ---------------------------------------------------------------------------
# T06.04 / FR-015 -- ``swarm run --resume`` end-to-end orchestration.
#
# The resume branch is intentionally implemented as a self-contained helper
# rather than threaded through the preflight-driven ``run_cmd`` body. The
# distinction is structural: preflight runs once at job-acceptance time and
# stamps ``manifest.json`` as the durable source-of-truth (INV-001 / INV-016);
# resume MUST NOT re-run preflight because doing so would re-consult the live
# LENSES registry and break the manifest-as-source-of-truth invariant. The
# resume orchestrator therefore reads the manifest, rehydrates the JobSpec
# via :func:`preflight.resume_mode` (no live LENSES lookup), and drives
# dispatch + normalize + reduce directly.
#
# Slot-state discovery:
#   The dispatcher writes a ``*.meta.json`` sidecar per worker (see
#   :func:`normalize._emit_meta`). The filename encodes the slot index in
#   the ``-NN-`` position derived from ``OutputSpec.filename_template``
#   (``{lens}-{index:02d}-{model_slug}.md`` → ``…-NN-….meta.json``).
#   ``discover_succeeded_slots`` parses the filename, reads the sidecar's
#   ``status`` field, and returns a ``{slot_index: WorkerResult}`` map for
#   workers whose status survived to ``success``. Workers whose sidecars
#   are missing or report a non-success status are scheduled for redispatch.
#
# Redispatch:
#   The orchestrator builds a synthetic :class:`PreflightResult` whose
#   ``workers_requested`` is the count of remaining slots, then calls
#   :func:`dispatch_wave1`. The returned :class:`WorkerResult` list is
#   reindexed onto the original slot positions so subsequent normalize /
#   reduce / merge stages see slot-aligned indices. The synthetic manifest
#   preserves ``resolved_lens_entry`` and ``preflight.transport_kind`` from
#   the original manifest verbatim (INV-016).
# ---------------------------------------------------------------------------


# Slot-index pattern: filenames produced by the canonical
# ``{lens}-{index:02d}-{model_slug}.md`` template land at
# ``…-NN-….meta.json``. The capture group extracts the slot index; the
# trailing slug is non-greedy so multi-segment model slugs (``-1-5-pro``)
# still match a single ``NN`` pair at the leftmost position.
_META_SLOT_INDEX_RE: re.Pattern[str] = re.compile(r"-(\d+)-[^/\\]+\.meta\.json$")


def discover_succeeded_slots(
    output_dir: Path,
    workers_requested: int,
    *,
    lens_name: Optional[str] = None,
    filename_template: Optional[str] = None,
) -> dict[int, WorkerResult]:
    """T06.04 -- scan ``output_dir`` for succeeded worker meta sidecars.

    Returns ``{slot_index: WorkerResult}`` for successful confined sidecars.
    With saved naming policy, match each original slot against that template
    and the historical canonical layout, including nested paths. Reject
    multiple slot matches and duplicate successful sidecars rather than guess.
    Two-argument callers retain the top-level historical numeric parser.
    Slots outside ``[0, workers_requested)`` are ignored.

    The reconstructed :class:`WorkerResult` carries:

        * ``index`` -- the slot the sidecar names.
        * ``meta_path`` -- absolute path to the on-disk sidecar.
        * ``final_path`` -- absolute path to the sibling
          ``…-NN-….final.md`` body when it is a regular file; empty
          string when absent and the sidecar reports no positive bytes.
          A non-file final or a missing positive-byte final is rejected
          as contradictory completed evidence.
        * ``raw_path`` -- absolute path to the sibling
          ``…-NN-….raw.md`` when it exists.
        * ``status`` -- ``"success"`` (the only branch admitted here).
        * ``model_label`` -- harvested from the model-slug segment of
          the filename so merge provenance survives resume.
        * ``bytes`` -- mirrored from the sidecar's ``bytes`` field.

    Args:
        output_dir: the original job's output directory. Must contain
            ``manifest.json`` and any per-worker sidecars. The function
            tolerates a missing directory (returns ``{}``) so a clean
            preflight that crashed before any worker landed surfaces
            as "redispatch everything".
        workers_requested: N from ``manifest.preflight.workers_requested``.
            Sidecars naming a slot outside ``[0, N)`` are ignored.

    Returns:
        Mapping from slot index to :class:`WorkerResult`. Empty when no
        sidecar reports success.
    """
    from superclaude.cli.swarm.preflight import worker_file_patterns
    from superclaude.cli.swarm.state import confine_path

    succeeded: dict[int, WorkerResult] = {}
    patterns: list[tuple[int, re.Pattern[str]]] = []
    if lens_name is not None:
        patterns = worker_file_patterns(
            output_dir, workers_requested, lens_name, filename_template
        )
    if not output_dir.is_dir():
        return succeeded
    for candidate in sorted(output_dir.rglob("*")):
        # Check directory symlinks too: rglob does not traverse them.
        confine_path(candidate, output_dir)
        if not candidate.name.endswith(".meta.json"):
            continue
        relative = candidate.relative_to(output_dir).as_posix()
        identities: dict[int, str] = {}
        if lens_name is not None:
            for index, pattern in patterns:
                match = pattern.fullmatch(relative)
                if match:
                    identities.setdefault(
                        index, match.groupdict().get("slug") or f"slot{index:02d}"
                    )
        elif candidate.parent == output_dir:
            match = _META_SLOT_INDEX_RE.search(candidate.name)
            if match:
                identities[int(match.group(1))] = candidate.name[
                    match.end(1) + 1 : -len(".meta.json")
                ]
        if not identities:
            continue
        if len(identities) != 1:
            raise ValueError("ambiguous worker slot identity")
        slot_index, slug_tail = identities.popitem()
        if slot_index < 0 or slot_index >= workers_requested:
            continue
        meta_file = confine_path(candidate, output_dir)
        try:
            payload = json.loads(meta_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            # Corrupt or unreadable sidecar -- treat as "not succeeded"
            # so the slot is redispatched. Defensive: do not crash the
            # whole resume on a single bad file.
            continue
        if not isinstance(payload, dict):
            continue
        if payload.get("status") != "success":
            continue

        stem = meta_file.name[: -len(".meta.json")]
        final_candidate = confine_path(
            meta_file.parent / f"{stem}.final.md", output_dir
        )
        raw_candidate = confine_path(meta_file.parent / f"{stem}.raw.md", output_dir)
        if slot_index in succeeded:
            raise ValueError("ambiguous duplicate worker slot sidecars")
        bytes_written = payload.get("bytes", 0)
        try:
            bytes_int = int(bytes_written)
        except (TypeError, ValueError):
            bytes_int = 0
        final_is_file = final_candidate.is_file()
        if not final_is_file and (final_candidate.exists() or bytes_int > 0):
            raise ValueError("completed worker final output is not a regular file")
        for flag in ("final_emitted", "raw_retained"):
            if flag in payload and not isinstance(payload[flag], bool):
                raise ValueError("invalid worker output presence metadata")
        # New sidecars distinguish this attempt from older retained siblings.
        # Missing flags preserve historical zero-byte/file-existence recovery.
        final_present = final_is_file and payload.get("final_emitted", True)
        raw_present = raw_candidate.is_file() and payload.get("raw_retained", True)
        succeeded[slot_index] = WorkerResult(
            index=slot_index,
            path=str(final_candidate) if final_present else "",
            raw_path=str(raw_candidate) if raw_present else "",
            meta_path=str(meta_file),
            final_path=str(final_candidate) if final_present else "",
            model_id=slug_tail,
            model_label=slug_tail,
            bytes=bytes_int,
            status="success",
        )
    return succeeded


def _prior_resume_context(output_dir: Path, job_id: str) -> dict[str, Any]:
    """Load only well-shaped context from a same-job historical contract."""
    import yaml

    try:
        prior = yaml.safe_load(
            (output_dir / "return-contract.yaml").read_text(encoding="utf-8")
        )
    except (OSError, UnicodeError, yaml.YAMLError):
        return {}
    if (
        not isinstance(prior, dict)
        or prior.get("job_id") != job_id
        or prior.get("contract_version") != "1.0"
    ):
        return {}
    context: dict[str, Any] = {}
    for name in ("lens", "lens_source", "recommended_next_command"):
        value = prior.get(name)
        if isinstance(value, str):
            context[name] = value
    shapes = {
        "caller": {
            "skill": (str, type(None)),
            "skill_version": (str, type(None)),
            "invocation_label": (str,),
            "kind": (str,),
        },
        "caller_metadata": {"suspect": (bool,), "tier": (str,)},
        "target": {
            "path": (str,),
            "checksum": (str,),
            "truncated": (bool,),
            "truncation_line_cap": (int,),
        },
    }
    for name, shape in shapes.items():
        value = prior.get(name)
        if isinstance(value, dict) and all(
            key in value and type(value[key]) in types for key, types in shape.items()
        ):
            context[name] = {key: value[key] for key in shape}
    if context.get("caller", {}).get("kind") not in ("cli", "claude", "subprocess"):
        context.pop("caller", None)
    if context.get("lens_source") not in ("", "registry", "custom"):
        context.pop("lens_source", None)
    return context


def _run_resume_branch(
    *,
    job_id: str,
    output_dir: Path,
    transport_kind_override: Optional[str],
    force_relens: bool = False,
) -> None:
    """T06.04 -- orchestrate ``swarm run --resume <job_id>``.

    Steps:

        1. Locate ``<output_dir>/manifest.json`` and rehydrate the
           :class:`JobSpec` via :func:`preflight.resume_mode` (INV-001
           manifest source-of-truth; live LENSES never consulted).
        2. Validate ``manifest.job_id == job_id`` so a wrong-job-id
           invocation is surfaced as :data:`EXIT_USAGE` instead of
           silently rewriting the wrong output directory.
        3. Discover succeeded slots from per-worker sidecars; remaining
           slots are the redispatch set.
        4. Build a synthetic :class:`PreflightResult` carrying
           ``workers_requested=len(remaining)`` plus the original
           manifest's ``resolved_lens_entry`` and ``preflight.target_checksum``
           verbatim so dispatch + downstream stages see an INV-016-aligned
           view of the lens binding.
        5. Call :func:`dispatch_wave1` for the remaining slots. Reindex
           the returned :class:`WorkerResult` instances to the original
           slot positions so merge provenance respects slot order.
        6. Call :func:`normalize_wave2` on the redispatched workers only
           (succeeded workers already have on-disk meta + final bodies).
        7. Combine succeeded + redispatched, sort by slot index, and
           call :func:`reduce_wave3` with ``resume=True`` so a stale
           ``merged.md`` from the crashed prior run is deleted before
           the regenerated body lands (INV-010 / T06.02).
        8. Emit a grep-friendly success line on stdout (mode=resume,
           workers, skipped, redispatched counts) and exit with the
           code of the resumed result's status (:func:`_exit_run`).

    Args:
        job_id: the prior job identifier the operator wants to resume.
            Must match :attr:`Manifest.job_id`.
        output_dir: directory containing the prior job's
            ``manifest.json`` and per-worker sidecars.
        transport_kind_override: optional ``--transport`` override.
            When omitted, the manifest's recorded ``transport_kind``
            is used (INV-016 source-of-truth). When supplied, the
            override wins so operators can switch transport between
            runs without re-creating the manifest.
        force_relens: T06.07 / FR-025 opt-in. When ``True``, the
            rehydrated JobSpec AND the synthetic manifest's
            ``resolved_lens_entry`` are taken from the live LENSES
            registry instead of the persisted snapshot, so the
            redispatched workers see the freshly-edited lens body
            (system prompt, user template, recipe, next-command
            template). The lens NAME, ``workers_requested``, and
            ``transport_kind`` still come from the manifest; only the
            lens body is re-resolved. Surfaces an EXIT_USAGE error
            when the lens name is no longer registered.
    """
    # Issue 1765, part 05 -- the start of the resumed attempt only; the first
    # attempt's times are not reused.
    resume_started, resume_started_clock = _utc_now_iso(), _monotonic()
    from superclaude.cli.swarm.dispatch import dispatch_wave1
    from superclaude.cli.swarm.models import (
        Manifest as _Manifest,
    )
    from superclaude.cli.swarm.models import (
        PreflightSummary as _PreflightSummary,
    )
    from superclaude.cli.swarm.models import (
        SwarmState as _SwarmState,
    )
    from superclaude.cli.swarm.normalize import normalize_wave2
    from superclaude.cli.swarm.preflight import (
        PreflightResult as _PreflightResult,
    )
    from superclaude.cli.swarm.preflight import (
        ResumeDelimitersError,
        resume_mode,
    )
    from superclaude.cli.swarm.reduce import reduce_wave3

    output_path = Path(output_dir)
    manifest_path = output_path / "manifest.json"
    if not manifest_path.is_file():
        click.echo(
            f"swarm run --resume: manifest.json not found under {output_path}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # Load the manifest into a Manifest dataclass (for downstream
    # synthetic-PreflightResult construction) AND rehydrate a JobSpec
    # via resume_mode (for normalization recipe + amalgamation_mode).
    try:
        manifest_payload = manifest_path.read_text(encoding="utf-8")
        manifest_dict = json.loads(manifest_payload)
    except (OSError, json.JSONDecodeError) as exc:
        click.echo(
            f"swarm run --resume: cannot read manifest at {manifest_path}: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    from superclaude.cli.swarm.models import from_dict as _from_dict

    try:
        manifest_obj: _Manifest = _from_dict(_Manifest, manifest_dict)
    except (TypeError, ValueError) as exc:
        click.echo(
            f"swarm run --resume: manifest at {manifest_path} is malformed: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    if manifest_obj.job_id != job_id:
        click.echo(
            f"swarm run --resume: job_id mismatch -- requested {job_id!r}, "
            f"manifest carries {manifest_obj.job_id!r}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    try:
        rehydrated_spec: JobSpec = resume_mode(manifest_path, force_relens=force_relens)
    except KeyError as exc:
        click.echo(
            f"swarm run --resume --force-relens: lens "
            f"{manifest_obj.resolved_lens_entry.name!r} is no longer "
            f"registered in the live LENSES registry: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)
    except ResumeDelimitersError as exc:
        # Refused here, before the previous done.json is retired below.
        click.echo(f"swarm run --resume: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_INVALID) from exc

    # T06.07 / FR-025 -- when --force-relens is set, the synthetic
    # manifest fed into dispatch must carry the freshly-resolved lens
    # snapshot so the redispatched workers see the live body (system
    # prompt, user template, recipe). The default path keeps the
    # persisted snapshot verbatim (INV-001 / INV-016 manifest immunity).
    if force_relens:
        from superclaude.cli.swarm.models import (
            ResolvedLensEntry as _ResolvedLensEntry,
        )
        from superclaude.cli.swarm.preflight import resolve_lens as _resolve_lens

        resolved_lens_entry_for_dispatch = _ResolvedLensEntry.from_lens(
            _resolve_lens(manifest_obj.resolved_lens_entry.name)
        )
    else:
        resolved_lens_entry_for_dispatch = manifest_obj.resolved_lens_entry

    workers_requested = manifest_obj.preflight.workers_requested
    resolved_transport_kind = (
        transport_kind_override
        if transport_kind_override
        else manifest_obj.preflight.transport_kind
    )
    amalgamation_mode = rehydrated_spec.amalgamation_mode
    recipe_name = rehydrated_spec.normalization.recipe

    # ----- Slot-state discovery ---------------------------------------------
    try:
        succeeded = discover_succeeded_slots(
            output_path,
            workers_requested,
            lens_name=rehydrated_spec.output.lens_name,
            filename_template=rehydrated_spec.output.filename_template,
        )
    except (ValueError, OSError) as exc:
        click.echo("swarm run --resume: unsafe or ambiguous worker inventory", err=True)
        raise click.exceptions.Exit(EXIT_INVALID) from exc
    retain_raw = rehydrated_spec.normalization.on_parse_error.retain_raw
    if not retain_raw:
        for worker in succeeded.values():
            worker.raw_path = ""
    remaining_indices: list[int] = [
        index for index in range(workers_requested) if index not in succeeded
    ]

    # Issue 1765, part 04 -- the two checks a first run makes, here before the
    # previous done.json is retired. The recipe is checked only when this
    # resume will use it: a worker is still to be sent and the rebuilt recipe
    # is not empty (an older record can hold none).
    from superclaude.cli.swarm.preflight import (
        check_next_command_template,
        check_recipe,
    )

    resume_failures = check_next_command_template(rehydrated_spec)
    if remaining_indices and recipe_name:
        resume_failures = resume_failures + check_recipe(rehydrated_spec)
    if resume_failures:
        _emit_preflight_failures(resume_failures, env_missing_contract_path=None)
        raise click.exceptions.Exit(EXIT_INVALID)

    # ----- Wave 1 redispatch (remaining slots only) -------------------------
    redispatched: list[WorkerResult] = []
    if remaining_indices:
        assembled_prompt = ""
        if resolved_transport_kind != "stub":
            # A lens snapshot cannot prove caller prompt/policy overrides.
            # Recover only accepted settings and checksum-verified target bytes;
            # historical stub jobs remain usable without enabling unsafe inference.
            if (
                manifest_obj.accepted_workers is None
                or manifest_obj.accepted_prompt is None
                or manifest_obj.target is None
            ):
                click.echo(
                    "swarm run --resume: cannot recover accepted provider inputs; "
                    "start a new job instead",
                    err=True,
                )
                raise click.exceptions.Exit(EXIT_INVALID)
            from superclaude.cli.swarm.preflight import (
                _target_checksum,
                _truncate_target,
            )

            try:
                target_bytes, _ = _truncate_target(
                    Path(rehydrated_spec.target.path).read_bytes(),
                    rehydrated_spec.target.truncation.line_cap,
                )
            except OSError:
                click.echo("swarm run --resume: cannot recover target input", err=True)
                raise click.exceptions.Exit(EXIT_INVALID) from None
            if _target_checksum(target_bytes) != manifest_obj.preflight.target_checksum:
                click.echo(
                    "swarm run --resume: cannot recover target input: checksum changed",
                    err=True,
                )
                raise click.exceptions.Exit(EXIT_INVALID)
            assembled_prompt = _assemble_inline_prompt(
                rehydrated_spec, target_bytes.decode("utf-8", errors="replace")
            )
            # An explicitly accepted empty prompt is valid with the guard
            # disabled. Preserve it just as fresh dispatch does; missing
            # accepted inputs and changed targets were rejected above.
        synthetic_manifest = _Manifest(
            contract_version=manifest_obj.contract_version,
            job_id=manifest_obj.job_id,
            resolved_lens_entry=resolved_lens_entry_for_dispatch,
            preflight=_PreflightSummary(
                target_checksum=manifest_obj.preflight.target_checksum,
                workers_requested=len(remaining_indices),
                transport_kind=resolved_transport_kind,
            ),
        )
        synthetic_state = _SwarmState(state="preflight_ok", job_id=manifest_obj.job_id)
        synthetic_preflight = _PreflightResult(
            manifest=synthetic_manifest, state=synthetic_state
        )

        # F-P3-1 -- construct the concrete transport for the resume
        # redispatch (previously ``transport=None``, the no-op that made
        # resume re-dispatch zero workers). The transport kind comes from
        # the manifest (or the ``--transport`` override resolved above);
        # ``stub`` needs no env, ``openai_compat`` reads the proxy variables
        # the record names (the default names for an old record).
        from superclaude.cli.swarm.transports.openai_compat import (
            TransportEnvError as _TransportEnvError,
        )
        from superclaude.cli.swarm.transports.openai_compat import (
            real_model_names as _real_model_names,
        )
        from superclaude.cli.swarm.transports.openai_compat import (
            without_skipped_models as _without_skipped_models,
        )

        try:
            # Guard against the ORIGINAL worker count (not len(remaining_indices)):
            # resume maps each remaining slot back to its original index, so the
            # pool must cover pool[original_index] for every remaining slot.
            resume_transport_factory = _resolve_run_transport_factory(
                resolved_transport_kind,
                # An old record (no saved proxy names) resumed on the proxy
                # keeps the env pool, so a resumed slot keeps its model.
                models=(
                    None
                    if manifest_obj.accepted_base_url_env is None
                    and resolved_transport_kind == "openai_compat"
                    else list(rehydrated_spec.workers.models)
                ),
                workers_requested=workers_requested,
                temperature=getattr(rehydrated_spec.workers, "temperature", None),
                # An old record resumes with the default names (resume_mode).
                proxy_url_env=rehydrated_spec.transport.base_url_env,
                proxy_key_env=rehydrated_spec.transport.api_key_env,
            )
        except (_TransportEnvError, ModelPoolTooSmallError) as exc:
            # The names come from the saved record: show the field, not the text.
            shown = _without_custom_env_names(
                exc,
                rehydrated_spec.transport.base_url_env,
                rehydrated_spec.transport.api_key_env,
            )
            click.echo(
                f"swarm run --resume: cannot construct "
                f"{resolved_transport_kind!r} transport -- {shown}",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_INVALID)

        # A practice record counts its slots on the listed names. On the proxy
        # the pool leaves skipped names out, so every slot after one would run
        # on another model than the job file pairs it with. A proxy record is
        # not refused: its first run built the same pool by the same rule.
        # Checked after the build, so the errors above keep their text.
        if (
            resolved_transport_kind == "openai_compat"
            and manifest_obj.preflight.transport_kind != "openai_compat"
            and manifest_obj.accepted_base_url_env is not None
        ):
            # Only the slots the job uses count: a skipped name behind the
            # last slot shifts nothing.
            _real = _real_model_names(rehydrated_spec.workers.models)
            _slots = _real[:workers_requested]
            _skipped = [n for n in _slots if n not in _without_skipped_models(_slots)]
            if _skipped:
                click.echo(
                    "swarm run --resume: cannot resume this practice record on "
                    "the proxy -- workers.models lists a name that is never "
                    f"used ({', '.join(_skipped)}) next to real names, so the "
                    "remaining slots would run on other models than the job "
                    "file pairs them with. Remove that name from "
                    "workers.models in the job file and start a new run.",
                    err=True,
                )
                raise click.exceptions.Exit(EXIT_INVALID)

        # Per-slot model identity must survive resume. dispatch_wave1 fans out
        # synthetic slot indices 0..K-1 for the K remaining workers, but the
        # per-slot factory keys the model off the slot index -- so without this
        # translation a worker that originally ran on ``pool[3]`` and failed
        # would be retried on ``pool[0]`` (a different model). Map each
        # synthetic position back to its ORIGINAL slot index before the factory
        # picks the model, so the resumed worker re-runs on the same model it
        # was first assigned (INV-016 verbatim-rehydration spirit).
        # The factory may defer actual construction until a slot is requested.
        # Materialize every needed slot now: constructor failure is rejection,
        # not an accepted worker failure after the prior marker was retired.
        prepared_transports = {
            index: resume_transport_factory(index) for index in remaining_indices
        }

        def _resume_slot_transport(new_pos: int) -> Any:
            return prepared_transports[remaining_indices[new_pos]]

    # Accepted-attempt boundary shared by redispatch and reduction-only resume.
    # All applicable input checks and redispatch preparation above are read-only.
    # Retirement precedes even the nonterminal state write, so an unlink error
    # preserves the old attempt byte-for-byte. Never restore it after acceptance.
    try:
        (output_path / DONE_SENTINEL_FILENAME).unlink()
    except FileNotFoundError:
        pass
    except OSError as exc:
        click.echo(
            "swarm run --resume: cannot retire previous completion marker", err=True
        )
        raise click.exceptions.Exit(EXIT_INVALID) from exc
    _write_swarm_state(output_path, "dispatching", manifest_obj.job_id)

    if remaining_indices:
        raw_redispatched = dispatch_wave1(
            synthetic_preflight,
            transport_for_slot=_resume_slot_transport,
            prompt=assembled_prompt,
            worker_spec=rehydrated_spec.workers,
            logger=None,
        )

        # Reindex returned slots (0..K-1) onto the original slot
        # positions so merge provenance and reduce M-counting honour
        # the original fan-out shape.
        for new_pos, worker in enumerate(raw_redispatched):
            if new_pos >= len(remaining_indices):
                # Defensive: dispatch returned more results than slots
                # we asked for. Drop the surplus rather than overwrite
                # a succeeded slot.
                break
            target_index = remaining_indices[new_pos]
            worker.index = target_index
            redispatched.append(worker)

    # Prepare only redispatched workers, after restoring their original indexes.
    redispatched = _stamp_inline_worker_paths(
        redispatched,
        output_path,
        rehydrated_spec.output.lens_name,
        rehydrated_spec.output.filename_template,
        retain_raw=retain_raw,
    )

    # ----- Wave 2 normalize (redispatched workers only) ---------------------
    if redispatched and recipe_name:
        recipe_args = _normalization_recipe_args(
            rehydrated_spec, manifest_obj.preflight.target_checksum
        )
        if (
            manifest_obj.target is None
            and "target" not in rehydrated_spec.normalization.recipe_args
        ):
            # Old manifests may still have accepted target context in the
            # same-job prior contract. Never read a live target for metadata.
            prior_target = _prior_resume_context(output_path, manifest_obj.job_id).get(
                "target", {}
            )
            recipe_args["target"] = prior_target.get("path", "")
        try:
            redispatched = normalize_wave2(
                redispatched,
                recipe_name=recipe_name,
                recipe_args=recipe_args,
                schema_version=rehydrated_spec.normalization.schema_version,
                salvage_enabled=rehydrated_spec.normalization.on_parse_error.salvage,
            )
        except KeyError as exc:
            click.echo(
                f"swarm run --resume: normalize recipe {recipe_name!r} "
                f"not registered: {exc}",
                err=True,
            )
            raise click.exceptions.Exit(EXIT_INVALID)

    # ----- Combine + sort by slot index -------------------------------------
    redispatched_by_index = {w.index: w for w in redispatched}
    combined: list[WorkerResult] = []
    for index in range(workers_requested):
        if index in succeeded:
            combined.append(succeeded[index])
        elif index in redispatched_by_index:
            combined.append(redispatched_by_index[index])
        # else: slot unfilled (dispatch returned fewer than requested);
        # reduce_wave3 will classify the overall run as partial/failed
        # via IMM-5 based on M/N.

    # ----- Wave 3 reduce with resume=True (merge regen per INV-010) ---------
    from superclaude.cli.swarm.models import CallerInfo, CallerMetadata, ContractTarget

    # Explicit manifest values win, including empty strings/dicts and false.
    # Only legacy/missing context consults the prior contract, BEFORE reduce
    # overwrites it. Historical reducer stubs (empty lens/command and false/"")
    # are not evidence of accepted overrides and must not mask the snapshot.
    prior = {}
    if (
        any(
            value is None
            for value in (
                manifest_obj.caller,
                manifest_obj.target,
                manifest_obj.lens_source,
                manifest_obj.recommended_next_command_template,
            )
        )
        or "caller_metadata" not in manifest_dict
    ):
        prior = _prior_resume_context(output_path, manifest_obj.job_id)
    snapshot = manifest_obj.resolved_lens_entry
    context_lens = snapshot.name or prior.get("lens", "")
    context_source = manifest_obj.lens_source
    if context_source is None:
        context_source = prior.get("lens_source") or (
            "custom"
            if context_lens == "custom"
            else ("registry" if context_lens else "")
        )
    context_caller = manifest_obj.caller
    if context_caller is None:
        context_caller = _from_dict(CallerInfo, prior.get("caller", {}))
    context_target = manifest_obj.target
    if context_target is None:
        context_target = _from_dict(ContractTarget, prior.get("target", {}))
        if not context_target.checksum:
            context_target.checksum = manifest_obj.preflight.target_checksum[:12]
    context_metadata = manifest_obj.caller_metadata
    if "caller_metadata" not in manifest_dict:
        prior_metadata = prior.get("caller_metadata", {})
        context_metadata = (
            _from_dict(CallerMetadata, prior_metadata)
            if prior_metadata and prior_metadata != {"suspect": False, "tier": ""}
            else CallerMetadata(suspect=snapshot.suspect, tier=snapshot.tier)
        )
    next_template = rehydrated_spec.recommended_next_command_template
    if (
        not force_relens
        and manifest_obj.recommended_next_command_template is None
        and not next_template
    ):
        # Prefer the accepted snapshot template: a prior rendered command can
        # contain only the workers that had succeeded before this resume.
        prior_command = prior.get("recommended_next_command", "")
        if prior_command:
            # Already rendered historical text is literal, not a new template.
            next_template = prior_command.replace("{", "{{").replace("}", "}}")
    succeeded_final_paths = [
        w.final_path for w in combined if w.status == "success" and w.final_path
    ]
    next_cmd_subs = dict(rehydrated_spec.recommended_next_command_substitutions)
    next_cmd_subs.setdefault(
        "suspect_files",
        ",".join(succeeded_final_paths) if succeeded_final_paths else "<no-bare-files>",
    )
    next_cmd_subs.setdefault(
        "compare_files", ",".join(["<existing-review>", *succeeded_final_paths])
    )
    started, finished, elapsed_ms = _attempt_times(resume_started, resume_started_clock)
    result_contract = reduce_wave3(
        combined,
        mode=amalgamation_mode,
        output_dir=output_path,
        workers_requested=workers_requested,
        status_policy=rehydrated_spec.status_policy,
        job_id=manifest_obj.job_id,
        lens=context_lens,
        lens_source=context_source,
        caller=context_caller,
        caller_metadata=context_metadata,
        target=context_target,
        recommended_next_command_template=next_template,
        recommended_next_command_substitutions=next_cmd_subs,
        resume=True,
        started=started,
        finished=finished,
        elapsed_ms=elapsed_ms,
    )

    # F-P3-3 -- resume reached its terminal wave; persist the terminal state
    # so ``swarm status`` on the resumed job reports completion (confined to
    # the ``--output`` root via the same atomic writer the inline path uses).
    _finish_run(
        result_contract,
        output_path,
        manifest_obj.job_id,
        rehydrated_spec.runtime.on_completion,
    )

    click.echo(
        f"swarm run --resume: job_id={manifest_obj.job_id} "
        f"workers={workers_requested} "
        f"skipped={len(succeeded)} "
        f"redispatched={len(remaining_indices)}"
    )
    _exit_run(result_contract, output_path)


# ---------------------------------------------------------------------------
# T07.04 / FR-002 -- ``superclaude swarm status`` subcommand.
#
# ``status_cmd`` is the COMP-013 operator surface for inspecting a job's
# current wave-level phase and (when terminal) the
# :class:`ResultContract` status. It reads ``.swarm-state.json`` via the
# state module, so the source-of-truth for "what wave is this job in"
# stays single-sourced in :class:`SwarmState`. When the state reports
# ``terminal``, the command additionally consults
# ``return-contract.yaml`` for the IMM-5-determined
# ``success``/``partial``/``failed`` status so the exit code reflects
# the run outcome (acceptance: "Returns exit code per terminal state").
#
# Exit codes:
#
#     * 0 -- non-terminal phase (job still running), OR terminal phase
#       with contract status ``success``, OR terminal phase with no
#       contract on disk (degraded but not a status-known failure --
#       operator should consult logs).
#     * 1 -- terminal phase with contract status ``partial`` or
#       ``failed`` (non-success terminal).
#     * 2 -- usage error: ``--output`` directory missing, state file
#       missing, corrupt JSON, or ``--job`` mismatch with the state's
#       recorded job_id.
#
# ``--watch`` polls every ``--watch-interval`` seconds and refreshes
# stdout until the state reaches ``terminal`` (or KeyboardInterrupt).
# A bounded ``--watch-max-iterations`` keeps the test surface fast and
# bounds the worst case for runaway jobs.
# ---------------------------------------------------------------------------


def _format_status_line(state: Any, contract_status: Optional[str]) -> str:
    """Render the grep-friendly status line.

    Shape: ``status: phase=<phase> job_id=<id> updated=<ts>[ terminal_status=<s>]``.
    Operators and CI scripts pattern-match on ``phase=`` and
    ``terminal_status=`` as stable identifiers. The optional suffix is
    present only when ``state.state == "terminal"`` and the contract
    resolved a status; otherwise it is omitted so non-terminal lines
    stay short.
    """
    base = (
        f"status: phase={state.state} "
        f"job_id={state.job_id or '<unset>'} "
        f"updated={state.updated or '<unset>'}"
    )
    if contract_status is not None:
        base += f" terminal_status={contract_status}"
    return base


def _read_terminal_status(output_dir: Path) -> Optional[str]:
    """Best-effort lookup of ``ResultContract.status`` from disk.

    Returns ``None`` when the contract is absent or unreadable -- the
    caller treats a missing contract as "status unknown" rather than a
    failure (the run may have crashed before reduce emitted it). When
    the contract is present, the lightweight YAML parse extracts the
    top-level ``status`` field without importing the full
    :class:`ResultContract` round-trip, keeping ``swarm status`` cheap
    enough to poll under ``--watch``.

    The contract is YAML by emission (``emit_contract`` writes via
    ``yaml.safe_dump``). PyYAML is already a transport dependency, so
    importing it here is safe; we import inside the function to keep
    the module-load surface light for ``validate`` / ``validate-lenses``
    invocations that never touch the contract.
    """
    contract_path = output_dir / RESULT_CONTRACT_FILENAME
    if not contract_path.is_file():
        return None
    try:
        import yaml

        payload = yaml.safe_load(contract_path.read_text(encoding="utf-8"))
    except Exception:  # noqa: BLE001 -- defensive: any parse error -> unknown
        return None
    if not isinstance(payload, dict):
        return None
    status = payload.get("status")
    if not isinstance(status, str):
        return None
    return status


def _read_status_once(
    output_dir: Path,
    job_id: Optional[str],
) -> tuple[int, str]:
    """Load state + contract once and return ``(exit_code, line)``.

    Pulled out of :func:`status_cmd` so the watch loop can reuse the
    exact same resolution logic and so the unit tests can pin the
    one-shot path without invoking the Click runner. On a usage error
    (missing dir, missing state, corrupt JSON, job_id mismatch) the
    function returns ``(EXIT_USAGE, <stderr-message>)`` so the caller
    routes it to stderr. On success the returned line is the stdout
    payload.
    """
    if not output_dir.is_dir():
        return (
            EXIT_USAGE,
            f"swarm status: output directory not found: {output_dir}",
        )

    state_path = output_dir / SWARM_STATE_FILENAME
    from superclaude.cli.swarm.state import read_state

    try:
        state = read_state(state_path)
    except json.JSONDecodeError as exc:
        return (
            EXIT_USAGE,
            f"swarm status: {state_path} is not valid JSON "
            f"(line {exc.lineno}, col {exc.colno}): {exc.msg}",
        )
    except ValueError as exc:
        return (
            EXIT_USAGE,
            f"swarm status: {state_path} has invalid SwarmState shape: {exc}",
        )

    if state is None:
        return (
            EXIT_USAGE,
            f"swarm status: state file not found: {state_path}",
        )

    if job_id is not None and state.job_id != job_id:
        return (
            EXIT_USAGE,
            f"swarm status: job_id mismatch -- requested {job_id!r}, "
            f"state carries {state.job_id!r}",
        )

    contract_status: Optional[str] = None
    if state.state == TERMINAL_STATE_VALUE:
        contract_status = _read_terminal_status(output_dir)

    line = _format_status_line(state, contract_status)

    # Exit code policy: only a terminal-with-non-success contract is a
    # non-zero. Non-terminal phases (job still running) and terminal
    # phases without a readable contract (degraded but unknown) report
    # 0 so CI scripts can distinguish "definitely failed" from "still
    # running or unknown" via the exit code alone.
    if state.state == TERMINAL_STATE_VALUE and contract_status in {
        "partial",
        "failed",
    }:
        return EXIT_INVALID, line
    return EXIT_OK, line


@click.command("status")
@click.option(
    "--output",
    "output_dir",
    type=click.Path(path_type=Path, file_okay=False),
    required=True,
    help=(
        "Directory containing the prior job's .swarm-state.json. "
        "Typically the same directory passed to ``swarm run --output``."
    ),
)
@click.option(
    "--job",
    "job_id",
    type=str,
    default=None,
    help=(
        "Optional job_id to verify against the state file. When set, a "
        "mismatch with .swarm-state.json's recorded job_id is surfaced "
        "as EXIT_USAGE so a wrong-directory invocation fails loudly "
        "instead of silently reporting a different job's phase."
    ),
)
@click.option(
    "--watch",
    "watch",
    is_flag=True,
    default=False,
    help=(
        "Poll .swarm-state.json on an interval and refresh stdout until "
        "the state reaches ``terminal`` (or Ctrl-C). Each poll emits the "
        "same single-line summary the one-shot mode produces, so log "
        "consumers see a stable, grep-friendly stream."
    ),
)
@click.option(
    "--watch-interval",
    "watch_interval",
    type=click.FloatRange(min=0.01),
    default=2.0,
    show_default=True,
    help="Seconds between polls when --watch is set.",
)
@click.option(
    "--watch-max-iterations",
    "watch_max_iterations",
    type=click.IntRange(min=1),
    default=None,
    help=(
        "Optional ceiling on poll iterations under --watch. Primarily a "
        "test-surface lever; production callers omit it so the loop "
        "runs until terminal or interrupted."
    ),
)
def status_cmd(
    output_dir: Path,
    job_id: Optional[str],
    watch: bool,
    watch_interval: float,
    watch_max_iterations: Optional[int],
) -> None:
    """Report a swarm job's phase + status (T07.04 / FR-002).

    Reads ``<output_dir>/.swarm-state.json`` and reports the wave-level
    phase (``preflight_ok`` / ``dispatching`` / ``normalizing`` /
    ``reducing`` / ``terminal``). When the phase is ``terminal``, also
    reads ``return-contract.yaml`` for the IMM-5-determined run status
    (``success`` / ``partial`` / ``failed``) and adjusts the exit code:

        * 0 -- non-terminal phase OR terminal+success OR terminal with
          unreadable contract (status unknown).
        * 1 -- terminal+partial or terminal+failed.
        * 2 -- usage error (directory missing, state missing, corrupt
          JSON, job_id mismatch).

    The ``--watch`` flag polls the state file on ``--watch-interval``
    seconds and re-emits the status line until ``terminal`` is reached
    or the operator interrupts. Each iteration writes a fresh line to
    stdout, so non-TTY callers (CI / monitor scripts) get a stable
    JSONL-adjacent stream they can parse line-by-line.
    """
    output_path = Path(output_dir)

    if not watch:
        exit_code, line = _read_status_once(output_path, job_id)
        stream = sys.stderr if exit_code == EXIT_USAGE else sys.stdout
        click.echo(line, file=stream)
        raise click.exceptions.Exit(exit_code)

    # --watch path: poll until terminal (or max-iterations) is reached.
    # The last observed exit code is the command's exit code so CI
    # scripts that loop on `swarm status --watch` still see the right
    # success/failed signal at the end of the run.
    last_exit_code = EXIT_OK
    iterations = 0
    try:
        while True:
            exit_code, line = _read_status_once(output_path, job_id)
            stream = sys.stderr if exit_code == EXIT_USAGE else sys.stdout
            click.echo(line, file=stream)
            last_exit_code = exit_code

            if exit_code == EXIT_USAGE:
                # Usage errors are not recoverable mid-watch (missing
                # dir, missing state, job_id mismatch). Stop polling so
                # the operator sees the diagnostic once instead of
                # spinning at watch_interval.
                break

            if "phase=" + TERMINAL_STATE_VALUE in line:
                break

            iterations += 1
            if watch_max_iterations is not None and iterations >= watch_max_iterations:
                break
            time.sleep(watch_interval)
    except KeyboardInterrupt:
        # Operator-initiated stop is a clean exit -- the last status
        # line is already on stdout. Propagate the last observed exit
        # code so the CI surface still distinguishes terminal-failed
        # from "user gave up".
        pass

    raise click.exceptions.Exit(last_exit_code)


# ---------------------------------------------------------------------------
# T07.05 / FR-003 -- ``superclaude swarm logs`` subcommand.
#
# ``logs_cmd`` is the COMP-013 operator surface for reading the
# dual-format event log produced by the T03.04 Logger (COMP-012). It
# supports two output formats and two read modes:
#
#   --md (default)   read ``execution-log.md`` -- human-readable.
#   --jsonl          read ``execution-log.jsonl`` -- canonical, machine-parseable.
#
#   one-shot (default)  read the file once and dump to stdout.
#   --follow / -f       poll-and-print appended lines until terminal
#                       state or the operator interrupts (Ctrl-C).
#
# Convenience flag ``--tail`` is shorthand for ``--jsonl --follow``,
# matching the T07.05 validation example ``swarm logs --job <id>
# --tail`` (follows the JSONL surface) and the AC wording "Tails JSONL
# or dumps markdown log as flag indicates".
#
# Exit codes:
#
#     * 0 -- file read successfully (one-shot) OR follow loop reached
#       a terminal state / max-iterations / KeyboardInterrupt cleanly.
#     * 2 -- usage error: ``--output`` directory missing, log file
#       missing, ``--job`` mismatch with the state's recorded job_id.
#
# Like ``status_cmd``, follow mode is bounded by
# ``--watch-max-iterations`` for the test surface; production callers
# omit it so the loop runs until terminal or interrupted.
# ---------------------------------------------------------------------------


def _validate_job_id(
    output_dir: Path,
    job_id: Optional[str],
) -> Optional[str]:
    """Return an error message when ``--job`` mismatches the state file.

    When ``job_id`` is ``None`` the function returns ``None`` (no
    validation requested). When the state file is missing we likewise
    return ``None`` -- the caller will fail loudly on the log-file path
    instead, and a state file is not required to read logs (operators
    may inspect a partial job that never reached the state-write stage).
    When ``job_id`` is supplied AND the state file is present AND its
    recorded job_id does not match, the function returns an error
    string for the caller to surface as :data:`EXIT_USAGE`.
    """
    if job_id is None:
        return None
    state_path = output_dir / SWARM_STATE_FILENAME
    if not state_path.is_file():
        return None
    from superclaude.cli.swarm.state import read_state

    try:
        state = read_state(state_path)
    except (json.JSONDecodeError, ValueError):
        # A corrupt state file is the status surface's problem, not
        # ours. The log file may still be intact and useful for
        # post-mortem; surface the corruption only when --job pins it.
        return f"swarm logs: {state_path} is unreadable; cannot verify --job {job_id!r}"
    if state is None:
        return None
    if state.job_id != job_id:
        return (
            f"swarm logs: job_id mismatch -- requested {job_id!r}, "
            f"state carries {state.job_id!r}"
        )
    return None


def _is_state_terminal(output_dir: Path) -> bool:
    """Best-effort check for ``.swarm-state.json`` reaching terminal.

    Used by :func:`_follow_log` so the follow loop exits cleanly once
    the job has wrapped up rather than spinning forever on a stable log
    file. Returns ``False`` when the state file is missing / unreadable
    / non-terminal -- a missing state file means "no signal yet, keep
    polling", which is the right behaviour for a job that crashed
    before writing state.
    """
    state_path = output_dir / SWARM_STATE_FILENAME
    if not state_path.is_file():
        return False
    from superclaude.cli.swarm.state import read_state

    try:
        state = read_state(state_path)
    except (json.JSONDecodeError, ValueError):
        return False
    if state is None:
        return False
    return state.state == TERMINAL_STATE_VALUE


def _dump_log_file(log_path: Path, lines_tail: Optional[int]) -> int:
    """Load ``log_path`` once and echo it on stdout. Returns exit code.

    When ``lines_tail`` is set, only the last N lines are emitted so
    operators can sample a long log without flooding the terminal.
    ``None`` dumps the full file.
    """
    try:
        text = log_path.read_text(encoding="utf-8")
    except OSError as exc:
        click.echo(
            f"swarm logs: cannot read {log_path}: {exc}",
            err=True,
        )
        return EXIT_USAGE
    if lines_tail is not None and lines_tail > 0:
        all_lines = text.splitlines()
        text = "\n".join(all_lines[-lines_tail:])
        if text:
            text += "\n"
    # ``click.echo`` adds its own trailing newline; strip exactly one so
    # the file's natural terminator survives unchanged.
    click.echo(text, nl=False)
    return EXIT_OK


def _follow_log(
    output_dir: Path,
    log_path: Path,
    *,
    lines_tail: Optional[int],
    watch_interval: float,
    watch_max_iterations: Optional[int],
) -> int:
    """Tail ``log_path`` for appended lines until terminal or interrupted.

    Opens the file once, seeks to ``EOF - lines_tail*avg_line`` when a
    seed is requested (or to byte zero when ``lines_tail`` is ``None``
    so the entire current contents are emitted as the seed), then polls
    on ``watch_interval`` seconds reading any new bytes that appended
    since the last read. Exits cleanly when ``.swarm-state.json``
    reports ``terminal`` or the operator hits Ctrl-C. Bounded by
    ``watch_max_iterations`` for the test surface (None = unbounded).

    The seed phase prints the file's current contents (or the trailing
    ``lines_tail`` lines) so the operator sees context before the live
    stream begins -- matching ``tail -f``'s default behaviour.
    """
    if not log_path.is_file():
        click.echo(
            f"swarm logs: log file not found: {log_path}",
            err=True,
        )
        return EXIT_USAGE

    # Seed: print existing contents (full file or last N lines) so the
    # operator has context before the follow loop blocks on new data.
    try:
        existing = log_path.read_text(encoding="utf-8")
    except OSError as exc:
        click.echo(
            f"swarm logs: cannot read {log_path}: {exc}",
            err=True,
        )
        return EXIT_USAGE
    if lines_tail is not None and lines_tail > 0:
        seed_lines = existing.splitlines()[-lines_tail:]
        seed_text = "\n".join(seed_lines)
        if seed_text:
            seed_text += "\n"
    else:
        seed_text = existing
    if seed_text:
        click.echo(seed_text, nl=False)

    # Track the byte position we've already emitted so the polling loop
    # only sees the newly-appended tail. Re-stat the file each iteration
    # to handle the rare case of truncation (we restart from byte zero
    # if the file shrinks, mirroring ``tail -F``).
    last_pos = len(existing.encode("utf-8"))
    iterations = 0
    try:
        while True:
            if _is_state_terminal(output_dir):
                # Drain any final bytes the writer landed between our
                # last poll and the terminal-state observation so the
                # follow surface never misses the closing events.
                _drain_appended(log_path, last_pos)
                break

            iterations += 1
            if watch_max_iterations is not None and iterations > watch_max_iterations:
                break

            time.sleep(watch_interval)

            try:
                size = log_path.stat().st_size
            except OSError:
                # File disappeared mid-follow; surface as usage error
                # so callers see a definite signal rather than spinning.
                click.echo(
                    f"swarm logs: log file vanished mid-follow: {log_path}",
                    err=True,
                )
                return EXIT_USAGE

            if size < last_pos:
                # Truncation -- restart from byte zero (``tail -F``
                # semantics). Re-emit nothing here; the next read will
                # pick up the new contents.
                last_pos = 0

            if size > last_pos:
                last_pos = _drain_appended(log_path, last_pos)
    except KeyboardInterrupt:
        # Operator-initiated stop is a clean exit. The follow surface
        # has already streamed everything it observed.
        pass

    return EXIT_OK


def _drain_appended(log_path: Path, start_pos: int) -> int:
    """Emit bytes appended since ``start_pos`` and return the new EOF position.

    Reads from ``start_pos`` to end-of-file, decodes as UTF-8, and
    writes to stdout via :func:`click.echo` (``nl=False`` so embedded
    newlines pass through unchanged). Returns the post-read byte
    position so the follow loop can resume from the new EOF on the next
    poll.
    """
    try:
        with open(log_path, "rb") as fh:
            fh.seek(start_pos)
            chunk = fh.read()
            new_pos = fh.tell()
    except OSError:
        return start_pos
    if chunk:
        try:
            text = chunk.decode("utf-8")
        except UnicodeDecodeError:
            # Drop the partial multi-byte tail; the next poll will pick
            # it up once the writer finishes the codepoint.
            text = chunk.decode("utf-8", errors="replace")
        click.echo(text, nl=False)
    return new_pos


def _tail_events(path: Path, offset: int) -> tuple[list[EventRecord], int]:
    """Collect ``EventRecord``s appended to ``path`` since ``offset``.

    INV-012 / FR-4. Byte-offset, exactly-once, partial-trailing-line-tolerant
    JSONL tailer for the ``--tui`` main-thread poll loop. Mirrors the
    ``_drain_appended`` seek/read/tell byte-offset bookkeeping
    (:func:`_drain_appended`) but parses each complete line into an
    :class:`~superclaude.cli.swarm.models.EventRecord` and **returns** the list
    instead of echoing to stdout (the TUI is the sole console writer, FR-1).

    Returns ``(events, new_offset)``. Two distinct disciplines distinguish a
    complete-but-malformed line from a partial trailing line:

    * **Complete (newline-terminated) lines:** the offset ADVANCES past every
      complete line regardless of parse outcome. A complete line that fails
      ``from_json`` (``json.JSONDecodeError`` / ``ValueError``) is SKIPPED
      (omitted from the returned list) and the offset still advances past it,
      so a corrupt complete line is never re-parsed -- no infinite reparse, no
      permanent stall.
    * **Partial trailing line (no terminating newline):** left UNCONSUMED --
      the offset is NOT advanced past it, so the next poll re-reads it once the
      writer finishes the line. A half-written JSON object is never fed to
      ``from_json``.

    A missing file returns ``([], offset)`` (the early-run window before the
    worker creates ``execution-log.jsonl``).
    """
    from superclaude.cli.swarm.models import from_json

    try:
        with open(path, "rb") as fh:
            fh.seek(offset)
            chunk = fh.read()
    except OSError:
        # Missing file (early-run window) or transient read error: nothing new.
        return [], offset
    if not chunk:
        return [], offset

    # Only bytes up to and including the final ``\n`` are complete lines.
    # Anything after the last newline is a partial trailing line: leave it
    # unconsumed (do NOT advance the offset past it) so it is re-read whole on
    # the next poll once the writer terminates it.
    last_nl = chunk.rfind(b"\n")
    if last_nl == -1:
        # No complete line yet -- the entire chunk is a partial trailing line.
        return [], offset
    complete = chunk[: last_nl + 1]
    new_offset = offset + len(complete)

    events: list[EventRecord] = []
    text = complete.decode("utf-8", errors="replace")
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        try:
            events.append(from_json(EventRecord, line))
        except (json.JSONDecodeError, ValueError):
            # Complete-but-malformed line: skip (omit from results); the offset
            # already advances past it (computed above) so it never re-parses.
            continue
    return events, new_offset


@click.command("logs")
@click.option(
    "--output",
    "output_dir",
    type=click.Path(path_type=Path, file_okay=False),
    required=True,
    help=(
        "Directory containing execution-log.jsonl / execution-log.md. "
        "Typically the same directory passed to ``swarm run --output``."
    ),
)
@click.option(
    "--job",
    "job_id",
    type=str,
    default=None,
    help=(
        "Optional job_id to verify against ``.swarm-state.json``. When "
        "set, a mismatch with the state's recorded job_id is surfaced "
        "as EXIT_USAGE so a wrong-directory invocation fails loudly. A "
        "missing state file is tolerated (logs may exist for a partial "
        "run that never reached the state-write stage)."
    ),
)
@click.option(
    "--jsonl/--md",
    "use_jsonl",
    default=False,
    show_default=True,
    help=(
        "Use the JSONL canonical surface (--jsonl) or the Markdown "
        "human-readable surface (--md, default). The two files share "
        "the same record stream so the choice is purely cosmetic -- "
        "use --jsonl when piping into ``jq`` or downstream parsers."
    ),
)
@click.option(
    "--follow",
    "-f",
    "follow",
    is_flag=True,
    default=False,
    help=(
        "Live-tail the log file: poll on --watch-interval seconds and "
        "emit appended lines until the job reaches terminal state or "
        "the operator interrupts (Ctrl-C). Default is one-shot dump."
    ),
)
@click.option(
    "--tail",
    "tail_shortcut",
    is_flag=True,
    default=False,
    help=(
        "Shorthand for ``--jsonl --follow``: live-tail the canonical "
        "JSONL surface. Matches the AC wording 'tails JSONL' so the "
        "common monitoring invocation is one flag instead of two."
    ),
)
@click.option(
    "--lines",
    "lines_tail",
    type=click.IntRange(min=1),
    default=None,
    help=(
        "Show only the last N lines of the log (instead of the full "
        "file). Applies to both one-shot dump and the seed phase of "
        "--follow. Omit to dump the entire log."
    ),
)
@click.option(
    "--watch-interval",
    "watch_interval",
    type=click.FloatRange(min=0.01),
    default=0.5,
    show_default=True,
    help="Seconds between polls when --follow / --tail is set.",
)
@click.option(
    "--watch-max-iterations",
    "watch_max_iterations",
    type=click.IntRange(min=1),
    default=None,
    help=(
        "Optional ceiling on poll iterations under --follow / --tail. "
        "Primarily a test-surface lever; production callers omit it so "
        "the loop runs until terminal state or KeyboardInterrupt."
    ),
)
def logs_cmd(
    output_dir: Path,
    job_id: Optional[str],
    use_jsonl: bool,
    follow: bool,
    tail_shortcut: bool,
    lines_tail: Optional[int],
    watch_interval: float,
    watch_max_iterations: Optional[int],
) -> None:
    """Dump or tail a swarm job's execution log (T07.05 / FR-003).

    Reads ``<output_dir>/execution-log.md`` (default) or
    ``<output_dir>/execution-log.jsonl`` (``--jsonl``). One-shot dump is
    the default; ``--follow`` / ``--tail`` polls for appended lines
    until the job reaches terminal state or the operator interrupts.

    Modes:

        * default          -- dump execution-log.md to stdout.
        * ``--jsonl``      -- dump execution-log.jsonl to stdout.
        * ``--follow``     -- live-tail the selected surface (default
                              md unless ``--jsonl`` also set).
        * ``--tail``       -- shorthand for ``--jsonl --follow``.

    The ``--lines N`` option caps the dump (and the follow-mode seed)
    to the last N lines so operators can sample a long log without
    flooding the terminal.

    Exit codes:

        * 0 -- log read successfully OR follow loop exited cleanly
          (terminal state, max-iterations, or Ctrl-C).
        * 2 -- usage error: ``--output`` missing, log file missing,
          ``--job`` mismatch.
    """
    output_path = Path(output_dir)

    if not output_path.is_dir():
        click.echo(
            f"swarm logs: output directory not found: {output_path}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # ``--tail`` is the convenience shorthand. Resolve it to the
    # underlying flags so the rest of the function has a single
    # mode-decision surface (use_jsonl + follow).
    if tail_shortcut:
        use_jsonl = True
        follow = True

    job_mismatch = _validate_job_id(output_path, job_id)
    if job_mismatch is not None:
        click.echo(job_mismatch, err=True)
        raise click.exceptions.Exit(EXIT_USAGE)

    log_filename = (
        EXECUTION_LOG_JSONL_FILENAME if use_jsonl else EXECUTION_LOG_MD_FILENAME
    )
    log_path = output_path / log_filename

    if follow:
        exit_code = _follow_log(
            output_path,
            log_path,
            lines_tail=lines_tail,
            watch_interval=watch_interval,
            watch_max_iterations=watch_max_iterations,
        )
        raise click.exceptions.Exit(exit_code)

    if not log_path.is_file():
        click.echo(
            f"swarm logs: log file not found: {log_path}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    exit_code = _dump_log_file(log_path, lines_tail)
    raise click.exceptions.Exit(exit_code)


# ---------------------------------------------------------------------------
# T07.07 / FR-004 -- ``superclaude swarm attach`` subcommand.
#
# ``attach_cmd`` is the COMP-014 operator surface for re-attaching to a
# detached tmux job launched via ``swarm run --detached`` (T07.11). It is
# a thin Click wrapper over :func:`tmux.attach`:
#
#     1. Validate tmux is available (``shutil.which`` + nested-session
#        check). Missing tmux is an operator-configuration error (the
#        job could not have been launched detached on this host) and
#        surfaces as EXIT_USAGE.
#     2. Probe for the live session via ``tmux.has_session(job_id)``. A
#        missing session is the AC "exits gracefully" branch: emit a
#        single grep-friendly stderr line and exit 0 so a script that
#        wraps ``swarm attach`` after ``swarm run`` does not error out
#        when the job has already terminated.
#     3. Delegate to :func:`tmux.attach`, which calls ``tmux
#        attach-session`` synchronously and blocks until the operator
#        detaches or the session ends. The tmux subprocess return code
#        propagates through to ``attach_cmd``'s exit code so an upstream
#        wrapper can distinguish "operator detached" (0) from "tmux
#        attach errored" (non-zero from tmux itself).
#
# Exit codes:
#
#     * 0 -- attached cleanly (tmux returned 0), OR session not present
#       (graceful no-op per AC: "Exits gracefully if no detached session
#       present").
#     * non-zero -- tmux returned a non-zero exit from attach-session
#       (propagated verbatim).
#     * 2 -- usage error: tmux not installed / nested tmux session.
#
# The positional ``JOB_ID`` matches the validation example in the task
# row (``swarm attach <id>``); :func:`tmux.session_name` validates the
# tmux-illegal characters before any subprocess fires, so a malformed
# job_id surfaces as EXIT_USAGE with a clear diagnostic instead of an
# opaque tmux complaint.
# ---------------------------------------------------------------------------


@click.command("attach")
@click.argument("job_id", type=str, required=True)
def attach_cmd(job_id: str) -> None:
    """Re-attach to a detached swarm tmux session (T07.07 / FR-004).

    Looks up the live ``swarm-<JOB_ID>`` tmux session, then runs
    ``tmux attach-session`` synchronously so the operator's terminal is
    re-bound to the detached job. Blocks until the operator detaches
    (Ctrl-b d by default) or the session ends.

    Exit codes:

        * 0 -- attached and detached cleanly, OR no live session for
          ``JOB_ID`` (graceful no-op so wrapper scripts can poll without
          erroring).
        * non-zero -- propagated from the tmux ``attach-session``
          subprocess when tmux itself reports a failure.
        * 2 -- usage error: tmux is not installed or the caller is
          already nested inside a tmux session, OR ``JOB_ID`` carries
          tmux-illegal characters.
    """
    # Import inside the function so the module-load surface stays light
    # for ``validate`` / ``validate-lenses`` invocations on hosts that
    # never touch the tmux integration.
    from superclaude.cli.swarm import tmux as swarm_tmux

    # Validate JOB_ID shape before any tmux call so a malformed id is
    # surfaced as a usage error rather than an opaque tmux complaint.
    try:
        target = swarm_tmux.session_name(job_id)
    except ValueError as exc:
        click.echo(f"swarm attach: invalid job_id: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)

    if not swarm_tmux.is_tmux_available():
        click.echo(
            "swarm attach: tmux is not available "
            "(missing on PATH or already nested inside a tmux session); "
            "detached jobs require tmux",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    if not swarm_tmux.has_session(job_id):
        # AC: "Exits gracefully if no detached session present." A
        # missing session is reported on stderr (so the stdout stream
        # stays clean for any subsequent pipeline stage) and exits 0.
        click.echo(
            f"swarm attach: no live tmux session for job_id={job_id!r} "
            f"(looked for {target!r})",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_OK)

    try:
        rc = swarm_tmux.attach(job_id)
    except swarm_tmux.TmuxUnavailableError as exc:
        # Race: tmux disappeared between is_tmux_available() and
        # attach(). Surface as EXIT_USAGE for symmetry with the
        # pre-flight check.
        click.echo(f"swarm attach: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)
    except swarm_tmux.TmuxSessionMissingError as exc:
        # Race: session ended between has_session() and attach().
        # Treat as the graceful "no session" branch.
        click.echo(f"swarm attach: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_OK)

    raise click.exceptions.Exit(rc)


# ---------------------------------------------------------------------------
# T07.08 / FR-005 -- ``superclaude swarm kill`` subcommand.
#
# ``kill_cmd`` is the COMP-014 operator surface for terminating a
# detached tmux job launched via ``swarm run --detached`` (T07.11). It
# layers three concerns on top of :func:`tmux.kill`:
#
#     1. tmux session termination -- :func:`tmux.kill` is idempotent
#        on its own; calling it on a missing session returns False
#        rather than raising.
#     2. Terminal state write -- when ``--output`` is supplied, the
#        run's ``.swarm-state.json`` is flipped to ``state="terminal"``
#        via the same atomic :func:`write_state` writer the executor
#        uses, so a polling reader (``swarm status``) observes the
#        killed state without any partial-file window.
#     3. Done sentinel emission -- ``done.json`` is written via
#        tmp+os.replace with ``terminal_status="killed"``. This is the
#        signal the FR-029 polling pattern (``until [ -f done.json ]``)
#        consumes. The shape mirrors :class:`models.DoneSentinel` but
#        the writer bypasses the dataclass: ``ResultStatus`` (locked to
#        ``success`` / ``partial`` / ``failed`` by T01.25) does NOT
#        admit ``killed`` because a kill is operator-initiated, not an
#        IMM-5 reduction outcome.
#
# Exit codes:
#
#     * 0 -- session terminated cleanly OR no session was present
#       (idempotent no-op per the AC "Idempotent (kill twice no-op)").
#     * 1 -- tmux refused the kill and the session is still running;
#       no state or done file is written.
#     * 2 -- usage error: tmux not installed,
#       JOB_ID carries tmux-illegal characters, or ``--output`` points
#       at an existing non-directory.
#
# Idempotency: a second ``swarm kill`` invocation against the same
# job_id finds no live tmux session AND finds the state already
# terminal AND finds ``done.json`` already on disk. The state writer
# becomes a no-op transition (still atomically re-stamps the
# ``updated`` field, which is a desirable refresh) and the done
# sentinel writer skips overwrite when the target already exists --
# preserving byte-for-byte equality of the first sentinel.
# ---------------------------------------------------------------------------


def _emit_killed_done_sentinel(output_dir: Path) -> Path:
    """Atomically write ``done.json`` with ``terminal_status="killed"``.

    Idempotent on rerun: when the target already exists, the writer is
    a no-op and the existing bytes are preserved. This keeps the AC
    "Idempotent (kill twice no-op)" honest -- a second kill leaves the
    first sentinel intact rather than rewriting it with a fresh
    timestamp.

    The shape mirrors :class:`models.DoneSentinel` (DM-017) field set
    so a future :func:`reduce.emit_done_sentinel` consumer can parse
    both flavours uniformly. ``contract_path`` is the empty string
    because killed jobs do not produce a :class:`ResultContract` --
    the executor was interrupted before reduce could emit one.

    Uses the tmp + :func:`os.replace` idiom (IMM-6 / NFR-002) so a
    mid-write kill leaves no partial sentinel. The matching
    enforcement test lives in ``tests/swarm/test_imm6_atomic_write.py``
    which sweeps the swarm package for any line writing ``done.json``
    without ``os.replace(`` in the same module.
    """
    import os as _os

    target = output_dir / DONE_SENTINEL_FILENAME
    if target.is_file():
        # Idempotent: preserve the first sentinel's bytes verbatim.
        return target

    payload = {
        "atomic_write": True,
        "terminal_status": KILLED_TERMINAL_STATUS,
        "contract_path": "",
    }
    body = json.dumps(payload, sort_keys=True, indent=2) + "\n"
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_text(body, encoding="utf-8")
    _os.replace(tmp, target)
    return target


def _write_killed_terminal_state(output_dir: Path, job_id: str) -> None:
    """Flip ``.swarm-state.json`` to ``state="terminal"`` for the killed job.

    When the state file is absent (kill invoked before the executor
    wrote one) a stub is materialised so ``swarm status`` still has a
    consistent terminal record to read. When the existing state's
    ``job_id`` mismatches the kill target the state is overwritten --
    the operator deliberately invoked ``swarm kill JOB_ID --output
    DIR``, naming both halves; the kill flow trusts that pairing over
    the on-disk record.
    """
    from superclaude.cli.swarm.state import read_state, write_state

    state_path = output_dir / SWARM_STATE_FILENAME
    try:
        existing = read_state(state_path)
    except (json.JSONDecodeError, ValueError):
        # Corrupt prior state must not block the kill flow; rewrite it
        # with a fresh terminal stub so the artifact set stays
        # consistent for downstream readers.
        existing = None

    if existing is not None and existing.state == TERMINAL_STATE_VALUE:
        # Already terminal: refresh the ``updated`` stamp atomically
        # but keep the recorded job_id (the executor's record wins
        # when the state already reached terminal naturally).
        # F-P3-3 -- confine the write to the ``--output`` root (NFR-013 /
        # AC-014) so the kill flow cannot escape the directory it was given.
        write_state(state_path, existing, output_dir=output_dir)
        return

    # F-P3-3 -- output-confined terminal write (see above).
    write_state(
        state_path,
        SwarmState(state=TERMINAL_STATE_VALUE, job_id=job_id),
        output_dir=output_dir,
    )


@click.command("kill")
@click.argument("job_id", type=str, required=True)
@click.option(
    "--output",
    "output_dir",
    type=click.Path(path_type=Path, file_okay=False),
    default=None,
    help=(
        "Directory carrying the killed job's observability artifacts. "
        "When supplied, the kill flow flips ``.swarm-state.json`` to "
        "``state=terminal`` and emits ``done.json`` with "
        "``terminal_status=killed`` so polling consumers (the FR-029 "
        "``until [ -f done.json ]`` pattern) observe the terminated "
        "job. When omitted, only the tmux session is torn down."
    ),
)
def kill_cmd(job_id: str, output_dir: Optional[Path]) -> None:
    """Terminate a detached swarm tmux session (T07.08 / FR-005).

    Tears down the live ``swarm-<JOB_ID>`` tmux session via
    :func:`tmux.kill`. When ``--output`` is supplied, also writes the
    terminal-state artifacts (``.swarm-state.json`` flipped to
    ``terminal``; ``done.json`` carrying ``terminal_status=killed``)
    so the three-layer durable monitoring set (NFR-004) stays
    consistent across the four artifacts.

    Exit codes:

        * 0 -- session terminated cleanly OR no live session was
          present (the AC "Idempotent (kill twice no-op)" branch --
          calling kill on an already-terminated job is a clean no-op).
        * 1 -- tmux refused the kill and the session is still running;
          nothing is written to ``--output``.
        * 2 -- usage error: tmux is not installed, ``JOB_ID`` carries
          tmux-illegal characters, or ``--output`` points at a
          non-directory.

    Known limits. Typed inside the job's own tmux session, this command
    can be ended together with that session before it writes the final
    state with ``--output``; run it from another terminal. The command
    looks only in the tmux server it is typed in. Typed inside a tmux
    server on another socket it does not find the job: it then reports
    success (exit 0) and, with ``--output``, records the job as killed
    although the job still runs, so run it from outside that server.
    This case has not been tested.
    """
    # Lazy import keeps the module-load surface light for
    # ``validate`` / ``validate-lenses`` callers that never touch the
    # tmux integration.
    from superclaude.cli.swarm import tmux as swarm_tmux

    # Validate JOB_ID shape before any tmux subprocess fires so a
    # malformed id surfaces as EXIT_USAGE with a clear diagnostic
    # rather than an opaque tmux complaint downstream.
    try:
        target_name = swarm_tmux.session_name(job_id)
    except ValueError as exc:
        click.echo(f"swarm kill: invalid job_id: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)

    try:
        killed = swarm_tmux.kill(job_id)
    except swarm_tmux.TmuxUnavailableError as exc:
        # tmux is not installed: nothing to kill a session with.
        click.echo(f"swarm kill: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_USAGE)
    except swarm_tmux.TmuxKillFailedError as exc:
        # The job still runs: report it and record nothing as killed.
        click.echo(f"swarm kill: {exc}", err=True)
        raise click.exceptions.Exit(EXIT_INVALID)

    if killed:
        click.echo(
            f"swarm kill: terminated tmux session {target_name!r} "
            f"for job_id={job_id!r}",
            err=True,
        )
    else:
        # AC "Idempotent (kill twice no-op)" branch: no live session.
        # Report on stderr so stdout stays clean for any downstream
        # pipeline stage, and still flow through the terminal-state
        # writes when --output is supplied so the observability
        # artifact set remains consistent.
        click.echo(
            f"swarm kill: no live tmux session for job_id={job_id!r} "
            f"(looked for {target_name!r}); treating as already-terminated",
            err=True,
        )

    if output_dir is not None:
        # ``click.Path(file_okay=False)`` already rejected an existing
        # regular file; materialise the directory tree so the writers
        # below can target it without a prior ``mkdir -p``.
        output_dir.mkdir(parents=True, exist_ok=True)
        _write_killed_terminal_state(output_dir, job_id)
        _emit_killed_done_sentinel(output_dir)

    raise click.exceptions.Exit(EXIT_OK)


# ---------------------------------------------------------------------------
# T07.09 / FR-006 -- ``swarm scaffold`` subcommand.
#
# Emits a fully-populated starter JobSpec for the named lens so operators
# get a valid baseline they can edit (target.path, output.dir, model IDs,
# transport env contract) instead of authoring the DM-001 surface from
# scratch. Reuses :func:`_build_spec_from_lens` -- the same helper the
# ``swarm run --lens`` shortcut path uses -- so the scaffold output is
# byte-identical to what a bare ``swarm run --lens NAME`` would synthesize
# internally; a single helper guarantees scaffold-then-validate-then-run
# stays consistent without duplicating lens-defaulting logic.
#
# Output mode:
#
#     * Default -- pretty-printed JSON emitted to stdout so operators can
#       pipe straight into ``swarm validate`` or redirect to a file with
#       their shell of choice.
#     * ``--output PATH`` -- write the JSON document to ``PATH`` atomically
#       (tmp + ``os.replace``) so partial writes never leave a malformed
#       spec on disk. A confirmation line lands on stderr so stdout stays
#       clean for callers that combine the flag with a piped consumer.
#
# Lens guards:
#
#     * ``custom`` is rejected with :data:`EXIT_USAGE` -- the FR-021
#       escape hatch has no registry defaults to expand from; its prompts
#       flow in from ``--custom-prompt-dir`` at preflight, so a starter
#       spec for ``custom`` is meaningless.
#     * Unknown lens names are rejected with :data:`EXIT_USAGE` and the
#       list of well-known non-custom lenses, mirroring the
#       ``swarm run --lens`` diagnostic so operators learn one error
#       shape for both surfaces.
# ---------------------------------------------------------------------------


def _scaffold_spec_payload(lens_name: str) -> str:
    """Render the starter JobSpec for ``lens_name`` as pretty JSON text.

    Pretty-printing (2-space indent, trailing newline) is chosen so the
    emitted document is human-editable straight out of the box --
    scaffold output is meant to be opened in ``$EDITOR``, not stored
    compactly. The trailing newline matches POSIX text-file conventions
    so the file plays nicely with version control and ``cat``.
    """
    spec = _build_spec_from_lens(lens_name)
    return json.dumps(spec, indent=2, sort_keys=False) + "\n"


def _write_scaffold_atomic(output_path: Path, payload: str) -> None:
    """Atomic-write ``payload`` to ``output_path`` via ``tmp + os.replace``.

    Mirrors the atomic-write discipline used elsewhere in the swarm
    surface (NFR-002 / DM-014 state writes) so an interrupted scaffold
    never leaves a half-written file on disk. The temp file lives in the
    same directory as the target so ``os.replace`` is guaranteed to be
    atomic (same-filesystem rename).
    """
    import os
    import tempfile

    output_path = output_path.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{output_path.name}.",
        suffix=".tmp",
        dir=str(output_path.parent),
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(payload)
        os.replace(tmp_path, output_path)
    except BaseException:
        # Best-effort cleanup; surface the original exception to the caller.
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise


@click.command("scaffold")
@click.option(
    "--lens",
    "lens_name",
    type=str,
    required=True,
    help=(
        "Lens to scaffold a starter JobSpec for (e.g. bare-review). "
        "Expands lens defaults (system/user prompts, recipe, workers, "
        "line_cap, next-command template) into a full DM-001 JobSpec "
        "the operator can edit. ``custom`` and unknown lens names are "
        "rejected -- ``custom`` is the FR-021 escape hatch with no "
        "registry defaults to expand from. Directory-backed custom prompts "
        "use the JobSpec ``custom_prompt_dir`` field with ``lens: custom`` "
        "and are loaded at preflight; custom specs may instead supply "
        "inline prompts without a directory."
    ),
)
@click.option(
    "--output",
    "-o",
    "output_path",
    type=click.Path(dir_okay=False, path_type=Path),
    default=None,
    help=(
        "Write the starter JobSpec to PATH atomically (tmp + os.replace). "
        "When omitted, the JSON document is emitted to stdout so it can "
        "be piped straight into ``swarm validate`` or redirected with "
        "the shell of choice."
    ),
)
def scaffold_cmd(lens_name: str, output_path: Optional[Path]) -> None:
    """Emit a starter JobSpec for the named lens (FR-006 / T07.09).

    Generates a fully-populated DM-001 JobSpec for ``--lens NAME`` so
    operators have a valid baseline they can edit instead of authoring
    the spec from scratch. The emitted spec passes ``swarm validate``
    out of the box -- the only fields the operator MUST override before
    invoking ``swarm run`` are ``target.path`` (placeholder ``""``) and
    ``output.dir`` (placeholder ``""``). Model IDs are filled with
    ``lens-default-model-<i>`` placeholders that schema-validate but
    never reach the wire (the transport defaults to ``stub`` for the
    same safe-quick-dispatch reasoning as ``swarm run --lens``).

    Exit codes:

        * 0 -- starter spec rendered successfully (to stdout, or to
          ``--output`` when supplied).
        * 2 -- usage error: lens unknown, lens is the ``custom`` escape
          hatch (no registry defaults to expand from), or ``--output``
          path is unwritable.
    """
    # ``custom`` is the FR-021 escape hatch: prompts flow in from
    # --custom-prompt-dir at preflight, so the registry carries no
    # defaults to expand from. Reject explicitly so operators learn the
    # same diagnostic shape ``swarm run --lens custom`` produces.
    if lens_name == "custom":
        click.echo(
            "swarm scaffold: --lens custom is not scaffoldable (FR-021 "
            "escape hatch); author a spec by hand with custom_prompt_dir "
            "set and validate via ``swarm validate``",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    if lens_name not in LENSES:
        known = ", ".join(n for n in LENS_NAMES if n != "custom")
        click.echo(
            f"swarm scaffold: unknown lens {lens_name!r}; known lenses: {known}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    payload = _scaffold_spec_payload(lens_name)

    if output_path is None:
        # Stdout mode -- the JSON document is the entire stdout payload
        # so pipelines (``swarm scaffold --lens NAME | swarm validate ...``)
        # see a clean JSON stream. ``click.echo`` adds its own newline,
        # but the payload already terminates with ``\n``; pass
        # ``nl=False`` so the document is not double-newline-terminated.
        click.echo(payload, nl=False)
        raise click.exceptions.Exit(EXIT_OK)

    try:
        _write_scaffold_atomic(output_path, payload)
    except OSError as exc:
        click.echo(
            f"swarm scaffold: cannot write {output_path}: {exc}",
            err=True,
        )
        raise click.exceptions.Exit(EXIT_USAGE)

    # Confirmation lands on stderr so stdout stays clean for callers
    # that combine ``--output`` with a piped consumer.
    click.echo(
        f"swarm scaffold: wrote starter spec for lens {lens_name!r} to {output_path}",
        err=True,
    )
    raise click.exceptions.Exit(EXIT_OK)
