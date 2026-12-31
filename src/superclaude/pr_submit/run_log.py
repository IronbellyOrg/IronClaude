"""Write-ahead JSONL run-log substrate for the ``sc:pr-submit`` core (spec §11).

The append-only ``monitor-run-<PR>.jsonl`` is AUTHORITATIVE; ``state.snapshot.json``
is a rebuildable cache. Every external action is preceded by a write-ahead record
fsynced BEFORE the side effect (the load-bearing crash-safety primitive — the push
triad in §12.1 is its instance). On snapshot/JSONL disagreement, rebuild FROM the
JSONL (NFR-6).

NFR-7 (credential redaction): no token/credential pattern ever reaches the JSONL —
:func:`_redact` scrubs values before they are written (T-N51).

Core purity: this module is pure file/fsync I/O — it contains no shell or
version-control command tokens.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

from superclaude.cli.dev_submodule import require_fetched
from superclaude.cli.engine.atomic import write_bytes

from .merge_guard import RUN_CYCLE, fold_draft_guard
from .models import EventType

# The 7 idempotency sets (§11.4 + V1.1 addendum §6.3 + INV-S1).
IDEMPOTENCY_SETS = (
    "processed_review_ids",
    "processed_finding_ids",  # keyed on fix_key
    "replied_comment_ids",
    "resolved_thread_ids",
    "pushed_commit_shas",
    "auggie_review_invoked",  # keyed on pr_number — INV-R2 strict-once fallback gate
    "silence_rerequest_invoked",  # keyed on pr_number — INV-S1 strict-once silence poke
)

_VALID_EVENT_VALUES = frozenset(e.value for e in EventType)

# NFR-7 credential/token patterns scrubbed before any value reaches the JSONL.
_REDACTION_PATTERNS = [
    re.compile(
        r"gh[pousr]_[A-Za-z0-9]{16,}"
    ),  # GitHub PATs / tokens (ghp_/gho_/ghu_/ghs_/ghr_)
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{8,}"),
    re.compile(
        r"(?i)(password|passwd|secret|api[_-]?key|token|access[_-]?key)"
        r"\s*[:=]\s*['\"]?[^'\"\s]{4,}"
    ),
    re.compile(r"sk-[A-Za-z0-9]{16,}"),  # generic secret-key prefix
]
_REDACTED = "[REDACTED]"
# A field with such a name holds a secret, whatever its value looks like. Not the
# shorter "authoriz": the state machine logs an ``authorized`` flag.
_SECRET_KEY = re.compile(
    r"password|passwd|secret|api_key|apikey|token|access_key|accesskey|authorization"
)


def _names_secret(key) -> bool:
    name = str(key).lower().replace("-", "_")
    # ``degraded_tokens`` holds warning names, not credentials.
    return name != "degraded_tokens" and _SECRET_KEY.search(name) is not None


def fix_key(path: str, line: int | str, body: str) -> str:
    """``sha256(path + line + finding_body)`` — comment_id-INDEPENDENT (INV-009 / §11.4)."""
    return hashlib.sha256(f"{path}\n{line}\n{body}".encode("utf-8")).hexdigest()


def _cycle_key(event: dict) -> str | None:
    """The event's ``cycle_id`` when it is a string, else ``None`` (never unhashable)."""
    cycle_id = event.get("cycle_id")
    return cycle_id if isinstance(cycle_id, str) else None


def _redact(value):
    """Recursively scrub credential/token patterns from a value (NFR-7)."""
    if isinstance(value, str):
        scrubbed = value
        for pat in _REDACTION_PATTERNS:
            scrubbed = pat.sub(_REDACTED, scrubbed)
        return scrubbed
    if isinstance(value, dict):
        return {
            k: _REDACTED if _names_secret(k) else _redact(v) for k, v in value.items()
        }
    if isinstance(value, (list, tuple)):
        return [_redact(v) for v in value]
    return value


