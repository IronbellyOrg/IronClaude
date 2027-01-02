"""Frozen data model for the read-only ``superclaude sweep`` (DESIGN section 7.2).

Every type is a frozen dataclass; collections are tuples. Class and state names
are plain ``str`` constants collected in tuples and printed as they are. Times
are aware UTC ``datetime`` values (parsed by ``probes.parse_time``). Only the
standard library is imported, and no type from ``superclaude.contracts`` is
redeclared here (DESIGN line 219).
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import TYPE_CHECKING

from .scope import ProjectScope

if TYPE_CHECKING:  # annotation only: the data model imports no type at run time
    from superclaude.contracts.progress import WorktreeFacts

JSON_SCHEMA_VERSION = 1
COMPACT_SCHEMA_VERSION = 2  # the short object ``sweep run`` prints (issue 939)

# The repositories (lower-cased ``owner/name``) whose open pull requests are read and whose rows
# get links. ``SUPERCLAUDE_SWEEP_REPOS`` (comma separated) replaces the default.
DEFAULT_REPO = "ironbellyorg/ironclaude"
REPOS_VARIABLE = "SUPERCLAUDE_SWEEP_REPOS"


def watched_repos() -> frozenset[str]:
    values = os.environ.get(REPOS_VARIABLE, "").split(",")
    named = frozenset(v.strip().lower() for v in values if v.strip())
    return named or frozenset({DEFAULT_REPO})


# The progress value of a row (issue 1599), measured from the session's last reply, or from the
# Dispatch start for a live but silent row with no reply read: ``quiet`` when that is more than
# QUIET_AFTER_S seconds old or the row is live but silent, ``advancing`` when it is not,
# ``unknown`` when it cannot be said.
# ``quiet`` is a request to inspect, never a stall proof. The 45 minutes are the cap of
# Deadline W in "Liveness supervision" of WORKER-CONTRACT.md.
PROGRESS_ADVANCING = "advancing"
PROGRESS_QUIET = "quiet"
PROGRESS_UNKNOWN = "unknown"
QUIET_AFTER_S = 45 * 60
# Looked for in the shell calls of a session log (issue 1699), never run; kept out of ``probes``,
# whose source holds no write verb even as a string.
WORKER_START_MARK = "worker-start"

# Shared by ``probes`` (which reads a contract through a row's report folder) and
# ``classify`` (which attaches that contract to the row), so the two cannot drift.
CONTRACT_FILE = "return-contract.yaml"
# The seven worker-contract keys of WORKER-CONTRACT.md WC-4; ``probes`` records which a file
# holds and ``classify`` reports the missing ones.
WC4_KEYS = (
    "worker_contract_version",
    "worker_status",
    "command",
    "report_path",
    "artifacts",
    "blocked_question",
    "reason",
)
# Kept return contracts (issue 954): the folder under the Coordinator checkout, the receipt file name
# and the receipt keys. The writer (``cli/contract.py``) and the sweep reader share them, so they cannot drift.
RUN_CONTRACTS_DIR = ".dev/run-contracts"
RECEIPT_FILE = "receipt.yaml"
RECEIPT_KEYS = (
    "dispatch_id",
    "run_id",
    "task_id",
    "source_path",
    "sha256",
    "source_mtime_ns",
    "kept_at",
    "admitted_status",
)
REPORT_DIR_RE = re.compile(
    r"--(?:report-dir|output-dir|output)[ =]+"
    r"(?:\"([^\"]+)\"|'([^']+)'|([^\s'\"`]+))"  # a quoted value is taken whole
)


def report_folders(text: str, worktree: str | None) -> tuple[str, ...]:
    """Report folders a brief's text names, absolute and without a trailing slash.

    A relative folder (the WC-16 example ``--report-dir .dev/tdd/auth-1/``) resolves
    against the worker's worktree; with no worktree path it names nothing.
    """
    folders: list[str] = []
    for match in REPORT_DIR_RE.finditer(text):
        raw = match.group(1) or match.group(2) or match.group(3)
        if raw.startswith("/"):
            folders.append(raw.rstrip("/"))
        elif worktree:
            folders.append(os.path.normpath(os.path.join(worktree, raw)))
    return tuple(folders)


# A relative contract path in a brief (``.dev/x/g5/return-contract.yaml``): it starts at a
# word boundary (never inside a longer path or a URL) and holds at least one folder.
# The path token must end at the file name: only prose punctuation may follow, then a
# delimiter or the end (so ``.yaml.bak``, ``.yaml..bak`` and ``.yaml../x`` are other paths).
END_OF_PATH = r"[.,;:!?]*(?:[\s'\"`<>()\[\]]|$)"
_REL_CONTRACT_RE = re.compile(
    rf"(?<![^\s'\"`<>()\[\]=,;:])((?:\./)?[\w.-]+(?:/[\w.-]+)*/{re.escape(CONTRACT_FILE)})"
    rf"(?={END_OF_PATH})"
)
# A quoted span with a space cannot be told from several words: it names nothing. A quote
# opens only after a non-word character and closes before one, so the apostrophes of
# "worker's ... it's" in prose are not a quoted span.
_QUOTED_WITH_SPACE_RE = re.compile(
    r"(?<!\w)\"[^\"\n]*\s[^\"\n]*\"(?!\w)|(?<!\w)'[^'\n]*\s[^'\n]*'(?!\w)"
)


def relative_contract_paths(text: str, worktree: str | None) -> tuple[str, ...]:
    """Contract files a brief names by a relative path, resolved against the worker's worktree.

    Absolute and normalized (no symlink is followed here; ``probes`` checks the allowed
    roots). With no absolute worktree path nothing is named, and a path with a ``..`` part
    is never taken. Probes and classify both call this, so the contract that is read is the
    contract that is attached.
    """
    if not worktree or not worktree.startswith("/"):
        return ()
    found: list[str] = []
    for match in _REL_CONTRACT_RE.finditer(_QUOTED_WITH_SPACE_RE.sub(" ", text)):
        raw = match.group(1)
        if ".." in raw.split("/"):
            continue
        found.append(os.path.normpath(os.path.join(worktree, raw)))
    return tuple(dict.fromkeys(found))


# Reason texts ``probes`` writes into an unscanned ``worker-show`` source row and
# ``classify`` reads back to count ``bound_reached`` (FR-020).
SHOW_CAP_REASON = "show cap reached"
TIME_BUDGET_REASON = "time budget reached"
# Start of the reason of the `claude project <key> <file>` source row that ``probes`` adds for a
# transcript read back to the byte cap with no person's reply (issue 1142); ``report`` reads it
# back to leave such a row out of ask-coverage completeness when the transcript is stale.
SCAN_CAP_REASON = "scan cap"

CLASSES: tuple[str, ...] = (
    "waiting on a person",
    "stalled (proved)",
    "fenced",
    "working",
    "finished",
    "idle",
    "person session (active)",
    "could not determine",
    # Last: ``classify`` unpacks and ``report`` picks classes by position (issue 1599).
    "live but silent",
)

# Precedence order, first match wins (read by ``classify.package_state``).
PACKAGE_STATES: tuple[str, ...] = (
    "conflict",
    "interrupted-archive",
    "archive-blocked",
    "unfinished",
    "archived",
    "unknown",
)

SAFE_VALUES: tuple[str, ...] = ("yes", "no", "could not determine")


def outcome_liveness(worker: object) -> tuple[object, object]:
    """``(outcome, liveness)`` of a worker row: top level when concise, under ``projection`` when full."""
    if not isinstance(worker, dict):
        return None, None
    projection = worker.get("projection")
    projection = projection if isinstance(projection, dict) else {}
    liveness = worker.get("liveness") or projection.get("liveness")
    if isinstance(liveness, dict):
        liveness = liveness.get("verdict")
    return worker.get("outcome") or projection.get("outcome"), liveness


def worker_running(worker: object) -> bool:
    """A worker row Orca reports as in progress and not exited (issue 1699)."""
    outcome, liveness = outcome_liveness(worker)
    return outcome == "in_progress" and liveness != "exited"


@dataclass(frozen=True)
class SweepContext:
    now: datetime
    window: timedelta
    window_start: datetime  # now - window
    root: Path
    runs: tuple[str, ...]
    # Header line saying where the Run ids came from (the Run ledger); None for --run or a bound Run.
    run_source: str | None = None
    # When the ask safety net last finished a complete scan (the run ledger's ``last_scan_at``,
    # issue 980); None when none is recorded. The report prints it and flags a lapse.
    last_scan_at: datetime | None = None
    # The project of --root (None for a hand-built context: collect derives it from the root).
    scope: ProjectScope | None = None
    # The Run that bind_run found (the coordinator's own Run); explicit --run ids are never bound.
    bound_runs: tuple[str, ...] = ()
    # Ledger Runs still read once the ``Budget`` reserve is reached (issue 1699): the
    # coordinator Run and the Runs with a running worker.
    reserve_exempt: tuple[str, ...] = ()


@dataclass(frozen=True)
class OrcaObservation:
    dispatch: str
    run: str
    # Orca-side join value (DESIGN 2.2 path A or B); None until it is observed.
    session_join: str | None = None
    # Parsed from worker-show dispatch.dispatchedAt, dispatch.completedAt and
    # dispatch.status; all three are None for a row with no worker-show result.
    dispatch_started: datetime | None = None
    dispatch_ended: datetime | None = None
    dispatch_status: str | None = None
    liveness_verdict: str | None = None  # live, unverifiable, exited or None
    status: str | None = None
    outcome: str | None = None
    # Set by parse_worker_show from worker-show ``observation.agentWait``, else
    # ``terminal.agentWait``. Captured: present and null for a running worker. A non-null
    # value was never captured, so its meaning is UNVERIFIED (DESIGN open item 6).
    agent_wait: object | None = None
    agent_wait_present: bool = False  # null versus absent (GQ-58)
    parent: str | None = None
    worktree_path: str | None = None
    body_text: str | None = None
    unsupervised: bool | None = None
    terminal_state: str | None = None
    next_action: str | None = None
    worker_done_seen: bool | None = None
    fenced_evidence: str = "unreadable"  # present, absent or unreadable
    task_spec_text: str | None = None
    # Reserved: the agentWait time. No code sets it: no captured field names a wait time.
    agent_wait_since: datetime | None = None
    # worker-show ``dispatch.assigneePaneKey``: the Orca tab and pane, kept when Orca relaunches
    # the tab. The tab map names its files by it (":" written as "+"), while ``session_join``
    # (the terminal handle) changes on every relaunch.
    pane_key: str | None = None
    # Issue 1264, so a replaced attempt is known: the Task id and the terminal of the worker
    # list row (both there also when the detail read was skipped) and the retry link of
    # worker-show ``dispatch.retryOfDispatchId``.
    task_id: str | None = None
    listed_terminal: str | None = None
    retry_of_dispatch: str | None = None


@dataclass(frozen=True)
class ContractRecord:
    path: Path
    worker_status: str | None = None
    blocked_question: str | None = None
    reason: str | None = None
    report_path: Path | None = None
    artifacts: tuple[Path, ...] = ()
    command: str | None = None
    # The contract file's st_mtime (aware UTC); the Waiting (a) age uses it (SP-15).
    mtime: datetime | None = None
    # The WC4_KEYS the file holds, sorted; None = not observed (never flagged for a missing key).
    keys_present: tuple[str, ...] | None = None
    # The dispatch id a kept copy was read for; None for an original contract.
    kept_dispatch: str | None = None


@dataclass(frozen=True)
class AskEvidence:
    """One open ask found in a transcript tail (issue 980, WORKER-CONTRACT.md WC-20, S14).

    ``kind`` is ``marker`` (a ``DECISION NEEDED:`` line), ``selection`` (an
    ``AskUserQuestion`` tool use with no result yet), ``dispatch`` (a Bash ``ask`` call) or
    ``file`` (an ask block written into a file). ``ask_id`` is built only from
    transcript fields, so both channels and every scan give the same id. ``options`` holds
    ``(label, description)`` pairs in the order the record shows them. ``moved_on`` is True
    when a later assistant record exists, so the worker kept working without an answer.
    ``source_path``, ``quality``, ``repairs`` and ``fields`` are the issue 1298 additions: the
    file a file ask was written to, the ids of the checks it failed, the id of the earlier ask
    it repairs, and its parsed fields (left out of equality and hashing).
    """

    ask_id: str
    kind: str
    question: str
    options: tuple[tuple[str, str], ...] = ()
    record_uuid: str | None = None
    tool_use_id: str | None = None
    record_ts: datetime | None = None
    moved_on: bool = False
    multi_select: bool = False
    alias: str | None = None
    source_path: str | None = None
    quality: tuple[str, ...] = ()
    repairs: str | None = None
    fields: dict | None = field(default=None, compare=False, hash=False)


# Issue 1264: attempts of a never-answered model request were 305 to 341 seconds apart in the
# hang capture; a longer gap between two request records starts a new run.
REQUEST_GAP_MAX_S = 420
# Issue 1264: a log is hung when its current run holds at least ``REQUEST_RUN_MIN`` request
# records, the first at least ``REQUEST_RUN_AGE_S`` old and the newest at most
# ``REQUEST_GAP_MAX_S`` old and not dated after the scan (``classify.retry_of``).
REQUEST_RUN_MIN = 2
REQUEST_RUN_AGE_S = 900
# Issue 1264: folder entries one session's helper log listing may go through before it is a
# failed listing: about 8 times the largest real session folder measured (2014 entries,
# 2026-12-25).
HELPER_LIST_MAX = 16384
BRIEF_SOURCE = "brief search "  # source row name, then the Dispatch id (issue 1264)
# does not pass with time, unlike the other reasons
BRIEF_CAP_REASON = "byte cap reached"
RETRY_NONE = "none"
RETRY_HUNG = "hung"  # the session's own log is in a request loop
RETRY_HELPER_HUNG = (
    "helper_hung"  # a helper log is, and the session wrote nothing since
)


@dataclass(frozen=True)
class RequestRun:
    """The current run of ``api-request`` records of one log (issue 1264): the request records
    after the newest ``assistant`` or ``user`` record, cut again at every gap longer than
    ``REQUEST_GAP_MAX_S``."""

    log: str  # file name of the log
    first_ts: datetime
    newest_ts: datetime
    count: int


@dataclass(frozen=True)
class TranscriptTail:
    path: Path
    session_id: str | None
    readable: bool
    last_record_ts: datetime | None
    # Earliest timestamp among the complete records read; for a file whose read stopped before
    # byte 0 (``tail_complete`` False) this is not the session start.
    first_record_ts: datetime | None
    # True when the read began at byte 0, so the first complete record is the file's first.
    tail_complete: bool
    mtime: datetime
    project_key: str
    # Open asks found in the tail (issue 980); empty when none, and for every older caller.
    asks: tuple[AskEvidence, ...] = ()
    # True when the tail is cut and holds no human reply, so an ask could be outside it:
    # "ask coverage unknown", never "no ask".
    ask_coverage_unknown: bool = False
    # Reserved: the probe never sets it; ``classify_all`` sets it on ``SessionRow`` (the stale rule).
    ask_coverage_excluded: bool = False
    # Time of the file's first timestamped record, read from byte 0 when the tail is cut
    # (``tail_complete`` False); None when the tail is complete or no such record lies in the
    # first TRANSCRIPT_HEAD bytes. It is the session start that ``first_record_ts`` is not.
    start_ts: datetime | None = None
    # The real folder the session was launched in, read from the transcript's own ``cwd`` records
    # (issue 1238): the project key is lossy (`/` and `-` both become `-`), so only this tells
    # `worktrees/IronClaude/tools-issue-5` from `worktrees/IronClaude-tools/issue-5`. None when no
    # record has a ``cwd`` that encodes to ``project_key`` (the transcript is then judged by key
    # alone), and ``""`` when a ``cwd`` is present but not a usable absolute path (such a
    # transcript is never kept and its asks are never relayed).
    launch_folder: str | None = None
    # Issue 1599: time of the last ``assistant`` record read (user, queue and system records are
    # not the session working) and newest modification time of its helper (subagent) logs.
    last_reply_ts: datetime | None = None
    helper_ts: datetime | None = None
    # Issue 1699: time of the reply that ended the last turn, set only when the log shows nothing
    # left that would wake the session (no pending job, wakeup, cron or ``worker-start``).
    turn_ended_ts: datetime | None = None
    # Issue 1264: the current run of request records of this log (None when it is empty), and one
    # per helper log read whose current run is not empty.
    request_run: RequestRun | None = None
    helper_request_runs: tuple[RequestRun, ...] = ()
    # Issue 1264 (the sender's proof): the newest reply of a model in this log (not a helper's and
    # not the client's own ``<synthetic>`` notice); whether the part read reaches back to before the
    # current request run (None when unknown); the newest write of any listed helper log; and
    # whether that listing succeeded.
    model_reply_ts: datetime | None = None
    log_complete: bool | None = None
    helper_newest_ts: datetime | None = None
    helpers_complete: bool = False


@dataclass(frozen=True)
class LoopFacts:
    """What the sender needs to know of a row's session (issue 1264): read by the sweep anyway."""

    session_id: str | None = None
    terminals: tuple[str, ...] = ()
    kind: str = "unknown"  # "worker" or "unknown": the sweep cannot tell a coordinator
    log_complete: bool | None = None
    last_reply_at: datetime | None = None
    helper_newest_write_at: datetime | None = None
    helpers_complete: bool = False
    # A worker row: a later attempt of the same Task, or one that names this one as retried, is in
    # the scan. A row built from a log: False when no listed attempt is seen behind it. None when
    # not known (the rules are in ``classify``).
    replaced: bool | None = None


