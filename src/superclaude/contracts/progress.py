"""Pure producer of the progress contract (issue 1099).

Pure functions that turn text into counts and states: no I/O, no process, no git.
Layer 2 of the design: the sweep reads files and passes their text in, the observer
only consumes the document. This module imports only the standard library at module
level (the one strict validator imports ``jsonschema`` inside its body) and nothing
from ``superclaude.cli``, from any skill script or from the observer.

The ledger grammar is the one written in
``src/superclaude/skills/sc-implement-protocol/refs/ledger.md``; the nine patterns
below are re-implemented from it and a test pins each one to that file.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

# The only place the integer is defined. Named so that it does not clash with the
# ``SCHEMA_VERSION`` that other modules assign.
PROGRESS_SCHEMA_VERSION = 1
LEDGER_BOUND_BYTES = 2 * 1024 * 1024  # per input; over it the package is unknown
STAGE_FILE_BOUND_BYTES = 256
TASK_STEPS_MAX = 40  # issue 1173: named plan steps published per package
TASK_STEP_NAME_MAX = 80
SWEEP_FILE_BUDGET_BYTES = (
    1835008  # 1.75 MiB, the design budget below the observer's 2 MiB cap
)

# --------------------------------------------------------------------------- ledger grammar

# The nine pattern lines of ``refs/ledger.md`` (header, start, verdict, Ruling, retry, halt,
# PLAN pin, FINAL, archive marker), copied byte for byte. A test reads that file and compares.
LEDGER_PATTERN_TEXTS: tuple[str, ...] = (
    r"^# implement ledger — source: .+ — created: [0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$",
    r"^T([0-9A-Za-z.-]+): start sha=([0-9a-f]{40}|nogit)$",
    r"^T([0-9A-Za-z.-]+): (complete|blocked) verdict=(compliant|missing|extra|misunderstood|cannot-verify) ac=([^ ]+) evidence=(.+) extras=lint:(pass|fail|skip),typecheck:(pass|fail|skip),test:(pass|fail|skip|unrelated-red) files=(.+)$",
    r"^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$",
    r"^T([0-9A-Za-z.-]+): retry n=([345]) (?:step=open checkpoint=([0-9a-f]{40}) tier=([A-Za-z0-9_]+)|step=revert brief=(\S+) supersedes=(T[0-9A-Za-z.-]+_brief-[34]\.md|none)|step=review)$",
    r"^T([0-9A-Za-z.-]+): halt review=([2-5]) reason=([a-z][a-z-]*)$",
    r"^PLAN: sha256=[0-9a-f]{64} source_sha256=[0-9a-f]{64}$",
    r"^FINAL: (pass|issues) evidence=.+ state=[0-9a-f]{64}$",
    r"^ARCHIVE: (start|failed|Ruling:) .+$",
)
(
    _HEADER,
    _START,
    _VERDICT,
    _RULING,
    _RETRY,
    _HALT,
    _PLAN_PIN,
    _FINAL,
    _ARCHIVE,
) = (re.compile(p) for p in LEDGER_PATTERN_TEXTS)

_PIN_HASHES = re.compile(r"^PLAN: sha256=([0-9a-f]{64}) source_sha256=([0-9a-f]{64})$")
_FINAL_STATUS = re.compile(r"^FINAL: (pass|issues) ")


@dataclass(frozen=True)
class TaskCounts:
    total: int
    complete: int
    open: int
    blocked: int
    ruled: int
    retrying: int
    unstarted: int


@dataclass(frozen=True)
class LedgerFacts:
    """What one ledger text says. ``state`` is ``ok`` or ``unknown`` (then ``reason`` is set)."""

    state: str
    reason: str | None
    bad_line: int | None
    counts: TaskCounts | None
    task_ids: tuple[str, ...] = ()
    done_ids: tuple[str, ...] = ()
    started: bool = False  # at least one ``T<id>: start`` line
    pin: tuple[str, str] | None = None  # the latest PLAN pin: (plan sha, source sha)
    final_pass: bool = (
        False  # a ``FINAL: pass`` line after the last task or PLAN record
    )
    archive_marker: bool = False  # any ARCHIVE line
    retries: int = 0  # retry lines with ``step=open`` (one per retry attempt)
    running: int = (
        0  # tasks whose latest start has no later verdict, plus retrying tasks
    )
    task_states: tuple[tuple[str, str], ...] = ()  # (id, done|running|failed|open)


def _unknown(reason: str, line: int | None) -> LedgerFacts:
    return LedgerFacts(state="unknown", reason=reason, bad_line=line, counts=None)


class _Task:
    __slots__ = (
        "last_start",
        "last_verdict",
        "last_status",
        "last_record",
        "blocked_seen",
        "ruling_after_block",
        "ruled",
    )

    def __init__(self) -> None:
        self.last_start: int | None = None
        self.last_verdict: int | None = None
        self.last_status: str | None = None
        self.last_record: str | None = (
            None  # verdict-blocked | verdict-complete | retry | halt | start
        )
        self.blocked_seen = False
        self.ruling_after_block = False
        self.ruled = False


def parse_ledger(text: str | bytes) -> LedgerFacts:
    """Parse one ledger text. Pure and total: it never raises.

    Strict UTF-8 and one terminating newline; every line must match one of the nine
    patterns. A line that matches none gives ``ledger-nonconforming`` with its line number
    and no counts; a last line without its newline gives ``ledger-truncated``; text over
    ``LEDGER_BOUND_BYTES`` gives ``ledger-over-bound``.
    """
    try:
        raw = text.encode("utf-8") if isinstance(text, str) else bytes(text)
    except (UnicodeError, TypeError, ValueError):
        return _unknown("ledger-nonconforming", 1)
    if len(raw) > LEDGER_BOUND_BYTES:
        return _unknown("ledger-over-bound", None)
    lines_raw = raw.split(b"\n")
    if lines_raw and lines_raw[-1] == b"":
        lines_raw.pop()
        terminated = True
    else:
        terminated = False
    if not lines_raw:
        return _unknown("ledger-truncated", None)
    lines: list[str] = []
    for number, chunk in enumerate(lines_raw, 1):
        try:
            lines.append(chunk.decode("utf-8"))
        except UnicodeDecodeError:
            return _unknown("ledger-nonconforming", number)

    tasks: dict[str, _Task] = {}
    pin: tuple[str, str] | None = None
    started = False
    archive_marker = False
    retries = 0
    final_pass = False
    last_task_or_pin = -1
    final_at = -1
    for number, line in enumerate(lines, 1):
        if _HEADER.match(line):
            continue
        if _PLAN_PIN.match(line):
            m = _PIN_HASHES.match(line)
            assert m is not None
            pin = (m.group(1), m.group(2))
            last_task_or_pin = number
            continue
        if _FINAL.match(line):
            fm = _FINAL_STATUS.match(line)
            final_pass = bool(fm and fm.group(1) == "pass")
            final_at = number
            continue
        if _ARCHIVE.match(line):
            archive_marker = True
            continue
        m = _START.match(line)
        if m:
            task = tasks.setdefault(m.group(1), _Task())
            task.last_start = number
            task.last_record = "start"
            task.blocked_seen = False
            task.ruling_after_block = False
            started = True
            last_task_or_pin = number
            continue
        m = _VERDICT.match(line)
        if m:
            task = tasks.setdefault(m.group(1), _Task())
            task.last_verdict = number
            task.last_status = m.group(2)
            task.last_record = "verdict-" + m.group(2)
            if m.group(2) == "blocked":
                task.blocked_seen = True
                task.ruling_after_block = False
            else:
                task.ruled = task.blocked_seen and task.ruling_after_block
            last_task_or_pin = number
            continue
        m = _RULING.match(line)
        if m:
            task = tasks.setdefault(m.group(1), _Task())
            if task.blocked_seen:
                task.ruling_after_block = True
            task.last_record = (
                "ruling"  # neither blocked nor retrying until the next record
            )
            last_task_or_pin = number
            continue
        m = _RETRY.match(line)
        if m:
            task = tasks.setdefault(m.group(1), _Task())
            task.last_record = "retry"
            if "step=open" in line:
                retries += 1
            last_task_or_pin = number
            continue
        m = _HALT.match(line)
        if m:
            task = tasks.setdefault(m.group(1), _Task())
            task.last_record = "halt"
            last_task_or_pin = number
            continue
        if not terminated and number == len(lines):
            return _unknown(
                "ledger-truncated", number
            )  # a cut last line matches no pattern
        return _unknown("ledger-nonconforming", number)
    if not terminated:
        return _unknown("ledger-truncated", len(lines))

    done: list[str] = []
    states: list[tuple[str, str]] = []
    blocked = retrying = ruled = unstarted = started_open = 0
    for task_id, t in tasks.items():
        is_done = (
            t.last_status == "complete"
            and t.last_verdict is not None
            and (t.last_start is None or t.last_start < t.last_verdict)
        )
        running_open = t.last_start is not None and (
            t.last_verdict is None or t.last_verdict < t.last_start
        )
        states.append(
            (
                task_id,
                "done"
                if is_done
                else "failed"
                if t.last_record in ("verdict-blocked", "halt")
                else "running"
                if t.last_record == "retry" or running_open
                else "open",
            )
        )
        if is_done:
            done.append(task_id)
            if t.last_start is None:
                unstarted += 1
            if t.ruled:
                ruled += 1
        elif t.last_record in ("verdict-blocked", "halt"):
            blocked += 1
        elif t.last_record == "retry":
            retrying += 1
        elif t.last_start is not None and (
            t.last_verdict is None or t.last_verdict < t.last_start
        ):
            started_open += 1
    total = len(tasks)
    counts = TaskCounts(
        total=total,
        complete=len(done),
        open=total - len(done),
        blocked=blocked,
        ruled=ruled,
        retrying=retrying,
        unstarted=unstarted,
    )
    return LedgerFacts(
        state="ok",
        reason=None,
        bad_line=None,
        counts=counts,
        task_ids=tuple(tasks),
        done_ids=tuple(done),
        started=started,
        pin=pin,
        final_pass=final_pass and final_at > last_task_or_pin,
        archive_marker=archive_marker,
        retries=retries,
        running=started_open + retrying,
        task_states=tuple(states),
    )


# --------------------------------------------------------------------------- plan and package

# Re-implemented from ``_TASK_HEADING`` of the archive helper (a parity test compares them).
_TASK_HEADING = re.compile(
    r"^#{2,6}\s+(?:Task\s+|T)([0-9][0-9A-Za-z.-]*?)(?::|\s|$)", re.M
)
_FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)

PHASES = (
    "not-started",
    "running",
    "blocked",
    "awaiting-final",
    "complete",
    "archived",
)


@dataclass(frozen=True)
class PackageFacts:
    """The package result (section 3.1 of the design): counts, state and reason, never a percent.

    Unknown is ``tasks`` None plus a ``reason``; ``phase`` is then ``not-started`` because the
    closed ``phase`` enum has no null.
    """

    package_key: str
    plan_revision: str
    source_revision: str
    input_revision: str
    stage_index: int | None
    phase: str
    state: str  # ok | unknown | conflict | error
    reason: str | None
    tasks: TaskCounts | None
    spec: tuple[int, int] | None = None
    task_steps: tuple[tuple[str, str, str], ...] = ()  # (id, name, state)


def plan_task_titles(plan_text: str) -> dict[str, str]:
    """``{id: heading title}`` of the plan's task headings; the id stands in for an empty title."""
    titles: dict[str, str] = {}
    for m in _TASK_HEADING.finditer(plan_text):
        line = plan_text[m.start(1) :].split("\n", 1)[0]
        titles[m.group(1)] = line[len(m.group(1)) :].strip(" :\t\r") or m.group(1)
    return titles


