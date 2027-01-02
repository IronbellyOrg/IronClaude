"""The view model: one pure function from a cycle result, a session and a clock to a ``View``.

Every spec status literal is defined here once (AD-8, AD-10); renderers only lay out and
truncate. This module does no I/O, holds no global state and reads time only through the
injected clock (``monotonic()``, ``wall()``, ``local_tz()``). It is the only module that
turns the ``UNKNOWN`` sentinel into screen words.
"""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from enum import Enum
from typing import Any

from superclaude import __version__
from superclaude.cli.observe.parse import (  # noqa: F401  (UNKNOWN is re-exported)
    ORDER_UNKNOWN as ORDER_UNKNOWN_FLAG,
)
from superclaude.cli.observe.parse import (
    UNKNOWN,
    Coverage,
    Row,
    format_local,
    format_utc_iso,
    parse_timestamp,
)
from superclaude.cli.observe.sanitize import sanitize
from superclaude.cli.observe.sweepfile import iso_to_epoch, progress_timed

KEY_NAMES = ("up", "down", "enter", "escape", "backspace", "ctrl_c", "text")

PRODUCER_NAME = "superclaude-observe"
STALE_SECONDS = (
    45.0  # three intervals without a successful poll, on the monotonic clock
)
# A sweep file's collected_end this far past the clock reads as clock skew. No field evidence
# is behind this number; revisit it if the file ever crosses hosts.
SKEW_TOLERANCE_S = 1.0
SWEEP_LAST_GOOD_FACTOR = (
    4  # last-good facts show only while younger than this many limits
)
SWEEP_NO_LIMIT = "no age limit set"
HISTORICAL_STATES = ("released", "retained")
CHANGE_KEY_FIELDS = (
    "stage_worker",
    "stage_dispatch",
    "next_action_kind",
    "liveness_verdict",
)  # CD-2

# -- literals defined once ---------------------------------------------------------------------
GAP_NOTICE = (
    'Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"'
)
LEDGER_TITLE = "worker-reported, not questions"
NO_READ_YET = "no successful worker-list read yet"
EMPTY_NOTICE = "no observed items in this source window; not proof none exist"
NOT_AVAILABLE_TEXT = "NOT AVAILABLE (no Orca CLI validated)"
MESSAGES_CELL = "messages UNVERIFIED (not read)"
# R2 coordinator-questions panel (one named Run); every literal is defined here once.
QUESTIONS_TITLE = "COORDINATOR QUESTIONS"
QUESTIONS_DISCLOSURE = (
    "bounded best effort; coverage unknown; at most 100 rows per read, not 100 questions; "
    "bursts over 100 rows between reads may be lost"
)
QUESTIONS_WINDOW_FULL = "window full: older questions may be missing"
QUESTIONS_PENDING = "question read pending"
QUESTIONS_NOT_HELD = (
    "this terminal does not hold the named Run; the observer never binds to a Run"
)
QUESTIONS_EMPTY = "no observed questions in this source window; not proof none exist"
QUESTIONS_REASON = "reason unknown"  # no verified reason field exists (PROPOSED)
# On screen the per-row "reason unknown" is replaced by this one title note: the source has no
# reason field, so "none in source" is a statement about the source, not about the world.
QUESTIONS_REASONS_NOTE = "reasons: none in source"
RETAIN_TITLE = (
    "RETAIN CONTEXT"  # the pane that holds the run, caveat and retention lines
)
QUESTIONS_CLOSED = "closed by evidence: unavailable (no source)"
# The 80 column list line (no strip there) uses two short forms of the same two phrases, 10
# characters each, plain ASCII (owner ruling 2026-11-18): "seen, not resolved" -> "seen !done",
# "closed by evidence" -> "proof-done". The record and the 160 and 116 strip keep the full words.
QUESTIONS_COUNT_SHORT = "seen !done"
QUESTIONS_CLOSED_SCREEN = "proof-done: unavailable (no source)"
QUESTIONS_RETENTION = (
    "retention reset at {hhmm}; questions observed before this start are not retained"
)
QUESTIONS_FENCE_CODES = ("consumer-fenced", "no-active-terminal")
QUESTIONS_COUNT_LABEL = (
    "seen, not resolved"  # the original SEEN IS NOT RESOLVED wording
)
QUESTIONS_NO_MARKER = "no read marker in source: answered questions stay listed"
QUESTIONS_ACTION = "start the observer in the terminal that holds {run} (inferred, not an Orca message)"
QUESTIONS_LATEST_EMPTY = "latest read returned 0 questions; the rows below are older"
QUESTIONS_EMPTY_COUNT = "0 (source window only; not proof none exist)"
QUESTIONS_AGE_SKEW = "age unknown (clock skew)"
# The shown key list names the keys most used; the dropped ones (Up/Down, Esc, m, d/u) still work.
QUESTIONS_KEYS_LINE = "j/k move  Enter open  / filter  h hist  v view  e export  q quit"
# With the R3 question link on the keys line also names n/p.
QUESTIONS_LINK_KEYS_LINE = (
    "j/k move  Enter open  / filter  n/p question  h hist  v view  e export  q quit"
)
# R3 Decision Desk (one stacked block under the question list); literals defined once.
DESK_TITLE = "DECISION DESK"
DESK_UNKNOWN_SCOPE = "affected scope unknown"
DESK_WORKTREE_NOTE = (
    "worktree is evidence for this one session; other sessions in it are not inferred "
    "affected"
)
DESK_NOT_FOUND = "dispatch not found in the collected worker rows"
DESK_PARTIAL = "oldest rows were not read"
DESK_NO_READ = "link not checked: no worker read yet"
DESK_NOT_REOBSERVED = "not reobserved"
DESK_NO_TEXT = "question text not given"
DESK_EVICTED = "selected {qid} no longer in source window"
DESK_HIDDEN = "decision desk hidden: terminal too short"
DESK_SELECTED_HIDDEN = "selected question not shown"
DESK_VOTE_LINES = {
    None: "",  # no line before a vote: the desk height is pinned
    True: "your vote: right call",
    False: "your vote: not the right call",
}
DESK_TEXT_LINES = 4  # the question text wraps to at most this many desk lines
DESK_EVIDENCE_TITLE = "LINKED SESSION"  # the title of the evidence pane (D-8)
UNAVAILABLE = "unavailable (no source)"
ABSENT_IN_SOURCE = "unknown (absent in source)"
PARTIAL_CAP_TEXT = (
    "newest first; oldest rows not read; long-running active workers may be among them"
)
KEYS_LINE = QUESTIONS_KEYS_LINE
LEDGER_LEGEND = "{dot} alive; any other state is spelled out"
NO_SOURCE_TOKEN = (
    "no source: settled, frozen, cost"  # one dim token for the three unavailable ones
)
READ_ONLY_BADGE = (
    "READ ONLY"  # right-aligned on the title bar; screen only, never in the record
)
FROZEN_MARKER = "FROZEN"  # fixture mode only; no other state overrides it (T34)
INSPECTOR_TITLE = "INSPECTOR"
INSPECTOR_HELP = "Esc back  j/k move  d/u scroll  e export  q quit"
INSPECTOR_ABOVE_TEXT = "{n} lines above (u)"
INSPECTOR_BELOW_TEXT = "{n} more lines below (d)"
INSPECTOR_SCROLL_STEP = 3  # lines per d/u press
NO_MATCH_TEXT = "no rows match the filter or the historical setting"
SOURCE_COUNT_KEYS = ("active", "reclaimable", "retained", "released")
UNAVAILABLE_FACTS = ("report status", "acceptance", "tests", "approval")

# Issue 706, stage 2: the join of the sweep file's rows to the observer's rows, by dispatch id.
# True after the V-8 code check (./artifacts/v8-code-check.md of the plan package): the
# observer's dispatch id and the sweep's ``orca:<dispatch>`` key have the same text for ordinary
# ids. False makes every row read "unknown (no sweep row)" while the rest of the group shows.
JOIN_ENABLED = True
SWEEP_NO_ROW = "unknown (no sweep row)"
SWEEP_OUTSIDE_SCOPE = "unknown (outside sweep scope)"
SWEEP_UNAVAILABLE = "sweep data unavailable"
SWEEP_PR_UNKNOWN = "unknown (no source)"
# The sweep's class for a row it could not read: no answer about a person either.
_UNDECIDED_CLASS = "could not determine"
# The sweep's two hung marks, copied (the observer does not import the sweep); a test pins them.
_HUNG_MARKS = ("hung", "helper_hung")
# The desk shows these sweep fields (labels apart from the inspector's "sweep" label, which
# would collapse into one key); the collapsible items and the open-session line stay in the
# inspector, where the keys that open them work.
DESK_SWEEP_LABELS = ("sweep file", "sweep class", "sweep summary", "sweep lifecycle")
# Task 6: the two collapsible items, their keys (inspector focus only), the footer that names
# them and the open-session line (the observer cannot open a session).
SWEEP_ITEM_KEYS = {"recommendation": "r", "watcher state": "w"}
INSPECTOR_HELP_SWEEP = (
    "Esc back  j/k move  d/u scroll  r rec  w watcher  x fold  e export  q quit"
)
OPEN_SESSION_LINE = "open session: cannot open sessions from here"
# The export spellings (a closed set, declared in the snapshot schema): the sweep state and
# the lifecycle word. The lifecycle words are those of classify._lifecycle in the sweep.
SWEEP_STATES = ("ok", "stale", "skewed", "none", "unavailable", "notConfigured")
SWEEP_LIFECYCLES = ("unknown", "settled", "running")


@dataclass(frozen=True)
class Key:
    """One decoded key press. ``char`` is set only for ``text``."""

    name: str
    char: str = ""

    def __post_init__(self) -> None:
        if self.name not in KEY_NAMES:
            raise ValueError(f"unknown key name: {self.name!r}")
        if (self.name == "text") != bool(self.char):
            raise ValueError("char is required for text keys and forbidden for others")


