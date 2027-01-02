"""Pure renderer for ``superclaude sweep``: Markdown report and JSON v1 (DESIGN 7.1, 7.4, 7.5).

Every function here is a pure function of a ``SweepResult`` and a ``SweepContext``: it
reads no clock, no file and no environment variable, and it starts no process. The one
exception is the list of recovery outcomes (issue 1264): it reads the unstick job's
``outcomes.jsonl``, in the state folder that ``XDG_STATE_HOME`` names. Only the
standard library ``re`` and ``unicodedata`` and the ``models`` module are imported. The
publication of the report (the one write) lives in ``commands``, never here.

``to_json`` builds the JSON v1 object that is saved beside the report. ``to_compact`` cuts it
down to the version 2 object (issue 939): ``schema_version``, ``report_path`` and ``summary``.

JSON v1 key ``asks`` (issue 980, additive, schema_version stays 1): one object per open ask
in the transcript tails read, oldest first, one entry per ask id. Keys: ``ask_id``,
``kind`` (``marker``, ``selection``, ``dispatch`` or ``file``), ``row_id`` (the session row that holds it),
``question`` (sanitized, never cut), ``options`` (``[{"label", "description"}]`` in the order
shown), ``record_time``, ``age_seconds``, ``past_limit`` (True when older than the 10 minute
delivery limit of WORKER-CONTRACT.md S14, None when the age is unknown),
``past_degraded_limit`` (the same against the 15 minute degraded limit), ``moved_on``,
``multi_select``, ``alias``, ``project_key`` (the Claude project folder of the session's
transcript, None without one), ``project_folder`` (issue 1238, additive: the real folder the
session was launched in, from the transcript's own ``cwd``, else None; the key is lossy) and, since issue 1298, ``source_path`` (the file a file ask was
written to, else None), ``quality`` (the ids of the checks the ask failed, a list), ``repairs``
(the id of the earlier ask this one repairs, else None) and ``fields`` (the parsed ask block with
every string sanitized, else None). The dashboard of issues 409 and 716 reads this key.

JSON v1 key ``safety_net`` (issue 980, additive): ``last_scan_at`` (when ``superclaude asks
relay`` last finished a complete scan, None when none is recorded), ``limit_seconds`` (the
delivery limit) and ``lapsed`` (True when the last scan is older than the limit, None when it
is unknown), so a lapsed monitor shows on the dashboard as well as in the report.

JSON v1 key ``ask_coverage`` (issue 757, additive): ``complete`` (False when an ask could have been
missed), ``unknown_rows`` (sorted ids of rows whose transcript tail was cut with no human
reply in it), ``excluded_rows`` (issue 1285: sorted ids of rows left out of ask coverage because
their cut transcript is idle past the sweep window and no Orca join claimed it; they never make
``complete`` False) and ``unscanned_sources`` (sanitized names of unscanned Claude project and
transcript sources). The ask relay reads it instead of the report text.

JSON v1 key ``rows[].detail`` (issue 706, additive): ``worktree_path``, ``branch``, ``origin_repo``,
``links`` (``issue`` read from the branch name; ``pull_request``: issue 1173, ``{number, url, draft, title,
basis}`` when exactly one open pull request has the session's branch in a linkable repository, else null), ``dimensions``
(``lifecycle``, ``health``, ``result``, ``freshness``, ``progress``: issue 1599, ``advancing``,
``quiet`` or ``unknown`` for a worker row, null for a pull request or inbox row; ``retry``: issue 1264,
``none``, ``hung`` or ``helper_hung``, always ``none`` for a pull request or inbox row), ``summary``, ``recommendation`` (the
report's own "Next inspection" sentence for the row's rule, tagged ``derived``) and
``source``; each ``worktrees[]`` entry also gains ``branch`` and ``origin_repo``.
"""

from __future__ import annotations

import dataclasses
import json
import re
import unicodedata
from collections import Counter
from datetime import datetime
from typing import NamedTuple

from superclaude import __version__
from superclaude.cli.engine.state import engine_dir, root_key
from superclaude.contracts import progress as progress_contract

from .models import (
    BRIEF_SOURCE,
    CLASSES,
    COMPACT_SCHEMA_VERSION,
    HELPER_LIST_MAX,
    INBOX_ROW_CLASS,
    INBOX_ROW_RULE,
    JSON_SCHEMA_VERSION,
    PACKAGE_STATES,
    PR_ROW_CLASS,
    PR_ROW_RULE,
    REQUEST_GAP_MAX_S,
    REQUEST_RUN_AGE_S,
    REQUEST_RUN_MIN,
    RETRY_NONE,
    SCAN_CAP_REASON,
    ClassifiedRow,
    InboxMessage,
    PullRequest,
    RequestRun,
    SourceCoverage,
    SweepContext,
    SweepResult,
    WorktreeState,
    watched_repos,
)

CHECKED_ORCA_VERSION: str = "1.4.245"
CELL_MAX: int = 200  # SP-23 (D4): a table cell is cut to this many characters
PR_TITLE_MAX: int = 120  # issue 1173: the title on a session row's pull request link

_IDLE = CLASSES[5]  # "idle": the Historical sessions rows
_UNKNOWN = CLASSES[7]  # "could not determine"
_SILENT = CLASSES[8]  # "live but silent" (issue 1599)

NO_RECORDS = "No matching records. This is not an all-clear."
DISTINCT = "Distinct affected sessions: {n} (set union, not a sum)"
BOUND_LINE = "[Show cap or time budget reached; row total is a lower bound]"
PAGE_LINE = "[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]"
WORKTREES_LINE = "[child worktrees not discovered: Orca unavailable; worktree count is a lower bound]"
# Orca answered, but the ``orca worktree ps`` source is unscanned (DESIGN 7.5): the reason is
# that source row's ``unscanned`` text, passed through ``sanitize``.
WORKTREES_PS_LINE = (
    "[child worktrees not discovered: orca worktree ps unscanned ({reason}); "
    "worktree count is a lower bound]"
)
# Must equal ``classify.NOTE_NO_CONTRACT``.
NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
# Must equal ``classify.NOTE_INVALID_CONTRACT``: a parsed contract that failed validation.
INVALID_CONTRACT = "invalid contract:"
NO_CONTRACT_HEADING = "### Settled workers with no contract read ({n})"
NO_CONTRACT_LINE = (
    "These workers have settled in Orca but no parsed contract was read for them, so "
    "they are not counted as finished and nothing here says it is safe to close them."
)
WC13_NOTE = "WC-13 violation, review"
SP24_LINE = (
    "Stalled and fenced are not observed in Phase 1; a zero count does not mean "
    "none occurred."
)
UNDETERMINED_NEXT_LINE = (
    "Next inspection: read the group's Evidence, Note and Source reason lines, then the "
    "sources marked unscanned in Source coverage (if none, the session's last transcript "
    "lines)."
)
SAFE_COLUMN = "Safe to close (terminal / worktree)"
PACKAGE_LINE_MAX = 400  # characters of one package catalog line, longer only for one id
REPO_NOT_CONFIRMED = "Repository not confirmed as the same for every worktree; packages are matched by id"
# WORKER-CONTRACT.md S14: an ask reaches the owner within 10 minutes (15 when degraded).
# The sources whose scan decides whether every ask was seen (used by ``ask_coverage`` below and
# by ``superclaude.cli.asks.relay``): the Claude project folders and the transcripts.
ASK_SOURCE_PREFIXES = ("claude project ", "transcript ")
ASK_DELIVERY_LIMIT_S = 600
ASK_DEGRADED_LIMIT_S = 900
# Owner ruling D2 of issue 1452: a question from a session idle for more than 72 hours is not re-asked.
ASK_EXPIRY_S = 72 * 3600
ASKS_HEADING = "## Asks waiting for the owner"
ASKS_NONE = (
    "None found in the transcript tails read. This is not an all-clear: an ask outside "
    "a cut tail is listed below as coverage unknown."
)
ASKS_LIMIT_LINE = (
    "Delivery limit: 10 minutes from the record time (15 when degraded). Past limit is "
    "yes when the ask is older than 10 minutes; the sweep cannot see whether delivery is "
    "degraded, so the JSON also carries past_degraded_limit (older than 15 minutes). "
    "Seen is not resolved: the sweep does not know whether an ask was relayed."
)
LAPSE_LINE = (
    "Safety net lapsed: last sweep older than the delivery limit (last complete ask scan "
    "{when}, {age} ago; limit 10 minutes)"
)
NO_SCAN_LINE = (
    "Safety net: no complete ask scan is recorded (the engine tick has not run the ask "
    "relay yet, or no run ledger exists to hold the time)."
)
SAFE_TO_CLOSE_LINE = (
    "Safe to close never prints yes in Phase 1: each cell gives the terminal value, "
    "the worktree value and, in parentheses, the reason for both."
)