def plan_task_ids(plan_text: str) -> tuple[tuple[str, ...], str | None]:
    """Task ids of a managed plan, without the ``T`` prefix so they compare with ledger ids.

    Returns ``(ids, reason)``: reason ``unsupported-plan`` when the plan has no task heading
    (a checkbox-only file included) and ``duplicate-task-id`` when a heading repeats.
    """
    if not isinstance(plan_text, str):
        return (), "unsupported-plan"
    ids = tuple(m.group(1) for m in _TASK_HEADING.finditer(plan_text))
    if not ids:
        return (), "unsupported-plan"
    if len(set(ids)) != len(ids):
        return ids, "duplicate-task-id"
    return ids, None


def _front_matter(text: str) -> dict[str, str]:
    m = _FRONT.match(text)
    out: dict[str, str] = {}
    if m:
        for line in m.group(1).splitlines():
            key, sep, value = line.partition(":")
            if sep and not line.startswith((" ", "-", "#")):
                out[key.strip()] = value.strip().strip("\"'")
    return out


def _digest(*parts: str) -> str:
    return hashlib.sha256("\n".join(parts).encode("utf-8")).hexdigest()[:16]


def _phase(counts: TaskCounts, ledger: LedgerFacts, archived: bool) -> str:
    if archived:
        return "archived"
    if counts.total > 0 and counts.open == 0:
        return "complete" if ledger.final_pass else "awaiting-final"
    if ledger.running > 0:
        return "running"
    if counts.blocked > 0:
        return "blocked"
    if not ledger.started and counts.complete == 0:
        return "not-started"
    return "running"  # started, some tasks done, none running or blocked right now


