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
import re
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
from superclaude.cli.sweep.asks import _blocks, _is_human_reply, _text_of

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

# The relay window of a plain owner reply (issue 1628): the records between the previous person's
# typed record (or a session-continuation summary) and the owner's record. The bounds apply to the
# WINDOW, never to the file, and overflow refuses; the reader never truncates the far end, because
# a dropped competitor is a way to a wrong closure. Read at run time so a test can shrink them.
RELAY_WINDOW_LINES: int = 5000
RELAY_WINDOW_BYTES: int = 128 * 1024 * 1024
MAX_RELAY_LINE_BYTES: int = (
    4 * 1024 * 1024
)  # a longer line is not parsed: it is no evidence
MAX_RELAY_IDS: int = 32  # distinct ask ids one window may name
# relay lines one text is read for: more than a window may name, so the rest is refused unread
MAX_RELAY_LINES_PER_TEXT: int = 4 * MAX_RELAY_IDS
# bytes of one relay's question region: a longer region is cut and the whole window is refused
# (window_overflow), so 128 regions of one text stay a few megabytes and a cut hides no relay
MAX_RELAY_REGION_BYTES: int = 256 * 1024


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
        mirrors = decision_store.own_mirrors(source, coordinator)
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

    def __init__(
        self,
        code: int,
        reason: str,
        detail: str | None = None,
        extra: dict[str, Any] | None = None,
    ):
        super().__init__(reason)
        self.code, self.reason, self.detail = code, reason, detail
        self.extra = (
            extra  # more keys for the refusal output only (never for a stored line)
        )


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
            except (ValueError, RecursionError):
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


# ---------------------------------------------------- the relay window (issue 1628)

_RELAY_ID_LINE = re.compile(r'^\[ASK-RELAY\] ([^\s\\"]+)\s*$')
_RELAY_CODE = re.compile(r"\bCode: (q-[0-9a-f]{6,8})\b")
_FENCE_LINE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
_SUMMARY_OPENING = "This session is being continued from a previous conversation"
RELAY_CODE_MISMATCH = "relay_code_mismatch"
RELAY_TEXT_MISMATCH = "relay_text_mismatch"


def _is_summary(record: dict) -> bool:
    """A session-continuation summary record: marked by the host, or by its opening words."""
    return record.get("isCompactSummary") is True or _text_of(
        record
    ).lstrip().startswith(_SUMMARY_OPENING)


def _squash(text: str) -> str:
    return " ".join(text.split())


def _relay_lines(text: str) -> tuple[list[tuple[str, str | None, str]], bool]:
    """``(found, cut)``: ``(ask id, code of the Kind line or None, question region)`` of each relay
    line of ``text``, and whether anything was left unread: the scan stopped at
    ``MAX_RELAY_LINES_PER_TEXT`` relay lines, or a region was cut at ``MAX_RELAY_REGION_BYTES``.

    A cut text is refused as a whole by the caller (``window_overflow``): a relay whose question
    sits past a cut could be a competing ask that this reader never saw. One region is never
    copied for each of thousands of relay lines.

    A relay line starts a line (no indent) and is not inside a code fence or a ``>`` quote. A
    fence closes only on a line of the same character that is at least as long as the opening run
    and holds nothing else, so a three-backtick example inside a four-backtick fence stays inside
    it. The region is the text after the blank line that follows the Kind line, up to the next
    line that is exactly ``---`` or the end, and at most ``MAX_RELAY_REGION_BYTES`` long: the
    question, then whatever follows it (options, quality).
    """
    lines = text.split("\n")
    found: list[tuple[str, str | None, str]] = []
    cut = False
    fence: tuple[str, int] | None = None  # (character, length of the opening run)
    for i, line in enumerate(lines):
        opening = _FENCE_LINE.match(line)
        if opening:
            run = opening.group(1)
            if fence is None:
                fence = (run[0], len(run))
            elif (
                run[0] == fence[0]
                and len(run) >= fence[1]
                and set(line.strip()) == {fence[0]}
            ):
                fence = None
            continue
        if fence is not None or line.lstrip().startswith(">"):
            continue
        match = _RELAY_ID_LINE.match(line)
        if match is None:
            continue
        if len(found) >= MAX_RELAY_LINES_PER_TEXT:
            return found, True
        kind = lines[i + 1] if i + 1 < len(lines) else ""
        code = _RELAY_CODE.search(kind) if kind.startswith("Kind:") else None
        region: list[str] = []
        j = i + 1
        while (
            j < len(lines) and lines[j].strip()
        ):  # the header lines, up to the blank line
            if lines[j].rstrip("\r") == "---":
                break
            j += 1
        if j < len(lines) and not lines[j].strip():
            size = 0
            for k in range(j + 1, len(lines)):
                later = lines[k]
                if later.rstrip("\r") == "---":
                    break
                # bytes, not code points; the last line of the text has no newline after it
                size += len(later.encode("utf-8")) + (k < len(lines) - 1)
                if size > MAX_RELAY_REGION_BYTES:
                    cut = True  # the rest of this region is unread: the caller refuses
                    break
                region.append(later)
        found.append(
            (match.group(1), code.group(1) if code else None, "\n".join(region))
        )
    return found, cut