# The ``next inspection`` value per rule name: what to read or check, nothing more.
# One rule can match rows with different evidence, so ``waiting_signal`` and ``fallback``
# name what the row's own Evidence cell names and stay true for every outcome of the rule.
NEXT_INSPECTION: dict[str, str] = {
    "blocked_contract": "read the contract's blocked question and the worker's last "
    "transcript lines",
    "orca_exit_proof": "read the worker's last transcript lines and its Orca worker-show "
    "result",
    "fenced": "read the fencing evidence named in the row",
    "waiting_signal": "read what the Evidence cell names: the Orca agent-wait entry and the "
    "worker's last transcript lines, the contract, or the ready Task in Orca task-list",
    "terminal_ask": "read the open ask in the worker's last transcript lines: the marker "
    "line, or the selection with its options",
    "working": "read the worker's last transcript lines to confirm it is active",
    "silent": "read the worker's last transcript lines and check what it is waiting for",
    "finished": "read the worker's report file and its contract",
    "idle": "read the session's last transcript lines",
    "person_active": "read the session's last transcript lines",
    "fallback": "read the row's Evidence and Notes cells, then the sources marked "
    "unscanned in Source coverage (if none, the session's last transcript lines)",
}
_NEXT_DEFAULT = "read the row's evidence and the source it names"

_SESSION_DIMENSIONS = (
    "Lifecycle",
    "Phase",
    "Health",
    "Approval",
    "Freshness",
    "Result",
    "Admission",
    "Evidence packet",
    "Policy",
    "Tests/review",
)


# --- Small helpers ----------------------------------------------------------------------


def _iso(value: object) -> str | None:
    """UTC ISO 8601 with a ``Z`` suffix for an aware UTC datetime; None for anything else."""
    if value is None or not hasattr(value, "isoformat"):
        return None
    return value.isoformat(timespec="seconds").replace("+00:00", "Z")  # type: ignore[attr-defined]


def _window_text(window: object) -> str:
    seconds = int(window.total_seconds())  # type: ignore[attr-defined]
    if seconds > 0 and seconds % 3600 == 0:
        return f"{seconds // 3600}h"
    if seconds > 0 and seconds % 60 == 0:
        return f"{seconds // 60}m"
    return f"{seconds}s"


def _yn(value: bool | None) -> str:
    return "unknown" if value is None else ("yes" if value else "no")


def _age_text(seconds: int | None) -> str:
    if seconds is None:
        return "unknown"
    if seconds < 60:
        return f"{seconds}s"
    if seconds < 3600:
        return f"{seconds // 60}m"
    if seconds < 86400:
        return f"{seconds // 3600}h {seconds % 3600 // 60}m"
    return f"{seconds // 86400}d {seconds % 86400 // 3600}h"


def _age_now(result: SweepResult, ctx: SweepContext) -> datetime:
    """The time ages count from: the end of the scan, as ``classify_all`` compares record times
    (issue 1699), so what was stamped while the sweep read is not "in the future"."""
    return max(ctx.now, result.collected_end)


def _wait_age_s(row: ClassifiedRow, now: datetime) -> int | None:
    """Seconds since a wait began (SP-15): the earlier of a blocked contract's file time and
    the agentWait time; None when neither is known or the earlier one is after ``now``."""
    orca, contract = row.row.orca, row.row.contract
    times = []
    if contract is not None and contract.worker_status == "blocked":
        times.append(contract.mtime)
    if orca is not None and orca.agent_wait is not None:
        times.append(orca.agent_wait_since)
    known = [t for t in times if t is not None]
    if not known:
        return None
    seconds = int((now - min(known)).total_seconds())
    return seconds if seconds >= 0 else None


def _table(
    headers: tuple[str, ...],
    rows: list[tuple[str, ...]],
    whole: tuple[str, ...] = (),
) -> str:
    """A Markdown table; every cell goes through ``cell`` and an empty cell is ``none``.

    A column named in ``whole`` goes through ``sanitize`` only, so it is never cut.
    """
    render_cell = [sanitize if header in whole else cell for header in headers]
    lines = [
        "| " + " | ".join(headers) + " |",
        "|" + "|".join("---" for _ in headers) + "|",
    ]
    for row in rows:
        cells = (fn(value) or "none" for fn, value in zip(render_cell, row))
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def _unread_count(result: SweepResult) -> int:
    """The number of source rows that carry a reason they were not scanned."""
    return sum(1 for s in result.sources if s.unscanned)


def _is_ready(row: ClassifiedRow) -> bool:
    return row.row.orca is not None and row.row.orca.status == "ready"


def _rows(result: SweepResult, class_name: str) -> list[ClassifiedRow]:
    return [r for r in result.rows if r.classification.class_name == class_name]


def _distinct(ids: object) -> str:
    return DISTINCT.format(n=len(set(ids)))  # type: ignore[call-overload]


def _version_line(observed: str | None) -> str:
    if observed is not None and observed.split("-", 1)[0] == CHECKED_ORCA_VERSION:
        return f"Orca lock risk: unlikely (checked for Orca {CHECKED_ORCA_VERSION})"
    seen = sanitize(observed) if observed else "unknown"
    return (
        f"Orca lock risk: UNVERIFIED (checked for Orca {CHECKED_ORCA_VERSION}; "
        f"observed {seen})"
    )


def _worktrees_line(result: SweepResult) -> str | None:
    """The header banner for incomplete worktree discovery, or None when it is complete."""
    if not result.orca_available:
        return WORKTREES_LINE
    for s in result.sources:
        if s.name == "orca worktree ps" and s.unscanned:
            return WORKTREES_PS_LINE.format(reason=sanitize(s.unscanned))
    return None


# --- Sections (DESIGN 7.5, in order) ----------------------------------------------------


def _scan_age_s(ctx: SweepContext) -> int | None:
    """Seconds since the ask safety net last finished a complete scan; None when unknown or in the future."""
    if ctx.last_scan_at is None:
        return None
    seconds = int((ctx.now - ctx.last_scan_at).total_seconds())
    return seconds if seconds >= 0 else None


def _lapse_line(ctx: SweepContext) -> str | None:
    """The lapse line when the last complete scan is older than the delivery limit, else None."""
    age = _scan_age_s(ctx)
    if age is None or age <= ASK_DELIVERY_LIMIT_S:
        return None
    return LAPSE_LINE.format(when=_iso(ctx.last_scan_at), age=_age_text(age))


def _scan_lines(ctx: SweepContext) -> list[str]:
    """Header lines for the safety net: the last scan time when known, then the lapse line."""
    if ctx.last_scan_at is None:
        return []
    lines = [f"Last complete ask scan: {_iso(ctx.last_scan_at)}"]
    lapse = _lapse_line(ctx)
    return lines + ([lapse] if lapse else [])


def _folders_line(scope) -> str:  # a models.ProjectScope; report.py imports only models
    """The folders the sweep reads: the main checkout and its Orca worktree folder."""
    if scope.known:
        return sanitize(f"Project folders: {scope.main} . {scope.worktree_folder}")
    return sanitize(
        f"Project folders: {scope.root} only (identity unknown: {scope.reason})"
    )


def _header(result: SweepResult, ctx: SweepContext) -> str:
    summary = result.summary
    shown, total = summary["visible"], summary["total"]
    sources = (
        f"{len(result.sources)} source rows ({_unread_count(result)} unscanned), "
        "listed under Source coverage"
        if result.sources
        else "none"
    )
    lines = [
        f"READ ONLY . observed {_iso(ctx.now)} . collected "
        f"{_iso(result.collected_start)} to {_iso(result.collected_end)} "
        "(not an atomic runtime snapshot)",
        f"Scope: Runs {sanitize(', '.join(ctx.runs)) or 'none'} . worktrees "
        f"{len(result.worktrees)} . sessions {shown}/{total} "
        f"(lower bound: remote hosts not scanned) . window {_window_text(ctx.window)}",
        *([sanitize(ctx.run_source)] if ctx.run_source is not None else []),
        *_scan_lines(ctx),
        *([_folders_line(ctx.scope)] if ctx.scope is not None else []),
        f"Orca binary: {sanitize(result.orca_binary)}",
        f"Sources: {sources}",
        "Messages coverage: partial",
        _version_line(result.orca_version),
        "Untracked paths: listed per file (--untracked-files=all); not observed in a "
        "worktree whose status was unread",
    ]
    worktrees_line = _worktrees_line(result)
    if worktrees_line is not None:
        lines.append(worktrees_line)
    if int(summary["bound_reached"]) >= 1:  # type: ignore[call-overload]
        lines.append(BOUND_LINE)
    if result.truncated:
        lines.append(PAGE_LINE)
    return "\n".join(lines)


