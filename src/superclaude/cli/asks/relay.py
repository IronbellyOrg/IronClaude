"""Scan the sweep for open asks and relay each one once (issue 980, decision record 4.2 to 4.4).

``check`` is the automation's precheck: exit 0 means "run the paid agent" (something to relay,
coverage unknown, or the scan failed), exit 1 means a complete scan found nothing to relay. Every
error fails open (exit 0), so a broken scan never looks like "nothing to relay". ``send`` relays
each unrelayed ask to the Run's coordinator with ``orca orchestration send --to run:<id> --type
status`` (``escalation`` is refused for a sender that is not an active Dispatch: live paid run,
``sender_not_assignee``). ``send`` records the time of a complete scan in the run ledger
(``last_scan_at``); ``check`` records it only when it exits 1, because then no ``send`` follows
(issue 1324 item d). The sweep report shows that time and flags it when it is older than the
delivery limit.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING

from superclaude.cli.engine.digest import project_folder_key as _project_key
from superclaude.cli.engine.orca import RunListError, orca_runner, read_run_list
from superclaude.cli.engine.state import LockTimeout
from superclaude.cli.issue_watch.launch import parse_origin
from superclaude.cli.sweep import ask_format
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES, RELAY_JSON_VERSION
from superclaude.cli.sweep.scope import project_scope

from . import decision_ingest, store
from .policy import ASK_READ_ORCA, ASK_SEND, checked_runner

if TYPE_CHECKING:
    from .decision_ingest import SourceMap

# The two checked runners of this file: each checks its argv first, then calls ``orca_runner`` as
# this module names it at that moment (so a test that patches ``relay.orca_runner`` still lands).
read_runner = checked_runner(ASK_READ_ORCA, lambda: orca_runner)
send_runner = checked_runner(ASK_SEND, lambda: orca_runner)

# The sweep's own budget is 90 s. This is its hard cap; ``--check`` passes a smaller ``timeout_s``
# when the Run lookup before it has used part of the automation's 120 s precheck limit.
SWEEP_TIMEOUT_S = 110
ORIGIN_TIMEOUT_S = 10  # the ``git remote get-url origin`` read of the project lookup
OBJECTIVE_PREFIX = "COORD-"  # a project Run's objective starts with COORD-<RepoName>
# A second or later page of the Run list starts only while the pages so far took under this, so the
# lookup of ``asks relay --check`` grows by 10 s at most (issue 1735).
RUN_PAGES_WINDOW_S = 10
COVERAGE_MARK = "Ask coverage unknown"
SUBJECT = "Ask relay"

Sweep = Callable[[], tuple[dict | None, str]]
Sender = Callable[[str, str, str], tuple[bool, str | None]]


def run_sweep(
    run_id: str | None = None, timeout_s: float = SWEEP_TIMEOUT_S
) -> tuple[dict | None, str]:
    """Run ``superclaude sweep run`` (for ``run_id`` when given, else the Run bound to this
    terminal) and return its parsed JSON, or ``(None, reason)``. A sweep that outlives
    ``timeout_s`` is a failed scan, which ``check`` treats as fail-open.

    The full object is asked for by version, and any other version is a failed scan: the
    compact object has no ``asks`` list and must never read as an empty one (issue 939)."""
    exe = shutil.which("superclaude") or "superclaude"
    argv = [exe, "sweep", "run", "--json-version", str(RELAY_JSON_VERSION)]
    if run_id:
        argv += ["--run", run_id]
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=timeout_s,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, f"sweep did not run: {type(exc).__name__}"
    if proc.returncode != 0:
        return None, f"sweep exited {proc.returncode}: {proc.stderr.strip()[-200:]}"
    try:
        payload = json.loads(proc.stdout)
    except (ValueError, RecursionError):
        return None, "sweep printed no JSON"
    if not isinstance(payload, dict):
        return None, "sweep JSON has no asks list"
    version = payload.get("schema_version")
    # type(), not isinstance: True == 1 and isinstance(True, int)
    if type(version) is not int or version != RELAY_JSON_VERSION:
        reason = f"sweep JSON schema_version is {version!r}, not {RELAY_JSON_VERSION}"
        return None, reason
    if not isinstance(payload.get("asks"), list):
        return None, "sweep JSON has no asks list"
    return payload, ""


def _scope_root(payload: dict) -> str | None:
    """``scope.root`` when ``scope`` is a dict and the root is a non-empty string, else None."""
    scope = payload.get("scope")
    root = scope.get("root") if isinstance(scope, dict) else None
    return root if isinstance(root, str) and root else None


def coverage_unknown(payload: dict) -> bool:
    """True when an ask may sit outside a cut transcript tail or an unread source, or this cannot be told.

    A payload with no usable ``scope.root`` is unknown coverage (issue 1324 item c): without the
    root ``own_project_asks`` keeps no transcript ask, so a "complete" scan would look empty.
    The sweep's own ``ask_coverage`` key decides when it is there (issue 757); a malformed value
    counts as unknown. A payload from an older sweep has no such key, so the report text and the
    sources list are read as before.
    """
    if _scope_root(payload) is None:
        return True
    if "ask_coverage" in payload:
        coverage = payload["ask_coverage"]
        complete = coverage.get("complete") if isinstance(coverage, dict) else None
        return complete is not True
    try:
        text = Path(payload["report_path"]).read_text(encoding="utf-8")
    except (KeyError, OSError, TypeError):
        return True  # fail open: an unreadable report is unknown coverage
    if COVERAGE_MARK in text:
        return True
    # A transcript or project folder that could not be read leaves no tail and no marker, so its
    # asks would look answered: any such unscanned source makes the coverage unknown.
    sources = payload.get("sources")
    if not isinstance(sources, list):
        return True
    return any(
        isinstance(s, dict)
        and s.get("unscanned")
        and str(s.get("name", "")).startswith(ASK_SOURCE_PREFIXES)
        for s in sources
    )


def excluded_rows(payload: dict) -> frozenset[str]:
    """The sweep's ``ask_coverage.excluded_rows`` (issue 1285): row ids left out of ask coverage.

    A missing key, an ``ask_coverage`` that is not a dict, or a value that is not a list gives an
    empty set and never raises, so an older sweep or a malformed payload excludes nothing.
    """
    coverage = payload.get("ask_coverage")
    rows = coverage.get("excluded_rows") if isinstance(coverage, dict) else None
    if not isinstance(rows, list):
        return frozenset()
    return frozenset(r for r in rows if isinstance(r, str))


def _is_expired(ask: object) -> bool:
    """True only for an ask dict whose ``expired`` value is the boolean true (issue 1452).

    A missing key (an older sweep), a non-boolean value or a non-dict is not expired."""
    return isinstance(ask, dict) and ask.get("expired") is True


def expired_rows(payload: dict) -> frozenset[str]:
    """The row ids of the sweep's expired asks (a session idle over 72 hours; owner ruling D2).

    Each expired ask gives its own string ``row_id`` and, for an id ``ask1:<session>:...``, also
    ``transcript:<session>``, so a row first stored under ``orca:<dispatch>`` matches through its
    session as ``excluded_rows`` rows do. A missing or non-list ``asks`` and a non-dict entry give
    nothing; it never raises."""
    asks = payload.get("asks")
    if not isinstance(asks, list):
        return frozenset()
    rows: set[str] = set()
    for ask in asks:
        if not _is_expired(ask):
            continue
        row_id = ask.get("row_id")
        if isinstance(row_id, str):
            rows.add(row_id)
        ask_id = ask.get("ask_id")
        parts = ask_id.split(":", 2) if isinstance(ask_id, str) else []
        if len(parts) == 3 and parts[0] == "ask1":
            rows.add(f"transcript:{parts[1]}")
    return frozenset(rows)


def own_project_keys(payload: dict) -> frozenset[str]:
    """The Claude project folder keys this scan could have seen, taken from the sweep's own project
    scope (``project_scope``): the checkout root's, the project's main checkout, the sweep's
    worktree folder (`<main.parent>/worktrees/<main.name>`) and every folder in that worktree
    folder. A root with no usable ``.git`` gives only its own key. Empty when the payload has no
    root. The set is the same from the main checkout and from a worker worktree inside the
    worktree folder; an unrelated project folder beside the main checkout is not in it.

    Known limit: only worktree folders that still exist are listed, so an ask of a worker whose
    worktree folder is already removed is not in the set (read this as "for newly scanned asks":
    rows already stored are not touched).

    The key is the lossy Claude folder name (`/` and `-` both become `-`), so an owned child such
    as `worktrees/<main>/tools-issue-5` and the foreign `worktrees/<main>-tools/issue-5` share
    one key. The key set alone cannot tell them apart; an ask that carries the transcript's real
    folder (``project_folder``, issue 1238) is also checked against the project's real folders by
    ``_in_project``. An ask of an older sweep without ``project_folder`` is judged by its key alone.

    ``own_project_asks`` keeps only the asks of these keys, and ``store.observe`` closes only the
    rows of these keys (issue 1324 item a), so both read one set.
    """
    root = _scope_root(payload)
    if not root:
        return frozenset()
    # The folder encoding is lossy (`/` and `-` both become `-`), so a prefix test would let
    # `IronClaude-tools/issue-5` pass: compare against the real folders of the project's scope,
    # never by prefix.
    scope = project_scope(Path(root))
    # The raw root key stays so a symlinked root keeps its current key (`project_scope` resolves it).
    own = {_project_key(root)} | {_project_key(str(f)) for f in scope.folders}
    if scope.worktree_folder is not None:
        try:
            own |= {
                _project_key(str(p))
                for p in scope.worktree_folder.iterdir()
                if p.is_dir()
            }
        except OSError:
            pass
    return frozenset(own)


def own_project_asks(payload: dict) -> list[dict]:
    """The asks of the destination project only (WC-19): the sweep reads worktrees host-wide.

    A transcript ask is kept when its Claude project folder is one of ``own_project_keys``: the
    checkout's own, the project's main checkout, the sweep's worktree folder or a folder in it;
    an ask of a Run-scoped worker (row id ``orca:...``) is kept too. With no known root nothing
    from a transcript is kept. A dropped ask stays in the sweep report; it is only never recorded
    or relayed here.
    """
    own = own_project_keys(payload)
    scope = _payload_scope(payload)
    kept = []
    for ask in payload.get("asks") or []:
        if _is_expired(ask):
            continue  # a session idle over 72 hours: listed as unanswered, never relayed or recorded
        if _in_project(ask, own, scope):
            kept.append(ask)
    return kept


def _payload_scope(payload: dict):
    """The sweep's project scope of the payload's root, or None when it has no root."""
    root = _scope_root(payload)
    return project_scope(Path(root)) if root else None


def _in_project(ask: dict, own: frozenset[str], scope=None) -> bool:
    """True when the ask belongs to the project.

    A transcript ask needs its key in ``own``. When it also carries ``project_folder`` (the real
    folder of its transcript, issue 1238), that folder must be an absolute path inside the project's
    real folders: the key is lossy, so `worktrees/<main>-tools/issue-5` shares the key of the owned
    `worktrees/<main>/tools-issue-5`. A missing ``project_folder`` (an older sweep, or no ``cwd`` in
    the transcript) is judged by the key alone; one that is not a string is dropped.
    """
    key = ask.get("project_key")
    if not isinstance(key, str):
        return key is None and str(ask.get("row_id", "")).startswith("orca:")
    if key not in own:
        return False
    folder = ask.get("project_folder")
    if folder is None:
        return True
    return (
        isinstance(folder, str)
        and folder.startswith("/")
        and scope is not None
        and scope.contains(folder)
    )


def expired_asks(payload: dict) -> list[str]:
    """The ids of the destination project's expired asks, in the sweep's order (issue 1452)."""
    own = own_project_keys(payload)
    scope = _payload_scope(payload)
    return [
        ask["ask_id"]
        for ask in payload.get("asks") or []
        if _is_expired(ask)
        and _in_project(ask, own, scope)
        and isinstance(ask.get("ask_id"), str)
    ]


def single_run(payload: dict) -> str | None:
    """The one Run id the sweep read, or None when it read none or several (or ``scope`` is not a dict)."""
    scope = payload.get("scope")
    runs = scope.get("runs") if isinstance(scope, dict) else None
    ok = isinstance(runs, list) and len(runs) == 1 and isinstance(runs[0], str)
    return runs[0] if ok and re.fullmatch(run_ledger.RUN_ID_RE, runs[0]) else None


@dataclass(frozen=True)
class Discovery:
    """The outcome of the project Run lookup: one Run id, or why none was chosen."""

    kind: str  # "found" | "missing" | "ambiguous" | "unreadable"
    run_id: str | None = None
    message: str = ""  # a plain diagnostic that names ``--run``; empty when found


def _unreadable(cause: str) -> Discovery:
    return Discovery(
        "unreadable", message=f"{cause}; pass --run <id> to choose the Run"
    )


def origin_repo_name() -> tuple[str | None, str]:
    """The repository name of the ``origin`` remote of the current checkout, or ``(None, cause)``.

    The name comes from the remote URL, never from the worktree folder or Orca's stored upstream.
    """
    try:
        proc = subprocess.run(
            ["git", "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            timeout=ORIGIN_TIMEOUT_S,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return None, f"git could not read the origin remote ({type(exc).__name__})"
    if proc.returncode != 0:
        return None, "git could not read the origin remote"
    return repo_name_from_origin(proc.stdout)


def repo_name_from_origin(stdout: str) -> tuple[str | None, str]:
    """The repository name in the stdout of ``git remote get-url origin``, or ``(None, cause)``.

    Starts no process: the part of ``origin_repo_name`` that the change watcher shares (issue 1347).
    """
    slug = parse_origin(stdout)
    if slug is None:
        return None, "the origin remote is not a GitHub URL"
    return slug.split("/", 1)[1], ""


def _names_project(objective: str, name: str) -> bool:
    """True when ``objective`` starts with ``COORD-<name>`` and the name ends there.

    The name ends at the end of the text or at a character outside letters, digits, ``.``, ``_``
    and ``-``, so ``COORD-IronClaude: relay`` matches ``IronClaude`` and ``COORD-IronClaude-tools``
    does not. The match is case-sensitive on the exact origin name.
    """
    prefix = OBJECTIVE_PREFIX + name
    if not objective.startswith(prefix):
        return False
    return re.match(r"[A-Za-z0-9._-]", objective[len(prefix) :]) is None


def discover_project_run() -> Discovery:
    """Find the one Run whose objective starts with ``COORD-<RepoName>``. Read-only.

    Reads every page of ``orchestration run-list`` (``engine.orca.read_run_list``, which checks the
    exit code, ``ok`` and the ``result.runs`` list of each page) and wants every row a dict with a string, null or missing ``objective``. A row whose objective names the
    project must have an ``id`` that fully matches ``RUN_ID_RE``, else the lookup fails; any other
    row with such an id is skipped, because the host list holds ``run_legacy_local`` (Orca's
    legacy state row, ``LEGACY_RUN_ID``). Exactly one match gives its id. Zero matches is
    ``missing``, two or more is ``ambiguous``, and any read or validation failure is
    ``unreadable``; each diagnostic names ``--run``. Never creates or binds a Run.
    """
    name, cause = origin_repo_name()
    if name is None:
        return _unreadable(cause)
    started = time.monotonic()
    try:
        rows = read_run_list(
            read_runner,
            ready=lambda: time.monotonic() - started < RUN_PAGES_WINDOW_S,
        )
    except FileNotFoundError:
        return _unreadable("the Orca CLI was not found")
    except (OSError, subprocess.SubprocessError) as exc:
        return _unreadable(
            f"`orchestration run-list` did not run ({type(exc).__name__})"
        )
    except RunListError as exc:
        return _unreadable(str(exc))
    return project_run_from_rows(rows, name)


def project_run_from_rows(runs: list, name: str) -> Discovery:
    """Pick the one Run named ``COORD-<name>`` among the rows of every page of ``run-list``.

    Starts no process: the part of ``discover_project_run`` that the change watcher shares (issue
    1347). The checks, the legacy-row skip and the three outcomes are those documented there.
    """
    matches = []
    for row in runs:
        objective = row.get("objective") if isinstance(row, dict) else None
        if not isinstance(row, dict) or not (
            objective is None or isinstance(objective, str)
        ):
            return _unreadable("`orchestration run-list` returned a malformed Run row")
        if objective is None or not _names_project(objective, name):
            continue  # not a candidate: its id is never used, so a legacy id is no error
        run_id = row.get("id")
        if (
            not isinstance(run_id, str)
            or re.fullmatch(run_ledger.RUN_ID_RE, run_id) is None
        ):
            return _unreadable(
                "`orchestration run-list` returned a project Run with a malformed id"
            )
        matches.append(run_id)
    if len(matches) == 1:
        return Discovery("found", run_id=matches[0])
    if not matches:
        return Discovery(
            "missing",
            message=f"no Run has an objective starting with {OBJECTIVE_PREFIX}{name}; "
            "pass --run <id> to choose the Run",
        )
    return Discovery(
        "ambiguous",
        message=f"{len(matches)} Runs have an objective starting with {OBJECTIVE_PREFIX}{name} "
        f"({', '.join(matches)}); pass --run <id> to choose one",
    )


def format_body(row: dict, code: str | None = None) -> str:
    """The relay message: the id line, the handle, then the question and options word for word.

    Issue 1298 adds, only when the row carries them: ``File: <path>`` after the ``Kind:`` line,
    ``Quality: <plain words>`` after the options, then ``Repair of: <id>; the earlier ask also
    remains pending``. Issue 1623 adds ``Asked again: ...`` when the row carries ``re_relay``.
    The first line (the id line) never changes.

    ``code`` is the short code of the ask's ``asked`` ledger event (issue 989), appended to the
    ``Kind:`` line; with none the body is what it always was.
    """
    lines = [
        f"[ASK-RELAY] {row['ask_id']}",
        f"Kind: {row.get('kind')}  Handle: {row.get('row_id')}  First seen: {row.get('first_seen')}"
        + (f"  Code: {code}" if code else ""),
    ]
    if row.get("source_path"):
        lines.append(f"File: {row['source_path']}")
    lines += ["", str(row.get("question") or "")]
    for i, opt in enumerate(row.get("options") or [], 1):
        label, desc = opt.get("label", ""), opt.get("description", "")
        lines.append(f"{i}. {label}" + (f" - {desc}" if desc else ""))
    quality = [q for q in row.get("quality") or [] if isinstance(q, str)]
    if quality:
        words = ", ".join(ask_format.QUALITY_TEXT.get(q, q) for q in quality)
        lines.append(f"Quality: {words}")
    if row.get("repairs"):
        lines.append(
            f"Repair of: {row['repairs']}; the earlier ask also remains pending"
        )
    if row.get("re_relay"):
        lines.append("Asked again: this ask left the sweep and came back")
    if row.get("duplicate_possible"):
        lines.append("(a copy of this ask may already have been sent)")
    return "\n".join(lines)


def orca_send(run_id: str, subject: str, body: str) -> tuple[bool, str | None]:
    """Send one status message to the Run's coordinator; ``(accepted, message id or None)``."""
    args = [
        "orchestration",
        "send",
        "--to",
        f"run:{run_id}",
        "--type",
        "status",
        "--subject",
        subject,
        "--body",
        body,
        "--from",
        "ask-relay",  # the same literal as policy.ASK_FROM: a process with no terminal needs a sender name
        "--json",
    ]
    try:
        code, out = send_runner(args)
        data = json.loads(out)
    except (OSError, subprocess.SubprocessError, ValueError, RecursionError):
        return False, None
    if code != 0 or not isinstance(data, dict) or data.get("ok") is not True:
        return False, None
    result = data.get("result")
    message = (
        (result.get("id") or result.get("messageId"))
        if isinstance(result, dict)
        else None
    )
    return True, str(message) if message else "sent"


