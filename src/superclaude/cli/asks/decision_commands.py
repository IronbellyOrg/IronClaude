"""The ``superclaude asks`` commands of the outstanding-decision ledger (issue 989).

``retire-copy`` is run by ``scripts/worktree_cleanup.py`` before a worktree is removed (and, with
``--annotate``, after it); ``repair`` is the operator repair of a damaged source. Both are thin
wrappers: the work is in ``decision_store`` and its result maps to an exit code here. ``outstanding``
(requirements 8) reads every source, folds them and prints the list the owner still has to decide,
only when it changed if ``--if-changed`` is given. ``answer`` records the owner's chat words as the
one closing line (requirements 7 and 10.1). ``decided`` appends one Decide recommendation as an
annotation that never closes anything (requirements 10.4). They are registered on ``asks_group`` by
``commands.py``.
"""

from __future__ import annotations

import errno
import json
import math
import os
import stat
import sys
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, NoReturn

import click

from superclaude.cli.engine.clock import iso_utc, utc_now
from superclaude.cli.engine.state import (
    LOCK_TIMEOUT_SECONDS,
    LockTimeout,
    locked,
    module_state_path,
    private_umask,
    read_module_state,
    root_key,
)
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep.asks import _is_human_reply, _text_of

from . import decision_match as dm
from . import decision_record, decision_store, relay
from . import decision_view as view_mod
from .decision_fold import CLOSING_EVENTS, Fold, Row, fold
from .decision_ingest import _flag, _record_time
from .decision_record import MAX_EVENT_BYTES, Problem, build_event_id
from .decision_store import (
    COORDINATOR_SOURCE,
    FILE_LEVEL,
    LOCK_NAME,
    AppendResult,
    Failure,
    ReadResult,
    _fsync_dir,
    _on_network_fs,
    _origin_name,
    append,
    coordinator_checkout,
)
from .store import payload_hash

# Read when a command runs, so a test can shorten the wait for a busy lock.
LOCK_TIMEOUT_S: float = LOCK_TIMEOUT_SECONDS


def _say(**fields: object) -> None:
    click.echo(json.dumps(fields, indent=1, default=str))


@click.command("retire-copy")
@click.argument("worktree", type=click.Path(path_type=Path))
@click.option(
    "--annotate",
    is_flag=True,
    help="After the removal: append one source_retired line per still-open ask of that worktree.",
)
def retire_copy_command(worktree: Path, annotate: bool) -> None:
    """Copy a worktree's ledger sources to their mirrors and say whether they are equal.

    Run by scripts/worktree_cleanup.py before it removes WORKTREE. Exit 0: every source equals its
    mirror (or there is no source). Exit 2: a source and its mirror differ. Exit 3: it could not tell
    (no single Coordinator checkout, a busy lock, an I/O error); nothing is proven, so nothing may
    be removed on the strength of it.
    """
    result = decision_store.retire_copy(
        worktree,
        annotate=annotate,
        git_runner=decision_store.default_git_runner,  # looked up now, so a test can replace it
        lock_timeout=LOCK_TIMEOUT_S,
    )
    _say(
        status={0: "equal", 2: "differs", 3: "failed"}[result.code],
        reason=result.reason,
        detail=result.detail,
        annotated=result.annotated,
    )
    sys.exit(result.code)


@click.command("repair")
@click.argument("source", type=click.Path(path_type=Path))
@click.argument("evidence_dir", type=click.Path(path_type=Path))
def repair_command(source: Path, evidence_dir: Path) -> None:
    """Repair a damaged ledger SOURCE and keep the original bytes in EVIDENCE_DIR.

    Never runs by itself. Exit 0: repaired. Exit 2: refused, nothing changed (the source is not
    damaged or does not exist, holds a line of a newer format, or is a symlink or on a network disk).
    Exit 3: failed, not acknowledged; when "changed" is true the source was already replaced and
    "evidence_copy" holds the original bytes.
    """
    result = decision_store.repair(
        source, original_copy_dir=evidence_dir, lock_timeout=LOCK_TIMEOUT_S
    )
    _say(
        status=result.status,
        reason=result.reason,
        detail=result.detail,
        evidence_copy=result.evidence_copy,
        valid_bytes=result.valid_bytes,
        replayed=result.replayed,
        skipped=list(result.skipped),
        changed=result.changed,
    )
    sys.exit({"repaired": 0, "refused": 2}.get(result.status, 3))


# ---------------------------------------------------------------------- outstanding (requirements 8)

_CHECKOUT_TOKENS = ("coordinator_checkout_missing", "coordinator_checkout_ambiguous")