def _source_coverage(result: SweepResult, ctx: SweepContext) -> str:
    out = ["## Source coverage", ""]
    if not result.sources:
        out.append(NO_RECORDS)
        return "\n".join(out)
    rows = [
        (
            s.name,
            s.coverage,
            "unknown" if s.age_seconds is None else str(s.age_seconds),
            f"unscanned: {s.unscanned}" if s.unscanned else "",
        )
        for s in result.sources
    ]
    headers = ("Source", "Coverage", "Age (s)", "Unscanned")
    # the one source list of the report, so its names and reasons are never cut (issue 939)
    out.append(_table(headers, rows, whole=("Source", "Coverage", "Unscanned")))
    return "\n".join(out)


def _open_asks(result: SweepResult, ctx: SweepContext) -> list:
    """``(ask, row)`` per ask id, oldest first; one entry per id however many rows hold it."""
    seen: dict = {}
    for r in result.rows:
        for ask in r.row.asks:
            seen.setdefault(ask.ask_id, (ask, r))

    def age_of(item: tuple) -> int | None:
        stamp = item[0].record_ts
        if stamp is None:
            return None
        seconds = int((_age_now(result, ctx) - stamp).total_seconds())
        return seconds if seconds >= 0 else None

    ordered = sorted(
        seen.values(),
        key=lambda i: (age_of(i) is None, -(age_of(i) or 0), i[0].ask_id),
    )
    return [(ask, r, age_of((ask, r))) for ask, r in ordered]


def _past_limit(age: int | None) -> bool | None:
    return None if age is None else age > ASK_DELIVERY_LIMIT_S


def _past_degraded_limit(age: int | None) -> bool | None:
    """The sweep cannot see whether delivery is degraded: this is the 15 minute reading."""
    return None if age is None else age > ASK_DEGRADED_LIMIT_S


def _ask_expired(row: object, ctx: SweepContext) -> bool:
    """True when the ask's session was last active more than ``ASK_EXPIRY_S`` before ``ctx.now``.

    An equal, a future or a missing ``last_activity`` is not expired. ``getattr`` because several
    report tests build their rows from ``SimpleNamespace``."""
    last = getattr(getattr(row, "row", None), "last_activity", None)
    return last is not None and (ctx.now - last).total_seconds() > ASK_EXPIRY_S


def _sanitized(value: object) -> object:
    """A parsed value with every string sanitized, lists and objects walked, other values kept."""
    if isinstance(value, str):
        return sanitize(value)
    if isinstance(value, (list, tuple)):
        return [_sanitized(v) for v in value]
    if isinstance(value, dict):
        return {sanitize(k): _sanitized(v) for k, v in value.items()}
    return value


def _options_text(options: tuple) -> str:
    return "; ".join(f"{i}. {label}" for i, (label, _) in enumerate(options, 1))


def _asks(result: SweepResult, ctx: SweepContext) -> str:
    """Asks waiting for the owner (issue 980): the question is printed word for word.

    Only the ask id, the handle and the option labels go through ``cell``, which cuts text
    at 200 characters; the question goes through ``sanitize`` alone, so it is never cut.
    """
    items = _open_asks(result, ctx)
    out = [ASKS_HEADING, ""]
    if items:
        headers = (
            "Ask ID",
            "Handle",
            "Kind",
            "Age",
            "Past limit",
            "Question",
            "Options",
        )
        lines = [
            "| " + " | ".join(headers) + " |",
            "|" + "|".join("---" for _ in headers) + "|",
        ]
        for ask, r, age in items:
            lines.append(
                "| "
                + " | ".join(
                    (
                        cell(ask.ask_id) or "none",
                        cell(r.row.row_id) or "none",
                        ask.kind,
                        _age_text(age),
                        _yn(_past_limit(age)),
                        sanitize(ask.question) or "none",
                        cell(_options_text(ask.options)) or "none",
                    )
                )
                + " |"
            )
        out += lines
        expired = [cell(ask.ask_id) for ask, r, _ in items if _ask_expired(r, ctx)]
        if expired:
            out += [
                "",
                "Expired (session idle over 72 hours; unanswered, not relayed): "
                + ", ".join(expired),
            ]
    else:
        out.append(ASKS_NONE)
    unknown = sorted(r.row.row_id for r in result.rows if r.row.ask_coverage_unknown)
    out += ["", ASKS_LIMIT_LINE]
    if ctx.last_scan_at is None:
        out.append(NO_SCAN_LINE)
    if unknown:
        out.append(
            "Ask coverage unknown (tail cut, no human reply in it): "
            + sanitize(", ".join(unknown))
        )
    return "\n".join(out)


def _waiting_a(result: SweepResult, ctx: SweepContext) -> str:
    # A terminal ask has no contract question; the asks group above lists it in full.
    rows = [
        r
        for r in result.rows
        if r.classification.waiting_kind == "a"
        and r.classification.rule != "terminal_ask"
    ]
    now = _age_now(result, ctx)
    aged = [(_wait_age_s(r, now), r) for r in rows]
    # Oldest first, tie-break by ID; rows of unknown age follow as their own group.
    known = sorted(
        ((a, r) for a, r in aged if a is not None),
        key=lambda p: (-p[0], p[1].row.row_id),
    )
    unknown = sorted(
        ((a, r) for a, r in aged if a is None), key=lambda p: p[1].row.row_id
    )
    table_rows = []
    for age, r in known + unknown:
        row, orca = r.row, r.row.orca
        affected = ", ".join(
            part
            for part in (
                f"Run {orca.run}" if orca is not None else "",
                f"worktree {orca.worktree_path}" if orca and orca.worktree_path else "",
            )
            if part
        )
        table_rows.append(
            (
                row.row_id,
                _age_text(age),
                (row.contract.blocked_question if row.contract else None) or "unknown",
                "unknown",
                "unknown",
                affected or "unknown",
                r.classification.evidence,
            )
        )
    out = ["## Waiting on a person (a)", ""]
    if table_rows:
        headers = (
            "ID",
            "Age",
            "Question",
            "Requested by",
            "Decision owner",
            "Affected",
        )
        out.append(_table((*headers, "Evidence"), table_rows))
        out += ["", _distinct(r.row.row_id for r in rows)]
    else:
        out.append(NO_RECORDS)
    out += ["", "Seen is not resolved", "Answered: could not determine"]
    return "\n".join(out)


def _waiting_b(result: SweepResult, ctx: SweepContext) -> str:
    rows = [r for r in result.rows if r.classification.waiting_kind == "b"]
    frozen = sorted((r for r in rows if not _is_ready(r)), key=lambda r: r.row.row_id)
    ready = sorted((r for r in rows if _is_ready(r)), key=lambda r: r.row.row_id)
    out = ["## Waiting on a person (b)", ""]
    if frozen:
        out.append(
            _table(
                ("ID", "Policy reason", "Evidence"),
                [
                    (r.row.row_id, r.classification.rule, r.classification.evidence)
                    for r in frozen
                ],
            )
        )
    else:
        out.append(NO_RECORDS)
    out += [
        "",
        "### Ready Tasks needing ownership review (creator not observable in Phase 1)",
        "",
    ]
    if ready:
        out.append(
            _table(
                ("ID", "Run", "Evidence"),
                [
                    (
                        r.row.row_id,
                        r.row.orca.run if r.row.orca else "",
                        r.classification.evidence,
                    )
                    for r in ready
                ],
            )
        )
    else:
        out.append(NO_RECORDS)
    out += ["", f"Ready Tasks: {len(ready)}"]
    if rows:
        out += ["", _distinct(r.row.row_id for r in rows)]
    return "\n".join(out)


class ReasonGroup(NamedTuple):
    """Undetermined rows that share one reason. ``label`` is local to one report."""

    label: str
    key: tuple
    rows: tuple[ClassifiedRow, ...]  # sorted by row_id


def _fold(
    headers: tuple[str, ...], rows: list[tuple[str, ...]]
) -> tuple[list[tuple[str, str]], tuple[str, ...], list[tuple[str, ...]]]:
    """(values every row shares, the remaining headers, the remaining rows).

    ``ID`` is never folded. Raw values are compared, so two values that only look alike
    after ``sanitize`` stay apart.
    """
    same = [
        i
        for i, header in enumerate(headers)
        if header != "ID" and len({row[i] for row in rows}) == 1
    ]
    keep = [i for i in range(len(headers)) if i not in same]
    return (
        [(headers[i], rows[0][i]) for i in same],
        tuple(headers[i] for i in keep),
        [tuple(row[i] for i in keep) for row in rows],
    )


def _unread_reasons(result: SweepResult) -> dict[str, list[str]]:
    """Each raw source name with every reason it was not scanned."""
    reasons: dict[str, list[str]] = {}
    for s in result.sources:
        if s.unscanned:
            reasons.setdefault(s.name, []).append(s.unscanned)
    return reasons