def measure_package(
    *,
    package_key: str,
    plan_text: str,
    plan_sha: str,
    source_sha: str,
    ledger_text: str | None,
    ledger_failed: str | None,
    contract_present: bool = True,
    archived: bool = False,
) -> PackageFacts:
    """Measure one package from the text of its files; pure, never raises.

    ``ledger_failed`` is the reason the caller could not read the ledger (for example
    ``ledger-over-bound``); the package is then unknown. A package is measured only when it
    is managed (front matter ``schema: workflow-plan/1.2``, ``slug`` equal to the package id
    and a contract file present), otherwise ``unsupported-plan``.
    """
    ledger_bytes = ledger_text if isinstance(ledger_text, str) else ""
    revisions = {
        "plan_revision": plan_sha[:16],
        "source_revision": source_sha[:16],
        "input_revision": _digest(plan_sha, source_sha, _digest(ledger_bytes)),
    }

    def unknown(state: str, reason: str) -> PackageFacts:
        return PackageFacts(
            package_key=package_key,
            stage_index=None,
            phase="not-started",
            state=state,
            reason=reason,
            tasks=None,
            **revisions,
        )

    front = _front_matter(plan_text) if isinstance(plan_text, str) else {}
    if (
        front.get("schema") != "workflow-plan/1.2"
        or front.get("slug") != package_key
        or not contract_present
    ):
        return unknown("unknown", "unsupported-plan")
    ids, reason = plan_task_ids(plan_text)
    if reason == "duplicate-task-id":
        return unknown("conflict", reason)
    if reason is not None:
        return unknown("unknown", reason)
    if ledger_failed is not None:
        return unknown("unknown", ledger_failed)
    if ledger_text is None:
        counts = TaskCounts(len(ids), 0, len(ids), 0, 0, 0, 0)
        ledger = LedgerFacts("ok", None, None, counts)
    else:
        ledger = parse_ledger(ledger_text)
        if ledger.state != "ok" or ledger.counts is None:
            return unknown("unknown", ledger.reason or "ledger-nonconforming")
        if not set(ledger.task_ids) <= set(ids):
            return unknown("conflict", "unknown-task-id")
        # any task record counts, not only a start line: a lost start must not hide an edit
        if ledger.task_ids:
            if ledger.pin is None:
                return unknown("unknown", "ledger-nonconforming")
            if ledger.pin[0] != plan_sha:
                return unknown("conflict", "plan-changed")
            if ledger.pin[1] != source_sha:
                return unknown("conflict", "source-changed")
    done = len(ledger.done_ids)
    base = ledger.counts
    assert base is not None
    counts = TaskCounts(
        total=len(ids),
        complete=done,
        open=len(ids) - done,
        blocked=base.blocked,
        ruled=base.ruled,
        retrying=base.retrying,
        unstarted=base.unstarted,
    )
    stage_index = 3 if counts.open == 0 else 2
    titles = plan_task_titles(plan_text)
    states = dict(ledger.task_states) if ledger_text is not None else {}
    return PackageFacts(
        package_key=package_key,
        stage_index=stage_index,
        phase=_phase(counts, ledger, archived),
        state="ok",
        reason=None,
        tasks=counts,
        task_steps=tuple(
            (i, titles[i][:TASK_STEP_NAME_MAX], states.get(i, "open"))
            for i in ids[:TASK_STEPS_MAX]
        ),
        **revisions,
    )