class _Failed(Exception):
    """A read or a state write that cannot be trusted; ``reason`` is the token printed after
    ``outstanding: failed`` (requirements 8.1)."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


@dataclass
class _World:
    """One read of the ledger: the fold input, where each file was read from, and the Coordinator
    checkout root (the key of the last-shown state, requirements 8.3)."""

    root: Path
    pairs: list[tuple[str, ReadResult]] = field(default_factory=list)
    where: dict[str, tuple[str, str]] = field(default_factory=dict)

    def add(self, name: str, result: ReadResult, path: Path, read_from: str) -> None:
        self.pairs.append((name, result))
        self.where[name] = (str(path), read_from)


def _first_line(path: Path) -> bytes | None:
    """The first line of ``path`` (``b""`` for an empty file), or None when it cannot be opened."""
    try:
        with open(path, "rb") as handle:
            return handle.readline(MAX_EVENT_BYTES + 2)
    except OSError:
        return None


def _read_world(git_runner: decision_store.GitRunner, root: Path) -> _World:
    """Read every source the way requirements 6.7 and 8.1 say; raise ``_Failed`` when none can be trusted.

    A registered source is read live, else (when it cannot be opened) from its mirror (``read_from``
    in the view). A source that is gone while its mirror exists, or a ``Coordinator.jsonl`` that was
    created (its marker exists, issue 1558) and is now absent or unreadable (FR-018), carries a
    file-level ``missing_source`` problem; a ``Coordinator.jsonl`` that was never created reads as
    an empty ledger. A mirror with no registered source is a retired source and is read as complete
    history (6.7 step 5).
    """
    coordinator = decision_store.coordinator_checkout(git_runner, root)
    if isinstance(coordinator, Failure):
        # a failed git read is not one of the two checkout tokens: it is an exception of the lookup
        raise _Failed(
            coordinator.reason
            if coordinator.reason in _CHECKOUT_TOKENS
            else "exception"
        )
    registered = decision_store.registered_sources(git_runner, root)
    if isinstance(registered, Failure):
        raise _Failed("exception")
    world = _World(coordinator.root)
    taken: set[Path] = (
        set()
    )  # mirrors of a registered source: byte prefixes, already read
    for source in registered:
        if source.root == coordinator.root:
            continue  # its ledger is Coordinator.jsonl, read below
        result = decision_store.read_registered(source, coordinator)
        live = _first_line(source.path)
        mirrors = coordinator.mirrors_of(source.name)
        # the mirror of this source has its first line; one with another first line is a retired
        # worktree's (the name was reused) and is read below
        taken.update(m for m in mirrors if live is None or _first_line(m) == live)
        if mirrors and any(
            p.reason.startswith("unreadable") for p in result.file_problems
        ):
            for mirror in (
                mirrors
            ):  # requirements 8.1: the live source when readable, else its mirror
                world.add(
                    mirror.name, decision_store.read_source(mirror), mirror, "mirror"
                )
            continue
        world.add(f"{source.name}.jsonl", result, source.path, "source")
    try:
        found = sorted(coordinator.folder.iterdir())
    except FileNotFoundError:
        found = []
    except OSError as exc:
        raise _Failed("missing_source") from exc
    for path in found:
        if (
            path in taken
            or path == coordinator.source_path
            or not path.name.endswith(".jsonl")
            or ".diverged-"
            in path.name  # the pre-repair copy of a mirror: damage kept as evidence
            or not path.is_file()
        ):
            continue
        name = (
            path.name if path.name not in world.where else f"{path.stem}.retired.jsonl"
        )
        world.add(name, decision_store.read_source(path), path, "mirror")
    own = coordinator.source_path
    result = decision_store.read_source(own)
    if (
        not os.path.lexists(own) and decision_store.was_created(own)
    ):  # FR-018: a ledger that existed and is now absent is missing evidence; a never-created one is empty
        result = ReadResult(problems=[Problem(str(own), FILE_LEVEL, "missing_source")])
    world.add(f"{COORDINATOR_SOURCE}.jsonl", result, own, "source")
    return world


def _scan(coordinator_root: Path, cwd: Path) -> tuple[str | None, list[str]]:
    """``scan_at`` and the coverage labels of the view (requirements 8.4, 8.8).

    ``scan_at`` is the Run ledger's ``last_scan_at``: when ``asks relay`` last finished a complete
    scan (the time ``net-status`` reports). ``cursor_behind`` comes from the asks module's engine
    record (``reason_code``), looked up under the Coordinator checkout and the folder this command
    runs in.
    shortcut: the engine keeps one reason per tick and ``cursor_behind`` is last in its order, so the
    label shows only when no other reason hides it; upgrade to a stored label if that is too coarse.
    """
    when = run_ledger.last_scan(run_ledger.ledger_path(None))
    labels: list[str] = []
    for root in (coordinator_root, cwd):
        record, _ = read_module_state(module_state_path(root_key(root), "asks"))
        if record is not None:
            if record.reason_code == "cursor_behind":
                labels.append("cursor_behind")
            break
    return (iso_utc(when) if when is not None else None), labels


def _build(
    git_runner: decision_store.GitRunner,
    now: datetime,
    *,
    history: bool = False,
    decided: bool = False,
) -> tuple[dict, Path]:
    """The ``decisions-view/1`` of this checkout's project and the Coordinator checkout root."""
    cwd = Path.cwd()
    world = _read_world(git_runner, cwd)
    scan_at, labels = _scan(world.root, cwd)
    view = view_mod.build_view(
        fold(world.pairs),
        now,
        history=history,
        decided=decided,
        annotations=view_mod.annotations_of(world.pairs),
        scan_at=scan_at,
        labels=labels,
        locations=world.where,
    )
    return view, world.root