def _source_reasons(
    r: ClassifiedRow, unread: dict[str, list[str]]
) -> tuple[tuple[str, str], ...]:
    """The (kind, reason) pairs of the unread sources that belong to this row."""
    names: list[tuple[str, str]] = []
    orca, path = r.row.orca, r.row.transcript_path
    if orca is not None:
        names += [
            ("contract", f"contract {orca.dispatch}"),
            ("worker-show", f"orca worker-show {orca.dispatch}"),
            ("brief search", BRIEF_SOURCE + orca.dispatch),
        ]
    if path is not None:
        names += [
            ("transcript", f"transcript {path}"),
            ("claude project", f"claude project {path.parent.name} {path.name}"),
        ]
    return tuple(
        sorted({(kind, text) for kind, name in names for text in unread.get(name, ())})
    )


def _reason_key(r: ClassifiedRow, unread: dict[str, list[str]]) -> tuple:
    """What two rows must share to be one group: rule, notes (else evidence), sources."""
    c, why = r.classification, _source_reasons(r, unread)
    if c.notes:
        return (c.rule, "notes", c.notes, why)
    return (c.rule, "evidence", c.evidence, why)


def _reason_groups(result: SweepResult) -> list[ReasonGroup]:
    """The undetermined rows by reason: the settled workers with no contract read come
    last, and within each part the larger group comes first."""
    unread = _unread_reasons(result)
    grouped: dict[tuple, list[ClassifiedRow]] = {}
    for r in sorted(_rows(result, _UNKNOWN), key=lambda r: r.row.row_id):
        grouped.setdefault(_reason_key(r, unread), []).append(r)
    ordered = sorted(
        grouped.items(),
        key=lambda item: (
            NO_CONTRACT in item[1][0].classification.notes,
            -len(item[1]),
            item[0],
        ),
    )
    return [
        ReasonGroup(f"R{n}", key, tuple(rows))
        for n, (key, rows) in enumerate(ordered, 1)
    ]


def _group_lines(group: ReasonGroup) -> list[str]:
    """One group: its shared text once, then a table of what differs between its rows."""
    first = group.rows[0].classification
    out = [
        f"Reason {group.label} ({len(group.rows)} sessions), rule {sanitize(first.rule)}"
    ]
    out += [f"- Note: {sanitize(note)}" for note in first.notes]
    out += [
        f"- Source reason ({kind}): {sanitize(text)}" for kind, text in group.key[-1]
    ]
    held = Counter(r.classification.evidence for r in group.rows)
    codes: dict[str, str] = {}  # evidence text to its code, for texts that repeat
    if len(held) == 1:
        out.append(f"- Evidence: {sanitize(first.evidence) or 'none'}")
    else:
        for text, count in held.items():
            if count > 1:
                codes[text] = f"E{len(codes) + 1}"
                out.append(
                    f"- Evidence {codes[text]} ({count} sessions): "
                    f"{sanitize(text) or 'none'}"
                )
    differs = len(held) > 1
    headers = ("ID", *_SESSION_DIMENSIONS, SAFE_COLUMN)
    rows = [
        (r.row.row_id, *_dimension_cells(r), _safe_cell(r))
        + (
            (codes.get(r.classification.evidence, r.classification.evidence),)
            if differs
            else ()
        )
        for r in group.rows
    ]
    shared, headers, rows = _fold(headers + (("Evidence",) if differs else ()), rows)
    if shared:
        values = " . ".join(f"{h} {sanitize(v) or 'none'}" for h, v in shared)
        out.append(f"- Same for all: {values}")
    return [*out, "", _table(headers, rows, whole=headers)]


def _could_not_determine(result: SweepResult, ctx: SweepContext) -> str:
    out = ["## Could not determine", ""]
    groups = _reason_groups(result)
    if not groups:
        out.append(NO_RECORDS)
        return "\n".join(out)
    ids = [r.row.row_id for group in groups for r in group.rows]
    out += [
        f"{len(ids)} sessions, {len(groups)} reasons. Each is in one reason group below "
        "and not in the Sessions table.",
        UNDETERMINED_NEXT_LINE,
    ]
    settled = [g for g in groups if NO_CONTRACT in g.rows[0].classification.notes]
    for group in groups:
        if settled and group is settled[0]:
            count = sum(len(g.rows) for g in settled)
            out += ["", NO_CONTRACT_HEADING.format(n=count), "", NO_CONTRACT_LINE]
        out += ["", *_group_lines(group)]
    out += ["", _distinct(ids)]
    return "\n".join(out)


def _retained_problems(result: SweepResult, ctx: SweepContext) -> str:
    lines: list[str] = []
    # One line per package set and problem; the ids and paths are under Worktrees.
    for packages in _package_sets(result):
        states = _states(packages.holders)
        problems = (
            ("conflict" in states, "in both to-do/ and done/ (conflict)"),
            (
                "interrupted-archive" in states,
                "with an interrupted archive (.archiving marker present)",
            ),
            (
                any(shared for _path, _state, shared in packages.holders),
                "active in several worktrees",
            ),
        )
        lines += [
            f"{packages.label}: {len(packages.ids)} packages {what}, see Worktrees"
            for present, what in problems
            if present
        ]
    for r in sorted(result.rows, key=lambda r: r.row.row_id):
        if WC13_NOTE in r.classification.notes:
            lines.append(f"{sanitize(r.row.row_id)}: {WC13_NOTE}")
    # A parsed contract that failed validation, in whatever class its row is. Any note may
    # carry the prefix (it is not always the first note); an unread contract never does.
    # An undetermined row's note is printed in its reason group, so only point there.
    labels = {r.row.row_id: g.label for g in _reason_groups(result) for r in g.rows}
    for r in sorted(result.rows, key=lambda r: r.row.row_id):
        invalid = next(
            (n for n in r.classification.notes if n.startswith(INVALID_CONTRACT)), None
        )
        if invalid is not None:
            label = labels.get(r.row.row_id)
            what = f"invalid contract, see reason {label}" if label else invalid
            lines.append(
                f"{sanitize(r.row.row_id)} ({sanitize(r.classification.class_name)}): "
                f"{sanitize(what)}"
            )
    bound = int(result.summary["bound_reached"])  # type: ignore[call-overload]
    if bound >= 1:
        lines.append(
            f"Show cap or time budget reached: {bound} Orca rows have no worker-show result"
        )
    out = ["## Retained problems", ""]
    out += [f"- {line}" for line in lines] if lines else [NO_RECORDS]
    return "\n".join(out)


def _dimension_cells(r: ClassifiedRow) -> tuple[str, ...]:
    row = r.row
    freshness = row.freshness
    if row.freshness_age_s is not None:
        freshness = f"{row.freshness} ({row.freshness_age_s}s)"
    return (
        row.lifecycle,
        row.phase,
        row.health,
        row.approval,
        freshness,
        row.result,
        row.admission,
        row.evidence_packet,
        "frozen" if r.policy == "frozen" else "unknown",  # never "not frozen" (OQ-11)
        row.tests_review if row.tests_review is not None else "unavailable",
    )


REQUEST_LOOP_HEADING = "### Sessions in a request loop ({n})"
REQUEST_LOOP_LINE = (
    "These sessions show a loop of repeated model requests with no reply between them "
    f"(at least {REQUEST_RUN_MIN} requests, the first at least {REQUEST_RUN_AGE_S} seconds ago, the "
    f"newest at most {REQUEST_GAP_MAX_S} seconds ago), in their own log or in a helper log. On this "
    "machine 4 of 9 such loops got a reply by themselves within 24 minutes, so a mark is a "
    "request to look and not proof that the session needs help."
)
REQUEST_LOOP_UNREAD = (
    "Marked rows with a note the change watcher lists as unread (shown here only, they wake "
    "nobody): {n}"
)
REQUEST_LOOP_LIMITS = (
    "A hang that writes no second request record is not detected (one request that never ends "
    "and is never retried).",
    f"A loop shorter than {REQUEST_RUN_AGE_S} seconds is never marked.",
    f"A session that died inside a loop can stay marked for up to {REQUEST_GAP_MAX_S} seconds "
    "after its last record.",
    "A background helper that hangs while its parent keeps working is not marked.",
    "A second hung helper under a row already marked helper_hung causes no second wake.",
    f"A client that retries more than {REQUEST_GAP_MAX_S} seconds apart is never marked.",
    "A session with an open ask is never marked, however old the ask is.",
    "A loop whose newest request is dated after the scan (a wrong clock) is not marked.",
    f"A session whose helper folders hold more than {HELPER_LIST_MAX} entries in all has none "
    "of its helper logs read; the scan, not the row, then gets one source row helper logs with "
    "the reason listing failed.",
    # 20 is HELPER_RUN_LOGS in probes.py, which this module may not import; a test pins it.
    "At most the 20 newest helper logs of a session in the window are read. The rest, a helper "
    "log that cannot be opened, the helper logs left when the scan's time is spent and every "
    "helper log of a session whose own log was not read are counted in one source row helper "
    "logs for the whole scan; that row names no session and puts no note on any row.",
    "A mark rests only on logs that were read: a skipped helper log never causes a mark and "
    "never stops the wake for one. A hung helper whose log is skipped is not marked, and when "
    "its log stops being read after the watcher confirmed the mark, the watcher reports the "
    "mark as cleared at the second scan, and the mark can return later.",
    f"When the helper folder itself holds more than {HELPER_LIST_MAX} entries, the session's "
    "helper activity is also not counted as a reply and an ended turn is not confirmed, so "
    "the row can read live but silent after 45 minutes while its helpers still work.",
    "A settled worker that was resumed and hangs is never marked.",
    "A worker whose session is older than its Dispatch is joined only when its log holds the "
    "brief line within the 128 MiB and the 10 seconds searched.",
    "A helper's mark can clear and return when its parent writes any record, and that can give "
    "extra wakes.",
    "A run whose first record lies before the bytes the sweep read (a log above 4 MiB is read "
    "from its end) looks younger than it is.",
    "The change watcher wakes for the mark when it appears on a row it reads in full and already "
    "holds unmarked, and is still there at a second scan at least 240 seconds later.",
    "A mark that clears before that second scan wakes nobody.",
    "A row already marked when it is first recorded (the first scan of a new watcher state, a "
    "worker row that joins silently, a held row that is promoted) gets no wake of its own for "
    "the mark, and neither does a worker row that is still on hold when the mark appears.",
    "A worker row that is still hung and turns live but silent after 45 minutes without a reply "
    "wakes once more.",
    "Rows in these cases still appear in this section.",
    "A session the sweep did not read completely is not helped by the recovery job.",
    "A session with no single recorded terminal is reported and never typed into.",
    "A loop that is only in a helper log is never acted on.",
)