@dataclass(frozen=True)
class Session:
    """What the user has done so far. Changed only by ``apply_cycle`` and ``apply_key``."""

    focus: str = "list"  # "list" | "inspector" | "filter"
    selected: tuple | None = None  # row identity, never an index
    selected_row: Any = None  # last-known ``Row`` of the selected identity
    filter_text: str = ""
    show_historical: bool = False
    lines_view: bool = False  # ``v``: the one-line-per-session view (issue 1173)
    baseline: Mapping | None = (
        None  # identity -> the four change-flag values; None before the first look
    )
    mark_wall_time: float | None = None
    marked: bool = False  # True once the user pressed ``m``
    inspector_scroll: int = 0  # inspector fields scrolled off the top (d/u keys)
    selected_question: tuple | None = (
        None  # (Run id, message id); only with the link on
    )
    # The collapsible sweep items the person opened ("recommendation", "watcher state"); kept
    # per item name, so choosing another row keeps it. A new session starts with none.
    expanded: frozenset = frozenset()
    # Saved votes by (Run id, message id): True = answering was the right call.
    votes: Mapping = field(default_factory=dict)


@dataclass(frozen=True)
class CountsToken:
    text: str
    protected: bool  # protected tokens are never truncated
    dim: bool = False  # the whole token reads in the muted role (a note, not a figure)


@dataclass(frozen=True)
class RowView:
    """One ledger row, display-ready, with the typed ``Row`` kept for the exports."""

    identity: tuple
    dispatch_id: str
    run: str
    worker_state: str
    dispatch_status: str
    terminal_state: str
    outcome: str
    next_action: str  # verbatim; blank or absent reads "unknown"
    liveness: str  # "verdict (source)"
    evidence_age: str
    flags: tuple[
        str, ...
    ]  # identity unknown, order unknown, conflict (time went back), not reobserved
    changed: bool  # the "*" marker
    frozen: bool  # fixture mode only
    historical: bool
    selected: bool
    inspector: tuple[tuple[str, str], ...]
    raw: Row
    # The one sweep fact the export carries per row (None unless the sweep is shown): the
    # lifecycle word, one of the sweep's closed set, else "unknown". Never the group's text.
    sweep_lifecycle: str | None = None
    # The one-line view (issue 1173): issue, pull request, lifecycle, phase, state, age mark.
    line: tuple[str, ...] = ("-", "-", "unknown", "unknown", "unknown", "")


@dataclass(frozen=True)
class SnapshotMeta:
    """Typed (not display) values the JSON snapshot needs (AD-10, AD-12)."""

    cycle: int
    generated_at: str  # UTC ISO 8601
    producer_name: str
    producer_version: str
    namespace: str
    source_status: str  # "OK" | "STALE" | "ERROR" | "UNKNOWN"
    source_observed_at: Any  # UTC ISO 8601 or UNKNOWN
    source_error: str | None  # short code, only when source_status is "ERROR"
    has_more: Any
    total: Any
    limit: Any
    scope: Any
    counts: Any
    collection_state: str | None
    collection_collected: int | None
    collection_changed_during_read: bool | None
    collection_duplicates_ignored: int | None


@dataclass(frozen=True)
class QuestionLine:
    """One retained coordinator question, display-ready. No body, handle or payload."""

    qid: str  # the full message id
    text: str  # "age  subject  reason unknown[  no longer in source window]"
    created_at: Any  # source text or UNKNOWN (exports)
    age_seconds: Any  # number or UNKNOWN (exports)
    in_window: bool
    # R3 (link switch on; every field below keeps its default with the switch off)
    screen_text: str = (
        ""  # like ``text`` with the payload question in place of the subject
    )
    ask: str = ""  # the sanitized payload question text, "" when none
    dispatch_id: str = ""  # a verified dispatch id, "" when unlinked
    link: str = ""  # "linked", the reason it is unlinked, or "" (switch off)
    selected: bool = False
    key: tuple = ()  # (Run id, message id): the selection identity
    age_text: str = ""  # "5s", "unknown" ...
    lead: str = ""  # age and, when the question left the window, the bracketed state
    shown: str = ""  # the question text shown on screen: ``ask``, else the subject
    # Screen only: the row without the per-row "reason unknown", and the reason when the source
    # gave one (it has no such field today, so this stays "").
    row_text: str = ""
    reason: str = ""
    record_line: str = ""  # like ``text`` without the subject: saved files hold none


@dataclass(frozen=True)
class DeskView:
    """The Decision Desk for the selected question (R3): evidence, never an inferred scope."""

    qid: str
    age_text: str
    ask: str  # the full question text, or the "not given" wording
    link: str
    session_fields: tuple[
        tuple[str, str], ...
    ]  # empty unless linked to a collected row
    notes: tuple[str, ...]
    vote_line: str = ""  # screen only; "" until the question has a saved vote


@dataclass(frozen=True)
class QuestionsPanel:
    """The R2 panel for one named Run (adapter-contract.md "R2 onward", rendering-rules.md)."""

    run_id: str
    state: str  # "PENDING" | "OK" | "STALE" | "FAILED"
    code: str | None
    title: str
    run_line: str
    disclosure: str
    state_lines: tuple[str, ...]  # the first line always names the state of the read
    counts_line: str
    caveat_line: str  # the source has no read marker
    header_cell: str  # the freshness-strip cell, with the same state words
    lines: tuple[QuestionLine, ...]  # oldest created first
    empty_text: str | None
    window_full_text: str | None
    notes: tuple[str, ...]
    retention_line: str
    summary: str  # one line; stands in for the gap notice once the source has read
    replaces_gap: bool
    open_total: Any  # int, or UNKNOWN when retention was exceeded or nothing was read
    retained: int
    evicted: int
    window_full: bool
    # Screen only (the record keeps ``header_cell`` and ``counts_line`` unchanged): the strip cell
    # without the Run id, and the count without the ``(no source)`` tail (the 80 column list line).
    screen_cell: str = ""
    screen_counts_line: str = ""
    # Render only: the figure of ``counts_line`` alone (``5``, ``100+``, or a word such as
    # ``unknown``), for the big-digit strip. The record and the snapshot never read it.
    count_figure: str = ""

    @property
    def link_on(self) -> bool:
        """True for a read whose questions carry a link state (every Task 2 value is non-empty)."""
        return any(line.link for line in self.lines)

    def window(
        self, capacity: int | None
    ) -> tuple[tuple[QuestionLine, ...], str | None]:
        """The question lines that fit ``capacity`` and the cut text when some are not shown.

        The oldest questions stay on screen (owner decision, 2026-11-12); the newer ones are
        reachable by the export only, and the cut text says so.
        """
        total = len(self.lines)
        if capacity is None or capacity >= total:
            return self.lines, None
        keep = max(capacity, 1)
        return (
            self.lines[:keep],
            f"questions shown {keep} of {total} (oldest first; {total - keep} newer "
            "not shown; e exports all)",
        )


@dataclass(frozen=True)
class Window:
    rows: tuple[RowView, ...]
    shown: int
    total: int
    more: int  # rows not shown, never counting the selected row
    text: str  # "x/y shown"
    more_text: str  # "+N more" or ""


@dataclass(frozen=True)
class ProjectRow:
    """The roll-up row of the progress band: counts only, never a percent or an estimate.

    ``active`` and ``unknown`` are the worktree counts of the document (they are not decremented
    when the producer drops rows to fit the file); ``omitted`` counts the dropped rows. The task
    sums cover the known packages only: they are labelled ``known tasks`` when ``partial``.
    ``known`` over ``known_of`` is the Known measure: fully measurable active worktrees over
    active plus unknown worktrees (an idle worktree is in neither).
    """

    active: int | None
    unknown: int | None
    omitted: int | None
    partial: bool  # coverage is not complete: the active count carries ``+?``
    done: int | None
    total: int | None
    open: int | None
    blocked: int | None
    known: int
    known_of: int | None
    awaiting_final: int


@dataclass(frozen=True)
class WorktreeRow:
    """One worktree of the band. ``key`` is the raw identity kept apart from the cleaned
    ``label``, so two labels that clean to the same text never merge two records."""

    key: str | None
    label: str
    active: bool | None
    stage_word: str | None
    stage_index: int | None
    stage_of: int
    basis: str | None
    reason: (
        str | None
    )  # the worktree reason, else the first reason of an unknown package
    done: int | None  # sums over the row's known packages (None when none is known)
    total: int | None
    blocked: int
    retries: int | None
    last_change_at: str | None
    last_change_age_seconds: (
        int | None
    )  # now minus ``last_change_at``; the renderer has no clock
    packages: int
    milestones: tuple[int, int] | None  # (present, of) of a spec run; None for no run
    measurable: (
        bool  # active, and every package known (or a spec run with its milestones)
    )


@dataclass(frozen=True)
class ProgressBand:
    """What the terminal draws and the snapshot carries (issue 1099): the project row, every
    worktree row in display order, the age of the document, the stale flag and the coverage."""

    project: ProjectRow
    rows: tuple[WorktreeRow, ...]
    age_seconds: int | None
    stale: bool
    coverage: str | None
    # The sanitized, bounded whole-document copy (unknown fields included) for the export.
    document: dict | None = field(default=None, compare=False, hash=False, repr=False)