# --------------------------------------------------------------------------- stage and document

# The closed worktree-level ``reason`` words (see the schema). The first five mark an unknown
# row; the last two ride on a row whose stage index is null.
UNKNOWN_REASONS = (
    "unread",
    "no-evidence",
    "unscanned-budget",
    "worktree-not-readable",
    "git-filter-blocked",
)
STAGE_OF = 3

# The four artifacts a brainstorm run writes, in the order the protocol writes them (the
# brainstorm skill's output list). ``enrichment`` stands for "one regular file in enrichment/".
SPEC_MILESTONES = (
    "seed-brief",
    "enrichment",
    "merged-requirements",
    "return-contract",
)


def spec_milestones(present: Mapping[str, bool] | None) -> tuple[int, int] | None:
    """``(milestones present, 4)`` for a bound brainstorm run; None when there is no run.

    ``present`` maps each name of ``SPEC_MILESTONES`` to whether its artifact exists (a name
    left out counts as absent). The count is artifact presence, never a percent of effort: a
    milestone that is missing is not counted even when a later one exists. Only the brainstorm
    route has this measure; any other specification route passes None (unknown sub-progress).
    """
    if present is None:
        return None
    return sum(1 for name in SPEC_MILESTONES if present.get(name)), len(SPEC_MILESTONES)


def spec_steps(present: Mapping[str, bool] | None) -> tuple[tuple[str, str], ...]:
    """The four ``(name, state)`` steps of a brainstorm run, or none for an unknown run.

    ``present`` when the artifact exists; ``missing`` when it does not but a later milestone
    does (an earlier step was skipped); ``absent`` when it is not there yet.
    """
    if present is None:
        return ()
    later = False
    states: list[tuple[str, str]] = []
    for name in reversed(SPEC_MILESTONES):
        if present.get(name):
            later = True
            states.append((name, "present"))
        else:
            states.append((name, "missing" if later else "absent"))
    return tuple(reversed(states))


_SPEC_WORDS = ("research", "spec")
_PLAN_WORDS = ("plan", "implement", "debug")


@dataclass(frozen=True)
class WorktreeFacts:
    worktree_key: str
    label: str
    active: bool | None
    stage_word: str | None
    stage_index: int | None
    basis: str
    retries: int
    last_change_at: str | None
    steps: tuple[tuple[str, str], ...]
    packages: tuple[PackageFacts, ...]
    main_checkout: bool = False
    reason: str | None = (
        None  # worktree-level reason, see UNKNOWN_REASONS and the stage reasons
    )


def unknown_worktree(worktree_key: str, label: str, reason: str) -> WorktreeFacts:
    """An unknown row: ``active`` null, no packages, one of the first five reason words.

    It carries the key and the label so the row has a place in the display order.
    """
    return WorktreeFacts(
        worktree_key=worktree_key,
        label=label,
        active=None,
        stage_word=None,
        stage_index=None,
        basis="unknown",
        retries=0,
        last_change_at=None,
        steps=(),
        packages=(),
        reason=reason if reason in UNKNOWN_REASONS else "unread",
    )