RECOVERY_HEADING = "### Recent recovery outcomes ({n})"
RECOVERY_LINE = (
    "What the unstick job recorded in the last 24 hours. This list can be up to 1800 seconds "
    "old, because a quiet tick reuses the last report."
)
RECOVERY_UNREAD = "The recovery job's record could not be read."
RECOVERY_WINDOW_S = 24 * 3600
RECOVERY_READ_CAP = 1024 * 1024  # the newest entries; a day of them is far smaller


def _recovery_outcomes(ctx: SweepContext) -> list[str]:
    """The unstick job's entries of the last 24 hours for this checkout (issue 1264).

    Read only. No file is normal and prints nothing.
    """
    path = engine_dir(root_key(ctx.root)) / "unstick" / "outcomes.jsonl"
    try:
        with open(path, "rb") as handle:
            size = handle.seek(0, 2)
            handle.seek(max(0, size - RECOVERY_READ_CAP))
            lines = handle.read().decode("utf-8", "replace").splitlines()
    except FileNotFoundError:
        return []
    except OSError:
        return ["", RECOVERY_UNREAD]
    if size > RECOVERY_READ_CAP:
        lines = lines[1:]
    body, unread = [], False
    for line in lines:
        try:
            entry = json.loads(line)
            at = datetime.fromisoformat(entry["at"])
            age = (ctx.now - at).total_seconds()
            cells = (
                sanitize(entry["at"]),
                sanitize(str(entry["row_id"])),
                sanitize(str(entry["kind"])),
                sanitize(
                    f"{entry['outcome']} ({entry['clause']})"
                    if entry.get("clause")
                    else str(entry["outcome"])
                ),
                str(int(entry["escapes"]))
                + (
                    f" (+{int(entry['escapes_unknown'])} unknown)"
                    if entry.get("escapes_unknown")
                    else ""
                ),
                {True: "yes", False: "no", None: "unknown"}[entry["typed"]],
            )
        except (ValueError, TypeError, KeyError):
            unread = True
            continue
        if age <= RECOVERY_WINDOW_S:
            body.append(cells)
    out = []
    if body:
        headers = ("Time", "ID", "Kind", "Outcome", "Escapes", "Line typed")
        out += ["", RECOVERY_HEADING.format(n=len(body)), "", RECOVERY_LINE, ""]
        out.append(_table(headers, body))
    if unread:
        out += ["", RECOVERY_UNREAD]
    return out


def _run_text(run: RequestRun, now: datetime) -> str:
    first = _age_text(int((now - run.first_ts).total_seconds()))
    newest = _age_text(int((now - run.newest_ts).total_seconds()))
    return f"{run.count} requests, first {first} ago, newest {newest} ago"


def _request_loops(result: SweepResult, ctx: SweepContext) -> list[str]:
    """The marked rows of issue 1264, or nothing when no row is marked.

    The count and the ages are report text only: the JSON holds the value alone, so an unchanged
    incident publishes the same value from scan to scan.
    """
    rows = sorted(
        (r for r in result.rows if r.row.retry != RETRY_NONE),
        key=lambda r: r.row.row_id,
    )
    if not rows:
        return []
    now = _age_now(result, ctx)
    body = [
        (
            r.row.row_id,
            r.row.retry,
            _run_text(r.row.request_run, now) if r.row.request_run else "",
            "; ".join(
                f"{h.log} ({_run_text(h, now)})" for h in r.row.helper_request_runs
            ),
        )
        for r in rows
    ]
    unread = result.summary.get("retry_unread", ())
    return [
        "",
        REQUEST_LOOP_HEADING.format(n=len(rows)),
        "",
        REQUEST_LOOP_LINE,
        "",
        _table(("ID", "Retry", "Own log", "Hung helper logs"), body),
        "",
        REQUEST_LOOP_UNREAD.format(n=len(unread)),  # type: ignore[arg-type]
        "",
        "Limits of this mark:",
        *(f"- {line}" for line in REQUEST_LOOP_LIMITS),
    ]


def _sessions(result: SweepResult, ctx: SweepContext) -> str:
    parts = [_sessions_table(result, ctx), *_request_loops(result, ctx)]
    return "\n".join([*parts, *_recovery_outcomes(ctx)])


def _safe_cell(r: ClassifiedRow) -> str:
    reason = f" ({r.safe.reason})" if r.safe.reason else ""
    return f"{r.safe.terminal} / {r.safe.worktree}{reason}"


def _sessions_table(result: SweepResult, ctx: SweepContext) -> str:
    """Every row except the undetermined ones (listed under Could not determine) and the
    idle ones (listed under Historical sessions); the sum line says how many."""
    rows = sorted(
        (
            r
            for r in result.rows
            if r.classification.class_name not in (_IDLE, _UNKNOWN)
        ),
        key=lambda r: r.row.row_id,
    )
    visible, total = result.summary["visible"], result.summary["total"]
    sum_line = (
        f"{len(rows)} here + {len(_rows(result, _UNKNOWN))} under Could not determine "
        f"= {visible} visible; + {len(_rows(result, _IDLE))} under Historical sessions "
        f"= {total} total"
    )
    heading = f"## Sessions ({len(rows)}/{total})"
    out = [heading, "", sum_line, SP24_LINE, SAFE_TO_CLOSE_LINE, ""]
    if not rows:
        out.append(NO_RECORDS)
        return "\n".join(out)
    headers = (
        "ID",
        *_SESSION_DIMENSIONS,
        "Class",
        "Rule",
        "Evidence",
        SAFE_COLUMN,
        "Notes",
        "Next inspection",
    )
    body = []
    for r in rows:
        c = r.classification
        label = c.class_name + (f" ({c.waiting_kind})" if c.waiting_kind else "")
        body.append(
            (
                r.row.row_id,
                *_dimension_cells(r),
                label,
                c.rule,
                c.evidence,
                _safe_cell(r),
                "; ".join(c.notes),
                NEXT_INSPECTION.get(c.rule, _NEXT_DEFAULT),
            )
        )
    out.append(_table(headers, body))
    return "\n".join(out)


class PackageSet(NamedTuple):
    """Package ids that the same worktrees hold in the same state with the same shared
    mark. ``label`` is local to one report."""

    label: str
    ids: tuple[str, ...]  # sorted
    holders: tuple[tuple[str, str, bool], ...]  # (worktree path, state, shared)


def _states(holders: tuple[tuple[str, str, bool], ...]) -> set[str]:
    return {state for _path, state, _shared in holders}


def _differs(holders: tuple[tuple[str, str, bool], ...]) -> bool:
    """True when the state or the shared mark is not the same in every holder."""
    return len({(state, shared) for _path, state, shared in holders}) > 1


def _package_sets(result: SweepResult) -> list[PackageSet]:
    """Every package id in exactly one set. Sets that differ between worktrees come
    first, then by state precedence, then by holders and first id."""
    held: dict[str, list[tuple[str, str, bool]]] = {}
    for w in sorted(result.worktrees, key=lambda w: w.path):
        for pkg in w.packages:
            holder = (w.path, pkg.state, pkg.id in w.shared_package_ids)
            held.setdefault(pkg.id, []).append(holder)
    grouped: dict[tuple[tuple[str, str, bool], ...], list[str]] = {}
    for pid in sorted(held):
        grouped.setdefault(tuple(held[pid]), []).append(pid)
    ordered = sorted(
        grouped.items(),
        key=lambda item: (
            not _differs(item[0]),
            min(PACKAGE_STATES.index(state) for state in _states(item[0])),
            item[0],
            item[1][0],
        ),
    )
    return [
        PackageSet(f"S{n}", tuple(ids), holders)
        for n, (holders, ids) in enumerate(ordered, 1)
    ]