class RunLog:
    """The authoritative append-only run-log + its materialized snapshot cache."""

    def __init__(self, pr_number: int, output_dir: str | Path):
        self.pr_number = pr_number
        self.output_dir = Path(output_dir)
        require_fetched(self.output_dir)
        self.jsonl_path = self.output_dir / f"monitor-run-{pr_number}.jsonl"
        self.snapshot_path = self.output_dir / "state.snapshot.json"
        self._event_id = 0
        # check_idempotent's private cache: ((size, mtime_ns), state).
        self._cache: tuple | None = None
        # If resuming an existing log, continue the event_id from the last line.
        if self.jsonl_path.exists():
            self._event_id = self._last_event_id()

    # --- writing ---------------------------------------------------------- #

    def _last_event_id(self) -> int:
        """Highest ``event_id`` in the existing JSONL — the resume continuation point.

        Consistent with :meth:`read_events` (FM-12): a corrupt/non-parseable line is
        SURFACED (propagates ``json.JSONDecodeError`` / ``ValueError``), never silently
        skipped. The JSONL is authoritative (NFR-6), so a corrupt log must halt as
        ``terminal_failed`` rather than let the constructor half-trust a partial
        ``event_id`` and then crash on the next rebuild (the inconsistency that would
        otherwise let writes succeed while state reconstruction fails on the same file).
        """
        last = 0
        for line in self.jsonl_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            last = max(last, int(json.loads(line).get("event_id", 0)))
        return last

    def _create_output_dir(self) -> None:
        """Create the folder for the first write of a new log, and only then.

        A log that already has events does not recreate a lost folder: the write
        fails instead of starting a partial log.
        """
        if self._event_id == 0:
            require_fetched(self.output_dir)
            self.output_dir.mkdir(parents=True, exist_ok=True)

    def append(self, event: dict) -> dict:
        """Append a validated, redacted event with a monotonic ``event_id`` and fsync.

        Raises :class:`ValueError` if ``event_type`` is not one of the 45 closed
        enum values (the run-log writer validates against ``models.EventType``).
        """
        event_type = event.get("event_type")
        if event_type not in _VALID_EVENT_VALUES:
            raise ValueError(
                f"unknown event_type: {event_type!r} "
                f"(not one of the {len(_VALID_EVENT_VALUES)} closed EventType values)"
            )
        self._create_output_dir()
        self._event_id += 1
        record = {"schema_version": "1.0", "event_id": self._event_id}
        # The log's own two fields win over the caller's and stay first.
        record.update((k, v) for k, v in _redact(event).items() if k not in record)
        record.setdefault("timestamp", None)
        with self.jsonl_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        return record

    def write_ahead(self, event: dict) -> dict:
        """Append + fsync BEFORE returning, so the caller performs the side effect after.

        Identical durability to :meth:`append`; named distinctly to mark the call
        sites where the fsync MUST precede the external action (§11.1).
        """
        return self.append(event)

    # --- reading / state -------------------------------------------------- #

    def read_events(self) -> list[dict]:
        """Return all events from the authoritative JSONL, in order.

        A corrupt/non-parseable line is SURFACED (raises ``json.JSONDecodeError``),
        never silently skipped: the JSONL is authoritative (NFR-6), so corruption must
        halt as ``terminal_failed`` (FM-12 — "surfaced, not silently trusted") rather
        than drop real events and rebuild wrong state. :meth:`_last_event_id` applies
        the same rule, so construction and rebuild are consistent on the same file.
        """
        if not self.jsonl_path.exists():
            return []
        events = []
        for line in self.jsonl_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                events.append(json.loads(line))
        return events

    def rebuild_state(self) -> dict:
        """Fold the authoritative JSONL into a state snapshot (the NFR-6 rebuild path).

        Reconstructs the FSM state, ``round_counter``, the 7 idempotency sets, and
        ``push_count``/``reply_count`` from the event stream. This is the source of
        truth on any snapshot/JSONL disagreement.

        ``rereview_request_count`` counts re-triggered push cycles: one cycle may
        post an Augment and a Codex re-trigger comment, so ``rereview_requested``
        events are folded by distinct ``cycle_id`` (an event without ``cycle_id``
        still counts once each, so old logs rebuild to the same number). An event
        whose ``cycle_id`` is the reserved run cycle (``run``) is skipped: the
        whole-run draft guard's triggers are not push cycles.
        ``absent_reviewers`` is the sorted set of reviewers named by
        ``reviewer_absent`` events.

        Issue #305 (conflict cycles and push kinds) adds four keys:

        - ``sync_push_count``: landed ``push_completed`` events with ``kind ==
          "sync"``. Such pushes do NOT count in ``push_count``; every other kind
          (``fix``, ``merge``, ``ci``, or absent, which means ``fix``) does.
        - ``conflict_cycles``: the distinct ``cycle_id`` values of ``sync_started``
          events in first-seen order (not sorted); a resume restart that re-opens
          the same id is counted once.
        - ``open_conflict_cycle``: the open cycle whose ``sync_started`` came last,
          or ``None``. A cycle opens on ``sync_started`` (the entry is the event's
          payload, so it carries ``hook``, ``review_terminal``, ``kind``,
          ``base_sha`` and ``pre_push_sha``, plus the flags ``push_initiated``,
          ``push_completed`` and ``superseded`` and the ``target_sha`` and
          ``expect_checks`` copied from its ``push_initiated``) and closes on
          ``sync_concluded``. A missing or non-bool ``expect_checks`` is stored as
          ``True`` (fail closed). A ``push_initiated`` of any other cycle marks
          every still-open cycle ``superseded``.
        - ``push_rejected``: ``True`` once a ``push_aborted_or_not_landed`` event
          carries ``rejected is True``.

        Issue #375 (merge guard) adds one key:

        - ``draft_guard``: :func:`~superclaude.pr_submit.merge_guard.fold_draft_guard`
          over the events, or ``None`` when the log holds no guard record. It is a
          plain dict (``phase``, ``phase_before_request``, ``cycle_id``,
          ``original_is_draft``, ``baseline``, ``run_toggles``, ``unsettled``,
          ``failed_mutations``, ``owned_draft``, ``disabled_cause``,
          ``release_cause``, ``run_owned``, ``redraft_pending``, ``ready_calls``,
          ``progress_since_ready``, ``expected_head``).

        Issue 1388 (CR-02) adds one key:

        - ``frozen_head``: ``True`` once any ``run_started`` event carries
          ``frozen_head: true``; it never goes back to ``False`` (one-way, like the
          max-rounds clamp). A resumed run reads it so a frozen run stays frozen.

        Issue 2103 adds two keys: ``final_fix_findings``, the ``final_fix`` list of a
        ``push_initiated`` (non-empty means the one final fix is used), and
        ``final_fix_landed``, ``True`` only once a ``push_completed`` carries it.

        A log without ``kind`` fields, conflict-cycle events, guard events or a
        frozen ``run_started`` rebuilds every pre-existing key exactly as before, with
        the four #305 keys at their defaults (``0``, ``[]``, ``None``, ``False``),
        ``draft_guard`` ``None`` and ``frozen_head`` ``False`` (NFR-12).
        """
        state = {
            "pr_number": self.pr_number,
            "state": None,
            "round_counter": 0,
            "push_count": 0,
            "reply_count": 0,
            # V1.1 (addendum §6.3): re-trigger count (INV-R1) and the monotone-min
            # effective_max_rounds clamp (INV-R3; None = never clamped).
            "rereview_request_count": 0,
            "effective_max_rounds": None,
            "silence_rerequested_at": None,
            "absent_reviewers": [],
            "last_event_id": 0,
            **{s: [] for s in IDEMPOTENCY_SETS},
            # Issue #305 (design section 6.3): push kinds and conflict cycles.
            "sync_push_count": 0,
            "conflict_cycles": [],
            "open_conflict_cycle": None,
            "push_rejected": False,
            # Issue #375: the folded merge-guard record (None until a guard event).
            "draft_guard": None,
            # Issue 1388: the freeze recorded on `run_started` (one-way, False until set).
            "frozen_head": False,
            # Issue 2103: the one final Medium fix (used vs. published).
            "final_fix_findings": [],
            "final_fix_landed": False,
        }
        sets = {s: set() for s in IDEMPOTENCY_SETS}
        retriggered_cycles: set = set()
        absent: set = set()
        # Open conflict cycles by id; insertion order is sync_started order (a
        # re-opened id is moved to the end), so the last entry is the newest.
        open_cycles: dict = {}
        events = self.read_events()
        for ev in events:
            state["last_event_id"] = ev.get("event_id", state["last_event_id"])
            et = ev.get("event_type")
            if ev.get("state_after"):
                state["state"] = ev["state_after"]
            if et == EventType.ROUND_INCREMENTED.value:
                state["round_counter"] += 1
            elif et == EventType.REREVIEW_REQUESTED.value:
                # IDIOM A (count fold) — INV-R1 monotone re-trigger count, by cycle.
                cycle_id = ev.get("cycle_id")
                if cycle_id != RUN_CYCLE:
                    if cycle_id is None or cycle_id not in retriggered_cycles:
                        state["rereview_request_count"] += 1
                    if cycle_id is not None:
                        retriggered_cycles.add(cycle_id)
            elif et == EventType.REVIEWER_ABSENT.value and ev.get("reviewer"):
                absent.add(ev["reviewer"])
            elif (
                et == EventType.AUGGIE_FALLBACK_INVOKED.value
                and ev.get("pr_number") is not None
            ):
                # IDIOM B (add-to-set fold) — INV-R2 strict-once, keyed on pr_number.
                sets["auggie_review_invoked"].add(ev["pr_number"])
            elif (
                et == EventType.SILENCE_REREQUESTED.value
                and ev.get("pr_number") is not None
            ):
                # IDIOM B — INV-S1 strict-once silence re-request, keyed on pr_number.
                sets["silence_rerequest_invoked"].add(ev["pr_number"])
                if (
                    state["silence_rerequested_at"] is None
                    and ev.get("elapsed") is not None
                ):
                    state["silence_rerequested_at"] = ev["elapsed"]
            elif (
                et == EventType.MAX_ROUNDS_CLAMPED.value
                and ev.get("effective_max_rounds") is not None
            ):
                # IDIOM C (monotone-min fold) — INV-R3: one-way non-increasing clamp.
                # A later higher value never raises the rebuilt value; None means
                # never-clamped, so the first clamp seeds it.
                prev = state["effective_max_rounds"]
                clamp = ev["effective_max_rounds"]
                state["effective_max_rounds"] = (
                    clamp if prev is None else min(prev, clamp)
                )
            elif et == EventType.RUN_STARTED.value and ev.get("frozen_head") is True:
                # One-way fold: a later `run_started` without the field never un-freezes.
                state["frozen_head"] = True
            elif et == EventType.SYNC_STARTED.value:
                cycle_id = _cycle_key(ev)
                if cycle_id is not None:
                    if cycle_id not in state["conflict_cycles"]:
                        state["conflict_cycles"].append(cycle_id)
                    # A resume restart re-opens the same id; it becomes the newest.
                    open_cycles.pop(cycle_id, None)
                    open_cycles[cycle_id] = {
                        **ev,
                        "push_initiated": False,
                        "push_completed": False,
                        "target_sha": None,
                        "expect_checks": None,
                        "superseded": False,
                    }
            elif et == EventType.SYNC_CONCLUDED.value:
                cycle_id = _cycle_key(ev)
                if cycle_id is not None:
                    open_cycles.pop(cycle_id, None)
            elif et == EventType.PUSH_INITIATED.value:
                if ev.get("final_fix"):
                    state["final_fix_findings"] = ev["final_fix"]
                cycle_id = _cycle_key(ev)
                for open_id, entry in open_cycles.items():
                    if open_id == cycle_id:
                        expect = ev.get("expect_checks")
                        entry["push_initiated"] = True
                        entry["target_sha"] = ev.get("target_sha")
                        # Fail closed: never a None or defaulted False here.
                        entry["expect_checks"] = (
                            expect if isinstance(expect, bool) else True
                        )
                    else:
                        # A push of another cycle: this one was never closed.
                        entry["superseded"] = True
            elif et == EventType.PUSH_COMPLETED.value:
                # Kind-aware count: absent means "fix"; only "sync" is excluded.
                if (ev.get("kind") or "fix") == "sync":
                    state["sync_push_count"] += 1
                else:
                    state["push_count"] += 1
                if ev.get("final_fix"):
                    state["final_fix_landed"] = True
                if ev.get("target_sha"):
                    sets["pushed_commit_shas"].add(ev["target_sha"])
                cycle_id = _cycle_key(ev)
                if cycle_id is not None and cycle_id in open_cycles:
                    open_cycles[cycle_id]["push_completed"] = True
            elif (
                et == EventType.PUSH_ABORTED_OR_NOT_LANDED.value
                and ev.get("rejected") is True
            ):
                state["push_rejected"] = True
            elif et == EventType.REPLY_POSTED.value:
                state["reply_count"] += 1
                if ev.get("comment_id") is not None:
                    sets["replied_comment_ids"].add(ev["comment_id"])
            elif et == EventType.THREAD_RESOLVED.value and ev.get("thread_id"):
                sets["resolved_thread_ids"].add(ev["thread_id"])
            elif (
                et == EventType.FINDINGS_NORMALIZED.value
                and ev.get("review_id") is not None
            ):
                # A normalized finding set implies its review was processed (the
                # emission-level mapping: findings_normalized.review_id is keyed here).
                sets["processed_review_ids"].add(ev["review_id"])
            elif et == EventType.FIX_APPLIED.value and ev.get("fix_key"):
                sets["processed_finding_ids"].add(ev["fix_key"])
        for s in IDEMPOTENCY_SETS:
            state[s] = sorted(sets[s], key=str)
        state["absent_reviewers"] = sorted(absent)
        state["open_conflict_cycle"] = (
            list(open_cycles.values())[-1] if open_cycles else None
        )
        state["draft_guard"] = fold_draft_guard(events)
        return state

    def materialize_snapshot(self) -> dict:
        """Write the rebuilt state to ``state.snapshot.json`` (a rebuildable cache)."""
        state = self.rebuild_state()
        self._create_output_dir()
        write_bytes(self.snapshot_path, json.dumps(state, indent=2).encode("utf-8"))
        return state

    # --- idempotency ------------------------------------------------------ #

    def _cached_state(self) -> dict:
        """The rebuilt state, reused while the log's size and mtime are unchanged."""
        # Stat before reading, so a write that lands during the read is re-read.
        try:
            stat = self.jsonl_path.stat()
            seen = (stat.st_size, stat.st_mtime_ns)
        except FileNotFoundError:
            seen = None
        if self._cache is None or self._cache[0] != seen:
            self._cache = (seen, self.rebuild_state())
        return self._cache[1]

    def check_idempotent(self, set_name: str, key) -> bool:
        """CHECK ``key`` against an idempotency set (does NOT itself persist membership).

        This is a CHECK-ONLY operation on the proceed path: it returns True when ``key``
        is ABSENT (the action should proceed) but does NOT record ``key`` — durable
        membership is established by the caller write-ahead-appending the corresponding
        DOMAIN event (``fix_applied`` → ``processed_finding_ids``, ``reply_posted`` →
        ``replied_comment_ids``, ``auggie_fallback_invoked`` → ``auggie_review_invoked``,
        etc.), which :meth:`rebuild_state` folds into the set. Returns False when ``key``
        is already present (the action is skipped and an ``idempotency_skip`` event IS
        appended here). The caller MUST append the domain event on the very next line
        after a True return. Dedup of fixes is keyed on ``fix_key`` (comment_id-independent).
        """
        if set_name not in IDEMPOTENCY_SETS:
            raise ValueError(f"unknown idempotency set: {set_name!r}")
        state = self._cached_state()
        if str(key) in {str(k) for k in state.get(set_name, [])}:
            self.append(
                {
                    "event_type": EventType.IDEMPOTENCY_SKIP.value,
                    "set": set_name,
                    "key": str(key),
                }
            )
            return False
        return True

    # --- output-dir resolution ------------------------------------------- #

    @staticmethod
    def default_output_dir(
        pr_number: int, timestamp: str, base_dir: str | Path | None = None
    ) -> Path:
        """Default ``<output-dir>`` = ``<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/`` (§11.2).

        ``base_dir`` defaults to the cwd (the repo root the operator invoked
        sc:pr-submit from) — repo-relative, NOT a hardcoded absolute path — so the
        run-log lands under the target repo's ``.dev/`` in any checkout. An explicit
        ``--output-dir`` overrides this entirely (the SKILL hands it straight to
        ``RunLog`` instead of calling here). ``timestamp`` is supplied by the caller
        (the SKILL) so this stays pure.
        """
        base = Path(base_dir) if base_dir is not None else Path.cwd()
        return base / ".dev" / "pr-monitor" / f"pr-{pr_number}-{timestamp}"

    def round_dirs(self, round_n: int) -> tuple[Path, Path]:
        """Create + return the ``validation/round-<N>/`` and ``troubleshoot/round-<N>/`` subdirs."""
        val = self.output_dir / "validation" / f"round-{round_n}"
        ts = self.output_dir / "troubleshoot" / f"round-{round_n}"
        val.mkdir(parents=True, exist_ok=True)
        ts.mkdir(parents=True, exist_ok=True)
        return val, ts