@dataclass(frozen=True)
class View:
    mode: str
    variant: str | None
    meta: SnapshotMeta
    source_state: str  # NOT_AVAILABLE > NOT_POLLED > FAILED > STALE > OK
    as_of: str  # "HH:MM:SS" of the last good poll, or "never"
    scope_text: str
    synthetic_banner: str | None
    header1: str
    header2: str
    freshness_cells: tuple[str, ...]
    poll_age: str | None
    counts_tokens: tuple[CountsToken, ...]
    collected_text: str
    gap_notice: str
    ledger_title: str
    ledger_empty: tuple[str, ...]
    changes_line: str | None
    filter_line: str | None
    historical_note: str | None
    duplicates_note: str | None
    selection_note: str | None
    all_rows: tuple[RowView, ...]  # every merged row, newest first (AD-12 order)
    visible_rows: tuple[
        RowView, ...
    ]  # after filter and historical toggle, in source order
    selected: RowView | None
    focus: str
    filter_text: str
    show_historical: bool
    inspector: tuple[tuple[str, str], ...] | None
    help_line: str
    inspector_scroll: int = 0
    questions: QuestionsPanel | None = None  # None unless R2 questions are on
    desk: DeskView | None = (
        None  # None unless the link is on and a question is selected
    )
    # Screen only: the freshness strip with the questions cell stripped of its Run id (the
    # panel title carries the Run once). ``header2`` stays as the record reads it.
    screen_header2: str = ""
    # Screen only: the title without ``mode=`` and ``as of``, and the strip without the second
    # scope, the unknown source counts, ``runs seen`` and the three unavailable tokens.
    screen_header1: str = ""
    screen_counts_tokens: tuple[CountsToken, ...] = ()
    # Screen and inspector only (never the record or snapshot): the sweep line, None when no
    # sweep read exists.
    sweep_text: str | None = None
    # Set only when the sweep group is shown (show_sweep on and a configured folder): the keys
    # r, w and x work and the inspector footer names them.
    sweep_keys: bool = False
    inspector_help: str = INSPECTOR_HELP
    lines_view: bool = False
    # The two sweep facts the export carries at the root (None unless the sweep is shown, and
    # the age None when the read is skewed, absent or has no collected.end).
    sweep_state: str | None = None
    sweep_age_seconds: int | None = None
    # Issue 1099: the progress band, None unless the sweep is shown and its read holds a believed
    # ``progress`` object. With the sweep group off this stays None and nothing else changes.
    progress: ProgressBand | None = None

    def window(self, capacity: int | None) -> Window:
        """The rows that fit ``capacity`` lines, always including the selected visible row."""
        rows = self.visible_rows
        total = len(rows)
        if capacity is None or capacity >= total:
            shown = rows
        else:
            capacity = max(capacity, 1)
            index = next((i for i, r in enumerate(rows) if r.selected), None)
            start = 0 if index is None or index < capacity else index - capacity + 1
            shown = rows[start : start + capacity]
        shown_ids = {r.identity for r in shown}
        selected_id = self.selected.identity if self.selected is not None else None
        more = sum(
            1 for r in rows if r.identity not in shown_ids and r.identity != selected_id
        )
        return Window(
            rows=shown,
            shown=len(shown),
            total=total,
            more=more,
            text=f"{len(shown)}/{total} shown",
            more_text=f"+{more} more" if more else "",
        )

    def footer_counts(self, window: Window) -> str:
        """The footer literal ``shown x/y``; ``collected n / reported T`` is in the counts strip."""
        return f"shown {window.shown}/{window.total}"

    def footer(self, window: Window) -> str:
        return f"{self.help_line}  {self.footer_counts(window)}"


# -- small helpers -------------------------------------------------------------------------------


def text_of(value: Any) -> str:
    """A source value as screen text: UNKNOWN reads ``unknown``; the text "unknown" is quoted."""
    if value is UNKNOWN:
        return "unknown"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, str):
        return f'"{value}"' if value.strip().lower() == "unknown" else value
    return str(value)


_HEX_RUN = re.compile(r"( ?)[0-9a-fA-F]{32,}( ?)")


def strip_hex(text: str) -> str:
    """``text`` without any run of 32 or more hexadecimal characters (a plan hash): nothing is
    left in its place, and the space on each side collapses to one. Display text only: the
    record and the snapshot never read the result."""
    return _HEX_RUN.sub(lambda m: " " if m[1] and m[2] else m[1] or m[2], text)


def aggregate(count: int, unknown: int) -> str:
    """An aggregate with unknown members is never a clean number: ``n+? (k unknown)``."""
    return str(count) if unknown == 0 else f"{count}+? ({unknown} unknown)"


def format_age(seconds: float) -> str:
    whole = max(0, int(seconds))
    if whole < 60:
        return f"{whole}s"
    if whole < 3600:
        return f"{whole // 60}m"
    return f"{whole // 3600}h"


def code_label(code: str | None) -> str:
    """``exit:2`` -> ``exit 2``, ``spawn-error`` -> ``spawn error``."""
    return (code or "error").replace(":", " ").replace("-", " ")


def source_state(result: Any, clock: Any) -> str:
    state = result.state
    if state in ("NOT_AVAILABLE", "NOT_POLLED", "FAILED"):
        return state
    last = result.last_success_mono
    if last is None or clock.monotonic() - last >= STALE_SECONDS:
        return "STALE"
    return "OK"


def is_historical(row: Row) -> bool:
    return (
        isinstance(row.terminal_state, str) and row.terminal_state in HISTORICAL_STATES
    )


def change_key(row: Row) -> tuple:
    return tuple(getattr(row, name) for name in CHANGE_KEY_FIELDS)


def _sort_key(row: Row) -> tuple:
    stamp = parse_timestamp(row.liveness_observed_at)
    if stamp is None:
        stamp = parse_timestamp(row.evidence_last_observed_at)
    dispatch = row.dispatch_id if isinstance(row.dispatch_id, str) else ""
    return (0 if stamp is not None else 1, -(stamp or 0.0), dispatch, row.namespace)


def _field(row: Row, attr: str) -> str:
    value = getattr(row, attr)
    if value is UNKNOWN or attr in row.absent_fields:
        return ABSENT_IN_SOURCE
    return text_of(value)


def _sweep_skewed(read: Any, now: float) -> bool:
    end = read.collected_end
    return end is not None and end - now > SKEW_TOLERANCE_S


def progress_for_view(read: Any, now: float) -> tuple[Any, str | None]:
    """``(progress object, state)`` that the band of ``build_view`` may draw (issue 1099).

    The observer's clock is here, and ``parse_sweep`` has none: a document whose ``generatedAt``
    or ``observedAt`` is more than 30 seconds ahead of ``now`` (or is not a time) is ``invalid``,
    and nothing is drawn while the sweep read itself is skewed (state ``skewed``). The object is
    None whenever the state is not ``ok``; a stale retained object keeps its own ``observedAt``.
    """
    if read is None or read.state != "OK":
        return None, None
    if _sweep_skewed(read, now):
        return None, "skewed"
    progress = getattr(read, "progress", None)
    if progress is None:
        return None, getattr(read, "progress_state", None)
    if not progress_timed(progress, now):
        return None, "invalid"
    return progress, "ok"


def _band_row(w: Any, now: float) -> WorktreeRow:
    changed = iso_to_epoch(w.last_change_at)
    known = [p for p in w.packages if p.state == "ok" and p.tasks is not None]
    milestones = (
        (sum(1 for _, state in w.steps if state == "present"), len(w.steps))
        if w.steps
        else None
    )
    all_known = bool(w.packages) and len(known) == len(w.packages)
    return WorktreeRow(
        key=w.worktree_key,
        label=sanitize(w.label if w.label is not None else (w.worktree_key or "")),
        active=w.active,
        stage_word=w.stage_word,
        stage_index=w.stage_index,
        stage_of=3,
        basis=w.basis,
        reason=w.reason or next((p.reason for p in w.packages if p.reason), None),
        done=sum(p.tasks.complete for p in known) if known else None,
        total=sum(p.tasks.total for p in known) if known else None,
        blocked=sum(p.tasks.blocked for p in known),
        retries=w.retries,
        last_change_at=w.last_change_at,
        last_change_age_seconds=None if changed is None else max(int(now - changed), 0),
        packages=len(w.packages),
        milestones=milestones,
        measurable=w.active is True
        and (all_known or (not w.packages and milestones is not None)),
    )


def _progress_band(read: Any, now: float, max_age: float | None) -> ProgressBand | None:
    """The band of ``build_view``: None unless the read holds a believed progress object.

    The clock rule is ``progress_for_view``. Stale follows the sweep age and ``--sweep-max-age``
    (the same rule as the sweep line), or is set when the collector kept an older object; the
    age counts from the object's own ``observedAt``.
    """
    progress, _state = progress_for_view(read, now)
    if progress is None:
        return None
    rows = tuple(_band_row(w, now) for w in progress.worktrees)
    project = progress.project
    tasks = None if project is None else project.tasks
    active = None if project is None else project.active
    unknown = None if project is None else project.unknown
    awaiting = {
        p.package_key
        for w in progress.worktrees
        for p in w.packages
        if p.phase == "awaiting-final" and p.package_key is not None
    }
    observed = iso_to_epoch(progress.observed_at)
    swept = read.collected_end
    return ProgressBand(
        project=ProjectRow(
            active=active,
            unknown=unknown,
            omitted=None if project is None else project.omitted,
            partial=progress.coverage != "complete",
            done=None if tasks is None else tasks.complete,
            total=None if tasks is None else tasks.total,
            open=None if tasks is None else tasks.open,
            blocked=None if tasks is None else tasks.blocked,
            known=sum(1 for r in rows if r.measurable),
            known_of=None if active is None or unknown is None else active + unknown,
            awaiting_final=len(awaiting),
        ),
        rows=rows,
        age_seconds=None if observed is None else max(int(now - observed), 0),
        stale=bool(read.progress_stale)
        or (max_age is not None and swept is not None and now - swept > max_age),
        coverage=progress.coverage,
        document=progress.document,
    )


def _sweep_age(read: Any, now: float) -> str:
    return (
        "unknown"
        if read.collected_end is None
        else format_age(now - read.collected_end)
    )


def _last_good_usable(
    read: Any, now: float, max_age: float | None, rows: tuple[Row, ...]
) -> bool:
    """The previous good read may be shown only when all of these hold: a limit is set; it is
    a good, unskewed read; it came from the folder the reader resolved now; every Run the
    observer shows (the ``run_id`` of each merged row) equals its recorded ``scope_runs`` as a
    set (a row with an unknown Run is not a string, so it makes the sets differ and drops
    the facts); and its age is under four times the limit."""
    last = read.last_good
    if max_age is None or last is None or last.state != "OK":
        return False
    if _sweep_skewed(last, now) or last.collected_end is None:
        return False
    if last.folder is None or last.folder != read.folder:
        return False
    shown = {r.run_id for r in rows}
    if shown != set(last.scope_runs):
        return False
    return now - last.collected_end < SWEEP_LAST_GOOD_FACTOR * max_age