def _unread_packages(result: SweepResult, w: WorktreeState) -> bool:
    """True when a package folder, package or ledger of this worktree was not read; or,
    with no package found, when the worktree itself could not be read."""
    folder = f"{w.path}/.dev/tasks/"
    names = (
        f"package folder {folder}",
        f"package {folder}",
        f"package ledger {folder}",
    )
    if any(s.unscanned and s.name.startswith(names) for s in result.sources):
        return True
    return not w.packages and any(
        s.name == f"git status {w.path}" and s.unscanned == "worktree not readable"
        for s in result.sources
    )


def _package_cell(result: SweepResult, w: WorktreeState, sets: list[PackageSet]) -> str:
    """The set labels of one worktree; a set that differs names this worktree's state."""
    labels = []
    for packages in sets:
        for path, state, shared in packages.holders:
            if path != w.path:
                continue
            mark = " (shared)" if shared else ""
            differs = _differs(packages.holders)
            labels.append(
                f"{packages.label}={state}{mark}" if differs else packages.label
            )
    text = ", ".join(labels)
    if _unread_packages(result, w):
        return f"{text or 'none seen'} (worktree not fully read, see Source coverage)"
    return text or "none"


def _id_lines(label: str, ids: tuple[str, ...]) -> list[str]:
    """The ids of one set, wrapped between ids only; each line starts with the label."""
    lines: list[str] = []
    for pid in ids:
        shown = sanitize(pid).replace(",", "&#44;")  # a comma separates two ids
        if lines and len(lines[-1]) + len(shown) + 2 <= PACKAGE_LINE_MAX:
            lines[-1] += f", {shown}"
        else:
            lines.append(f"{label}: {shown}")
    return lines


def _package_catalog(
    result: SweepResult, ctx: SweepContext, sets: list[PackageSet]
) -> list[str]:
    """The one place each package id of the project is listed."""
    out: list[str] = []
    if sets:
        scope = ctx.scope
        where = scope.main if scope is not None and scope.known else ctx.root
        total = sum(len(packages.ids) for packages in sets)
        out += [
            "",
            f"Packages of {sanitize(where)}: {total} packages in {len(sets)} sets, "
            "each package listed once",
        ]
    for packages in sets:
        states = _states(packages.holders)
        title = (
            "state differs by worktree" if len(states) > 1 else f"state {min(states)}"
        )
        if any(shared for _path, _state, shared in packages.holders):
            title += ", active in several worktrees"
        out += [
            "",
            f"{packages.label} ({sanitize(title)}, {len(packages.ids)} packages, "
            f"{len(packages.holders)} worktrees)",
            *_id_lines(packages.label, packages.ids),
        ]
    origins = {w.origin_repo for w in result.worktrees if w.origin_repo}
    unchecked = any(
        s.name == "project scope" and s.coverage == "repo check not run"
        for s in result.sources
    )
    if len(origins) > 1 or unchecked:
        out += ["", REPO_NOT_CONFIRMED]
    return out


def _worktrees(result: SweepResult, ctx: SweepContext) -> str:
    out = ["## Worktrees", ""]
    if not result.worktrees:
        out.append(NO_RECORDS)
        return "\n".join(out)
    sets = _package_sets(result)
    rows = [
        (
            w.path,
            _yn(w.uncommitted),
            _yn(w.unpushed) + (f" ({w.upstream_note})" if w.upstream_note else ""),
            _yn(w.dev_tasks_unsaved),
            _package_cell(result, w, sets),
            w.removable,
            w.removable_reason or "",
        )
        for w in sorted(result.worktrees, key=lambda w: w.path)
    ]
    headers = (
        "Path",
        "Uncommitted",
        "Unpushed",
        ".dev/tasks/ unsaved",
        "Packages",
    )
    headers = (*headers, "Removable", "Reason")
    out.append(_table(headers, rows, whole=("Path", "Packages")))
    out += _package_catalog(result, ctx, sets)
    return "\n".join(out)


def _historical(result: SweepResult, ctx: SweepContext) -> str:
    rows = sorted(_rows(result, _IDLE), key=lambda r: r.row.row_id)
    out = ["## Historical sessions", ""]
    if not rows:
        out.append(NO_RECORDS)
        return "\n".join(out)
    out.append(
        _table(
            ("ID", "Last activity", "Evidence"),
            [
                (
                    r.row.row_id,
                    _iso(r.row.last_activity) or "unknown",
                    r.classification.evidence,
                )
                for r in rows
            ],
        )
    )
    return "\n".join(out)


def _shift_brief(result: SweepResult, ctx: SweepContext) -> str:
    needing = {
        r.row.row_id
        for r in result.rows
        if r.classification.waiting_kind in ("a", "b")
        or r.classification.class_name in (_UNKNOWN, _SILENT)
    }
    return "\n".join(
        [
            "## Shift Brief",
            "",
            "Sessions waiting on a person (a or b), live but silent or could not determine:",
            _distinct(needing),
            "Raw logs are omitted. This brief is not an assurance of completeness.",
        ]
    )


def _not_determined(result: SweepResult, ctx: SweepContext) -> str:
    lines = []
    unread = _unread_count(result)
    if unread:
        lines.append(
            f"- {unread} source rows were not scanned: see the rows marked unscanned "
            "in Source coverage"
        )
    if not result.orca_available:
        lines.append(
            "- Orca became unavailable; the Orca sources marked unscanned above were not read"
        )
    if result.truncated:
        lines.append(
            "- A worker list was not read in full (see its unscanned rows); "
            "the Orca row total is a lower bound"
        )
    lines.append("- Remote hosts were not scanned; the session count is a lower bound")
    lines.append(
        "- Messages coverage is partial: pending questions cannot be read without "
        "consuming them"
    )
    return "\n".join(["## What I could not determine", "", *lines])


def _footer(result: SweepResult, ctx: SweepContext) -> str:
    lapse = _lapse_line(
        ctx
    )  # repeated here so the end of the report shows a lapsed net
    return "\n".join(
        ["Inspection only.", *([lapse] if lapse else []), "Report complete"]
    )


SECTIONS = (
    _header,
    _source_coverage,
    _waiting_a,
    _asks,
    _waiting_b,
    _could_not_determine,
    _retained_problems,
    _sessions,
    _worktrees,
    _historical,
    _shift_brief,
    _not_determined,
    _footer,
)

# --- sanitize, cell, render, to_json ----------------------------------------------------

_ESCAPES = re.compile(
    r"\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)?"  # OSC
    r"|[\x1b\x9b]\[[0-?]*[ -/]*[@-~]?"  # CSI
    r"|\x1b[@-Z\\-_]?"  # other two-character escapes
)


def sanitize(text: object) -> str:
    """Make untrusted text safe for one table cell or line (FR-016, GQ-107).

    Strips ESC, CSI and OSC sequences, control and bidi characters and carriage returns,
    folds newlines to a space, and neutralises backslashes, ``|``, HTML tags and Markdown
    links.
    """
    s = _ESCAPES.sub("", "" if text is None else str(text))
    kept = []
    for ch in s:
        category = unicodedata.category(ch)
        if ch == "\r":
            continue
        if ch in "\n\t\v\f\x85" or category in ("Zl", "Zp"):
            kept.append(" ")
        elif category in ("Cc", "Cf", "Cs", "Co"):
            continue
        else:
            kept.append(ch)
    s = "".join(kept)
    # The backslash goes first, so a backslash in the text cannot pair with one added below.
    for old, new in (
        ("\\", "\\\\"),
        ("|", "\\|"),
        ("<", "&lt;"),
        (">", "&gt;"),
        ("[", "\\["),
        ("]", "\\]"),
    ):
        s = s.replace(old, new)
    return s


def cell(text: object) -> str:
    """``sanitize``, then cut to ``CELL_MAX`` characters ending in ``...``."""
    s = sanitize(text)
    return s if len(s) <= CELL_MAX else s[: CELL_MAX - 3] + "..."


def render(result: SweepResult, ctx: SweepContext) -> str:
    """The whole report: every ``SECTIONS`` block in order, ending ``Report complete``."""
    return "\n\n".join(section(result, ctx) for section in SECTIONS) + "\n"


# Issue 706: the only repositories whose issue links are written as URLs. The value is the
# worktree's own ``origin_repo`` (lower-cased owner/name), never Orca's stored project id.
# An optional "<login>/", then "issue-<N>", then optionally "-<words>".
_ISSUE_BRANCH = re.compile(r"^(?:[^/]+/)?issue-(\d+)(?:-.+)?$")
_DETAIL_SOURCE = {
    "worktree_path": "orca",
    "branch": "git",
    "origin_repo": "git",
    "links": "derived",
    "dimensions": "sweep",
    "summary": "derived",
    "recommendation": "derived",
}