def stage_for(
    word: str | None,
    packages: tuple[PackageFacts, ...] | list[PackageFacts],
    spec: tuple[int, int] | None,
) -> tuple[int | None, str | None]:
    """``(index, reason)`` of a worktree stage out of ``STAGE_OF`` (3).

    Index 2 when a bound valid plan has a task not done; index 3 when every task of the bound
    valid plans is done; index 1 needs positive specification evidence (stage word ``research``
    or ``spec``, or a bound brainstorm run). A worktree whose stage word is ``plan``,
    ``implement`` or ``debug`` and that has no bound package gets index null with reason
    ``package-unbound``. A bound valid plan decides before the label does.
    """
    valid = [p for p in packages if p.state == "ok" and p.tasks is not None]
    if valid:
        return (2, None) if any(p.tasks.open > 0 for p in valid) else (3, None)
    if word in _SPEC_WORDS or spec is not None:
        return 1, None
    if word in _PLAN_WORDS and not packages:
        return None, "package-unbound"
    return None, None


def _tasks_dict(tasks: TaskCounts | None) -> dict | None:
    if tasks is None:
        return None
    return {
        "total": tasks.total,
        "complete": tasks.complete,
        "open": tasks.open,
        "blocked": tasks.blocked,
        "ruled": tasks.ruled,
        "retrying": tasks.retrying,
        "unstarted": tasks.unstarted,
    }


def _facts_key(p: PackageFacts) -> tuple:
    return (
        p.plan_revision,
        p.source_revision,
        p.input_revision,
        p.phase,
        p.state,
        p.reason,
        p.tasks,
        p.spec,
    )


def _package_dict(p: PackageFacts, *, conflict: bool) -> dict:
    if (
        conflict
    ):  # differing facts across worktrees: no counts, no stage, never chosen by time
        return {
            "packageKey": p.package_key,
            "planRevision": p.plan_revision,
            "sourceRevision": p.source_revision,
            "inputRevision": p.input_revision,
            "stage": {"index": None, "of": STAGE_OF},
            "phase": "not-started",
            "state": "conflict",
            "reason": None,
            "tasks": None,
            "spec": None,
        }
    out = {
        "packageKey": p.package_key,
        "planRevision": p.plan_revision,
        "sourceRevision": p.source_revision,
        "inputRevision": p.input_revision,
        "stage": {"index": p.stage_index, "of": STAGE_OF},
        "phase": p.phase,
        "state": p.state,
        "reason": p.reason,
        "tasks": _tasks_dict(p.tasks),
        "spec": None
        if p.spec is None
        else {"completed": p.spec[0], "total": p.spec[1]},
    }
    if (
        p.task_steps
    ):  # optional (schema version 1): absent when there is nothing to name
        out["taskSteps"] = [
            {"id": i, "name": n, "state": s} for i, n, s in p.task_steps
        ]
    return out


def document_revision(doc: dict) -> str:
    """First 16 hex characters of the SHA-256 of the canonical JSON of the document without
    ``generatedAt``, ``observedAt`` and ``revision``."""
    body = {
        k: v
        for k, v in doc.items()
        if k not in ("generatedAt", "observedAt", "revision")
    }
    canonical = json.dumps(
        body, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]


def _row_blocked(row: dict) -> bool:
    return any(
        p["phase"] == "blocked"
        or (p["tasks"] is not None and p["tasks"]["blocked"] > 0)
        for p in row["packages"]
    )