def _scan(
    sweep: Sweep, ledger_file: Path, now: datetime, run_id: str | None = None
) -> tuple[dict | None, bool, str]:
    """One scan: observe its asks and record a complete scan. ``(payload, complete, reason)``.

    ``run_id`` is the Run the asks belong to when the caller already knows it (the engine module
    finds the coordinator Run itself); without it the one Run the scan read is used.
    """
    payload, reason = sweep()
    if payload is None:
        return None, False, reason
    complete = not coverage_unknown(payload)
    store.observe(
        ledger_file,
        own_project_asks(payload),
        now,
        coverage_complete=complete,
        run_id=run_id or single_run(payload),
        excluded=excluded_rows(payload) | expired_rows(payload),
        scanned_keys=own_project_keys(payload),
        expired=expired_rows(payload),
    )
    return payload, complete, "" if complete else "ask coverage unknown"


def check(
    now: datetime,
    ledger_file: Path,
    run_ledger_file: Path,
    sweep: Sweep = run_sweep,
) -> int:
    """The precheck exit code: 0 to run the relay agent, 1 only when a complete scan found nothing."""
    try:
        payload, complete, _ = _scan(sweep, ledger_file, now)
        if payload is None:
            return 0
        pending = store.pending_relays(ledger_file, now, single_run(payload))
        if complete and not pending:
            # The one case where check exits 1 and no send follows. With asks pending the send
            # pass stamps the time itself, so the safety net never looks healthy before a send.
            run_ledger.record_scan(run_ledger_file, now)
        return 0 if (pending or not complete) else 1
    except (LockTimeout, OSError, ValueError, KeyError, TypeError):
        return 0  # fail open: an error is never "nothing to relay"