def _norm_path(path: str) -> str:
    return path.rstrip("/") or "/"


def issue_link(branch: str | None, origin_repo: str | None) -> dict[str, object] | None:
    """``{"number", "url", "basis"}`` read from the branch name, or None without an issue number."""
    m = None if branch is None else _ISSUE_BRANCH.match(branch)
    if m is None:
        return None
    number = int(m.group(1))
    url = (
        f"https://github.com/{origin_repo}/issues/{number}"
        if origin_repo in watched_repos()
        else None
    )
    return {"number": number, "url": url, "basis": "branch name"}


def pull_request_link(
    branch: str | None, origin_repo: str | None, pulls: tuple[PullRequest, ...]
) -> dict[str, object] | None:
    """The one open pull request of ``branch``, or None: no guess between several.

    ``pulls`` is empty when the source was not read. A pull request links only to a row
    of its own repository.
    """
    if branch is None or origin_repo not in watched_repos():
        return None
    found = [
        pr for pr in pulls if pr.repo == origin_repo and sanitize(pr.branch) == branch
    ]
    if len(found) != 1:
        return None
    pr = found[0]
    return {
        "number": pr.number,
        "url": f"https://github.com/{origin_repo}/pull/{pr.number}",
        "draft": pr.draft,
        "title": sanitize(pr.title)[:PR_TITLE_MAX],
        "basis": "branch name",
    }


def _row_detail(
    r: ClassifiedRow,
    by_path: dict[str, WorktreeState],
    pulls: tuple[PullRequest, ...] = (),
) -> dict[str, object]:
    path = None if r.row.orca is None else r.row.orca.worktree_path
    wt = None if path is None else by_path.get(_norm_path(path))
    branch = None if wt is None or wt.branch is None else sanitize(wt.branch)
    origin = None if wt is None or wt.origin_repo is None else sanitize(wt.origin_repo)
    return {
        "worktree_path": None if path is None else sanitize(path),
        "branch": branch,
        "origin_repo": origin,
        "links": {
            "issue": issue_link(branch, origin),
            "pull_request": pull_request_link(branch, origin, pulls),
        },
        "dimensions": {
            "lifecycle": r.row.lifecycle,
            "health": r.row.health,
            "result": r.row.result,
            "freshness": r.row.freshness,
            "progress": r.row.progress,
            "retry": r.row.retry,
        },
        "summary": sanitize(
            f"{r.classification.class_name}: {r.classification.evidence}"
        ),
        # the Sessions table's "Next inspection" text; it never depends on a worktree
        "recommendation": sanitize(
            NEXT_INSPECTION.get(r.classification.rule, _NEXT_DEFAULT)
        ),
        "source": dict(_DETAIL_SOURCE),
        "request_loop": _request_loop(r),
    }


def _request_loop(r: ClassifiedRow) -> dict[str, object]:
    """The facts the sender's proof reads (issue 1264). In no watched or fingerprinted field."""
    loop, run = r.row.loop, r.row.request_run

    def stamp(value: datetime | None) -> str | None:
        return None if value is None else value.isoformat()

    return {
        "session_id": None if loop.session_id is None else sanitize(loop.session_id),
        "log_path": None
        if r.row.transcript_path is None
        else sanitize(r.row.transcript_path),
        "terminals": [sanitize(t) for t in loop.terminals],
        "kind": loop.kind,
        "log_complete": loop.log_complete,
        "first_request_at": stamp(None if run is None else run.first_ts),
        "newest_request_at": stamp(None if run is None else run.newest_ts),
        "last_reply_at": stamp(loop.last_reply_at),
        "helper_newest_write_at": stamp(loop.helper_newest_write_at),
        "helpers_complete": loop.helpers_complete,
        "replaced": loop.replaced,
    }


def pull_request_row(pr: PullRequest) -> dict[str, object]:
    """The JSON row of one open pull request (issue 1347, stage 2, Task 11).

    One fixed class and rule; the watcher compares the row id only. The title and branch are
    untrusted display text: sanitized, and in no watched field.
    """
    return {
        "row_id": f"pr:{pr.number}",
        "class": PR_ROW_CLASS,
        "waiting_kind": None,
        "rule": PR_ROW_RULE,
        "evidence": sanitize(f"#{pr.number} {pr.title} ({pr.branch})"),
        "notes": [],
        "policy": None,
        "person_started": None,
        "safe_to_close": {
            "terminal": "could not determine",
            "worktree": "could not determine",
            "reason": None,
        },
        "detail": {
            "branch": sanitize(pr.branch),
            "dimensions": {
                "lifecycle": None,
                "health": None,
                "result": None,
                "freshness": None,
                "progress": None,
                "retry": RETRY_NONE,
            },
            "summary": sanitize(f"{PR_ROW_CLASS}: #{pr.number} {pr.title}"),
        },
    }


def inbox_row(msg: InboxMessage) -> dict[str, object]:
    """The JSON row of one unread coordinator inbox message (issue 1347, stage 2, Task 12).

    One fixed class and rule; the watcher compares the row id only. The sender, kind and the one-line
    body are untrusted display text: sanitized, and in no watched field.
    """
    return {
        "row_id": f"inbox:{msg.id}",
        "class": INBOX_ROW_CLASS,
        "waiting_kind": None,
        "rule": INBOX_ROW_RULE,
        "evidence": sanitize(f"{msg.kind} from {msg.sender}: {msg.line}"),
        "notes": [],
        "policy": None,
        "person_started": None,
        "safe_to_close": {
            "terminal": "could not determine",
            "worktree": "could not determine",
            "reason": None,
        },
        "detail": {
            "branch": None,
            "dimensions": {
                "lifecycle": None,
                "health": None,
                "result": None,
                "freshness": None,
                "progress": None,
                "retry": RETRY_NONE,
            },
            "summary": sanitize(f"{INBOX_ROW_CLASS}: {msg.line}"),
        },
    }


def _cap_source_left_out(
    source: SourceCoverage, left_out: set[tuple[str, str]]
) -> bool:
    """True for the scan-cap source row of a transcript the stale rule left out of ask coverage.

    The row is named ``claude project <key> <file>`` (``probes._read_transcripts``) and its reason
    starts with ``SCAN_CAP_REASON``; ``left_out`` holds the (project folder, file name) of every
    excluded row's transcript. The row stays in Source coverage; it only stops counting against
    ``complete`` (issue 1142, Codex review of PR 1304).
    """
    if not (source.unscanned or "").startswith(SCAN_CAP_REASON):
        return False
    key, _, file_name = source.name.removeprefix("claude project ").partition(" ")
    return (key, file_name) in left_out


def _ask_coverage(result: SweepResult) -> dict[str, object]:
    """Whether this sweep read every transcript tail an ask could be in (issue 757, decision B).

    ``unknown_rows``: sorted ids of the rows whose tail was cut with no human reply in it
    (the rows behind the report's "Ask coverage unknown" line). ``excluded_rows``: sorted ids of
    the rows the stale rule leaves out of ask coverage (issue 1285); they do not count against
    ``complete``, and neither does the scan-cap source row of their transcript. ``unscanned_sources``:
    the sanitized names of the transcript sources the sweep did not scan. ``complete`` is True only
    when ``unknown_rows`` and ``unscanned_sources`` are empty. ``superclaude asks relay`` reads
    this instead of the report text.
    """
    left_out = {
        (r.row.transcript_path.parent.name, r.row.transcript_path.name)
        for r in result.rows
        if r.row.ask_coverage_excluded and r.row.transcript_path is not None
    }
    unknown = sorted(
        sanitize(r.row.row_id) for r in result.rows if r.row.ask_coverage_unknown
    )
    excluded = sorted(
        sanitize(r.row.row_id) for r in result.rows if r.row.ask_coverage_excluded
    )
    unscanned = [
        name
        for name in (
            sanitize(s.name)
            for s in result.sources
            if s.unscanned and not _cap_source_left_out(s, left_out)
        )
        if name.startswith(ASK_SOURCE_PREFIXES)
    ]
    return {
        "complete": not unknown and not unscanned,
        "unknown_rows": unknown,
        "excluded_rows": excluded,
        "unscanned_sources": unscanned,
    }


def _json_len(value: object) -> int:
    """Bytes of ``value`` as the sweep file writes it (``json.dumps`` with its defaults)."""
    return len(json.dumps(value).encode("utf-8"))


_PROGRESS_KEY_BYTES = len(
    ', "progress": '
)  # what the key adds to the object that precedes it