def build_document(
    worktrees: list[WorktreeFacts] | tuple[WorktreeFacts, ...],
    *,
    producer: dict,
    project_key: str,
    observed_at: str,
    generated_at: str,
    discovered: int,
    unreadable: int,
    incomplete: bool = False,
) -> dict:
    """Assemble the progress document (sections 4.4 and 4.5 of the design); pure.

    ``worktrees`` holds one row per worktree that has facts (an unreadable one is an
    ``unknown_worktree`` row); ``discovered`` is the number of worktrees the scan found and
    ``unreadable`` the number it found but could not turn into a row. ``incomplete`` says the
    scan's own worktree list may be short (listing failed, cut or not attempted), so coverage
    is ``partial`` however well the listed ones were measured. Equal package facts
    across worktrees count once; differing facts exclude the package from every sum and set
    coverage ``partial``. Sums run over eligible known packages of active worktrees only.
    """
    seen: dict[str, tuple] = {}
    conflicting: set[str] = set()
    for wt in worktrees:
        for p in wt.packages:
            key = _facts_key(p)
            if seen.setdefault(p.package_key, key) != key:
                conflicting.add(p.package_key)

    rows: list[dict] = []
    totals = {"total": 0, "complete": 0, "open": 0, "blocked": 0, "ruled": 0}
    counted: set[str] = set()
    stage_counts: dict[str, int] = {}
    active = idle = unknown = 0
    partial = (
        incomplete
        or unreadable > 0
        or discovered > len(worktrees) + unreadable
        or bool(conflicting)
    )
    for wt in worktrees:
        packages = [
            _package_dict(p, conflict=p.package_key in conflicting) for p in wt.packages
        ]
        label = wt.label if len(packages) < 2 else f"{wt.label} +{len(packages)} pkgs"
        row: dict = {
            "worktreeKey": wt.worktree_key,
            "label": label,
            "active": wt.active,
            "stage": {"word": wt.stage_word, "index": wt.stage_index, "of": STAGE_OF},
            "basis": wt.basis,
            "signals": {"retries": wt.retries, "lastChangeAt": wt.last_change_at},
            "steps": [{"name": n, "state": s} for n, s in wt.steps],
            "packages": packages,
        }
        if wt.reason is not None:
            row["reason"] = wt.reason
        rows.append(row)
        if wt.active is None:
            unknown += 1
            partial = True
        elif wt.active:
            active += 1
            if wt.stage_word is not None:
                stage_counts[wt.stage_word] = stage_counts.get(wt.stage_word, 0) + 1
        else:
            idle += 1
        for p in wt.packages:
            if p.state != "ok":
                partial = True
            if (
                wt.active
                and p.state == "ok"
                and p.tasks is not None
                and p.package_key not in conflicting
                and p.package_key not in counted
            ):
                counted.add(p.package_key)
                for name in totals:
                    totals[name] += getattr(p.tasks, name)
    rows.sort(
        key=lambda r: (
            not _row_blocked(r),
            r["stage"]["index"] is None,
            r["stage"]["index"] or 0,
            r["worktreeKey"],
        )
    )
    doc: dict = {
        "schemaVersion": PROGRESS_SCHEMA_VERSION,
        "producer": dict(producer),
        "projectKey": project_key,
        "revision": "",
        "generatedAt": generated_at,
        "observedAt": observed_at,
        "coverage": "partial" if partial else "complete",
        "project": {
            "activeWorktrees": active,
            "unknownWorktrees": unknown + unreadable,
            "omittedWorktrees": 0,
            "finishedOrIdleWorktrees": idle,
            "tasks": totals,
            "stageCounts": dict(sorted(stage_counts.items())),
        },
        "worktrees": rows,
    }
    doc["revision"] = document_revision(doc)
    return doc


# --------------------------------------------------------------------------- size fit, validate, consume


def _serialized_len(value: object) -> int:
    """Bytes of ``value`` as the sweep file writes it (``json.dumps`` with its defaults)."""
    return len(json.dumps(value).encode("utf-8"))


def _task_sums(rows: list[dict]) -> dict[str, int]:
    """Project task sums over eligible known packages of active rows, each package once."""
    totals = {"total": 0, "complete": 0, "open": 0, "blocked": 0, "ruled": 0}
    seen: set[str] = set()
    for row in rows:
        if row.get("active") is not True:
            continue
        for p in row.get("packages", ()):
            tasks = p.get("tasks")
            if p.get("state") != "ok" or tasks is None or p["packageKey"] in seen:
                continue
            seen.add(p["packageKey"])
            for name in totals:
                totals[name] += tasks[name]
    return totals


def fit_budget(doc: dict, rest_bytes: int, limit: int) -> tuple[dict, int]:
    """Step 1 of the size fit: drop worktree rows from the end of the display order until
    ``rest_bytes`` plus the serialized document fits ``limit``; return ``(fitted, still_over_by)``.

    ``rest_bytes`` is the byte length of the rest of the scan as the file writes it (it should
    include the ``"progress": `` key). Dropped rows are counted in ``omittedWorktrees`` and
    their tasks leave the project sums; the worktree counts are not decremented. Coverage
    becomes ``partial`` and ``revision`` is recomputed over the fitted document. JSON text is
    never truncated. ``still_over_by`` is the number of bytes by which ``rest_bytes`` plus the
    result still exceeds ``limit`` after every row that may be dropped is dropped (0 when it
    fits); the caller runs step 2 on the sweep section when it is above 0.
    """
    if rest_bytes + _serialized_len(doc) <= limit:
        return doc, 0
    rows = [
        {
            **row,
            "packages": [
                {k: v for k, v in p.items() if k != "taskSteps"}
                for p in row["packages"]
            ],
        }
        for row in doc["worktrees"]
    ]  # step names go first; only then whole rows

    def build(keep: int) -> dict:
        kept = rows[:keep]
        fitted = {**doc, "worktrees": kept}
        project = dict(doc["project"])
        project["omittedWorktrees"] = doc["project"]["omittedWorktrees"] + (
            len(rows) - keep
        )
        project["tasks"] = _task_sums(kept)
        fitted["project"] = project
        fitted["coverage"] = "partial"
        fitted["revision"] = document_revision(fitted)
        return fitted

    sizes = [_serialized_len(r) + 2 for r in rows]  # the row and its ", " separator
    budget = limit - rest_bytes - _serialized_len(build(0))
    used = 0
    keep = 0
    for size in sizes:  # the longest prefix that fits, by arithmetic
        if used + size > budget:
            break
        used += size
        keep += 1
    fitted = build(keep)
    while (
        keep > 0 and rest_bytes + _serialized_len(fitted) > limit
    ):  # digits may have grown
        keep -= 1
        fitted = build(keep)
    return fitted, max(0, rest_bytes + _serialized_len(fitted) - limit)


