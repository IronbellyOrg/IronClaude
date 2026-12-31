"""The locked, write-ahead approval record helper (plan Task 3).

Two kinds of row live in an approvals directory of their own, never inside the
watcher's state directory and never touching ``dispatch.json``:

* An **adoption row** is keyed (issue, stage, round). It is created before any plan
  exists, so it needs no plan hash. It is the per-issue reservation that stops a
  second start: state ``reserved``, then ``started`` (with the Dispatch id) or
  ``uncertain`` when ``worker-start`` did not report ready, and ``settled`` once the
  worker's run is over (a ``settled`` row keeps its Dispatch id). An ``uncertain`` row
  is resolved by a person or by reading ``worker-list``, never by starting again.
* An **approval row** is keyed (issue, stage, plan hash) and hangs under the
  adoption row. States: ``recorded``, ``instructed``, ``acked``, ``revoked``.

Every mutation holds ``FileStore(<dir>).lock()``: an exclusive non-blocking
``flock`` on ``<dir>/lock``, so a second concurrent caller gets ``lock-held`` at
once and the verbs say "retry", never "lost". ``record.py`` of the watcher is not
edited; only its ``FileStore.lock`` is used. Rows are written with
``write_prepared_bytes`` followed by a directory sync, as ``FileStore.save`` does.
Nothing here keeps or prints GitHub text: every stored value matches a fixed pattern,
except the ``round_approval`` words and source of an adoption row above the round
limit, which are free text given by the caller.
"""

from __future__ import annotations

import json
import os
import re
import stat
from datetime import date as _date
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.engine.atomic import fsync_dir
from superclaude.cli.issue_watch.record import FileStore, LockError, LockHeld
from superclaude.cli.swarm.atomic import write_prepared_bytes

from . import start_mark
from .approval_line import record_id

LOCK_FILE = "lock"
_ADOPTION_NAME = re.compile(r"adoption-([1-9][0-9]*)-.+\.json")

STAGE_PATTERN = re.compile(r"[a-z][a-z0-9-]{0,31}")
HASH_PATTERN = re.compile(r"[0-9a-f]{64}")
ID_PATTERN = re.compile(r"[0-9A-Za-z_:.=-]{1,80}")
TIME_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
CHANNELS = ("label", "comment", "reply")
ADOPTION_STATES = ("reserved", "started", "uncertain", "settled")
# The most rounds of one (issue, stage) that a default ``adopt_create`` opens; the next one
# is refused as ``round-limit`` and a person decides (an explicit ``round`` still opens it,
# but only with the person's quoted words, their date and their source, which the new row
# stores under ``round_approval``).
MAX_ROUNDS = 3
APPROVAL_STATES = ("recorded", "instructed", "acked", "revoked")
_FORWARD = {"recorded": "instructed", "instructed": "acked"}