def _progress_facts(
    result: SweepResult,
) -> list[progress_contract.WorktreeFacts] | None:
    """One facts row per worktree, or None when no worktree carries progress facts.

    A worktree whose ``progress`` is None (its state was built outside ``read_worktree``) gets an
    unknown row with reason ``unread``, so it stays in the discovered and unknown counts.
    """
    if not any(w.progress is not None for w in result.worktrees):
        return None
    rows = []
    for w in result.worktrees:
        facts = w.progress
        if facts is None:
            key = _norm_path(w.path).rsplit("/", 1)[-1] or w.path
            facts = progress_contract.unknown_worktree(key, key, "unread")
        rows.append(
            dataclasses.replace(
                facts,
                worktree_key=sanitize(facts.worktree_key),
                label=sanitize(facts.label),
                packages=tuple(
                    dataclasses.replace(
                        p,
                        task_steps=tuple(
                            (
                                sanitize(i),
                                sanitize(n)[: progress_contract.TASK_STEP_NAME_MAX],
                                s,
                            )
                            for i, n, s in p.task_steps
                        ),
                    )
                    for p in facts.packages
                ),
            )
        )
    return rows


def _cut_package_lists(worktrees: list[dict], over_by: int) -> list[dict]:
    """Step 2 of the size fit (section 4.6): from the last entry backwards, empty each
    ``packages`` list and record its length as ``packages_omitted`` until ``over_by`` bytes are
    saved. Session rows are not touched; with every list empty the rest stays over budget."""
    cut = list(worktrees)
    saved = 0
    for i in range(len(cut) - 1, -1, -1):
        if saved >= over_by:
            break
        entry = cut[i]
        if not entry["packages"]:
            continue
        smaller = {**entry, "packages": [], "packages_omitted": len(entry["packages"])}
        saved += _json_len(entry) - _json_len(smaller)
        cut[i] = smaller
    return cut


def _discovery_incomplete(result: SweepResult) -> bool:
    """True when the worktree list itself may be short: Orca unavailable, its listing unread or
    cut (the header banner's own test), or the project identity unknown (root only)."""
    return _worktrees_line(result) is not None or any(
        s.name == "project scope" and s.unscanned for s in result.sources
    )


def _with_progress(
    scan: dict[str, object], result: SweepResult, ctx: SweepContext
) -> dict[str, object]:
    """``scan`` plus the ``progress`` key beside ``worktrees``, fitted to the file budget.

    ``generatedAt`` is the scan's own clock (``ctx.now``, taken before collection starts) and
    ``observedAt`` is the end of collection: ``to_json`` is pure, so no later publication
    clock exists here.
    """
    facts = _progress_facts(result)
    if facts is None:
        return scan
    document = progress_contract.build_document(
        facts,
        producer={"name": "superclaude-sweep", "version": __version__},
        project_key=sanitize(ctx.root),
        observed_at=_iso(result.collected_end) or "",
        generated_at=_iso(ctx.now) or "",
        discovered=len(result.worktrees),
        unreadable=0,
        incomplete=_discovery_incomplete(result),
    )
    rest = _json_len(scan) + _PROGRESS_KEY_BYTES
    document, over_by = progress_contract.fit_budget(
        document, rest, progress_contract.SWEEP_FILE_BUDGET_BYTES
    )
    if over_by > 0:
        scan = {**scan, "worktrees": _cut_package_lists(scan["worktrees"], over_by)}  # type: ignore[arg-type]
    published: dict[str, object] = {}
    for name, value in scan.items():
        published[name] = value
        if name == "worktrees":
            published["progress"] = document
    return published


def to_json(
    result: SweepResult, ctx: SweepContext, report_path: str
) -> dict[str, object]:
    """The JSON v1 object (DESIGN 7.4): every key present, values sanitized but never cut."""
    summary = result.summary
    counts = summary["counts"]
    by_path = {_norm_path(w.path): w for w in result.worktrees}
    scan: dict[str, object] = {
        "schema_version": JSON_SCHEMA_VERSION,
        "observed_at": _iso(ctx.now),
        "collected": {
            "start": _iso(result.collected_start),
            "end": _iso(result.collected_end),
        },
        "scope": {
            "runs": [sanitize(r) for r in ctx.runs],
            "root": sanitize(ctx.root),
            "worktrees": len(result.worktrees),
        },
        "window": _window_text(ctx.window),
        "orca_available": result.orca_available,
        "sources": [
            {
                "name": sanitize(s.name),
                "coverage": sanitize(s.coverage),
                "age_seconds": s.age_seconds,
                "unscanned": None if s.unscanned is None else sanitize(s.unscanned),
            }
            for s in result.sources
        ],
        "rows": [
            {
                "row_id": sanitize(r.row.row_id),
                "class": r.classification.class_name,
                "waiting_kind": r.classification.waiting_kind,
                "rule": r.classification.rule,
                "evidence": sanitize(r.classification.evidence),
                "notes": [sanitize(n) for n in r.classification.notes],
                "policy": r.policy,
                "person_started": r.row.person_started,
                "safe_to_close": {
                    "terminal": r.safe.terminal,
                    "worktree": r.safe.worktree,
                    "reason": None
                    if r.safe.reason is None
                    else sanitize(r.safe.reason),
                },
                "detail": _row_detail(r, by_path, result.pull_requests),
            }
            for r in result.rows
        ]
        + [
            pull_request_row(pr)
            for pr in sorted(result.pull_requests, key=lambda p: p.number)
        ]
        + [inbox_row(m) for m in sorted(result.inbox, key=lambda m: m.id)],
        "worktrees": [
            {
                "path": sanitize(w.path),
                "status_read": w.status_read,
                "uncommitted": w.uncommitted,
                "unpushed": w.unpushed,
                "dev_tasks_unsaved": w.dev_tasks_unsaved,
                "frozen": w.frozen,
                "packages": [
                    {"id": sanitize(p.id), "location": p.location, "state": p.state}
                    for p in w.packages
                ],
                "shared_package_ids": [sanitize(i) for i in w.shared_package_ids],
                "removable": w.removable,
                "removable_reason": (
                    None if w.removable_reason is None else sanitize(w.removable_reason)
                ),
                "branch": None if w.branch is None else sanitize(w.branch),
                "origin_repo": None
                if w.origin_repo is None
                else sanitize(w.origin_repo),
            }
            for w in result.worktrees
        ],
        "waiting": {
            "a": [sanitize(i) for i in result.waiting_a],
            "b": [sanitize(i) for i in result.waiting_b],
        },
        "asks": [
            {
                "ask_id": sanitize(ask.ask_id),
                "kind": ask.kind,
                "row_id": sanitize(r.row.row_id),
                "question": sanitize(
                    ask.question
                ),  # never cut: the dashboard shows it whole
                "options": [
                    {"label": sanitize(label), "description": sanitize(desc)}
                    for label, desc in ask.options
                ],
                "record_time": _iso(ask.record_ts),
                "age_seconds": age,
                "past_limit": _past_limit(age),
                "past_degraded_limit": _past_degraded_limit(age),
                "moved_on": ask.moved_on,
                "multi_select": ask.multi_select,
                "alias": None if ask.alias is None else sanitize(ask.alias),
                "source_path": (
                    None if ask.source_path is None else sanitize(ask.source_path)
                ),
                "quality": [sanitize(q) for q in ask.quality],
                "repairs": None if ask.repairs is None else sanitize(ask.repairs),
                "fields": None if ask.fields is None else _sanitized(ask.fields),
                # the ask's session was last active more than 72 hours before the sweep (issue 1452)
                "expired": _ask_expired(r, ctx),
                # the Claude project folder of the session's transcript (None when the row
                # has no transcript): lets the ask relay keep only its own project's asks
                "project_key": (
                    None
                    if r.row.transcript_path is None
                    else sanitize(r.row.transcript_path.parent.name)
                ),
                # the real folder the session was launched in (issue 1238), from the transcript's
                # own ``cwd``; the key above is lossy, so the relay compares this one when it is set
                "project_folder": (
                    None
                    if getattr(r.row, "transcript_folder", None) is None
                    else sanitize(r.row.transcript_folder)
                ),
            }
            for ask, r, age in _open_asks(result, ctx)
        ],
        "ask_coverage": _ask_coverage(result),
        "summary": {
            "counts": {name: counts[name] for name in CLASSES},  # type: ignore[index]
            "bound_reached": summary["bound_reached"],
            "visible": summary["visible"],
            "historical": summary["historical"],
            "total": summary["total"],
            "total_is_lower_bound": summary["total_is_lower_bound"],
        },
        "safety_net": {
            "last_scan_at": _iso(ctx.last_scan_at),
            "limit_seconds": ASK_DELIVERY_LIMIT_S,
            "lapsed": None
            if _scan_age_s(ctx) is None
            else _lapse_line(ctx) is not None,
        },
        "report_path": report_path,  # the real path: json.dumps escapes it, and Read needs it as is
    }
    return _with_progress(scan, result, ctx)


def to_compact(full: dict[str, object]) -> dict[str, object]:
    """The version 2 object: the version number, report_path and summary of a version 1 object."""
    return {
        "schema_version": COMPACT_SCHEMA_VERSION,
        "report_path": full["report_path"],
        "summary": full["summary"],
    }