def validate_document(doc: object) -> list[str]:
    """Strict validation against ``progress.schema.json``; the messages found, empty when valid.

    The one function of this module that reads a file and imports ``jsonschema``; it serves
    tests and consumers that want strictness and is never called on the producer path.
    """
    try:
        from jsonschema import Draft7Validator
    except ImportError:
        return ["jsonschema is not installed"]
    schema_path = Path(__file__).resolve().with_name("progress.schema.json")
    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [f"schema file unreadable: {type(exc).__name__}"]
    return sorted(e.message for e in Draft7Validator(schema).iter_errors(doc))


@dataclass(frozen=True)
class ConsumedPackage:
    package_key: str | None
    phase: str | None
    state: str | None
    reason: str | None
    tasks: TaskCounts | None
    stage_index: int | None
    spec: tuple[int, int] | None
    task_steps: tuple[tuple[str, str, str], ...] = ()  # (id, name, state)


@dataclass(frozen=True)
class ConsumedWorktree:
    worktree_key: str | None
    label: str | None
    active: bool | None
    stage_word: str | None
    stage_index: int | None
    basis: str | None
    retries: int | None
    last_change_at: str | None
    reason: str | None
    steps: tuple[tuple[str, str], ...]
    packages: tuple[ConsumedPackage, ...]


@dataclass(frozen=True)
class ConsumedProject:
    active: int | None
    unknown: int | None
    omitted: int | None
    finished_or_idle: int | None
    tasks: TaskCounts | None
    stage_counts: tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class ConsumedProgress:
    """What a consumer keeps of a progress document: the fields it knows, unknown enum values
    as raw text, and a sanitized, depth- and size-bounded copy of the whole document
    (``document``, unknown fields included; None when the bounds were exceeded)."""

    state: str  # ok | absent | invalid | unsupported-version
    schema_version: int | None = None
    project_key: str | None = None
    revision: str | None = None
    generated_at: str | None = None
    observed_at: str | None = None
    coverage: str | None = None
    project: ConsumedProject | None = None
    worktrees: tuple[ConsumedWorktree, ...] = ()
    document: dict | None = None


_COPY_MAX_DEPTH = 8
_COPY_MAX_NODES = 200_000


def _bounded_copy(value: object, clean) -> object:
    """Deep copy with every string passed through ``clean``; raises ``ValueError`` over the
    depth or node bound."""
    nodes = 0

    def walk(v: object, depth: int) -> object:
        nonlocal nodes
        nodes += 1
        if depth > _COPY_MAX_DEPTH or nodes > _COPY_MAX_NODES:
            raise ValueError("copy bound exceeded")
        if isinstance(v, str):
            return clean(v)
        if isinstance(v, dict):
            return {clean(str(k)): walk(x, depth + 1) for k, x in v.items()}
        if isinstance(v, list):
            return [walk(x, depth + 1) for x in v]
        if v is None or isinstance(v, (bool, int, float)):
            return v
        return clean(str(v))

    return walk(value, 0)


def _int(v: object) -> int | None:
    """A whole number of zero or more, else None: every number of the contract is a count, an
    index or a version, and the schema bounds each at zero, so a negative one is damage."""
    return v if isinstance(v, int) and not isinstance(v, bool) and v >= 0 else None


def _text(v: object, clean) -> str | None:
    return clean(v) if isinstance(v, str) else None


def _task_counts(v: object) -> TaskCounts | None:
    if not isinstance(v, dict):
        return None
    got = {
        k: _int(v.get(k))
        for k in (
            "total",
            "complete",
            "open",
            "blocked",
            "ruled",
            "retrying",
            "unstarted",
        )
    }
    if any(got[k] is None for k in ("total", "complete", "open", "blocked", "ruled")):
        return None
    # project totals omit these two: absent is 0, present but damaged is unknown
    if any(k in v and got[k] is None for k in ("retrying", "unstarted")):
        return None
    return TaskCounts(
        total=got["total"],
        complete=got["complete"],
        open=got["open"],
        blocked=got["blocked"],
        ruled=got["ruled"],
        retrying=got["retrying"] or 0,
        unstarted=got["unstarted"] or 0,
    )