def _sweep_text(
    read: Any, now: float, max_age: float | None, rows: tuple[Row, ...]
) -> str | None:
    """The one sweep line (screen and inspector); None when no sweep read exists."""
    if read is None:
        return None
    state = read.state
    if state == "NOT_CONFIGURED":
        return "sweep file: not configured"
    if state == "OK":
        if _sweep_skewed(read, now):
            return "sweep file: clock skew"
        text = f"sweep file: age {_sweep_age(read, now)}"
        if max_age is None:
            return f"{text} ({SWEEP_NO_LIMIT})"
        # no stale claim when the age cannot be computed (no collected.end in the file)
        if read.collected_end is not None and now - read.collected_end > max_age:
            return f"{text}, stale"
        return text
    base = (
        "sweep file: none found"
        if state == "ABSENT"
        else f"sweep data unavailable ({read.reason or 'unreadable'})"
    )
    if max_age is None:
        return f"{base}; age unknown ({SWEEP_NO_LIMIT})" if state != "ABSENT" else base
    if read.last_good is None:
        return base if state == "ABSENT" else f"{base}; age unknown"
    if _last_good_usable(read, now, max_age, rows):
        last = read.last_good
        return (
            f"{base}; last good {last.file_name or 'file'}: "
            f"stale (last good, read {_sweep_age(last, now)} ago)"
        )
    return f"{base}; age unknown"


def _sweep_export(
    read: Any, now: float, max_age: float | None
) -> tuple[str, int | None]:
    """(state, age in whole seconds or None) for the export: one of ``SWEEP_STATES``; never
    a reason or any text of the file. Mirrors ``_sweep_text``'s branches."""
    if read is None:
        return "unavailable", None  # no read yet
    if read.state == "NOT_CONFIGURED":
        return "notConfigured", None
    if read.state == "ABSENT":
        return "none", None
    if read.state != "OK":
        return "unavailable", None
    if _sweep_skewed(read, now):
        return "skewed", None
    end = read.collected_end
    if end is None:
        return "ok", None
    age = max(int(now - end), 0)  # within the skew tolerance the age is clamped to 0
    stale = max_age is not None and now - end > max_age
    return ("stale" if stale else "ok"), age


def _row_lifecycle(row: Row, ctx: "_SweepContext | None") -> str | None:
    """The exported lifecycle word of one row: only from the current read (last-good facts are
    never exported) and only one of ``SWEEP_LIFECYCLES``, else "unknown"."""
    if ctx is None or ctx.read is None or ctx.label is not None:
        return "unknown"
    facts = _sweep_outcome(row, ctx.read)[1]
    word = None if facts is None else facts.lifecycle
    return word if word in SWEEP_LIFECYCLES else "unknown"


@dataclass(frozen=True)
class _SweepContext:
    """What the sweep group of every row is built from, once per ``build_view``."""

    read: Any  # the read whose rows are joined; None when there is no usable read
    label: (
        str | None
    )  # "stale (last good, read <age> ago)" when ``read`` is the last good one
    file_line: str  # the stage 1 sweep file line
    observer_rows: int  # the rows the observer collected
    expanded: frozenset = frozenset()  # the collapsible items the person opened
    progress: Any = (
        None  # the believed progress object of ``read`` (``progress_for_view``)
    )
    progress_stale: bool = False  # the band's own stale rule
    old: bool = False  # the joined rows are older than the limit, or the last good read


def _with_progress(
    ctx: _SweepContext, now: float, max_age: float | None
) -> _SweepContext:
    swept = ctx.read.collected_end
    old = bool(ctx.label) or (
        max_age is not None and swept is not None and now - swept > max_age
    )
    ctx = replace(ctx, old=old)
    progress, _state = progress_for_view(ctx.read, now)
    if progress is None:
        return ctx
    stale = old or bool(ctx.read.progress_stale)
    return replace(ctx, progress=progress, progress_stale=stale)


def _sweep_context(
    read: Any,
    sweep_text: str | None,
    now: float,
    max_age: float | None,
    rows: tuple[Row, ...],
    expanded: frozenset = frozenset(),
) -> _SweepContext | None:
    """None when no group is shown: no read, or a folder that is not configured."""
    if read is None or sweep_text is None or read.state == "NOT_CONFIGURED":
        return None
    if (
        read.state == "OK"
    ):  # a stale or skewed read still joins; only its file line says so
        ctx = _SweepContext(read, None, sweep_text, len(rows), expanded)
        return _with_progress(ctx, now, max_age)
    if _last_good_usable(read, now, max_age, rows):
        last = read.last_good
        label = f"stale (last good, read {_sweep_age(last, now)} ago)"
        ctx = _SweepContext(last, label, sweep_text, len(rows), expanded)
        return _with_progress(ctx, now, max_age)
    return _SweepContext(None, None, sweep_text, len(rows), expanded)  # no usable rows


def _item_lines(
    name: str, ctx: _SweepContext, body: str
) -> tuple[tuple[str, str], ...]:
    """One collapsible item: a short line when collapsed, the heading and its text when open."""
    if name not in ctx.expanded:
        key = SWEEP_ITEM_KEYS[name]
        return (("sweep", f"> {name} ({key} to open)"),)
    return (("sweep", f"v {name}"), ("sweep", f"  {body}"))


def _watcher_text(ctx: _SweepContext) -> str:
    """The ask relay's last complete scan and its overdue flag, from the file-level read: the
    same for every row, whatever the join. The line names the ask relay and says the flag was
    computed when the sweep ran."""
    read = ctx.read
    if read is None:
        return f"unavailable ({SWEEP_UNAVAILABLE})"
    suffix = f" ({ctx.label})" if ctx.label else ""
    if read.ask_relay_scan is None:
        return "unavailable (no ask relay scan recorded)" + suffix
    base = f"ask relay: last complete scan {read.ask_relay_scan}, "
    if read.ask_relay_lapsed is True:
        return base + "delivery overdue as of the sweep run" + suffix
    if read.ask_relay_lapsed is False:
        return base + "delivery on time as of the sweep run" + suffix
    return base + "delivery state unknown" + suffix


def _sweep_outcome(row: Row, read: Any) -> tuple[str, Any]:
    """(outcome text, facts or None) of one observer row against the usable rows of the file.

    First match wins: (1) an empty, absent or UNKNOWN dispatch id never joins; (2) a key of the
    sweep rows is matched whatever the row's Run; (3) no key, and the row's Run is empty,
    UNKNOWN or not in the file's ``scope_runs`` (a recorded scope only): outside the scope;
    (4) otherwise no sweep row. ``JOIN_ENABLED`` False skips (2) and (3). Nothing is merged by
    guess: a repeated sweep row id was already dropped by the reader.
    """
    key = row.dispatch_id
    if not isinstance(key, str) or not key or "dispatch_id" in row.absent_fields:
        return SWEEP_NO_ROW, None
    if not JOIN_ENABLED:
        return SWEEP_NO_ROW, None
    facts = read.rows.get(key)
    if facts is not None:
        return "matched", facts
    run = row.run_id
    if read.scope_runs and not (
        isinstance(run, str) and run and run in read.scope_runs
    ):
        return SWEEP_OUTSIDE_SCOPE, None
    return SWEEP_NO_ROW, None


def _known(value: Any) -> str:
    return "unknown" if value is None else str(value)


def _worktree_packages(facts: Any, ctx: _SweepContext) -> tuple[Any, ...]:
    """Every package of the one progress worktree named like the session's worktree
    folder; none when the folder is unknown or zero or two worktrees carry that name."""
    if ctx.progress is None or not facts.worktree_path:
        return ()
    name = facts.worktree_path.rstrip("/").rsplit("/", 1)[-1]
    found = [w for w in ctx.progress.worktrees if w.worktree_key == name]
    return tuple(found[0].packages) if len(found) == 1 else ()


def session_packages(facts: Any, ctx: _SweepContext) -> tuple[Any, ...]:
    """The counted packages among the session worktree's packages."""
    return tuple(
        p
        for p in _worktree_packages(facts, ctx)
        if p.state == "ok" and p.tasks is not None
    )


def _next_step(package: Any) -> str:
    """The first open step after the last done or running one, in plan order. Unknown
    when tasks are not listed: one of them may already be done or running."""
    steps = package.task_steps
    hidden = package.tasks.total - len(steps)
    if hidden > 0:
        return f"unknown ({hidden} more tasks not listed)"
    last = max(
        (i for i, s in enumerate(steps) if s[2] in ("done", "running")), default=-1
    )
    for _id, name, state in steps[last + 1 :]:
        if state == "open":
            return name
    return "unknown"


def _summary_lines(facts: Any, packages: tuple[Any, ...]) -> list[str]:
    """What the task is, what is done and left, and whether it needs the person."""
    if facts.pr_title:
        task = facts.pr_title
    elif facts.issue_number is not None:
        task = f"issue #{facts.issue_number}"
    else:
        task = "unknown"
    out = [f"task: {task}"]
    for p in packages:
        key = f" ({p.package_key})" if len(packages) > 1 else ""
        hidden = max(p.tasks.total - len(p.task_steps), 0)
        more = f" (names cover the first {len(p.task_steps)} tasks)" if hidden else ""
        done = ", ".join(n for _i, n, s in p.task_steps if s == "done")
        left = ", ".join(n for _i, n, s in p.task_steps if s != "done")
        out.append(
            f"done{key}: {p.tasks.complete} of {p.tasks.total} tasks"
            + (f": {done}" if done else "")
            + more
        )
        out.append(
            f"left{key}: {p.tasks.total - p.tasks.complete} tasks"
            + (f": {left}" if left else "")
            + more
        )
    if not packages:
        out += ["done: unknown", "left: unknown"]
    if facts.waiting_kind is not None:
        needs = f"yes ({_known(facts.cls)})"
    else:
        needs = "unknown" if facts.cls in (None, _UNDECIDED_CLASS) else "no"
    return out + [f"needs you: {needs}"]


def _step_lines(packages: tuple[Any, ...]) -> list[str]:
    """Each step by name with its state word, then the next one, per package."""
    out: list[str] = []
    for p in packages:
        if len(packages) > 1:
            out.append(f"package {p.package_key}:")
        out += [f"step {state}: {name}" for _i, name, state in p.task_steps]
        out.append(f"next step: {_next_step(p)}")
    if not any(p.task_steps for p in packages):
        out = ["steps: unknown", "next step: unknown"]
    return out