def send(
    now: datetime,
    ledger_file: Path,
    run_ledger_file: Path,
    sweep: Sweep = run_sweep,
    sender: Sender = orca_send,
    run_id: str | None = None,
    ready: Callable[[], bool] | None = None,
    sources: SourceMap | None = None,
) -> dict:
    """Relay every unrelayed ask once; return a summary dict (what the command prints).

    ``sources`` is the decision ledger's ``SourceMap`` (the engine module has it): with it the body of
    each ask shows the code of its ``asked`` event; without it, or with no line for the ask, no code.

    ``run_id`` names the Run to send to when the caller found it (the engine module); without it the
    one Run the scan read is used, and with none or several nothing is sent. ``ready`` is asked before
    each send (the engine module's time check): when it says no, the ask is deferred and stays pending,
    so a send is never started that the module's deadline would cut short. ``skipped`` holds the asks
    that another pass holds or that are already delivered; ``deferred`` holds the asks still waiting;
    ``expired`` holds the pending asks of a session idle over 72 hours, which are never sent: the
    store keeps an ``expired_at`` marker on the row, so a later sweep that does not mention the
    session does not send the ask either; a sweep that lists the ask again clears the marker.
    """
    summary: dict = {
        "scan": "failed",
        "relayed": [],
        "failed": [],
        "skipped": [],
        "deferred": [],
        "expired": [],
    }
    payload, complete, reason = _scan(sweep, ledger_file, now, run_id)
    if payload is None:
        summary["reason"] = reason
        return summary
    summary["scan"] = "complete" if complete else "coverage-unknown"
    if complete:
        summary["last_scan_recorded"] = run_ledger.record_scan(run_ledger_file, now)
    else:
        # Issue 1142: say how many rows made the scan unknown, so a failed pass explains itself.
        coverage = payload.get("ask_coverage")
        rows = coverage.get("unknown_rows") if isinstance(coverage, dict) else None
        if isinstance(rows, list):
            summary["unknown_rows"] = len(rows)
    run_id = run_id or single_run(payload)
    # an expired ask is never sent; its id is listed in ``summary["expired"]`` (issue 1452)
    live = store.pending_relays(ledger_file, now, run_id, expired_rows(payload))
    sendable = {r["ask_id"] for r in live}
    skipped_rows = [
        r["ask_id"]
        for r in store.pending_relays(ledger_file, now, run_id)
        if r["ask_id"] not in sendable
    ]
    listed = expired_asks(payload)
    held = skipped_rows + store.expired_pending(
        ledger_file, run_id
    )  # the stored marker holds across sweeps
    summary["expired"] = listed + list(
        dict.fromkeys(a for a in held if a not in listed)
    )
    codes: dict = {}  # each destination ledger is read once in this pass
    for row in live:
        ask_id = row["ask_id"]
        if run_id is None:
            summary["failed"].append(
                {"ask_id": ask_id, "reason": "no single Run to send to"}
            )
            continue
        if ready is not None and not ready():
            summary["deferred"].append(ask_id)  # no time for a send: it stays pending
            continue
        if not store.begin_relay(ledger_file, ask_id, now):
            summary["skipped"].append(
                ask_id
            )  # another pass holds it, or it is delivered
            continue
        stored = store.read_store(ledger_file)["asks"][ask_id]
        ok, receipt = sender(
            run_id,
            SUBJECT,
            format_body(stored, decision_ingest.asked_code(stored, sources, codes)),
        )
        store.finish_relay(ledger_file, ask_id, now, ok, receipt)
        (summary["relayed"] if ok else summary["failed"]).append(
            ask_id if ok else {"ask_id": ask_id, "reason": "the send was not accepted"}
        )
    return summary