@dataclass(frozen=True)
class TabMapEntry:
    file_name: str  # pane key with ":" written as "+"
    session_id: str
    launch_dir: str
    terminal_handle: str


@dataclass(frozen=True)
class SessionRow:
    id: str
    person_started: bool | None
    orca: OrcaObservation | None
    contract: ContractRecord | None
    transcript_path: Path | None
    transcript_readable: bool | None
    last_activity: datetime | None
    gate_policy: str | None
    row_id: str
    # The #409 dimensions, nine fields (OQ-11): dimension 9 "policy" is not a field here,
    # it is printed from ClassifiedRow.policy; they are report-only, never JSON keys.
    lifecycle: str = "unknown"
    phase: str = "unknown"
    health: str = "unknown"
    approval: str = "unknown"
    freshness: str = "unknown"
    freshness_age_s: int | None = None
    result: str = "unknown"
    admission: str = "unknown"
    evidence_packet: str = "unknown"
    tests_review: str | None = None
    # Open asks read from this session's transcript tail (issue 980); empty for every row
    # built without a readable tail. The ask id is the dedupe key across rows and channels.
    asks: tuple[AskEvidence, ...] = ()
    ask_coverage_unknown: bool = False
    # The row would have been "ask coverage unknown" but the stale rule leaves it out of ask
    # coverage: idle past the sweep window, no Orca join and not left by the join code.
    ask_coverage_excluded: bool = False
    # The real launch folder of the transcript (``TranscriptTail.launch_folder``); None without a transcript.
    transcript_folder: str | None = None
    # Issue 1599: ``PROGRESS_*``, set by ``classify_all`` (``classify.progress_of``).
    progress: str = PROGRESS_UNKNOWN
    # Issue 1599: when the session or one of its helpers last answered; None when not known.
    last_reply: datetime | None = None
    # Issue 1699: the turn ended then with nothing pending and no helper log is newer; else None.
    turn_ended: datetime | None = None
    # Issue 1264: ``RETRY_*``, set by ``classify_all`` (``classify.retry_of``). A request to look,
    # never proof of a stall.
    retry: str = RETRY_NONE
    # Issue 1264, report text only, never JSON: the current run of the session's own log, and the
    # helper runs. After ``classify_all`` the second holds only the helper logs that count as hung.
    request_run: RequestRun | None = None
    helper_request_runs: tuple[RequestRun, ...] = ()
    loop: LoopFacts = LoopFacts()