def _pull_request_text(facts: Any) -> str:
    if facts.pr_number is None:
        return SWEEP_PR_UNKNOWN
    text = f"#{facts.pr_number}"
    if facts.pr_url:
        text += f" {facts.pr_url}"
    return text + (" (draft)" if facts.pr_draft else "")


def _line_facts(row: Row, ctx: "_SweepContext | None") -> tuple[str, ...]:
    """(issue, pull request, lifecycle, phase, state, age mark) of one one-line row. The
    state is the first that applies: blocked, stuck, at-pr, done, running, else unknown."""
    facts = (
        None if ctx is None or ctx.read is None else _sweep_outcome(row, ctx.read)[1]
    )
    stopped = text_of(row.outcome) in ("failed", "stopped")
    if facts is None:
        state = "blocked" if stopped else "unknown"
        return ("-", "-", "unknown", "unknown", state, "")
    packages = session_packages(facts, ctx)
    phases = {p.phase for p in packages}
    if (
        stopped
        or facts.waiting_kind is not None
        or any(p.tasks.blocked for p in packages)
    ):
        state = "blocked"
    elif facts.retry in _HUNG_MARKS:
        state = "stuck"
    elif facts.pr_number is not None:
        state = "at-pr"
    elif facts.lifecycle == "settled" and facts.result in ("succeeded", "partial"):
        state = "done"
    else:
        state = "running" if facts.lifecycle == "running" else "unknown"
    return (
        "-" if facts.issue_number is None else f"#{facts.issue_number}",
        "-" if facts.pr_number is None else f"PR#{facts.pr_number}",
        _known(facts.lifecycle),
        _known(phases.pop() if len(phases) == 1 else None),
        state,
        "stale" if ctx.old or (packages and ctx.progress_stale) else "",
    )


def _sweep_group_lines(
    row: Row, ctx: _SweepContext, items: tuple[tuple[str, str], ...] = ()
) -> tuple[tuple[str, str], ...]:
    """The "sweep" group of the inspector: every field is labelled exactly ``sweep`` and the
    line names its own subject. ``items`` (the collapsible items and the open-session line) go
    before the counts line, which is the last line of the group."""
    suffix = f" ({ctx.label})" if ctx.label else ""
    lines: list[tuple[str, str]] = [("sweep", ctx.file_line)]
    read = ctx.read
    if read is None:
        lines.append(("sweep", SWEEP_UNAVAILABLE))
        counts = (
            f"sweep rows unknown, observer rows {ctx.observer_rows}, sweep cut: unknown"
        )
    else:
        outcome, facts = _sweep_outcome(row, read)
        lines.append(("sweep", f"join: {outcome}{suffix}"))
        if facts is not None:
            issue = (
                "unknown"
                if facts.issue_number is None
                else f"#{facts.issue_number} (from branch name)"
                + (f" {facts.issue_url}" if facts.issue_url else "")
            )
            lines += [
                (
                    "sweep",
                    f"class and rule: {_known(facts.cls)} / {_known(facts.rule)}{suffix}",
                ),
                ("sweep", f"evidence: {_known(facts.evidence)}{suffix}"),
                ("sweep", f"policy: {_known(facts.policy)}{suffix}"),
                (
                    "sweep",
                    f"safe to close reason: {_known(facts.safe_to_close_reason)}{suffix}",
                ),
                ("sweep", f"summary: {_known(facts.summary)}{suffix}"),
                ("sweep", f"lifecycle: {_known(facts.lifecycle)}{suffix}"),
                ("sweep", f"issue: {issue}{suffix}"),
                ("sweep", f"pull request: {_pull_request_text(facts)}{suffix}"),
                ("sweep", f"branch: {_known(facts.branch)}{suffix}"),
                ("sweep", f"worktree path: {_known(facts.worktree_path)}{suffix}"),
            ]
            packages = session_packages(facts, ctx)
            stale = " (stale)" if packages and ctx.progress_stale else suffix
            texts = _summary_lines(facts, packages) + _step_lines(packages)
            left_out = len(_worktree_packages(facts, ctx)) - len(packages)
            if left_out:
                texts.insert(
                    1, f"packages not counted below: {left_out} (facts not usable)"
                )
            lines += [("sweep", f"{text}{stale}") for text in texts]
        lines.append(("sweep", f"dispatch id: {_field(row, 'dispatch_id')}{suffix}"))
        if facts is not None and facts.duplicate_note:
            lines.append(("sweep", f"note: {facts.duplicate_note}{suffix}"))
        counts = (
            f"sweep rows {read.sweep_rows}, observer rows {ctx.observer_rows}, "
            f"sweep cut: {'yes' if read.cut else 'no'}"
        )
    # the recommendation is a fact about one sweep row; the watcher state is about the file
    facts = None if read is None else _sweep_outcome(row, read)[1]
    if read is None:
        rec_body = SWEEP_UNAVAILABLE
    elif facts is None:
        rec_body = _sweep_outcome(row, read)[0]
    else:
        rec_body = _known(facts.recommendation) + suffix
    lines.extend(_item_lines("recommendation", ctx, rec_body))
    lines.extend(_item_lines("watcher state", ctx, _watcher_text(ctx)))
    lines.append(("sweep", OPEN_SESSION_LINE))
    lines.extend(items)
    lines.append(("sweep", counts + suffix))
    return tuple(lines)


def _desk_sweep_fields(row: Row, ctx: _SweepContext) -> tuple[tuple[str, str], ...]:
    """The four sweep fields of the desk (``DESK_SWEEP_LABELS``): the sweep file line, class and
    rule, the summary and the lifecycle word, or the outcome text when there are no facts."""
    suffix = f" ({ctx.label})" if ctx.label else ""
    if ctx.read is None:
        outcome, facts = SWEEP_UNAVAILABLE, None
    else:
        outcome, facts = _sweep_outcome(row, ctx.read)
    if facts is None:
        return (
            (DESK_SWEEP_LABELS[0], ctx.file_line),
            (DESK_SWEEP_LABELS[1], outcome + suffix),
            (DESK_SWEEP_LABELS[2], "unknown"),
            (DESK_SWEEP_LABELS[3], "unknown"),
        )
    return (
        (DESK_SWEEP_LABELS[0], ctx.file_line),
        (DESK_SWEEP_LABELS[1], f"{_known(facts.cls)} / {_known(facts.rule)}{suffix}"),
        (DESK_SWEEP_LABELS[2], _known(facts.summary) + suffix),
        (DESK_SWEEP_LABELS[3], _known(facts.lifecycle) + suffix),
    )


def _inspector(
    row: Row,
    result: Any,
    snapshot: Any,
    sweep_text: str | None = None,
    sweep_group: tuple[tuple[str, str], ...] | None = None,
) -> tuple[tuple[str, str], ...]:
    lines: list[tuple[str, str]] = [
        ("dispatchId", _field(row, "dispatch_id")),
        ("taskId", _field(row, "task_id")),
        ("runId", _field(row, "run_id")),
        ("workerState", _field(row, "worker_state")),
        ("dispatchStatus", _field(row, "dispatch_status")),
        ("terminalState", _field(row, "terminal_state")),
        ("projection.outcome", _field(row, "outcome")),
        ("projection.nextAction.kind", _field(row, "next_action_kind")),
        ("resource.worktreeId", _field(row, "worktree_id")),
        ("resource.ownerDispatchId", _field(row, "owner_dispatch_id")),
        ("resource.originDispatchId", _field(row, "origin_dispatch_id")),
        ("projection.host.id", _field(row, "host_id")),
        ("projection.workspace.id", _field(row, "workspace_id")),
        ("projection.stage.worker (worker-reported)", _field(row, "stage_worker")),
        ("projection.stage.dispatch (worker-reported)", _field(row, "stage_dispatch")),
        ("projection.stage.activity (worker-reported)", _field(row, "stage_activity")),
        ("projection.stage.detail (worker-reported)", _field(row, "stage_detail")),
        ("unrecognised keys", f"{row.unrecognised_keys} unrecognised keys"),
    ]
    if getattr(result, "question_state", "OFF") != "OFF":
        # With the questions on the desk shows the worktree short; the full note lives here.
        lines.insert(9, ("worktree note", DESK_WORKTREE_NOTE))
    flags = row.flags + (() if row.reobserved else ("not reobserved",))
    if flags:
        lines.append(("flags", ", ".join(flags)))
    # The strip no longer carries these two (decision D-16): they live with the row detail.
    runs = (
        {r.run_id for r in snapshot.rows if r.run_id is not UNKNOWN}
        if snapshot
        else set()
    )
    unknown_runs = (
        sum(1 for r in snapshot.rows if r.run_id is UNKNOWN) if snapshot else 0
    )
    lines.append(
        ("source counts", _source_counts_text(snapshot)[len("source counts: ") :])
    )
    if snapshot is not None:
        lines.append(("runs seen", aggregate(len(runs), unknown_runs)))
    if sweep_group is not None:  # the group starts with the sweep file line
        lines.extend(sweep_group)
    lines.extend((fact, UNAVAILABLE) for fact in UNAVAILABLE_FACTS)
    if sweep_text is not None and sweep_group is None:
        lines.append(("sweep", sweep_text))
    if snapshot is not None:
        lines.extend(("source warning", warning) for warning in snapshot.warnings)
    if result.diagnostic:
        lines.append(("last poll error (sanitized)", result.diagnostic))
    return tuple(lines)


def _next_action_text(row: Row) -> str:
    value = row.next_action_kind
    if value is UNKNOWN or not str(value).strip():
        return "unknown"  # absent or blank
    return text_of(value)