def _consume_package(p: object, clean) -> ConsumedPackage | None:
    if not isinstance(p, dict):
        return None
    stage = p.get("stage") if isinstance(p.get("stage"), dict) else {}
    spec = p.get("spec")
    spec_pair = None
    if (
        isinstance(spec, dict)
        and _int(spec.get("completed")) is not None
        and _int(spec.get("total")) is not None
    ):
        spec_pair = (spec["completed"], spec["total"])
    steps = p.get("taskSteps")
    return ConsumedPackage(
        task_steps=tuple(
            (clean(s["id"]), clean(s["name"])[:TASK_STEP_NAME_MAX], clean(s["state"]))
            for s in (steps if isinstance(steps, list) else ())[:TASK_STEPS_MAX]
            if isinstance(s, dict)
            and all(isinstance(s.get(k), str) for k in ("id", "name", "state"))
        ),
        package_key=_text(p.get("packageKey"), clean),
        phase=_text(p.get("phase"), clean),
        state=_text(p.get("state"), clean),
        reason=_text(p.get("reason"), clean),
        tasks=_task_counts(p.get("tasks")),
        stage_index=_int(stage.get("index")),
        spec=spec_pair,
    )


def _consume_worktree(w: object, clean) -> ConsumedWorktree | None:
    if not isinstance(w, dict):
        return None
    stage = w.get("stage") if isinstance(w.get("stage"), dict) else {}
    signals = w.get("signals") if isinstance(w.get("signals"), dict) else {}
    steps = []
    for s in w.get("steps") if isinstance(w.get("steps"), list) else ():
        if (
            isinstance(s, dict)
            and isinstance(s.get("name"), str)
            and isinstance(s.get("state"), str)
        ):
            steps.append((clean(s["name"]), clean(s["state"])))
    packages = [
        c
        for c in (
            _consume_package(p, clean)
            for p in (w.get("packages") if isinstance(w.get("packages"), list) else ())
        )
        if c is not None
    ]
    return ConsumedWorktree(
        worktree_key=_text(w.get("worktreeKey"), clean),
        label=_text(w.get("label"), clean),
        active=w.get("active") if isinstance(w.get("active"), bool) else None,
        stage_word=_text(stage.get("word"), clean),
        stage_index=_int(stage.get("index")),
        basis=_text(w.get("basis"), clean),
        retries=_int(signals.get("retries")),
        last_change_at=_text(signals.get("lastChangeAt"), clean),
        reason=_text(w.get("reason"), clean),
        steps=tuple(steps),
        packages=tuple(packages),
    )


def parse_consumer(raw: object, sanitize=None) -> ConsumedProgress:
    """Tolerant consumer parse: never raises, validates only the fields it knows, ignores
    unknown fields (kept in the sanitized copy ``document``), shows an unknown enum value as
    raw text and rejects an unknown major ``schemaVersion`` for progress only.

    ``sanitize`` is the caller's string cleaner (the observer passes its own); every string
    that this function keeps goes through it.
    """
    clean = sanitize if callable(sanitize) else str
    try:
        if raw is None:
            return ConsumedProgress(state="absent")
        if not isinstance(raw, dict):
            return ConsumedProgress(state="invalid")
        version = _int(raw.get("schemaVersion"))
        if version is None:
            return ConsumedProgress(state="invalid")
        if version != PROGRESS_SCHEMA_VERSION:
            return ConsumedProgress(state="unsupported-version", schema_version=version)
        project_raw = (
            raw.get("project") if isinstance(raw.get("project"), dict) else None
        )
        project = None
        if project_raw is not None:
            counts = project_raw.get("stageCounts")
            stage_counts = tuple(
                (clean(str(k)), v)
                for k, v in (counts.items() if isinstance(counts, dict) else ())
                if _int(v) is not None
            )
            project = ConsumedProject(
                active=_int(project_raw.get("activeWorktrees")),
                unknown=_int(project_raw.get("unknownWorktrees")),
                omitted=_int(project_raw.get("omittedWorktrees")),
                finished_or_idle=_int(project_raw.get("finishedOrIdleWorktrees")),
                tasks=_task_counts(project_raw.get("tasks")),
                stage_counts=stage_counts,
            )
        worktrees = [
            c
            for c in (
                _consume_worktree(w, clean)
                for w in (
                    raw.get("worktrees")
                    if isinstance(raw.get("worktrees"), list)
                    else ()
                )
            )
            if c is not None
        ]
        try:
            document = _bounded_copy(raw, clean)
        except (ValueError, RecursionError):
            document = None
        return ConsumedProgress(
            state="ok",
            schema_version=version,
            project_key=_text(raw.get("projectKey"), clean),
            revision=_text(raw.get("revision"), clean),
            generated_at=_text(raw.get("generatedAt"), clean),
            observed_at=_text(raw.get("observedAt"), clean),
            coverage=_text(raw.get("coverage"), clean),
            project=project,
            worktrees=tuple(worktrees),
            document=document if isinstance(document, dict) else None,
        )
    except Exception:  # noqa: BLE001 - a consumer parse must never raise
        return ConsumedProgress(state="invalid")