def _fail(reason: str) -> NoReturn:
    click.echo(view_mod.failed_line(reason))
    sys.exit(3)


def _check_changed(git_runner: decision_store.GitRunner, now: datetime) -> None:
    """``--if-changed`` (requirements 8.1): print once, then store; print only the sentinel when unchanged.

    The view is built before the last-shown lock is taken, so two checks that overlap may print a
    list twice; the lock keeps the stored value whole.
    """
    view, root = _build(git_runner, now)
    reason = view_mod.failure_reason(view)
    if (
        reason is not None
    ):  # a damaged, newer or missing source never advances the state (8.2)
        raise _Failed(reason)
    last = view_mod.LastShown(root)
    with last.lock(LOCK_TIMEOUT_S):
        try:
            shown = last.read(now)
        except OSError as exc:  # the rename of an invalid state file failed
            raise _Failed("state_write_failed") from exc
        state = view_mod.change_state(view, shown)
        digest = view_mod.fingerprint(view)
        if state == "unchanged":
            click.echo(view_mod.unchanged_line(digest))
            return
        click.echo(
            view_mod.render_outstanding(view)
            if state == "list"
            else view_mod.empty_line(digest)
        )
        try:
            last.store(
                view, now
            )  # store-on-print (8.1): a failure here follows the printed list
        except OSError as exc:
            raise _Failed("state_write_failed") from exc


def _damage_lines(view: dict) -> list[str]:
    """One ``ledger damaged: <n> unreadable lines in <path>`` line per damaged source (8.1)."""
    counts: dict[str, int] = {}
    for problem in view["problems"]:
        if problem["offset"] != FILE_LEVEL:
            counts[problem["source"]] = counts.get(problem["source"], 0) + 1
    return [view_mod.damaged_line(n, path) for path, n in sorted(counts.items())]


@click.command("outstanding")
@click.option(
    "--if-changed",
    "if_changed",
    is_flag=True,
    help="Change-only view: print the list when it changed, else one sentinel line.",
)
@click.option(
    "--json", "as_json", is_flag=True, help="Print the decisions-view/1 read model."
)
@click.option(
    "--all",
    "history",
    is_flag=True,
    help="With --json: add answered and withdrawn entries (resolved history).",
)
@click.option(
    "--with-decide",
    "with_decide",
    is_flag=True,
    help="With --json: add the Decide results of open entries.",
)
def outstanding_command(
    if_changed: bool, as_json: bool, history: bool, with_decide: bool
) -> None:
    """Print the decisions the owner still has to make (requirements 8).

    Without options: the current list, or "No outstanding decisions."; it never reads or writes the
    last-shown state. With --if-changed: exit 0 only after it printed a changed list (then it stores
    the fingerprint), "outstanding: unchanged <8 hex>", or "outstanding: empty <8 hex>". Every other
    outcome exits 3 and prints one line "outstanding: failed <reason>" (exception, lock_timeout,
    damaged_source, newer_version, missing_source, coordinator_checkout_missing,
    coordinator_checkout_ambiguous, state_write_failed); on damage the request path first prints
    "ledger damaged: <n> unreadable lines in <path>", then the list. Exit 1 is never produced on
    purpose, and a process killed by a signal prints no sentinel.
    """
    if if_changed:
        if as_json or history or with_decide:
            raise click.UsageError("--if-changed takes no other option")
        try:
            _check_changed(decision_store.default_git_runner, utc_now())
        except _Failed as exc:
            _fail(exc.reason)
        except view_mod.ViewIncomplete as exc:
            _fail(exc.reason)
        except LockTimeout:
            _fail("lock_timeout")
        except (
            Exception
        ):  # a signal (BaseException) must still kill the process with no sentinel
            _fail("exception")
        return
    try:
        view, _ = _build(
            decision_store.default_git_runner,
            utc_now(),
            history=history,
            decided=with_decide,
        )
    except _Failed as exc:
        _fail(exc.reason)
    except LockTimeout:
        _fail("lock_timeout")
    except Exception:
        _fail("exception")
    reason = view_mod.failure_reason(view)
    if as_json:
        click.echo(json.dumps(view, indent=1))
    else:
        if reason == "damaged_source":
            for line in _damage_lines(view):
                click.echo(line)
        elif reason is not None:
            _fail(reason)
        click.echo(view_mod.render_outstanding(view))
    sys.exit(0 if reason is None else 3)


# ------------------------------------------------------------------ answer (requirements 7, 10.1)


class _Stop(Exception):
    """The answer ends here: exit 2 (refused, nothing closed) or 3 (failed), with its token."""

    def __init__(self, code: int, reason: str, detail: str | None = None):
        super().__init__(reason)
        self.code, self.reason, self.detail = code, reason, detail