def _row_view(
    row: Row,
    *,
    result: Any,
    snapshot: Any,
    clock: Any,
    selected: bool,
    changed: bool,
    mode: str,
    force_not_reobserved: bool = False,
    sweep_text: str | None = None,
    sweep_ctx: _SweepContext | None = None,
    sweep_shown: bool = False,
) -> RowView:
    stamp = parse_timestamp(row.evidence_last_observed_at)
    age = "unknown" if stamp is None else format_age(clock.wall() - stamp)
    frozen = bool(row.fixture_frozen) and mode == "fixture"
    flags = (
        ((FROZEN_MARKER,) if frozen else ())
        + row.flags
        + (() if row.reobserved and not force_not_reobserved else ("not reobserved",))
    )
    return RowView(
        identity=row.identity,
        dispatch_id=text_of(row.dispatch_id),
        run=text_of(row.run_id),
        worker_state=text_of(row.worker_state),
        dispatch_status=text_of(row.dispatch_status),
        terminal_state=text_of(row.terminal_state),
        outcome=text_of(row.outcome),
        next_action=_next_action_text(row),
        liveness=f"{text_of(row.liveness_verdict)} ({text_of(row.liveness_source)})",
        evidence_age=age,
        flags=flags,
        changed=changed,
        frozen=frozen,
        historical=is_historical(row),
        selected=selected,
        inspector=_inspector(
            row,
            result,
            snapshot,
            sweep_text,
            None if sweep_ctx is None else _sweep_group_lines(row, sweep_ctx),
        ),
        raw=row,
        sweep_lifecycle=_row_lifecycle(row, sweep_ctx) if sweep_shown else None,
        line=_line_facts(row, sweep_ctx),
    )


def _matches(view: RowView, text: str) -> bool:
    if not text:
        return True
    cells = (
        view.dispatch_id,
        view.run,
        view.worker_state,
        view.dispatch_status,
        view.terminal_state,
        view.outcome,
        view.next_action,
        view.liveness,
    )
    return text.lower() in " ".join(cells).lower()


def _scope_text(snapshot: Any) -> tuple[str, bool]:
    scope = snapshot.scope if snapshot is not None else UNKNOWN
    source = scope.get("source") if isinstance(scope, dict) else None
    if not isinstance(source, str) or not source:
        return "scope unknown", False
    return f"scope={source}", source == "bound"


def _partial_text(coverage: Coverage) -> str | None:
    if not coverage.partial:
        return None
    total = coverage.reported_total
    reported = f"reported {total}" if isinstance(total, int) else "reported unknown"
    error = coverage.stopped_by_error
    if coverage.empty_page is not None:
        return f"PARTIAL (empty page {coverage.empty_page})"
    if error == "cursor-stalled":
        return f"PARTIAL (cursor missing or not advancing, page {coverage.pages_read})"
    if error == "cursor-rejected":
        return f"PARTIAL (cursor rejected, page {coverage.pages_read})"
    if error is not None:
        return f"PARTIAL ({code_label(error)}, page {coverage.pages_read})"
    return f"PARTIAL: collected {coverage.collected} of {reported} ({PARTIAL_CAP_TEXT})"


def _collected_text(coverage: Coverage | None) -> str:
    """The ``collected n / reported T`` text."""
    if coverage is None:
        return "collected unknown / reported unknown"
    known = [t for t in coverage.page_totals if isinstance(t, int)]
    if coverage.total_changed:
        reported = f"reported {known[0]}-{known[-1]} (changed during read)"
    elif isinstance(coverage.reported_total, int):
        reported = f"reported {coverage.reported_total}"
        if coverage.pages_read > 1:
            reported += f" (page {coverage.pages_read})"
    else:
        reported = "reported unknown"
    text = f"collected {coverage.collected} / {reported}"
    if coverage.mismatch and not coverage.total_changed:
        text += " (mismatch)"
    return text


def _freshness(result: Any, clock: Any, state: str) -> tuple[str, str | None]:
    age = (
        None
        if result.last_success_mono is None
        else format_age(clock.monotonic() - result.last_success_mono)
    )
    if state == "NOT_AVAILABLE":
        return f"worker-list {NOT_AVAILABLE_TEXT}", None
    if state == "NOT_POLLED":
        return "worker-list NOT POLLED", None
    if state == "FAILED":
        cell = f"worker-list FAILED ({code_label(result.code)})"
    else:
        cell = f"worker-list {state}"
    return (f"{cell} {age}" if age else cell), age


def _meta(
    result: Any, snapshot: Any, coverage: Coverage | None, state: str, clock: Any
) -> SnapshotMeta:
    status = {"OK": "OK", "STALE": "STALE", "FAILED": "ERROR"}.get(state, "UNKNOWN")
    observed = (
        UNKNOWN
        if result.last_success_wall is None
        else format_utc_iso(result.last_success_wall)
    )
    return SnapshotMeta(
        cycle=result.cycle,
        generated_at=format_utc_iso(clock.wall()),
        producer_name=PRODUCER_NAME,
        producer_version=__version__,
        namespace=result.namespace,
        source_status=status,
        source_observed_at=observed,
        source_error=result.code if status == "ERROR" else None,
        has_more=snapshot.has_more if snapshot is not None else UNKNOWN,
        total=snapshot.total if snapshot is not None else UNKNOWN,
        limit=snapshot.limit if snapshot is not None else UNKNOWN,
        scope=snapshot.scope if snapshot is not None else UNKNOWN,
        counts=snapshot.counts if snapshot is not None else UNKNOWN,
        collection_state=coverage.state if coverage is not None else None,
        collection_collected=coverage.collected if coverage is not None else None,
        collection_changed_during_read=coverage.total_changed
        if coverage is not None
        else None,
        collection_duplicates_ignored=coverage.duplicates
        if coverage is not None
        else None,
    )


def _source_counts_text(snapshot: Any) -> str:
    counts = snapshot.counts if snapshot is not None else UNKNOWN
    if not isinstance(counts, dict):
        return "source counts: unknown"
    parts = [
        f"{key} {text_of(counts[key]) if key in counts else 'unknown'}"
        for key in SOURCE_COUNT_KEYS
    ]
    return "source counts: " + " / ".join(parts)


def _questions_panel(
    result: Any, clock: Any, selected_question: tuple | None = None
) -> QuestionsPanel | None:
    """The coordinator-questions panel, or None when the question source is off."""
    qstate = getattr(result, "question_state", "OFF")
    if qstate == "OFF":
        return None
    run = result.question_run if result.question_run else "unknown"
    retained = result.questions
    last = result.question_last_success_mono
    age = None if last is None else format_age(clock.monotonic() - last)
    code = result.question_code if qstate == "FAILED" else None
    if qstate == "NOT_POLLED":
        state = "PENDING"
    elif qstate == "FAILED":
        state = "FAILED"
    elif last is None or clock.monotonic() - last >= STALE_SECONDS:
        state = "STALE"
    else:
        state = "OK"

    state_lines: list[str] = []
    # Wall time of the last good read, for the "list as of" line (display only).
    as_of = (
        None
        if last is None
        else format_local(
            clock.wall() - (clock.monotonic() - last), clock.local_tz(), "%H:%M:%S"
        )
    )
    cell_state = ""
    if state == "PENDING":
        state_lines.append(QUESTIONS_PENDING)
        status = QUESTIONS_PENDING
        cell = "not read yet"
    elif state == "FAILED":
        # The two fence codes read as the source codes (hyphens kept); others as code_label.
        label = code if code in QUESTIONS_FENCE_CODES else code_label(code)
        cell_state = f"FAILED ({label})"
        state_lines.append(f"question read: {cell_state}" + (f" {age}" if age else ""))
        if as_of:
            state_lines.append(f"list as of {as_of} (last good read)")
        if code in QUESTIONS_FENCE_CODES:
            state_lines.append(QUESTIONS_NOT_HELD)
            state_lines.append(QUESTIONS_ACTION.format(run=run))
        status = cell_state
        cell = cell_state
    elif state == "STALE":
        cell_state = f"STALE {age or 'never'}"
        state_lines.append(f"question read: {cell_state}")
        if as_of:
            state_lines.append(f"list as of {as_of} (last good read)")
        status = cell_state
        cell = cell_state
    else:
        cell_state = f"OK {age or '0s'}"
        state_lines.append(f"question read: {cell_state}")
        status = f"last read {cell_state}"
        cell = cell_state
    header_cell = f"coordinator questions {cell} (one Run {run})"
    screen_cell = f"questions {cell}"

    if retained is None:
        open_total: Any = UNKNOWN
        open_text = "unknown (no question read yet)"
        lines: tuple[QuestionLine, ...] = ()
        count_retained = evicted = 0
        window_full = False
    else:
        open_total = UNKNOWN if retained.evicted else retained.open_total
        open_text = retained.open_total_text
        if retained.evicted:
            open_text += f" (retained {retained.retained})"
        elif retained.window_full:
            # exactly 100 rows came back: older questions may be missing, so "at least"
            open_text = f"{retained.open_total}+ (window full)"
        elif state in ("OK", "STALE") and not retained.records:
            open_text = QUESTIONS_EMPTY_COUNT
        count_retained, evicted = retained.retained, retained.evicted
        window_full = retained.window_full
        built = []
        for record in retained.records:
            q = record.question
            epoch = q.created_epoch
            if epoch is UNKNOWN:
                seconds: Any = UNKNOWN
                shown_age = "unknown"
            elif clock.wall() - epoch < 0:
                seconds, shown_age = UNKNOWN, QUESTIONS_AGE_SKEW
            else:
                seconds = clock.wall() - epoch
                shown_age = format_age(seconds)
            # State first, then the subject: only the end of a line is ever clipped.
            lead = [shown_age]
            if not record.in_window:
                lead.append(f"[{record.status_text}]")
            # R3: the payload question replaces the subject on screen only (text stays subject).
            ask = q.ask if isinstance(q.ask, str) and q.ask.strip() else ""
            shown = strip_hex(ask or text_of(q.subject))
            built.append(
                QuestionLine(
                    qid=text_of(q.qid),
                    text="  ".join(lead + [text_of(q.subject), QUESTIONS_REASON]),
                    record_line="  ".join(lead + [QUESTIONS_REASON]),
                    row_text="  ".join(lead + [strip_hex(text_of(q.subject))]),
                    created_at=q.created_at,
                    age_seconds=seconds,
                    in_window=record.in_window,
                    screen_text="  ".join(lead + [shown, QUESTIONS_REASON]),
                    ask=ask,
                    dispatch_id=q.dispatch_id if isinstance(q.dispatch_id, str) else "",
                    link=q.link,
                    selected=selected_question is not None
                    and record.key == selected_question,
                    key=record.key,
                    age_text=shown_age,
                    lead="  ".join(lead),
                    shown=shown,
                )
            )
        lines = tuple(built)
    counts_line = f"{QUESTIONS_COUNT_LABEL}: {open_text} | {QUESTIONS_CLOSED}"
    screen_counts_line = (
        f"{QUESTIONS_COUNT_SHORT}: {open_text} | {QUESTIONS_CLOSED_SCREEN}"
    )

    notes: list[str] = []
    read = result.question_read
    if read is not None:
        for count, label in (
            (read.contradictory_rows, "contradictory rows ignored"),
            (read.malformed_rows, "malformed rows skipped"),
            (read.duplicates, "duplicate rows ignored"),
            (read.identity_unknown_rows, "rows with identity unknown not retained"),
        ):
            if count:
                notes.append(f"{count} {label}")
        if read.raw_count == 0 and retained is not None and retained.records:
            notes.append(QUESTIONS_LATEST_EMPTY)  # old rows under an empty latest read
    empty_text = (
        QUESTIONS_EMPTY
        if state in ("OK", "STALE") and retained is not None and not lines
        else None
    )
    since = result.question_retention_wall
    hhmm = format_local(
        clock.wall() if since is None else since, clock.local_tz(), "%H:%M"
    )
    summary = (
        f"coordinator questions: {QUESTIONS_COUNT_LABEL} {open_text}; {status}; "
        f"one Run only: {run}; best effort, coverage unknown"
    )
    return QuestionsPanel(
        run_id=run,
        state=state,
        code=code,
        title=QUESTIONS_TITLE,
        run_line=f"one Run only: {run}",
        disclosure=QUESTIONS_DISCLOSURE,
        state_lines=tuple(state_lines),
        counts_line=counts_line,
        caveat_line=QUESTIONS_NO_MARKER,
        header_cell=header_cell,
        lines=lines,
        empty_text=empty_text,
        window_full_text=QUESTIONS_WINDOW_FULL if window_full else None,
        notes=tuple(notes),
        retention_line=QUESTIONS_RETENTION.format(hhmm=hhmm),
        summary=summary,
        replaces_gap=qstate in ("OK", "FAILED"),
        open_total=open_total,
        retained=count_retained,
        evicted=evicted,
        window_full=window_full,
        screen_cell=screen_cell,
        screen_counts_line=screen_counts_line,
        count_figure=open_text.split(" ", 1)[0],
    )