@dataclass(frozen=True)
class StatusParse:
    entries: tuple[tuple[str, str], ...]  # (XY code, path)
    branch_header: str
    ahead: int | None
    has_upstream: bool | None
    header_note: str | None
    branch: str | None = None  # the branch name only; None when detached or unreadable


@dataclass(frozen=True)
class PackageRecord:
    id: str
    location: str  # to-do, done or both
    has_final_line: bool | None
    archiving_marker: bool
    active: bool | None
    state: str  # set by classify.package_state


@dataclass(frozen=True)
class WorktreeState:
    path: str
    status_read: bool
    uncommitted: bool | None
    unpushed: bool | None
    dev_tasks_unsaved: bool | None
    changed_paths: tuple[str, ...]
    packages: tuple[PackageRecord, ...]
    shared_package_ids: tuple[str, ...]
    frozen: bool | None
    upstream_note: str | None = None
    # Set after mark_shared_packages / classify.removable (DESIGN 7.2 SweepResult, 7.4 JSON).
    removable: str = "could not determine"
    removable_reason: str | None = None
    # Issue 706: the branch name and the lower-cased owner/name of remote.origin.url; None when
    # the status was not read or the value is not available.
    branch: str | None = None
    origin_repo: str | None = None
    # Issue 1099: the progress facts of this worktree (``superclaude.contracts.progress``); None
    # for a state built outside ``probes._read_worktree``. A default keeps every constructor call valid.
    progress: WorktreeFacts | None = None