def _relay_texts(record: dict) -> tuple[str, list[str]]:
    """``(form, texts)`` whose lines may hold a relay: a result's content, or an assistant's text.

    Only ``tool_result`` content of a user record and ``text`` blocks of an assistant record are
    read. The plain string of a user record (a notice, a typed line), ``tool_use`` input and
    ``thinking`` are never relay evidence.
    """
    if record.get("type") == "assistant":
        return "assistant", [
            b["text"]
            for b in _blocks(record)
            if b.get("type") == "text" and isinstance(b.get("text"), str)
        ]
    texts: list[str] = []
    for block in _blocks(record):
        if block.get("type") != "tool_result":
            continue
        content = block.get("content")
        if isinstance(content, str):
            texts.append(content)
        elif isinstance(content, list):
            texts += [
                b["text"]
                for b in content
                if isinstance(b, dict)
                and b.get("type") == "text"
                and isinstance(b.get("text"), str)
            ]
    return "tool_result", texts


@dataclass(frozen=True)
class RelayWindow:
    """What the relay reader found before the owner's record.

    ``outcome`` is None when at least one relay counts, else ``no_relay_evidence`` or
    ``window_overflow`` (then ``candidates`` is empty: the window is never truncated; a line that
    holds a relay marker but could not be read, over the line limit or not valid JSON, also gives
    ``window_overflow``, because the unread relay might be a second ask that fits).
    ``candidates`` lists each relayed ask of the ledger once: ``ask_id``, ``relay_uuid`` (the first
    record that relayed it) and ``forms``. ``dropped`` lists relays refused as stale or for a wrong
    code; ``unresolved`` lists relayed ids no ledger row holds.
    """

    outcome: str | None
    candidates: list[dict[str, Any]] = field(default_factory=list)
    dropped: list[dict[str, str]] = field(default_factory=list)
    unresolved: list[str] = field(default_factory=list)
    window_start_uuid: str | None = None
    last_text: str | None = None
    unseen: bool = False

    def question_shown(self, row: Row) -> bool:
        """Whether the last assistant text before the reply showed ``row``'s question word for word.

        The text holds the question (whitespace squashed) and the ask id or its code. A text over
        the parse limit that came after the last parsed assistant text counts as not shown.
        """
        if self.unseen or not self.last_text or not row.question:
            return False
        text = self.last_text
        named = row.ask_id in text or bool(row.code and row.code in text)
        return named and _squash(row.question) in _squash(text)


class _Window:
    """The mutable state of one window while the reader walks forward; a boundary resets it."""

    def __init__(self) -> None:
        self.reset(None)

    def reset(self, start_uuid: str | None) -> None:
        self.start_uuid = start_uuid
        self.lines = 0
        self.bytes = 0
        self.candidates: dict[str, dict[str, Any]] = {}
        self.dropped: list[dict[str, str]] = []
        self.unresolved: list[str] = []
        self.ids: set[str] = set()
        self.last_text: str | None = None
        self.unseen = False
        # a relay marker that was never read: an unparsed line, or relay lines past the cap of a text
        self.unread_relay = False

    def count(self, size: int) -> None:
        self.lines += 1
        self.bytes += size

    def drop(self, ask_id: str, reason: str) -> None:
        entry = {"ask_id": ask_id, "reason": reason}
        if entry not in self.dropped:
            self.dropped.append(entry)

    def take(self, record: dict, rows: dict[str, Row]) -> None:
        """Add the relays of one window record: resolve, check the code, check the question."""
        form, texts = _relay_texts(record)
        for text in texts:
            found, cut = _relay_lines(text)
            self.unread_relay = self.unread_relay or cut
            for ask_id, code, region in found:
                self.ids.add(ask_id)
                row = rows.get(ask_id)
                if row is None:
                    if ask_id not in self.unresolved:
                        self.unresolved.append(ask_id)
                    continue
                if code is not None and code != row.code:
                    self.drop(ask_id, RELAY_CODE_MISMATCH)
                    continue
                if form == "tool_result" and (
                    not row.question or _squash(row.question) not in _squash(region)
                ):
                    self.drop(ask_id, RELAY_TEXT_MISMATCH)
                    continue
                entry = self.candidates.setdefault(
                    ask_id,
                    {"ask_id": ask_id, "relay_uuid": record.get("uuid"), "forms": []},
                )
                if form not in entry["forms"]:
                    entry["forms"].append(form)

    def freeze(self) -> RelayWindow:
        if (
            self.lines > RELAY_WINDOW_LINES
            or self.bytes > RELAY_WINDOW_BYTES
            or len(self.ids) > MAX_RELAY_IDS
            or self.unread_relay
        ):
            return RelayWindow("window_overflow", window_start_uuid=self.start_uuid)
        return RelayWindow(
            None if self.candidates else "no_relay_evidence",
            list(self.candidates.values()),
            list(self.dropped),
            list(self.unresolved),
            self.start_uuid,
            self.last_text,
            self.unseen,
        )