def _desk(
    panel: QuestionsPanel | None,
    selected: tuple | None,
    all_rows: tuple[RowView, ...],
    *,
    has_snapshot: bool,
    partial: bool,
    worker_state: str,
    as_of: str,
    sweep_ctx: _SweepContext | None = None,
    votes: Mapping | None = None,
) -> DeskView | None:
    """The Decision Desk, or None unless the link is on and a question is selected (R3).

    The join is exact: the question's verified ``dispatch_id`` against ``raw.dispatch_id`` of a
    collected row. The worktree id is shown as evidence about that one session; no other
    session is ever listed or counted from it (AC-7).
    """
    if panel is None or selected is None or not panel.link_on:
        return None
    line = next((ln for ln in panel.lines if ln.key == selected), None)
    if line is None:  # evicted from the retained set: the identity stays selected
        qid = text_of(selected[-1]) if selected else "unknown"
        return DeskView(qid, "", "", "", (), (DESK_EVICTED.format(qid=qid),))
    notes: list[str] = []
    fields: tuple[tuple[str, str], ...] = ()
    if line.link == "linked":
        row = next(
            (rv for rv in all_rows if rv.raw.dispatch_id == line.dispatch_id), None
        )
        if row is not None:
            fields = (
                ("dispatchId", row.dispatch_id),
                ("workerState", row.worker_state),
                ("dispatchStatus", row.dispatch_status),
                ("terminalState", row.terminal_state),
                ("outcome", row.outcome),
                ("nextAction.kind", row.next_action),
                ("liveness", row.liveness),
                ("evidence age", row.evidence_age),
                ("resource.worktreeId", _field(row.raw, "worktree_id")),
            )
            if sweep_ctx is not None:  # only with the sweep shown (a stage 2 addition)
                fields += _desk_sweep_fields(row.raw, sweep_ctx)
            notes.append(DESK_WORKTREE_NOTE)
            if not row.raw.reobserved:
                notes.append(DESK_NOT_REOBSERVED)
        elif not has_snapshot:
            notes.append(DESK_NO_READ)
        else:
            notes.append(DESK_NOT_FOUND)
            if partial:
                notes.append(DESK_PARTIAL)
        if has_snapshot and worker_state in ("STALE", "FAILED"):
            notes.append(f"worker list {worker_state}; values as of {as_of}")
    else:
        notes += [DESK_UNKNOWN_SCOPE, line.link]
    return DeskView(
        qid=line.qid,
        age_text=line.age_text,
        ask=strip_hex(line.ask).strip() or DESK_NO_TEXT,
        link=line.link,
        session_fields=fields,
        notes=tuple(notes),
        vote_line=DESK_VOTE_LINES[(votes or {}).get(selected)],
    )


def _changes(rows: tuple[Row, ...], session: Session) -> tuple[frozenset, int]:
    """(identities of rows to star, k for ``changed since``): added, removed or changed rows."""
    baseline = session.baseline
    if baseline is None:
        return frozenset(), 0
    current = {
        r.identity: r for r in rows if not r.identity_unknown
    }  # no identity, no tracking
    flagged = {
        i
        for i, r in current.items()
        if i not in baseline or baseline[i] != change_key(r)
    }
    removed = sum(1 for i in baseline if i not in current)
    return frozenset(flagged), len(flagged) + removed


def build_view(
    result: Any,
    session: Session,
    clock: Any,
    sweep_max_age: float | None = None,
    show_sweep: bool = False,
) -> View:
    """Pure: the same inputs always give an equal ``View``. ``result`` is a ``CycleResult``.

    ``sweep_max_age`` is the ``--sweep-max-age`` limit in seconds (None: no limit).
    ``show_sweep`` switches the sweep line on (the commands do); off, the screen is the
    recorded release-1 and link-off surface, byte for byte."""
    snapshot = result.snapshot
    coverage = result.coverage
    state = source_state(result, clock)
    rows: tuple[Row, ...] = snapshot.rows if snapshot is not None else ()
    tz = clock.local_tz()
    mode = result.mode

    scope_text, bound = _scope_text(snapshot)
    as_of = (
        "never"
        if result.last_success_wall is None
        else format_local(result.last_success_wall, tz, "%H:%M:%S")
    )
    banner = (
        f"SYNTHETIC FIXTURE {result.fixture_variant}, not Orca data"
        if mode == "fixture"
        else None
    )
    header_parts = ["ORCA OBSERVER", f"mode={mode}"]
    if banner:
        header_parts.append(banner)
    header_parts.append(scope_text)
    if bound:
        header_parts.append("one Run only")
    header_parts.append(f"as of {as_of}")
    header1 = "  ".join(header_parts)
    # Screen only: no ``mode=`` and no ``as of`` (the strip says how fresh each source is).
    screen_header1 = "  ".join(
        part
        for part in header_parts
        if not part.startswith("mode=") and not part.startswith("as of ")
    )

    fresh_cell, age = _freshness(result, clock, state)
    panel = _questions_panel(result, clock, session.selected_question)
    # The questions cell uses the same state words as the worker-list cell (F07).
    messages_cell = MESSAGES_CELL if panel is None else panel.header_cell
    cells = [fresh_cell, messages_cell]
    if snapshot is not None and snapshot.warnings:
        cells.append(f"source warnings: {len(snapshot.warnings)} (inspector)")
    if result.code == "overrun":
        cells.append(f"cycle overran ({int(result.duration)}s)")
    header2 = "  ".join(cells)
    sweep_read = getattr(result, "sweep", None)
    sweep_text = (
        _sweep_text(sweep_read, clock.wall(), sweep_max_age, rows)
        if show_sweep
        else None
    )
    export_sweep = (
        _sweep_export(sweep_read, clock.wall(), sweep_max_age) if show_sweep else None
    )
    sweep_ctx = (
        _sweep_context(
            sweep_read,
            sweep_text,
            clock.wall(),
            sweep_max_age,
            rows,
            session.expanded,
        )
        if show_sweep
        else None
    )
    screen_header2 = "  ".join(
        [
            panel.screen_cell if panel is not None and c == messages_cell else c
            for c in cells
        ]
        + ([sweep_text] if sweep_text is not None else [])
    )

    collected_text = _collected_text(coverage)
    tokens = [CountsToken(collected_text, True)]
    partial = _partial_text(coverage) if coverage is not None else None
    if partial:
        tokens.append(CountsToken(partial, True))
    tokens.append(CountsToken(scope_text, True))
    tokens.append(CountsToken(_source_counts_text(snapshot), False))
    if snapshot is not None:
        runs = {r.run_id for r in rows if r.run_id is not UNKNOWN}
        unknown_runs = sum(1 for r in rows if r.run_id is UNKNOWN)
        tokens.append(
            CountsToken(f"runs seen: {aggregate(len(runs), unknown_runs)}", False)
        )
    tokens.append(CountsToken(f"SETTLED {UNAVAILABLE}", False))
    tokens.append(CountsToken(f"POLICY FROZEN {UNAVAILABLE}", False))
    tokens.append(CountsToken("cost unavailable", False))
    screen_tokens = [CountsToken(collected_text, True)]
    if partial:
        screen_tokens.append(CountsToken(partial, True))
    screen_tokens.append(CountsToken(NO_SOURCE_TOKEN, False, dim=True))
    source_counts = _source_counts_text(snapshot)
    if not source_counts.endswith("unknown"):  # unknown counts are in the inspector
        screen_tokens.append(CountsToken(source_counts, False))

    flagged, changed_k = _changes(rows, session)
    changes_line = None
    if session.baseline is not None and session.mark_wall_time is not None:
        hhmm = format_local(session.mark_wall_time, tz, "%H:%M")
        changes_line = f"changed since {hhmm} ({changed_k})"
        if not session.marked:
            changes_line = f"new baseline at {hhmm} (observer started) | {changes_line}"

    def make(row: Row, **extra: Any) -> RowView:
        return _row_view(
            row,
            result=result,
            snapshot=snapshot,
            clock=clock,
            selected=row.identity == session.selected,
            changed=row.identity in flagged,
            mode=mode,
            sweep_text=sweep_text,
            sweep_ctx=sweep_ctx,
            sweep_shown=export_sweep is not None,
            **extra,
        )

    source_order = tuple(make(r) for r in rows)
    all_rows = tuple(sorted(source_order, key=lambda rv: _sort_key(rv.raw)))
    matching = tuple(rv for rv in source_order if _matches(rv, session.filter_text))
    hidden_historical = (
        0 if session.show_historical else sum(1 for rv in matching if rv.historical)
    )
    visible = tuple(
        rv for rv in matching if session.show_historical or not rv.historical
    )

    filter_line = None
    if session.filter_text:
        filter_line = f"filter {session.filter_text}: {len(matching)} of {len(source_order)} collected"
    duplicates = coverage.duplicates if coverage is not None else 0

    selected_view = next(
        (rv for rv in source_order if rv.identity == session.selected), None
    )
    selection_note = None
    placeholder = False
    if (
        selected_view is None
        and session.selected is not None
        and session.selected_row is not None
    ):
        selected_view = make(session.selected_row, force_not_reobserved=True)
        placeholder = True
    if selected_view is not None and (placeholder or not selected_view.raw.reobserved):
        # Gone from the source window, or read in an earlier cycle only: stays selected.
        selection_note = (
            f"selected {selected_view.dispatch_id} no longer in source window"
        )

    if rows:
        ledger_empty: tuple[str, ...] = ()
    elif result.last_success_mono is None:
        ledger_empty = (NO_READ_YET,)
    else:
        ledger_empty = (EMPTY_NOTICE, f"worker-list returned 0 workers in {scope_text}")

    return View(
        mode=mode,
        variant=result.fixture_variant,
        meta=_meta(result, snapshot, coverage, state, clock),
        source_state=state,
        as_of=as_of,
        scope_text=scope_text,
        synthetic_banner=banner,
        header1=header1,
        header2=header2,
        freshness_cells=tuple(cells),
        poll_age=age,
        counts_tokens=tuple(tokens),
        collected_text=collected_text,
        gap_notice=panel.summary
        if panel is not None and panel.replaces_gap
        else GAP_NOTICE,
        ledger_title=LEDGER_TITLE,
        ledger_empty=ledger_empty,
        changes_line=changes_line,
        filter_line=filter_line,
        historical_note=f"{hidden_historical} historical hidden (h)"
        if hidden_historical
        else None,
        duplicates_note=f"{duplicates} duplicate rows ignored" if duplicates else None,
        selection_note=selection_note,
        all_rows=all_rows,
        visible_rows=visible,
        selected=selected_view,
        focus=session.focus,
        filter_text=session.filter_text,
        show_historical=session.show_historical,
        inspector=selected_view.inspector
        if session.focus == "inspector" and selected_view is not None
        else None,
        help_line=KEYS_LINE
        if panel is None
        else (QUESTIONS_LINK_KEYS_LINE if panel.link_on else QUESTIONS_KEYS_LINE),
        inspector_scroll=session.inspector_scroll,
        lines_view=session.lines_view,
        screen_header2=screen_header2,
        screen_header1=screen_header1,
        screen_counts_tokens=tuple(screen_tokens),
        sweep_text=sweep_text,
        sweep_keys=sweep_ctx is not None,
        inspector_help=INSPECTOR_HELP if sweep_ctx is None else INSPECTOR_HELP_SWEEP,
        sweep_state=None if export_sweep is None else export_sweep[0],
        sweep_age_seconds=None if export_sweep is None else export_sweep[1],
        progress=(
            _progress_band(sweep_read, clock.wall(), sweep_max_age)
            if show_sweep
            else None
        ),
        questions=panel,
        desk=_desk(
            panel,
            session.selected_question,
            all_rows,
            has_snapshot=snapshot is not None,
            partial=bool(partial),
            worker_state=state,
            as_of=as_of,
            sweep_ctx=sweep_ctx,
            votes=session.votes,
        ),
    )