class ApprovalError(Exception):
    """A closed refusal; ``reason`` never holds file or GitHub text."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason
        self.next_round: int | None = None  # only ``round-limit`` sets it


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _need(pattern: re.Pattern[str], value: str, reason: str) -> str:
    if not isinstance(value, str) or not pattern.fullmatch(value):
        raise ApprovalError(reason)
    return value


def _issue(issue: int) -> int:
    if isinstance(issue, bool) or not isinstance(issue, int) or issue < 1:
        raise ApprovalError("bad-issue")
    return issue


def init_dir(directory: str | Path) -> None:
    """Create the approvals directory (0700) and its ``lock`` file (0600).

    ``FileStore.lock()`` opens an existing file with no create flag and raises
    ``lock_missing`` otherwise, so ``init`` is the only creator. Safe to repeat.
    """
    path = Path(directory)
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ApprovalError("bad-dir")
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = path / LOCK_FILE
    if lock.is_symlink():
        raise ApprovalError("bad-dir")
    fd = os.open(lock, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600)
    os.close(fd)
    os.chmod(path, 0o700)
    os.chmod(lock, 0o600)
    fsync_dir(path)


def _locked(directory: Path):
    """The lock context, with the closed refusals mapped."""
    if directory.is_symlink() or not directory.is_dir():
        raise ApprovalError("not-initialized")
    return FileStore(directory).lock()


class FileGuard:
    def __init__(self, directory: Path) -> None:
        self._cm = _locked(directory)

    def __enter__(self) -> None:
        try:
            self._cm.__enter__()
        except LockHeld:
            raise ApprovalError("lock-held") from None
        except LockError as exc:
            raise ApprovalError(
                "not-initialized" if exc.reason == "lock_missing" else "lock-invalid"
            ) from None

    def __exit__(self, *exc_info: Any) -> bool | None:
        return self._cm.__exit__(*exc_info)


def _adoption_path(directory: Path, issue: int, stage: str) -> Path:
    return (
        directory
        / f"adoption-{_issue(issue)}-{_need(STAGE_PATTERN, stage, 'bad-stage')}.json"
    )


def _round_path(directory: Path, issue: int, stage: str, n: int) -> Path:
    """The file of round ``n``: the legacy name for round 1, ``.r<n>.json`` after it."""
    base = _adoption_path(directory, issue, stage)
    return base if n == 1 else base.with_name(f"{base.stem}.r{n}.json")


def _approval_path(directory: Path, issue: int, stage: str, plan_hash: str) -> Path:
    name = f"approval-{_issue(issue)}-{_need(STAGE_PATTERN, stage, 'bad-stage')}-{_need(HASH_PATTERN, plan_hash, 'bad-hash')}.json"
    return directory / name


_ADOPTION_KEYS = frozenset(
    {"kind", "issue", "stage", "state", "dispatch_id", "created_at", "updated_at"}
)
_APPROVAL_KEYS = frozenset(
    {
        "kind",
        "record_id",
        "issue",
        "stage",
        "plan_hash",
        "state",
        "evidence",
        "created_at",
        "updated_at",
    }
)
_EVIDENCE_KEYS = frozenset({"channel", "id", "actor", "time"})
_ROUND_APPROVAL_KEYS = frozenset({"words", "date", "source"})


def _round_approval(words: object, date: object, source: object) -> dict[str, str]:
    """The record of a person's yes to a round above ``MAX_ROUNDS``, ends stripped.

    ``approval-missing`` when one of the three is not a string or is blank;
    ``bad-approval`` when the date is not a real calendar date written ``YYYY-MM-DD``, is
    a day that has not begun anywhere yet, or the words or the source hold no visible
    character. It is a record of what the caller says: nothing here can check that the
    words are real, so no length is asked of them.
    """
    given = {"words": words, "date": date, "source": source}
    if any(not isinstance(v, str) or not v.strip() for v in given.values()):
        raise ApprovalError("approval-missing")
    clean = {key: str(value).strip() for key, value in given.items()}
    if not _real_past_date(clean["date"]) or not all(
        any(c.isprintable() and not c.isspace() for c in clean[key])
        for key in ("words", "source")
    ):
        raise ApprovalError("bad-approval")
    return clean


def _real_past_date(text: str) -> bool:
    """A calendar date ``YYYY-MM-DD`` that is today or earlier somewhere on Earth."""
    if not _DATE.fullmatch(text):  # fromisoformat alone also takes 20261226 on 3.11+
        return False
    try:
        day = _date.fromisoformat(text)
    except ValueError:
        return False
    # The person's own date can be ahead of UTC, by at most 14 hours.
    return day <= (datetime.now(timezone.utc) + timedelta(hours=14)).date()


def _valid_round_approval(value: object) -> bool:
    if not isinstance(value, dict) or set(value) != _ROUND_APPROVAL_KEYS:
        return False
    try:
        _round_approval(**value)
    except ApprovalError:
        return False
    return True


def _matches(pattern: re.Pattern[str], value: object) -> bool:
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _valid_evidence(entries: object) -> bool:
    if not isinstance(entries, list) or not entries:
        return False
    seen: set[tuple[str, str]] = set()
    for e in entries:
        if not isinstance(e, dict) or set(e) != _EVIDENCE_KEYS:
            return False
        if e["channel"] not in CHANNELS or not _matches(ID_PATTERN, e["id"]):
            return False
        if not _matches(ID_PATTERN, e["actor"]) or not _matches(
            TIME_PATTERN, e["time"]
        ):
            return False
        if (e["channel"], e["id"]) in seen:
            return False
        seen.add((e["channel"], e["id"]))
    return True


def _row_is_valid(
    row: object,
    kind: str,
    issue: int,
    stage: str,
    plan_hash: str | None,
    *,
    round: int | None = None,
) -> bool:
    """Structural check: exact keys, fixed patterns, and the row names its own file's key.

    ``round`` is the round of an adoption row's file: ``None`` (or 1) for the legacy
    round-1 file, whose keys are exactly ``_ADOPTION_KEYS`` (a ``round`` key there is
    not valid), and N of 2 or more for a ``.rN`` file, which also holds an int ``round``
    equal to N. It has no meaning for an approval row and is ignored there. A file of
    a round above ``MAX_ROUNDS`` may also hold ``round_approval`` (the three checked
    values); rows written before that key existed have none and stay valid.
    """
    if not isinstance(row, dict):
        return False
    keys = _ADOPTION_KEYS if kind == "adoption" else _APPROVAL_KEYS
    later_round = kind == "adoption" and round is not None and round > 1
    if later_round:
        keys = _ADOPTION_KEYS | {"round"}
        if round > MAX_ROUNDS and "round_approval" in row:
            if not _valid_round_approval(row["round_approval"]):
                return False
            keys = keys | {"round_approval"}
    if set(row) != keys or row["kind"] != kind:
        return False
    if later_round and (type(row["round"]) is not int or row["round"] != round):
        return False
    if row["issue"] != issue or type(row["issue"]) is not int or row["stage"] != stage:
        return False
    if not _matches(TIME_PATTERN, row["created_at"]) or not _matches(
        TIME_PATTERN, row["updated_at"]
    ):
        return False
    if kind == "adoption":
        state, dispatch = row["state"], row["dispatch_id"]
        if state not in ADOPTION_STATES:
            return False
        if dispatch is not None and not _matches(ID_PATTERN, dispatch):
            return False
        return (state in ("started", "settled")) == (
            dispatch is not None
        ) or state == "uncertain"
    return (
        row["state"] in APPROVAL_STATES
        and plan_hash is not None
        and row["plan_hash"] == plan_hash
        and row["record_id"] == record_id(issue, plan_hash)
        and _valid_evidence(row["evidence"])
    )


def _read_row(
    path: Path,
    kind: str,
    issue: int,
    stage: str,
    plan_hash: str | None = None,
    *,
    round: int | None = None,
) -> dict[str, Any] | None:
    """Read one row; a row that is not exactly the expected shape is ``row-invalid``.

    ``round`` is the round of the adoption file being read (see ``_row_is_valid``).
    """
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(st.st_mode):
        raise ApprovalError("row-invalid")
    try:
        row = json.loads(path.read_bytes())
    except (OSError, ValueError):
        raise ApprovalError("row-invalid") from None
    if not _row_is_valid(row, kind, issue, stage, plan_hash, round=round):
        raise ApprovalError("row-invalid")
    return row


def _write_row(path: Path, row: dict[str, Any]) -> None:
    text = json.dumps(row, sort_keys=True, indent=2, ensure_ascii=True)
    write_prepared_bytes(path, text.encode() + b"\n")
    os.chmod(path, 0o600)
    fsync_dir(path.parent)


# --- adoption rows ------------------------------------------------------------


def _refused_by(row: dict[str, Any]) -> ApprovalError:
    """The refusal for a second reservation of a round that already has this row."""
    return ApprovalError(
        "already-started"
        if row["state"] in ("started", "settled")
        else "uncertain-launch"
    )


def _claim_start_mark(directory: Path, repo: str, issue: int, stamp: str) -> None:
    """Refuse unless the issue's start mark is this folder's coordinator mark (issue 985).

    Called under the folder lock, after every other refusal and before the row is
    written. With no mark, this folder's coordinator mark is created.
    """
    folder = os.path.realpath(directory)
    try:
        mark = start_mark.read(repo, issue)
        if mark is None:
            made = start_mark.coordinator_mark(repo, issue, folder, stamp)
            if start_mark.create(made):
                return
            mark = start_mark.read(repo, issue)  # another side won the create
    except start_mark.MarkInvalid as exc:
        raise ApprovalError(exc.reason) from None
    if mark is None:
        raise ApprovalError("start-mark-invalid")
    if mark["owner"] == "hand":
        raise ApprovalError("hand-started")
    if mark["approvals_dir"] != folder:
        raise ApprovalError("start-mark-mismatch")


def register_start_marks(directory: str | Path, repo: str) -> dict[str, Any]:
    """Give every issue with an adoption row its coordinator mark, under the folder lock.

    Rows made before the start marks existed have none. Existing marks are kept.
    """
    d = Path(directory)
    with FileGuard(d):
        found = (_ADOPTION_NAME.fullmatch(name) for name in os.listdir(d))
        issues = sorted({int(m.group(1)) for m in found if m})
        try:
            marked, kept = start_mark.register(repo, str(d), issues)
        except start_mark.MarkInvalid as exc:
            raise ApprovalError(exc.reason) from None
    return {"status": "registered", "marked": marked, "kept": kept}


def has_unsettled_row(directory: str | Path, issue: int) -> bool:
    """True when any adoption row of ``issue`` in the folder is not ``settled``.

    Under the folder lock. A folder or a row that cannot be read is refused, never
    taken as "no row".
    """
    d = Path(directory)
    _issue(issue)
    with FileGuard(d):
        try:
            for name in os.listdir(d):
                found = _ADOPTION_NAME.fullmatch(name)
                if not found or int(found.group(1)) != issue:
                    continue
                row = json.loads((d / name).read_bytes())
                if not isinstance(row, dict) or row.get("state") != "settled":
                    return True
        except (OSError, ValueError, RecursionError):
            raise ApprovalError("row-invalid") from None
    return False


def adopt_create(
    directory: str | Path,
    issue: int,
    stage: str,
    now: str | None = None,
    *,
    repo: str,
    round: int | None = None,
    approval_words: str | None = None,
    approval_date: str | None = None,
    approval_source: str | None = None,
) -> dict[str, Any]:
    """Reserve a round of (issue, stage). Only the caller that gets ``created`` may start a worker.

    The reservation is per issue, stage and round. A default call (no ``round``) creates
    round 1 when there is no row, and the next round when the latest round is ``settled``;
    a latest round that is not ``settled`` refuses as before: ``reserved`` or ``uncertain``
    with ``uncertain-launch`` (a start may or may not have happened; never start again),
    ``started`` with ``already-started``. An explicit ``round`` N must be an int
    (``bad-round`` otherwise): a round that exists is refused by its state (``settled`` and
    ``started`` give ``already-started``, ``reserved`` and ``uncertain`` give
    ``uncertain-launch``); N below 1 or above latest + 1 is ``bad-round`` (with no row at
    all, anything but 1); otherwise a latest round that is not ``settled`` is
    ``round-unsettled``; otherwise round N is created. ``bad-round`` and
    ``round-unsettled`` are refusal words of this module only. The result carries the
    round under ``round``.

    A default call opens at most ``MAX_ROUNDS`` rounds of one issue and stage: when the
    latest round is ``settled`` and is already round ``MAX_ROUNDS`` or more, it refuses
    ``round-limit`` and writes nothing, so a person decides. The count is the number of
    adoption rows only, never a file time or a claim file. The explicit ``round``
    (latest + 1) is not refused by the limit: the coordinator passes it only after a
    person said yes to that one round (WORKER-CONTRACT H6). A round above ``MAX_ROUNDS``
    is created only with ``approval_words``, ``approval_date`` (``YYYY-MM-DD``) and
    ``approval_source``: the person's quoted words, their date and their source. After
    every refusal above, a missing or blank one refuses ``approval-missing`` and a
    malformed one ``bad-approval``, and nothing is written; otherwise the new row stores
    the three, ends stripped, under ``round_approval``. They are a record of what the
    caller says, never proof. For a round of ``MAX_ROUNDS`` or lower the three are
    ignored and not stored.

    ``repo`` (``owner/name``) names the issue's start mark (issue 985). After every
    refusal above, a mark of a hand launch refuses ``hand-started``, a mark of another
    approvals folder ``start-mark-mismatch``, an unreadable one ``start-mark-invalid``
    (a malformed ``repo``: ``bad-repo``), and nothing is written. With no mark, this
    folder's coordinator mark is created before the row.
    """
    d = Path(directory)
    _adoption_path(d, issue, stage)  # issue and stage are checked before anything else
    if round is not None and type(round) is not int:
        raise ApprovalError("bad-round")
    with FileGuard(d):
        rows = _rounds(d, issue, stage)
        latest = max(rows) if rows else 0
        if round is None:
            if rows and rows[latest]["state"] != "settled":
                raise _refused_by(rows[latest])
            if latest >= MAX_ROUNDS:
                limit = ApprovalError("round-limit")
                limit.next_round = (
                    latest + 1
                )  # what a person types as the explicit round
                raise limit
            n = latest + 1
        elif round in rows:
            raise _refused_by(rows[round])
        elif round < 1 or round > latest + 1:
            raise ApprovalError("bad-round")
        elif rows and rows[latest]["state"] != "settled":
            raise ApprovalError("round-unsettled")
        else:
            n = round
        approval = (
            _round_approval(approval_words, approval_date, approval_source)
            if n > MAX_ROUNDS
            else None
        )
        stamp = _need(TIME_PATTERN, now or utc_now(), "bad-time")
        row: dict[str, Any] = {
            "kind": "adoption",
            "issue": issue,
            "stage": stage,
            "state": "reserved",
            "dispatch_id": None,
            "created_at": stamp,
            "updated_at": stamp,
        }
        if n > 1:
            row["round"] = n
        if approval is not None:
            row["round_approval"] = approval
        _claim_start_mark(d, repo, issue, stamp)
        _write_row(_round_path(d, issue, stage, n), row)
        return {"result": "created", "row": row, "round": n}


def adopt_mark(
    directory: str | Path,
    issue: int,
    stage: str,
    state: str,
    dispatch_id: str | None = None,
    now: str | None = None,
    *,
    round: int | None = None,
) -> dict[str, Any]:
    """Move a row: ``reserved`` to ``started`` (needs a Dispatch id) or ``uncertain``;
    ``uncertain`` to ``started``; ``started`` to ``settled`` (the same Dispatch id).

    The row marked is the latest round's unless ``round`` names one. The result carries
    the round it names under ``round``. A settle of a row already ``settled`` with the
    same id is ``already`` and writes nothing. Checks run in this order: the state value
    (``bad-move``), the Dispatch id shape for ``started`` and ``settled``
    (``bad-dispatch-id``, before any row is read), an explicit ``round`` that is not an
    int of 1 or more (``bad-round``), no row at all (``no-row``), an explicit round above
    the latest (``bad-round``), then the row's own rules (``bad-move``, ``bad-dispatch-id``).
    """
    d = Path(directory)
    _adoption_path(d, issue, stage)  # issue and stage are checked before anything else
    if state not in ("started", "uncertain", "settled"):
        raise ApprovalError("bad-move")
    if state in ("started", "settled"):
        _need(ID_PATTERN, dispatch_id or "", "bad-dispatch-id")
    if round is not None and (type(round) is not int or round < 1):
        raise ApprovalError("bad-round")
    with FileGuard(d):
        rows = _rounds(d, issue, stage)
        if not rows:
            raise ApprovalError("no-row")
        latest = max(rows)
        if round is not None and round > latest:
            raise ApprovalError("bad-round")
        n = latest if round is None else round
        row = rows[n]
        path = _round_path(d, issue, stage, n)
        if state == "settled":
            if row["state"] not in ("started", "settled"):
                raise ApprovalError("bad-move")
            if row["dispatch_id"] != dispatch_id:
                raise ApprovalError("bad-dispatch-id")
            if row["state"] == "settled":
                return {"result": "already", "row": row, "round": n}
        elif (row["state"], state) not in (
            ("reserved", "started"),
            ("reserved", "uncertain"),
            ("uncertain", "started"),
        ):
            raise ApprovalError("bad-move")
        row["state"] = state
        if state == "started":
            row["dispatch_id"] = dispatch_id
        row["updated_at"] = _need(TIME_PATTERN, now or utc_now(), "bad-time")
        _write_row(path, row)
        return {"result": "marked", "row": row, "round": n}


def _rounds(directory: Path, issue: int, stage: str) -> dict[int, dict[str, Any]]:
    """Every adoption row of (issue, stage), by round: ``{1: row, 2: row, ...}``; ``{}`` when none.

    Round 1 is the legacy file ``adoption-<issue>-<stage>.json``; round N of 2 or more is
    ``adoption-<issue>-<stage>.r<N>.json``. One ``os.scandir`` of the folder finds the
    round files (names ending ``.tmp``, ``.r1``, ``.r02`` and ``.bak`` variants do not
    match and are ignored). The history must be round 1 plus exactly the rounds 2 to the
    highest, checked by count and minimum, so a number of any size works and a range is
    never built. Anything else is ``row-invalid``: a gap, an orphan (a ``.rN`` file with
    no ``.r<N-1>`` or no round-1 file), a symlink, a directory or a malformed file in a
    round file's place, a file that vanishes between the scan and its read, an ``OSError``
    from the scan. A missing folder is no row, as before. Read-only: call it under the
    lock or from a reader.
    """
    round_1 = _adoption_path(directory, issue, stage)  # also checks issue and stage
    pattern = re.compile(
        rf"adoption-{issue}-{re.escape(stage)}\.r((?:[2-9]|[1-9][0-9]+))\.json"
    )
    try:
        with os.scandir(directory) as entries:
            found = {
                int(m.group(1)): e.name
                for e in entries
                if (m := pattern.fullmatch(e.name))
            }
    except FileNotFoundError:
        found = {}
    except OSError:
        raise ApprovalError("row-invalid") from None
    later = sorted(found)
    if later and (later[0] != 2 or len(later) != later[-1] - 1):
        raise ApprovalError("row-invalid")

    def read(path: Path, **kwargs: Any) -> dict[str, Any] | None:
        try:
            return _read_row(path, "adoption", issue, stage, **kwargs)
        except ApprovalError:
            raise
        except OSError:
            # an lstat that is not "no such file" (permission, not a directory)
            raise ApprovalError("row-invalid") from None

    first = read(round_1)
    if first is None:
        if later:  # a .rN file with no round-1 file
            raise ApprovalError("row-invalid")
        return {}
    rows = {1: first}
    for n in later:
        row = read(directory / found[n], round=n)
        if row is None:  # the file vanished between the scan and the read
            raise ApprovalError("row-invalid")
        rows[n] = row
    return rows


def adopt_show(directory: str | Path, issue: int, stage: str) -> dict[str, Any]:
    """The row of the latest round of (issue, stage)."""
    rows = _rounds(Path(directory), issue, stage)
    if not rows:
        raise ApprovalError("no-row")
    return rows[max(rows)]


# --- approval rows ------------------------------------------------------------


def record_create(
    directory: str | Path,
    issue: int,
    stage: str,
    plan_hash: str,
    channel: str,
    evidence_id: str,
    actor: str,
    now: str | None = None,
) -> dict[str, Any]:
    """Create the row for (issue, stage, plan hash), or append evidence to the existing one.

    A second approval for the same key, from any channel, appends evidence and
    returns the existing row, so a label plus a comment never produce two rows.
    A re-approval of the same plan after ``revoked`` reopens the same row.
    """
    d = Path(directory)
    path = _approval_path(d, issue, stage, plan_hash)
    if channel not in CHANNELS:
        raise ApprovalError("bad-channel")
    _need(ID_PATTERN, evidence_id, "bad-evidence-id")
    _need(ID_PATTERN, actor, "bad-actor")
    stamp = _need(TIME_PATTERN, now or utc_now(), "bad-time")
    with FileGuard(d):
        if _read_row(_adoption_path(d, issue, stage), "adoption", issue, stage) is None:
            raise ApprovalError("no-adoption")
        evidence = {
            "channel": channel,
            "id": evidence_id,
            "actor": actor,
            "time": stamp,
        }
        row = _read_row(path, "approval", issue, stage, plan_hash)
        if row is None:
            row = {
                "kind": "approval",
                "record_id": record_id(issue, plan_hash),
                "issue": issue,
                "stage": stage,
                "plan_hash": plan_hash,
                "state": "recorded",
                "evidence": [evidence],
                "created_at": stamp,
                "updated_at": stamp,
            }
            _write_row(path, row)
            return {"result": "created", "row": row}
        # The same GitHub event or comment is one piece of evidence, whatever time a
        # retry records it at: a replay changes nothing, and so cannot undo a revoke.
        if any(
            (e["channel"], e["id"]) == (channel, evidence_id) for e in row["evidence"]
        ):
            return {"result": "exists", "row": row}
        row["evidence"].append(evidence)
        if row["state"] == "revoked":
            row["state"] = "recorded"  # only genuinely new approval evidence reopens
        row["updated_at"] = stamp
        _write_row(path, row)
        return {"result": "exists", "row": row}


def record_show(
    directory: str | Path, issue: int, stage: str, plan_hash: str
) -> dict[str, Any]:
    row = _read_row(
        _approval_path(Path(directory), issue, stage, plan_hash),
        "approval",
        issue,
        stage,
        plan_hash,
    )
    if row is None:
        raise ApprovalError("no-row")
    return row


# --- publish-ok rows (issue 1147) ---------------------------------------------
#
# The owner's chat order to publish a plan package whose review failed. One row per
# issue under the launch-level store (`<store>/publish-ok/issue-<N>.json`), bound to
# the head the refused worker reported and to the package ids it refused. The plan
# gate reads it with the standard library only; a bound worker may not write it (the
# launch-level guard denies the verb).

PUBLISH_DIR = "publish-ok"
PUBLISH_CHANNELS = ("chat",)
PUBLISH_STATES = ("recorded", "revoked")
_HEAD = re.compile(r"[0-9a-f]{40}")
_PACKAGE = re.compile(r"TASK-WF-[a-z][A-Za-z0-9]{0,15}-[0-9]{8}-[0-9]{6}(?:-[2-9])?")
_REPOSITORY = re.compile(
    r"(?!\.\.?/)[A-Za-z0-9_.-]{1,100}/(?!\.\.?(?![A-Za-z0-9_.-]))[A-Za-z0-9_.-]{1,100}"
)
_PUBLISH_KEYS = frozenset(
    {
        "kind",
        "issue",
        "repository",
        "head",
        "packages",
        "evidence",
        "state",
        "created_at",
        "updated_at",
    }
)


def publish_ok_dir(store: str | Path) -> Path:
    return Path(store) / PUBLISH_DIR


def publish_ok_path(store: str | Path, issue: int) -> Path:
    return publish_ok_dir(store) / f"issue-{_issue(issue)}.json"


def _valid_publish_row(row: object, issue: int) -> bool:
    if not isinstance(row, dict) or set(row) != _PUBLISH_KEYS:
        return False
    if row["kind"] != "publish_ok" or type(row["issue"]) is not int:
        return False
    if row["issue"] != issue or row["state"] not in PUBLISH_STATES:
        return False
    if not _matches(_REPOSITORY, row["repository"]):
        return False
    if not _matches(_HEAD, row["head"]):
        return False
    pkgs = row["packages"]
    if (
        not isinstance(pkgs, list)
        or not pkgs
        or any(not _matches(_PACKAGE, p) for p in pkgs)
        or pkgs != sorted(set(pkgs))
    ):
        return False
    ev = row["evidence"]
    if (
        not isinstance(ev, dict)
        or set(ev) != _EVIDENCE_KEYS
        or ev["channel"] not in PUBLISH_CHANNELS
        or not _matches(ID_PATTERN, ev["id"])
        or not _matches(ID_PATTERN, ev["actor"])
        or not _matches(TIME_PATTERN, ev["time"])
    ):
        return False
    return _matches(TIME_PATTERN, row["created_at"]) and _matches(
        TIME_PATTERN, row["updated_at"]
    )


def publish_ok_read(store: str | Path, issue: int) -> dict[str, Any] | None:
    """The row of ``issue``, ``None`` when there is none; a malformed row is ``row-invalid``."""
    path = publish_ok_path(store, issue)
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(st.st_mode):
        raise ApprovalError("row-invalid")
    try:
        row = json.loads(path.read_bytes())
    except (OSError, ValueError):
        raise ApprovalError("row-invalid") from None
    if not _valid_publish_row(row, issue):
        raise ApprovalError("row-invalid")
    return row


def publish_ok_record(
    store: str | Path,
    issue: int,
    head: str,
    packages: list[str],
    evidence_id: str,
    actor: str,
    repository: str,
    now: str | None = None,
) -> dict[str, Any]:
    """Write (or replace) the row of ``issue``: the owner's order for this head and these packages.

    ``repository`` is the canonical ``owner/repo`` the checkout pushes to, as
    ``git remote get-url --push --all origin`` names it. The store is global to the machine,
    so the gate honours the row only in the repository it names.
    """
    _need(_HEAD, head, "bad-head")
    if not isinstance(packages, (list, tuple)) or not packages:
        raise ApprovalError("bad-package")
    for p in packages:
        _need(_PACKAGE, p, "bad-package")
    _need(ID_PATTERN, evidence_id, "bad-evidence-id")
    _need(ID_PATTERN, actor, "bad-actor")
    _need(_REPOSITORY, repository, "bad-repo")
    stamp = _need(TIME_PATTERN, now or utc_now(), "bad-time")
    if Path(store).is_symlink():
        raise ApprovalError("bad-dir")
    d = publish_ok_dir(store)
    init_dir(d)
    path = publish_ok_path(store, issue)
    with FileGuard(d):
        row = {
            "kind": "publish_ok",
            "issue": issue,
            "repository": repository,
            "head": head,
            "packages": sorted(set(packages)),
            "evidence": {
                "channel": "chat",
                "id": evidence_id,
                "actor": actor,
                "time": stamp,
            },
            "state": "recorded",
            "created_at": stamp,
            "updated_at": stamp,
        }
        _write_row(path, row)
        return {"result": "recorded", "row": row}


def publish_ok_revoke(
    store: str | Path, issue: int, now: str | None = None
) -> dict[str, Any]:
    """End the row of ``issue`` (state ``revoked``); a row already revoked is ``bad-move``."""
    _issue(issue)
    stamp = _need(TIME_PATTERN, now or utc_now(), "bad-time")
    d = publish_ok_dir(store)
    with FileGuard(d):
        row = publish_ok_read(store, issue)
        if row is None:
            raise ApprovalError("no-row")
        if row["state"] == "revoked":
            raise ApprovalError("bad-move")
        row["state"] = "revoked"
        row["updated_at"] = stamp
        _write_row(publish_ok_path(store, issue), row)
        return {"result": "revoked", "row": row}


def record_mark(
    directory: str | Path,
    issue: int,
    stage: str,
    plan_hash: str,
    state: str,
    now: str | None = None,
) -> dict[str, Any]:
    """Only ``recorded`` to ``instructed`` to ``acked``, and ``revoked`` from any of them."""
    d = Path(directory)
    path = _approval_path(d, issue, stage, plan_hash)
    if state not in APPROVAL_STATES[1:]:
        raise ApprovalError("bad-move")
    stamp = _need(TIME_PATTERN, now or utc_now(), "bad-time")
    with FileGuard(d):
        row = _read_row(path, "approval", issue, stage, plan_hash)
        if row is None:
            raise ApprovalError("no-row")
        current = row["state"]
        allowed = (state == "revoked" and current != "revoked") or _FORWARD.get(
            current
        ) == state
        if not allowed:
            raise ApprovalError("bad-move")
        row["state"] = state
        row["updated_at"] = stamp
        _write_row(path, row)
        return {"result": "marked", "row": row}