def _relays_before(
    shown: Path, uuid: str, session: str, rows: dict[str, Row]
) -> RelayWindow:
    """The relays a coordinator sent between the previous person's record and the owner's ``uuid``.

    ``shown`` is the transcript ``_owner_record`` already validated (same open checks here: a
    regular, non-symlink ``.jsonl`` file). One forward pass; a line is parsed only when its bytes
    hold ``"type":"user"``, ``"type":"assistant"``, ``[ASK-RELAY]`` or the owner's uuid, and a
    line over ``MAX_RELAY_LINE_BYTES`` is never parsed (no evidence). The window starts after
    the last boundary before the owner's record: a person's typed record (a person's own words
    that are not machine text) or a session-continuation summary. Notices, ``<task-notification>``
    records and tool results do not cut it. Records of a sidechain or of another session are
    skipped as relay source, as the record that showed the question and as boundary. ``rows`` are
    all ledger rows by ask id, open or closed, with or without a code: every relayed ask that
    resolves is a candidate. The owner's uuid must be met exactly once as a ``uuid`` field, else
    ``no_relay_evidence``.
    """
    if shown.suffix != ".jsonl":
        raise _Stop(2, "not_coordinator_transcript", "not a .jsonl file")
    try:
        fd = os.open(shown, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
    except OSError as exc:
        if exc.errno in (errno.ENOENT, errno.ELOOP, errno.ENOTDIR):
            raise _Stop(
                2, "not_coordinator_transcript", "missing, or a symbolic link"
            ) from exc
        raise
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise _Stop(2, "not_coordinator_transcript", "not a regular file")
    except BaseException:
        os.close(fd)
        raise
    needle = uuid.encode("utf-8")
    window = _Window()
    hits = 0
    frozen: RelayWindow | None = None
    with os.fdopen(fd, "rb") as handle:
        for raw in handle:
            size = len(raw)
            named = size <= MAX_RELAY_LINE_BYTES and needle in raw
            if (
                frozen is not None
            ):  # past the owner's record: only a second copy of its uuid matters
                if named and _uuid_of(raw) == uuid:
                    hits += 1
                continue
            if (
                size > MAX_RELAY_LINE_BYTES
            ):  # never parsed: no evidence, and maybe an unseen text
                window.unseen = window.unseen or b'"type":"assistant"' in raw
                # an unread relay could be a second fitting ask: the window is then refused
                window.unread_relay = window.unread_relay or b"[ASK-RELAY]" in raw
                window.count(size)
                continue
            wanted = (
                named
                or b'"type":"user"' in raw
                or b'"type":"assistant"' in raw
                or b"[ASK-RELAY]" in raw
            )
            record = _parse(raw) if wanted else None
            if record is None:
                window.unread_relay = window.unread_relay or b"[ASK-RELAY]" in raw
                window.count(size)
                continue
            if named and record.get("uuid") == uuid:
                hits += 1
                frozen = window.freeze()
                continue
            if not _walk(window, record, session, rows):
                window.count(
                    size
                )  # a boundary record is the window's edge, not inside it
    if hits != 1 or frozen is None:
        return RelayWindow("no_relay_evidence")
    return frozen


def _parse(raw: bytes) -> dict | None:
    try:
        record = json.loads(raw)
    except (ValueError, RecursionError):
        return None
    return record if isinstance(record, dict) else None


def _uuid_of(raw: bytes) -> object:
    record = _parse(raw)
    return record.get("uuid") if record else None


def _walk(window: _Window, record: dict, session: str, rows: dict[str, Row]) -> bool:
    """Fold one record before the owner's into ``window``; True when it was a boundary.

    A boundary resets the window; a sidechain or other-session record is skipped as boundary,
    relay source and record that showed the question; any other record relays.
    """
    if record.get("isSidechain") is True:
        return False
    other = record.get("sessionId")
    if isinstance(other, str) and other != session:
        return False
    kind = record.get("type")
    if kind == "user":
        if _is_summary(record) or (
            _is_human_reply(record) and not dm.refuse_machine_record(_text_of(record))
        ):
            window.reset(record.get("uuid"))
            return True
    elif kind == "assistant":
        text = _text_of(record)
        if text.strip():  # a tool_use-only or thinking-only record is skipped
            window.last_text, window.unseen = text, False
    else:
        return False
    window.take(record, rows)
    return False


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


def _relay_gate(
    row: Row,
    words: str,
    *,
    shown: Path,
    uuid: str,
    session: str,
    ledger: Fold,
    line_damage: str | None,
) -> None:
    """Rules R2 to R8 for a record that names no code and is not the only open entry's.

    Returns when ``words`` may close ``row``; else raises exit 2 ``ambiguous`` with the specific
    ``detail`` and the refusal keys (``candidates``, ``window_start_uuid``, ``owner_record``,
    ``dropped``). Exit 3 when a relayed id is in no ledger row and damage could hide its asked line.
    """
    by_id = {
        r.ask_id: r for r in ledger.rows
    }  # all rows: a closed or code-less ask is a competitor
    window = _relays_before(shown, uuid, session, by_id)
    if window.unresolved and line_damage:
        raise _Stop(3, line_damage)
    named = {**_ask_of(row), "open": row.status == "open"}
    candidates = [
        {**_ask_of(by_id[c["ask_id"]]), "relay_uuid": c["relay_uuid"]}
        for c in window.candidates
    ]
    decision = dm.relay_target(
        words, named, candidates, shown_verbatim=window.question_shown(row)
    )
    if decision.accepted:
        return
    detail = decision.detail
    if window.outcome == "window_overflow" and detail != dm.NOT_OPEN:
        detail = "window_overflow"  # the reader never truncates: it refuses
    raise _Stop(
        2,
        "ambiguous",
        detail,
        {
            "candidates": list(decision.candidates),
            "window_start_uuid": window.window_start_uuid,
            "owner_record": uuid,
            "dropped": window.dropped,
        },
    )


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
    # A sidechain record and a session-continuation summary are never the owner's words, on every
    # path below (issue 1628). The summary's text is in no machine-prefix tuple, so it is named here.
    if record.get("isSidechain") is True:
        raise _Stop(2, "not_owner_record", "sidechain_record")
    if _is_summary(record):
        raise _Stop(2, "not_owner_record", "summary_record")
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
        # No code in the record (7.5). A correction names its entry by the event id it corrects,
        # and a retry of a recorded line is a no-op; neither needs the entry to be open. Otherwise
        # the record closes the named ask only when it is the one open entry of the whole fold
        # (R1), or when the coordinator's relay window names it and the owner's words fit its
        # ledger row while no other relayed ask fits (R2 to R8). Every other case is exit 2
        # ``ambiguous`` with a specific ``detail`` and a candidate list, and writes nothing: the
        # coordinator then reports it to the owner and suggests a clearer reply.
        if mode != "correct" and not again:
            only = [r.ask_id for r in ledger.outstanding]
            if only == [row.ask_id]:
                if line_damage:  # damage could hide a second open entry
                    raise _Stop(3, line_damage)
            else:
                _relay_gate(
                    row,
                    text,
                    shown=shown,
                    uuid=uuid,
                    session=str(record.get("sessionId")),
                    ledger=ledger,
                    line_damage=line_damage,
                )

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
    the reason is one of machine_record, not_owner_record (a summary or sidechain record),
    unbound_code, ambiguous_code, ambiguous, pointer_mismatch, hash_mismatch, context_request,
    relay_deferred, dashboard_not_released, unsupported_channel, event_conflict, oversized,
    unmatched, not_coordinator_transcript, not_coordinator_checkout or record_not_found. An
    ``ambiguous`` refusal (a record with no code that is not the one open entry's, and that the
    coordinator's relays do not tie to this ask) also carries a ``detail`` (not_open,
    no_relay_evidence, several_fit, target_not_fit, affirmation_unseen, no_fit or window_overflow),
    ``candidates`` (per relayed ask: ask_id, code, question, fits, relay_uuid), ``window_start_uuid``,
    ``owner_record`` and ``dropped``. Exit 3: failed (lock_timeout, damaged_source, newer_version,
    missing_source, coordinator_checkout_missing, coordinator_checkout_ambiguous,
    origin_unreadable, worktree_list_failed, io_error, exception).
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
            **(
                stop.extra or {}
            ),  # the refusal keys of an ``ambiguous`` answer (issue 1628)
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