# -- session transitions: the only two ways a Session changes (AD-15) -----------------------


class Effect(Enum):
    """What the loop must do after a key; no effect ever reaches Orca."""

    NONE = "none"
    EXPORT = "export"
    QUIT = "quit"
    VOTE_YES = "vote_yes"  # a local file write for the selected question
    VOTE_NO = "vote_no"


def _baseline_of(rows: Any) -> dict:
    return {r.identity: change_key(r) for r in rows if not r.identity_unknown}


def apply_cycle(session: Session, result: Any, clock: Any) -> Session:
    """A new cycle arrived: take the baseline on the first successful look, refresh the selection."""
    snapshot = result.snapshot
    changes: dict[str, Any] = {}
    if (
        session.baseline is None
        and snapshot is not None
        and result.last_success_mono is not None
    ):
        changes.update(
            baseline=_baseline_of(snapshot.rows),
            mark_wall_time=clock.wall(),
            marked=False,
        )
    if snapshot is not None and session.selected is not None:
        fresh = next((r for r in snapshot.rows if r.identity == session.selected), None)
        if fresh is not None:
            changes["selected_row"] = fresh  # last-known values follow the source
    return replace(session, **changes)


def _move(session: Session, view: View, step: int) -> Session:
    rows = view.visible_rows
    if not rows:
        return replace(session)
    index = next(
        (i for i, r in enumerate(rows) if r.identity == session.selected), None
    )
    if index is None:  # nothing selected, or the selection is not in the list
        target = 0 if step > 0 else len(rows) - 1
    else:
        target = min(max(index + step, 0), len(rows) - 1)
    row = rows[target]
    return replace(
        session, selected=row.identity, selected_row=row.raw, inspector_scroll=0
    )


def _move_question(session: Session, panel: QuestionsPanel, step: int) -> Session:
    """``n`` (step 1) and ``p`` (-1): oldest first, stopping at the ends; none selected starts at an end."""
    keys = [line.key for line in panel.lines]
    index = (
        keys.index(session.selected_question)
        if session.selected_question in keys
        else None
    )
    if index is None:  # nothing selected, or the selection left the retained set
        target = 0 if step > 0 else len(keys) - 1
    else:
        target = min(max(index + step, 0), len(keys) - 1)
    return replace(session, selected_question=keys[target], inspector_scroll=0)


def inspector_line_bound(fields: tuple[tuple[str, str], ...]) -> int:
    """An upper bound on the wrapped inspector lines at the narrowest width (80 columns).

    The view knows no width, so the scroll limit uses this; the renderer clamps to the real
    count, so an overshoot only costs a press or two of ``u`` at the end.
    """
    return sum(-(-(len(label) + 2 + len(value)) // 60) or 1 for label, value in fields)


def _filter_key(session: Session, key: Key) -> Session:
    if key.name == "text":
        return replace(session, filter_text=session.filter_text + key.char)
    if key.name == "backspace":
        return replace(session, filter_text=session.filter_text[:-1])
    if key.name in ("enter", "escape"):
        return replace(session, focus="list")
    return replace(session)  # arrows and the rest do nothing while typing


def apply_key(
    session: Session, key: Key, view: View, clock: Any
) -> tuple[Session, Effect]:
    """One key press. Keys change the session only; there is no refresh key and none reaches Orca."""
    if key.name == "ctrl_c":
        return replace(session), Effect.QUIT
    if session.focus == "filter":
        return _filter_key(session, key), Effect.NONE
    name = key.name
    char = key.char if name == "text" else ""
    inspecting = session.focus == "inspector"
    if name == "up" or char == "k":
        return _move(session, view, -1), Effect.NONE
    if name == "down" or char == "j":
        return _move(session, view, 1), Effect.NONE
    if inspecting and char in ("d", "u") and view.inspector:
        step = INSPECTOR_SCROLL_STEP if char == "d" else -INSPECTOR_SCROLL_STEP
        top = session.inspector_scroll + step
        top = min(max(top, 0), max(inspector_line_bound(view.inspector) - 1, 0))
        return replace(session, inspector_scroll=top), Effect.NONE
    if inspecting and view.sweep_keys and char in ("r", "w", "x"):
        if char == "x":  # collapse all
            return replace(session, expanded=frozenset()), Effect.NONE
        item = "recommendation" if char == "r" else "watcher state"
        return replace(session, expanded=session.expanded ^ {item}), Effect.NONE
    if char == "q":
        return replace(session), Effect.QUIT
    if char == "e":
        return replace(session), Effect.EXPORT
    if char == "v" and not inspecting:
        return replace(session, lines_view=not session.lines_view), Effect.NONE
    if char == "m":
        rows = tuple(rv.raw for rv in view.all_rows)
        return (
            replace(
                session,
                baseline=_baseline_of(rows),
                mark_wall_time=clock.wall(),
                marked=True,
            ),
            Effect.NONE,
        )
    if name == "escape" and inspecting:
        return replace(session, focus="list", inspector_scroll=0), Effect.NONE
    if not inspecting:
        panel = view.questions
        if panel is not None and panel.link_on and panel.lines:  # R3: list focus only
            if char in ("n", "p"):
                return _move_question(
                    session, panel, 1 if char == "n" else -1
                ), Effect.NONE
            if char in ("y", "x") and any(
                line.key == session.selected_question for line in panel.lines
            ):
                effect = Effect.VOTE_YES if char == "y" else Effect.VOTE_NO
                return replace(session), effect
            if name == "escape" and session.selected_question is not None:
                return replace(session, selected_question=None), Effect.NONE
        if name == "enter" and view.selected is not None:
            return replace(session, focus="inspector", inspector_scroll=0), Effect.NONE
        if char == "/":
            return replace(session, focus="filter"), Effect.NONE
        if char == "h":
            return replace(
                session, show_historical=not session.show_historical
            ), Effect.NONE
    return replace(session), Effect.NONE