@dataclass(frozen=True)
class Classification:
    class_name: str  # JSON key "class"
    waiting_kind: str | None  # "a", "b" or None
    rule: str
    evidence: str
    notes: tuple[str, ...] = ()


@dataclass(frozen=True)
class SafeToClose:
    terminal: str
    worktree: str
    reason: str | None = None


@dataclass(frozen=True)
class SourceCoverage:
    name: str
    coverage: str
    age_seconds: int | None
    unscanned: str | None


# The rows of the open pull request source (issue 1347, stage 2, Task 11): ``pr:<number>`` rows with
# one fixed class and rule, because a pull request is not a session and has no Orca class.
PR_ROW_CLASS = "open pull request"
PR_ROW_RULE = "open_pull_request"


@dataclass(frozen=True)
class PullRequest:
    """One open pull request. Only ``number`` is compared; the rest is display text."""

    number: int
    title: str
    branch: str
    draft: bool
    repo: str = DEFAULT_REPO


# The rows of the coordinator inbox source (issue 1347, stage 2, Task 12): ``inbox:<message id>`` rows
# with one fixed class and rule. The inbox is only ever peeked, so a message that leaves it is not a change.
INBOX_ROW_CLASS = "inbox message"
INBOX_ROW_RULE = "inbox_message"