def _stop_for(result: AppendResult) -> _Stop:
    """The stop of a refused append: ``event_conflict`` and ``oversized`` are refusals, the rest failures."""
    code = 2 if result.reason in ("event_conflict", "oversized") else 3
    return _Stop(code, result.reason or "refused", result.detail)


def _owner_record(transcript: Path, uuid: str, checkout: Path) -> tuple[dict, Path]:
    """The record ``uuid`` of the coordinator's own transcript, and that transcript's absolute path.

    M-8: the transcript is a regular, non-symlink ``.jsonl`` file, the record's ``cwd`` is the
    Coordinator checkout and its ``sessionId`` is the file name without ``.jsonl``. Else exit 2
    ``not_coordinator_transcript`` and nothing is written.

    Read from a live Claude Code transcript (``~/.claude/projects/<project folder>/<session id>.jsonl``)
    on 2026-12-18: every ``user`` and ``assistant`` record carries ``cwd`` (the absolute working
    folder) and ``sessionId`` (equal to the file name without ``.jsonl``), plus ``uuid``,
    ``timestamp``, ``type``, ``message``, ``parentUuid``, ``isSidechain`` and ``gitBranch``. Other
    record types (``attachment``, ``system``, ``queue-operation``) exist; a record with no ``cwd``
    or no ``sessionId`` fails this check.
    """
    shown = Path(os.path.abspath(transcript))

    def refuse(why: str) -> _Stop:
        return _Stop(2, "not_coordinator_transcript", why)

    if shown.suffix != ".jsonl":
        raise refuse("not a .jsonl file")
    try:
        fd = os.open(shown, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    except OSError as exc:
        if exc.errno in (errno.ENOENT, errno.ELOOP, errno.ENOTDIR):
            raise refuse("missing, or a symbolic link") from exc
        raise
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise refuse("not a regular file")
    except BaseException:
        os.close(fd)
        raise
    found: dict | None = None
    with os.fdopen(fd, "rb") as handle:
        needle = uuid.encode("utf-8")
        for raw in handle:
            if needle not in raw:
                continue
            try:
                parsed = json.loads(raw)
            except ValueError:
                continue
            if isinstance(parsed, dict) and parsed.get("uuid") == uuid:
                found = parsed
                break
    if found is None:
        raise _Stop(2, "record_not_found", str(shown))
    cwd, session = found.get("cwd"), found.get("sessionId")
    if not (
        isinstance(cwd, str)
        and os.path.isabs(cwd)
        and Path(cwd).resolve() == checkout.resolve()
        and session == shown.stem
    ):
        raise refuse("the record's cwd or sessionId is not this coordinator's")
    return found, shown


def _ask_of(row: Row) -> dict[str, Any]:
    return {
        "ask_id": row.ask_id,
        "code": row.code,
        "kind": row.kind,
        "question": row.question,
        "options": row.options,
        "payload_hash": row.payload_hash,
    }


def _hash_cited(row: Row) -> str:
    """The hash of the question as the ledger holds it, which is what the owner was shown.

    A chat record cites no hash, so the answer points at the saved question text: it is hashed again
    and compared with the saved ``payload_hash`` (``check_hash``). The relay stores ``options`` as
    ``[]`` while the delivery store may have hashed a missing key, so an empty list is tried both ways.
    """
    forms = [row.options] if row.options else [row.options, None]
    hashes = {
        payload_hash({"kind": row.kind, "question": row.question, "options": o})
        for o in forms
    }
    return row.payload_hash if row.payload_hash in hashes else min(hashes)


def _closing_event(
    kind: str,
    row: Row,
    *,
    at: str,
    answer: str,
    text: str,
    how: str,
    shared: bool,
    evidence: dict[str, str],
    evidence_at: str | None,
    corrects: str | None,
) -> dict[str, Any]:
    """The one closing event of ``asks answer``: ``answered``, ``withdrawn`` or ``corrected``.

    The only place in the ledger commands that builds one (the static check of
    ``tests/asks/test_decision_authority.py`` allows this function and no other here). ``answer`` is
    the verbatim bound span (or the whole record when it names no code); ``text`` is the whole
    record, kept as the ``reason`` of a withdrawal.
    """
    ref = evidence["record_uuid"]
    parts = {"ref": ref} if kind == "answered" else {"record_uuid": ref}
    event: dict[str, Any] = {
        "event": kind,
        "event_id": build_event_id(kind, ask_id=row.ask_id, **parts),
        "ask_id": row.ask_id,
        "at": at,
        "answer": answer,
        "channel": "chat",
        "evidence_at": evidence_at,
        "match": how,
        "payload_hash": row.payload_hash,
        "evidence": evidence,
    }
    if kind == "withdrawn":
        event["reason"] = text
    if kind == "corrected":
        event["corrects"] = corrects
        event["status"] = "answered"
    elif shared:
        event["shared_span"] = True
    return event


def _damage(result: Fold, own_source: Path) -> str | None:
    """The token of line-level damage that could hide an entry, or None; whole-source loss stops here.

    A source that cannot be read at all (a file-level problem) hides the open set: exit 3
    ``missing_source`` whatever the argument is. The Coordinator's own source that does not exist
    yet is an empty ledger for this command, because this command is what creates it. Damaged lines
    and lines of a newer format are returned for the caller to weigh (M-6).
    """
    problems = [
        p
        for p in result.problems
        if not (
            p.offset == FILE_LEVEL
            and p.reason == "missing_source"
            and p.source == str(own_source)
        )
    ]
    if any(p.offset == FILE_LEVEL for p in problems):
        raise _Stop(3, "missing_source")
    if problems:
        return "damaged_source"
    return "newer_version" if result.skipped_newer else None


def _answer(
    target: str,
    channel: str,
    transcript: Path,
    uuid: str,
    mode: str,
    corrects: str | None,
    git_runner: decision_store.GitRunner,
    now: datetime,
) -> dict[str, Any]:
    """Run ``asks answer``; return what happened, or raise ``_Stop`` (refused or failed)."""
    if channel == "relay":
        raise _Stop(2, "relay_deferred")
    if channel == "dashboard":
        # the dashboard answer arrives through the adapter's ledger-answer/1, never this command
        if not decision_record.DASHBOARD_ANSWERS_RELEASED:
            raise _Stop(2, "dashboard_not_released")
        raise _Stop(2, "unsupported_channel")

    cwd = Path.cwd()
    checkout = coordinator_checkout(git_runner, cwd)
    if isinstance(checkout, Failure):
        raise _Stop(3, checkout.reason)
    if cwd.resolve() != checkout.root.resolve():
        raise _Stop(2, "not_coordinator_checkout", str(checkout.root))
    repo = _origin_name(git_runner, checkout.root)
    if repo is None:
        raise _Stop(3, "origin_unreadable")
    by = f"coordinator:{relay.OBJECTIVE_PREFIX}{repo}"

    record, shown = _owner_record(transcript, uuid, checkout.root)
    text = _text_of(record)
    if not _is_human_reply(record) or dm.refuse_machine_record(text):
        raise _Stop(2, dm.MACHINE_RECORD)
    evidence = {"record_uuid": uuid, "transcript": str(shown)}
    stamp = iso_utc(now)
    dest = checkout.source_path

    try:
        world = _read_world(git_runner, cwd)
    except _Failed as exc:
        raise _Stop(3, exc.reason) from exc
    ledger = fold(world.pairs)
    line_damage = _damage(ledger, dest)

    rows = [r for r in ledger.rows if r.code is not None]
    hits = [r for r in rows if target in (r.ask_id, r.code)]
    named = [r for r in hits if r.status == "open"] or hits
    if not named:  # a damaged line may be the ask's own asked line: then it cannot be said to be absent
        raise _Stop(3, line_damage) if line_damage else _Stop(2, "unmatched")
    if len(named) > 1:
        raise _Stop(2, "ambiguous_code")
    row = named[0]
    ask = _ask_of(row)
    if dm.refuse_machine_record(text, ask):
        raise _Stop(2, dm.MACHINE_RECORD)

    events = [e for _, r in world.pairs for e in r.events]
    kind = {"answer": "answered", "withdraw": "withdrawn", "correct": "corrected"}[mode]
    # the line of this very record is already in the ledger: a retry, which is a no-op
    again = any(
        e["ask_id"] == row.ask_id
        and e["event"] == kind
        and (e.get("evidence") or {}).get("record_uuid") == uuid
        for e in events
    )
    if mode == "correct" and not any(
        e["event_id"] == corrects
        and e["ask_id"] == row.ask_id
        and e["event"] in CLOSING_EVENTS
        for e in events
    ):
        raise _Stop(2, "unmatched", "no closing event of that ask has that event id")

    def note(reason: str, words: str) -> None:
        flag = _flag(reason, row.ask_id, uuid, stamp, words=words, evidence=evidence)
        result = append(dest, flag, by=by, lock_timeout=LOCK_TIMEOUT_S)
        if not result.ok:
            raise _stop_for(result)

    open_asks = [_ask_of(r) for r in ledger.outstanding if r.code is not None]
    asks = open_asks if row.status == "open" else [*open_asks, ask]
    mine = [b for b in dm.bind_codes(text, asks) if b.code == row.code]
    if mine:
        bound = mine[0]
        if bound.result == dm.AMBIGUOUS_CODE:
            raise _Stop(2, "ambiguous_code")
        if bound.result == dm.CONTEXT_REQUEST:
            note("context_request", bound.answer)
            raise _Stop(2, dm.CONTEXT_REQUEST)
        words, how, shared = bound.answer, "bound_code", bound.shared_span
    elif dm._bound_tokens(text):  # a bound code, but not the argument's
        raise _Stop(2, "pointer_mismatch")
    elif row.code in text:  # the argument's code, named only as a mention
        raise _Stop(2, "unbound_code")
    else:
        words, how, shared = text, "named_by_cli", False
        if text.strip().endswith("?"):
            note("context_request", text)
            raise _Stop(2, dm.CONTEXT_REQUEST)
        # No code in the record: only the one open entry of the whole fold may be named (7.5). A
        # correction names its entry by the event id it corrects, and a retry of a recorded line
        # is a no-op; neither needs the entry to be open. Anything but "the named ask is the only
        # open entry" is exit 2 ``ambiguous`` and writes nothing (7.5), also when none or one other
        # entry is open: the coordinator then asks the owner which question is meant.
        if mode != "correct" and not again:
            only = [r.ask_id for r in ledger.outstanding]
            if only != [row.ask_id]:
                raise _Stop(2, "ambiguous")
            if line_damage:  # damage could hide a second open entry
                raise _Stop(3, line_damage)

    binding = dm.Binding(row.code or "", row.ask_id, dm.ANSWER, words)
    if dm.check_hash(binding, ask, _hash_cited(row)).result == dm.HASH_MISMATCH:
        note(dm.HASH_MISMATCH, words)
        raise _Stop(2, dm.HASH_MISMATCH)

    event = _closing_event(
        kind,
        row,
        at=stamp,
        answer=words,
        text=text,
        how=how,
        shared=shared,
        evidence=evidence,
        evidence_at=_record_time(record),
        corrects=corrects,
    )
    result = append(dest, event, by=by, lock_timeout=LOCK_TIMEOUT_S)
    if not result.ok:
        raise _stop_for(result)
    return {
        "status": "applied" if result.status == "appended" else "duplicate",
        "reason": None,
        "detail": None,
        "ask_id": row.ask_id,
        "event_id": event["event_id"],
        "match": how,
        "by": by,
        "source": str(dest),
    }


@click.command("answer")
@click.argument("target")
@click.option(
    "--channel",
    type=click.Choice(["chat", "relay", "dashboard"]),
    required=True,
    help="chat is the only channel this command writes; relay and dashboard are refused.",
)
@click.option(
    "--transcript",
    type=click.Path(path_type=Path),
    required=True,
    help="The coordinator's own transcript (.jsonl) that holds the owner's record.",
)
@click.option(
    "--record", "record_uuid", required=True, help="The uuid of the owner's record."
)
@click.option(
    "--withdraw", is_flag=True, help="Record the owner's words as a withdrawal."
)
@click.option(
    "--corrects",
    default=None,
    help="The event id of the closing event this record corrects.",
)
def answer_command(
    target: str,
    channel: str,
    transcript: Path,
    record_uuid: str,
    withdraw: bool,
    corrects: str | None,
) -> None:
    """Record the owner's chat words as the answer to TARGET (a short code or an ask id).

    The answer text is never an argument: the command reads the record --record from the
    coordinator's own --transcript and writes one line to Coordinator.jsonl. Run it in the Coordinator
    checkout. Exit 0: applied, or the same line was already there. Exit 2: refused, nothing closed;
    the reason is one of machine_record, unbound_code, ambiguous_code, ambiguous, pointer_mismatch,
    hash_mismatch, context_request, relay_deferred, dashboard_not_released, unsupported_channel,
    event_conflict, oversized, unmatched, not_coordinator_transcript, not_coordinator_checkout or
    record_not_found. Exit 3: failed (lock_timeout, damaged_source, newer_version, missing_source,
    coordinator_checkout_missing, coordinator_checkout_ambiguous, origin_unreadable,
    worktree_list_failed, io_error, exception).
    """
    if withdraw and corrects is not None:
        raise click.UsageError("--withdraw and --corrects exclude each other")
    mode = "withdraw" if withdraw else "correct" if corrects is not None else "answer"
    try:
        out = _answer(
            target,
            channel,
            transcript,
            record_uuid,
            mode,
            corrects,
            decision_store.default_git_runner,  # looked up now, so a test can replace it
            utc_now(),
        )
        code = 0
    except _Stop as stop:
        code = stop.code
        out = {
            "status": "refused" if stop.code == 2 else "failed",
            "reason": stop.reason,
            "detail": stop.detail,
        }
    except LockTimeout:
        code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
    except Exception as exc:  # a signal (BaseException) must still kill the process
        code = 3
        out = {
            "status": "failed",
            "reason": "exception",
            "detail": f"{type(exc).__name__}: {exc}",
        }
    _say(**out)
    sys.exit(code)


# ------------------------------------------------------------------ create-ledger (issue 1558)


def _ledger_state(source: Path) -> str | None:
    """``exists`` when the ledger and its marker are both there, None when a write is needed.

    The ledger absent while its marker exists is a deleted ledger: it is never recreated here
    (``missing_source``), so the outstanding view keeps failing for it.
    """
    present = os.path.lexists(source)
    if present and not source.is_file():  # a directory or a special file is no ledger
        raise _Stop(3, "not_a_regular_file", str(source))
    marked = decision_store.was_created(source)
    if present and marked:
        return "exists"
    if marked:
        # the marker path is the detail: it is the file to delete when the checkout was recreated
        raise _Stop(3, "missing_source", str(decision_store.created_marker(source)))
    return None


def _create_ledger(git_runner: decision_store.GitRunner) -> dict[str, Any]:
    """Run ``asks create-ledger``: create the empty Coordinator ledger and its marker, once."""
    cwd = Path.cwd()
    checkout = coordinator_checkout(git_runner, cwd)
    if isinstance(checkout, Failure):
        raise _Stop(3, checkout.reason)
    if cwd.resolve() != checkout.root.resolve():
        raise _Stop(2, "not_coordinator_checkout", str(checkout.root))
    source = checkout.source_path
    if any(p.is_symlink() for p in (source, source.parent, source.parent / LOCK_NAME)):
        raise _Stop(3, "symlink")
    if _on_network_fs(source):
        raise _Stop(3, "not_local_disk")
    # a refusal or a no-op is decided before the lock, so it never makes the folder or the lock file
    status = _ledger_state(source)
    if status is None:
        try:
            with private_umask(), locked(source, LOCK_NAME, LOCK_TIMEOUT_S):
                status = _ledger_state(source)  # again under the lock
                if status is None:
                    if os.path.lexists(source):
                        status = "marked"  # a ledger written before the marker existed
                    else:
                        fd = os.open(
                            source,
                            os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC,
                            0o600,
                        )
                        try:
                            os.fsync(fd)
                        finally:
                            os.close(fd)
                        _fsync_dir(source.parent)
                        status = "created"
                    # last: a failure here leaves a file with no marker, which a rerun marks
                    decision_store.mark_created(source)
        except OSError as exc:
            raise _Stop(3, "io_error", f"{type(exc).__name__}: {exc}") from exc
    return {
        "status": status,
        "ledger": str(source),
        "marker": str(decision_store.created_marker(source)),
    }


@click.command("create-ledger")
def create_ledger_command() -> None:
    """Create the empty Coordinator ledger once; safe to run again (workspace setup calls it).

    Run in the Coordinator checkout. Prints one JSON line. Exit 0 with status created (file and
    marker made), marked (the ledger existed without a marker: only the marker was written) or
    exists (nothing to do); the line names the ledger and its creation marker. Exit 2:
    not_coordinator_checkout. Exit 3: missing_source (the ledger was created and then deleted; it
    is never recreated; the line's detail is the path of its creation marker: delete that file
    when the Coordinator checkout was recreated at the same path), not_a_regular_file (the
    ledger path is a directory or another special file; its path is the detail), symlink,
    not_local_disk, lock_timeout,
    coordinator_checkout_missing, coordinator_checkout_ambiguous, origin_unreadable,
    worktree_list_failed, io_error, exception.
    """
    try:
        out = _create_ledger(decision_store.default_git_runner)
        code = 0
    except _Stop as stop:
        code = stop.code
        out = {
            "status": "refused" if stop.code == 2 else "failed",
            "reason": stop.reason,
            "detail": stop.detail,
        }
    except LockTimeout:
        code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
    except Exception as exc:  # a signal (BaseException) must still kill the process
        code = 3
        out = {
            "status": "failed",
            "reason": "exception",
            "detail": f"{type(exc).__name__}: {exc}",
        }
    click.echo(json.dumps(out))
    sys.exit(code)


# ------------------------------------------------------------------ decided (requirements 10.1, 10.4)


def _read_answer_file(path: Path) -> str:
    """The Decide recommendation text of ``--answer-file``, read once and bounded.

    The file is a regular, non-symlink file of at most ``MAX_EVENT_BYTES`` bytes of UTF-8. Anything
    else is exit 2: ``answer_file_invalid`` (missing, a symbolic link, not a regular file, not
    UTF-8) or ``oversized``. The text is kept verbatim and is never printed.
    """
    try:
        # O_NONBLOCK: a named pipe is refused below instead of blocking this open
        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
        fd = os.open(path, flags)
    except OSError as exc:
        raise _Stop(
            2, "answer_file_invalid", errno.errorcode.get(exc.errno or 0)
        ) from exc
    try:
        if not stat.S_ISREG(
            os.fstat(fd).st_mode
        ):  # before fdopen: it fails on a folder
            raise _Stop(2, "answer_file_invalid", "not a regular file")
    except BaseException:
        os.close(fd)
        raise
    with os.fdopen(fd, "rb") as handle:
        data = handle.read(MAX_EVENT_BYTES + 1)
    if len(data) > MAX_EVENT_BYTES:
        raise _Stop(2, "oversized", "answer file")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise _Stop(2, "answer_file_invalid", "not UTF-8") from exc


def _decided(
    target: str,
    fields: dict[str, Any],
    answer_file: Path | None,
    git_runner: decision_store.GitRunner,
    now: datetime,
    *,
    answer_text: str | None = None,
) -> dict[str, Any]:
    """Run ``asks decided``; return what happened, or raise ``_Stop`` (refused or failed).

    One ``decided`` annotation goes to ``Coordinator.jsonl``, found the way ``answer`` finds it. It
    is only an annotation: the fold never lets it change a status and the fingerprint never reads
    it (requirements 5.3, 10.4), so it may arrive after the owner has answered. Missing values are
    null, never zero (requirements 5.3).

    ``answer_text`` (issue 1623) is the recommendation text itself, used instead of reading
    ``answer_file``, so ``asks decide route`` needs no temporary file; ``fields`` may also carry the
    optional ``route``, ``reason``, ``would_route``, ``confidence`` and ``pick``.
    """
    if answer_text is not None:
        answer = answer_text
    else:
        answer = None if answer_file is None else _read_answer_file(answer_file)
    cwd = Path.cwd()
    checkout = coordinator_checkout(git_runner, cwd)
    if isinstance(checkout, Failure):
        raise _Stop(3, checkout.reason)
    try:
        world = _read_world(git_runner, cwd)
    except _Failed as exc:
        raise _Stop(3, exc.reason) from exc
    ledger = fold(world.pairs)
    line_damage = _damage(ledger, checkout.source_path)
    row = next((r for r in ledger.rows if r.ask_id == target), None)
    if row is None:  # a damaged line may be the ask's own asked line
        raise _Stop(3, line_damage) if line_damage else _Stop(2, "unmatched")
    event = {
        "event": "decided",
        "event_id": build_event_id(
            "decided",
            ask_id=row.ask_id,
            pipeline=fields["pipeline"],
            config=fields["config"],
            attempt=fields["attempt"],
        ),
        "ask_id": row.ask_id,
        "at": iso_utc(now),
        **fields,
        "answer": answer,
    }
    by = f"decide:{fields['config']}"
    result = append(checkout.source_path, event, by=by, lock_timeout=LOCK_TIMEOUT_S)
    if not result.ok:
        raise _stop_for(result)
    return {
        "status": "applied" if result.status == "appended" else "duplicate",
        "reason": None,
        "detail": None,
        "ask_id": row.ask_id,
        "event_id": event["event_id"],
        "by": by,
        "source": str(checkout.source_path),
    }


@click.command("decided")
@click.argument("ask_id")
@click.option(
    "--pipeline",
    type=click.Choice(list(decision_record.PIPELINES)),
    required=True,
    help="The Decide pipeline that produced the result.",
)
@click.option("--config", required=True, help="The name of the pipeline configuration.")
@click.option(
    "--attempt", required=True, help="The attempt id; one attempt gives one line."
)
@click.option(
    "--answer-file",
    type=click.Path(path_type=Path),
    default=None,
    help="A file with the recommendation text (at most 262144 bytes of UTF-8); it is never printed.",
)
@click.option(
    "--status",
    type=click.Choice(list(decision_record.DECIDED_STATUSES)),
    default=None,
    help="How the attempt ended; left out is recorded as null.",
)
@click.option(
    "--tokens",
    type=click.IntRange(min=0),
    default=None,
    help="Tokens used; left out is null, never zero.",
)
@click.option(
    "--seconds",
    type=click.FloatRange(min=0),
    default=None,
    help="Run time of the pipeline in seconds; left out is null, never zero.",
)
@click.option(
    "--result-ref",
    default=None,
    help="Path of the pipeline's own result file; left out is null.",
)
def decided_command(
    ask_id: str,
    pipeline: str,
    config: str,
    attempt: str,
    answer_file: Path | None,
    status: str | None,
    tokens: int | None,
    seconds: float | None,
    result_ref: str | None,
) -> None:
    """Record one Decide result for ASK_ID as a ``decided`` annotation (requirements 10.4).

    The line goes to Coordinator.jsonl and is idempotent by pipeline, config and attempt: the same
    call again adds nothing, and a call that changes the body is refused. A ``decided`` line never
    closes an ask, never changes its status or the human's time to answer, and never moves the
    outstanding fingerprint; ``asks outstanding --json --with-decide`` shows it while the ask is
    open. Prints one JSON object with a ``status`` and a ``reason`` token. Exit 0: applied, or the
    same line was already there. Exit 2: refused, nothing written (unmatched, answer_file_invalid,
    event_conflict or oversized). Exit 3: failed (lock_timeout, damaged_source, newer_version,
    missing_source, coordinator_checkout_missing, coordinator_checkout_ambiguous,
    origin_unreadable, worktree_list_failed, io_error, exception).
    """
    if not config or not attempt:
        raise click.UsageError("--config and --attempt must not be empty")
    if seconds is not None and not math.isfinite(seconds):
        raise click.UsageError("--seconds must be a finite number")
    fields = {
        "pipeline": pipeline,
        "config": config,
        "attempt": attempt,
        "status": status,
        "tokens": tokens,
        "seconds": seconds,
        "result_ref": result_ref,
    }
    try:
        out = _decided(
            ask_id,
            fields,
            answer_file,
            decision_store.default_git_runner,  # looked up now, so a test can replace it
            utc_now(),
        )
        code = 0
    except _Stop as stop:
        code = stop.code
        out = {
            "status": "refused" if stop.code == 2 else "failed",
            "reason": stop.reason,
            "detail": stop.detail,
        }
    except LockTimeout:
        code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
    except Exception as exc:  # a signal (BaseException) must still kill the process
        code = 3
        out = {
            "status": "failed",
            "reason": "exception",
            "detail": f"{type(exc).__name__}: {exc}",
        }
    _say(**out)
    sys.exit(code)