@dataclass(frozen=True)
class InboxMessage:
    """One unread message of the coordinator Run's inbox. Only ``id`` is compared; the rest is display text."""

    id: str
    sender: str
    kind: str
    line: str  # the one-line body: the subject, else the first line of the body


@dataclass(frozen=True)
class SweepInput:
    orca_rows: tuple[OrcaObservation, ...]
    contracts: tuple[ContractRecord, ...]
    transcripts: tuple[TranscriptTail, ...]
    tab_map: tuple[TabMapEntry, ...]
    worktrees: tuple[WorktreeState, ...]
    sources: tuple[SourceCoverage, ...]
    orca_available: bool
    orca_binary: str
    orca_version: str | None
    truncated: bool
    collected_start: datetime
    collected_end: datetime
    # The Runs collect kept (named with --run, or trusted from the ledger); None = not reported.
    trusted_runs: tuple[str, ...] | None = None
    # The open pull requests of the pull-request source; the engine tick's sweep module sets them.
    pull_requests: tuple[PullRequest, ...] = ()
    # The unread messages of the coordinator inbox source (the engine tick's sweep module sets them).
    inbox: tuple[InboxMessage, ...] = ()
    # (Dispatch id, session id) pairs where the session's log holds that Dispatch's brief
    # (issue 1264): proof for the join of a session that is older than its Dispatch.
    brief_proofs: tuple[tuple[str, str], ...] = ()


# OQ-14: builder decision, the row plus Classification, policy and SafeToClose (DESIGN line 468).
@dataclass(frozen=True)
class ClassifiedRow:
    row: SessionRow
    classification: Classification
    policy: str | None  # classify.policy_of value: "frozen" or None
    safe: SafeToClose


@dataclass(frozen=True)
class SweepResult:
    rows: tuple[ClassifiedRow, ...]
    worktrees: tuple[WorktreeState, ...]  # after mark_shared_packages
    waiting_a: tuple[str, ...]  # row ids
    waiting_b: tuple[str, ...]  # row ids
    # counts per class (zeros included), bound_reached, visible, historical, total,
    # total_is_lower_bound
    summary: dict[str, object]
    # Header data carried from SweepContext and SweepInput.
    context: SweepContext
    sources: tuple[SourceCoverage, ...]
    orca_available: bool
    orca_binary: str
    orca_version: str | None
    truncated: bool
    collected_start: datetime
    collected_end: datetime
    # The open pull requests (``classify_all`` copies them from ``SweepInput``); the JSON lists them as rows.
    pull_requests: tuple[PullRequest, ...] = ()
    # The unread inbox messages (copied the same way); the JSON lists them as rows too.
    inbox: tuple[InboxMessage, ...] = ()
