d6083e3c4567a4d4b1ec0173fd6a31b1b169c2fc
Review one task for spec compliance.

Task brief: ## Task 18: Build the shared read model, fingerprint and last-shown state

Depends on: Task 7

Create `src/superclaude/cli/asks/decision_view.py` with `build_view(fold, now) -> dict` (`decisions-view/1`, the fields of requirements section 10.2: `schema`, `generated_at`, `scan_at`, `coverage`, `sources`, `problems`, `skipped_newer`, `complete`, `items` with the answer record and per-pipeline `decided` list), `fingerprint(view)` (SHA-256 over canonical JSON of the sorted list of `[ask_id, payload_hash, status, sorted set of flag kinds]` for every open entry; age, scan time, coverage labels, flag counts, candidate words, classification and Decide results are excluded), `LastShown` (read, write and rename-invalid of `state_base()/superclaude/decisions-view/<root_key(Coordinator root)>.json` with lock `decisions-view.lock`, written with `write_atomic` inside `private_umask`; content `{"v":1,"root":...,"fingerprint":...,"shown_at":...}`), and the renderers for the outstanding list (first line `scan: <last complete scan time> <coverage labels>`, one line per open entry oldest first, options numbered, flagged entry's candidate words on an indented line, `source_retired` asks as one counted line, no header, no table, no DONE / NEXT table) and for the sentinel lines. Create `tests/asks/test_decision_view.py`.

Covers: REQ-989001, REQ-989005

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_view.py -v` passes: the view keys, the fingerprint contents (a new ask changes it; a second candidate of an existing flag kind does not; answering removes an entry and changes it once; a damaged source never advances it), the sentinel lines, and the per-root last-shown state with the invalid-file rename (an unreadable or wrong-version state file is renamed `.invalid-<UTC time>` and treated as a first run, never as unchanged).
- `build_view` returns resolved history only when asked (the outstanding list never contains answered entries) and returns `decided` results only for closed entries or when requested.
- The read model carries everything the dashboard and the Decide table need from one function (one record per ask with source worktree, session, Dispatch, question, options verbatim, times, status, answer and its channel, and the time to answer).

AC ids (source order): T18.AC1; T18.AC2; T18.AC3
T18.AC1 = `uv run pytest tests/asks/test_decision_view.py -v` passes: the view keys, the fingerprint contents (a new ask changes it; a second candidate of an existing flag kind does not; answering removes an entry and changes it once; a damaged source never advances it), the sentinel lines, and the per-root last-shown state with the invalid-file rename (an unreadable or wrong-version state file is renamed `.invalid-<UTC time>` and treated as a first run, never as unchanged).
T18.AC2 = `build_view` returns resolved history only when asked (the outstanding list never contains answered entries) and returns `decided` results only for closed entries or when requested.
T18.AC3 = The read model carries everything the dashboard and the Decide table need from one function (one record per ask with source worktree, session, Dispatch, question, options verbatim, times, status, answer and its channel, and the time to answer).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: d6083e3c4567a4d4b1ec0173fd6a31b1b169c2fc
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_view.py b/src/superclaude/cli/asks/decision_view.py
new file mode 100644
index 000000000..74848eb35
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_view.py
@@ -0,0 +1,544 @@
+"""The shared read model of the outstanding-decision ledger (issue 989, requirements 8 and 10.2).
+
+``build_view`` turns one ``Fold`` into the ``decisions-view/1`` dict that the coordinator's text
+view, the dashboard and Decide's scorer all read (requirements 10.2); none of them folds files
+itself. It is a pure function of the fold, the annotation events it is given and ``now``: it opens
+no file. The fold holds no annotations (``flagged`` words, ``classified``, ``decided``,
+``source_retired``), so the caller passes them in (``annotations_of`` pulls them out of the same
+``read_source`` results the fold was built from).
+
+Also here, so the command of Task 19 reuses them and nothing else prints these lines:
+
+* ``fingerprint`` (requirements 8.2): SHA-256 over the identity-bearing fields of the open entries;
+* ``LastShown`` (requirements 8.3): the one state file per Coordinator root, with its lock and the
+  rename-invalid rule;
+* the renderers and the sentinel lines of requirements 8.1 and 8.4.
+"""
+
+from __future__ import annotations
+
+import contextlib
+import hashlib
+import json
+import re
+from collections import defaultdict
+from collections.abc import Iterable, Iterator, Mapping
+from dataclasses import dataclass
+from datetime import datetime
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.engine.clock import iso_utc, parse_time
+from superclaude.cli.engine.state import (
+    LOCK_TIMEOUT_SECONDS,
+    locked,
+    private_umask,
+    root_key,
+    state_base,
+    write_atomic,
+)
+from superclaude.cli.sweep.report import sanitize
+
+from .decision_fold import Fold, Resolved, Row
+from .decision_record import PIPELINES
+from .decision_store import ReadResult
+
+SCHEMA = "decisions-view/1"
+LAST_SHOWN_VERSION = 1
+LOCK_NAME = "decisions-view.lock"
+STATE_FOLDER = "decisions-view"
+ANNOTATION_EVENTS = ("flagged", "classified", "decided", "source_retired")
+QUESTION_CHARS = (
+    160  # requirements 8.4: the question column keeps its first 160 characters
+)
+
+# ----------------------------------------------------- the lines (requirements 8.1, 8.4, 8.5)
+
+# Reason tokens of ``outstanding: failed <reason>`` (requirements 8.1), in the order a damaged
+# ledger is reported when several apply.
+FAILURE_TOKENS = (
+    "exception",
+    "lock_timeout",
+    "damaged_source",
+    "newer_version",
+    "missing_source",
+    "coordinator_checkout_missing",
+    "coordinator_checkout_ambiguous",
+    "state_write_failed",
+)
+NO_OUTSTANDING_LINE = (
+    "No outstanding decisions."  # the request path only (requirements 8.1)
+)
+
+
+def unchanged_line(fingerprint_hex: str) -> str:
+    return f"outstanding: unchanged {fingerprint_hex[:8]}"
+
+
+def empty_line(fingerprint_hex: str) -> str:
+    return f"outstanding: empty {fingerprint_hex[:8]}"
+
+
+def failed_line(reason: str) -> str:
+    return f"outstanding: failed {reason}"
+
+
+def damaged_line(count: int, path: object) -> str:
+    """The first line of the request path on a damaged ledger (requirements 8.1)."""
+    return f"ledger damaged: {count} unreadable lines in {path}"
+
+
+def retired_line(count: int) -> str:
+    return f"{count} open questions from retired worktrees"
+
+
+def scan_line(view: dict) -> str:
+    """``scan: <last complete scan time> <coverage labels>`` (requirements 8.4)."""
+    return " ".join(["scan:", view["scan_at"] or "unknown", *view["coverage"]])
+
+
+# ------------------------------------------------------------------------- the read model
+
+_STATUS_OF_LABEL = {"ok": "ok", "damaged": "damaged", "newer_version": "newer_version"}
+
+
+def _source_status(label: str, retired: bool) -> str:
+    """``ok`` | ``missing`` | ``damaged`` | ``retired`` (requirements 10.2) or ``newer_version``.
+
+    ``newer_version`` is added to the table's four values: a source with a line of a higher ``v``
+    is neither damaged nor missing, and ``failure_reason`` must tell the three apart. A source that
+    is unreadable for any other reason is ``missing``: it is readable in neither form (8.1).
+    """
+    status = _STATUS_OF_LABEL.get(label, "missing")
+    return "retired" if retired and status == "ok" else status
+
+
+def annotations_of(sources: Iterable[tuple[str, ReadResult]]) -> list[dict]:
+    """The annotation events of the sources a fold was built from (pure; no I/O)."""
+    return [
+        event
+        for _, result in sources
+        for event in result.events
+        if event.get("event") in ANNOTATION_EVENTS
+    ]
+
+
+@dataclass
+class _Notes:
+    """What the annotations say about one ask."""
+
+    flags: set
+    words: list
+    category: str | None = None
+    complexity: str | None = None
+    decided: list | None = None
+    retired: bool = False
+
+
+def _notes(annotations: Iterable[dict]) -> tuple[dict[str, _Notes], set[str]]:
+    """Per-ask notes, and the file names a ``source_retired`` line names. Deterministic: events
+    are taken once per ``event_id`` (a mirror repeats its source's lines) in ``(at, event_id)`` order."""
+    seen: dict[str, dict] = {}
+    for event in annotations:
+        if event.get("event") in ANNOTATION_EVENTS and isinstance(
+            event.get("event_id"), str
+        ):
+            seen.setdefault(event["event_id"], event)
+    notes: dict[str, _Notes] = defaultdict(lambda: _Notes(set(), [], decided=[]))
+    retired_sources: set[str] = set()
+    for event in sorted(seen.values(), key=lambda e: (str(e.get("at")), e["event_id"])):
+        name, ask_id = event["event"], event.get("ask_id")
+        if name == "source_retired" and isinstance(event.get("source"), str):
+            retired_sources.add(event["source"])
+        if not isinstance(ask_id, str):  # a source-level line, for example torn_tail
+            continue
+        note = notes[ask_id]
+        if name == "flagged":
+            note.flags.add(event["reason"])
+            words = event.get("words")
+            if isinstance(words, str) and words and words not in note.words:
+                note.words.append(words)
+        elif name == "classified":
+            note.category, note.complexity = event["category"], event["complexity"]
+        elif name == "decided":
+            note.decided.append(
+                {
+                    k: event.get(k)
+                    for k in (
+                        "pipeline",
+                        "config",
+                        "attempt",
+                        "status",
+                        "answer",
+                        "tokens",
+                        "seconds",
+                        "result_ref",
+                        "at",
+                        "by",
+                        "event_id",
+                    )
+                }
+            )
+        elif name == "source_retired":
+            note.retired = True
+    for note in notes.values():
+        note.decided.sort(
+            key=lambda d: (
+                PIPELINES.index(d["pipeline"]) if d["pipeline"] in PIPELINES else 99,
+                d["config"],
+                d["attempt"],
+                str(d["at"]),
+                d["event_id"],
+            )
+        )
+    return notes, retired_sources
+
+
+def _answer(resolved: Resolved) -> dict:
+    return {
+        "channel": resolved.channel,
+        "answer": resolved.answer,
+        "evidence_at": resolved.evidence_at,
+        "match": resolved.match,
+        "evidence": resolved.evidence,
+        "time_to_answer_s": resolved.seconds,
+        "time_to_answer_reason": resolved.seconds_reason,
+        "by": resolved.by,
+        "via": resolved.via,
+        "event_id": resolved.event_id,
+    }
+
+
+def _age_s(row: Row, now: datetime) -> int | None:
+    asked = parse_time(row.asked_at)
+    if row.status != "open" or asked is None:
+        return None
+    return max(
+        0, int((now - asked).total_seconds())
+    )  # display only, so a clock skew shows 0
+
+
+def _item(
+    row: Row,
+    now: datetime,
+    note: _Notes | None,
+    resolved: Resolved | None,
+    twins: list[str],
+    with_decided: bool,
+) -> dict:
+    note = note or _Notes(set(), [], decided=[])
+    closed = row.status != "open"
+    flags = (
+        set(row.flags) | note.flags | ({"source_retired"} if note.retired else set())
+    )
+    return {
+        "code": row.code,
+        "ask_id": row.ask_id,
+        "worktree": row.worktree,
+        "session": row.session,
+        "run": row.run,
+        "dispatch": row.dispatch,
+        "kind": row.kind,
+        "question": row.question,
+        "options": row.options,
+        "payload_hash": row.payload_hash,
+        "source": row.source,
+        "asked_at": row.asked_at,
+        "age_s": _age_s(row, now),
+        "status": row.status,
+        "flags": sorted(flags),
+        "flag_words": list(note.words),
+        "possible_duplicates": list(twins),
+        "source_retired": note.retired,
+        "category": note.category,
+        "complexity": note.complexity,
+        "answer": _answer(resolved) if resolved is not None else None,
+        "decided": list(note.decided) if (with_decided or closed) else [],
+    }
+
+
+def build_view(
+    fold: Fold,
+    now: datetime,
+    *,
+    history: bool = False,
+    decided: bool = False,
+    annotations: Iterable[dict] = (),
+    scan_at: str | None = None,
+    labels: Iterable[str] = (),
+    locations: Mapping[str, tuple[str, str]] | None = None,
+) -> dict:
+    """The ``decisions-view/1`` read model of ``fold`` at ``now`` (requirements 10.2). Pure.
+
+    ``history`` adds answered and withdrawn entries (resolved history); without it ``items`` holds
+    open entries only. ``decided`` adds the Decide results of open entries; the results of a
+    closed entry are always carried. ``annotations`` are the annotation events (``annotations_of``),
+    ``scan_at`` the time of the last complete scan the view rests on, ``labels`` the coverage labels
+    that are not source problems (for example ``cursor_behind``), and ``locations`` maps a source
+    file name to ``(path, read_from)`` with ``read_from`` ``source`` or ``mirror`` (default
+    ``(None, "source")``). ``complete`` is the fold's own flag and no label set.
+    """
+    notes, retired_sources = _notes(annotations)
+    resolved = {r.ask_id: r for r in fold.resolved}
+    twins = {
+        f.ask_id: list(f.detail) for f in fold.flags if f.name == "possible_duplicate"
+    }
+    coverage = sorted(set(labels))
+    where = locations or {}
+    return {
+        "schema": SCHEMA,
+        "generated_at": iso_utc(now),
+        "scan_at": scan_at,
+        "coverage": coverage,
+        "sources": [
+            {
+                "name": name,
+                "path": where.get(name, (None, "source"))[0],
+                "read_from": where.get(name, (None, "source"))[1],
+                "status": _source_status(label, name in retired_sources),
+            }
+            for name, label in fold.coverage.items()
+        ],
+        "problems": [
+            {"source": p.source, "offset": p.offset, "reason": p.reason}
+            for p in fold.problems
+        ],
+        "skipped_newer": fold.skipped_newer,
+        "complete": fold.complete and not coverage,
+        "items": [
+            _item(
+                row,
+                now,
+                notes.get(row.ask_id),
+                resolved.get(row.ask_id),
+                twins.get(row.ask_id, []),
+                decided,
+            )
+            for row in fold.rows
+            if history or row.status == "open"
+        ],
+    }
+
+
+def failure_reason(view: dict) -> str | None:
+    """The ``outstanding: failed`` token a view of an unreadable ledger must give, or None.
+
+    ``damaged_source``, ``newer_version`` and ``missing_source`` are read from the per-source
+    status, so a label such as ``cursor_behind`` is not a failure (requirements 8.1, 8.2).
+    """
+    statuses = {s["status"] for s in view["sources"]}
+    if "damaged" in statuses:
+        return "damaged_source"
+    if "newer_version" in statuses or view["skipped_newer"]:
+        return "newer_version"
+    if "missing" in statuses:
+        return "missing_source"
+    return None
+
+
+# ------------------------------------------------------------ the fingerprint (requirements 8.2)
+
+
+def fingerprint(view: dict) -> str:
+    """SHA-256 hex of the canonical JSON of ``[ask_id, payload_hash, status, flag kinds]`` per open entry.
+
+    Entries are sorted by ``ask_id`` and flag kinds are a sorted set. Age, scan time, coverage
+    labels, flag counts, candidate words, classification and Decide results are not read, so a
+    second candidate of an existing flag kind changes nothing; answered and withdrawn entries are
+    not in it, so answering removes one entry and changes it once. It is pure: a damaged source
+    cannot be told from this value, so ``LastShown.store`` refuses a view ``failure_reason`` names.
+    """
+    entries = [
+        [
+            item["ask_id"],
+            item["payload_hash"],
+            item["status"],
+            sorted(set(item["flags"])),
+        ]
+        for item in view["items"]
+        if item["status"] == "open"
+    ]
+    entries.sort(key=lambda entry: entry[0])
+    text = json.dumps(
+        entries, sort_keys=True, separators=(",", ":"), ensure_ascii=False
+    )
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
+
+
+def change_state(view: dict, shown: "Shown | None") -> str:
+    """``list`` (changed, nonempty: print it and store), ``empty`` (print the empty sentinel and
+    store) or ``unchanged`` (print the unchanged sentinel), requirements 8.1 cases 1 to 3."""
+    if shown is not None and shown.fingerprint == fingerprint(view):
+        return "unchanged"
+    return "list" if any(i["status"] == "open" for i in view["items"]) else "empty"
+
+
+# ---------------------------------------------------------- the last-shown state (requirements 8.3)
+
+_HEX64 = re.compile(r"[0-9a-f]{64}")
+
+
+@dataclass(frozen=True)
+class Shown:
+    fingerprint: str
+    shown_at: str
+
+
+class ViewIncomplete(Exception):
+    """A view of a damaged, newer-format or missing source may not be stored."""
+
+    def __init__(self, reason: str):
+        super().__init__(reason)
+        self.reason = reason
+
+
+class LastShown:
+    """The fingerprint last printed for one Coordinator checkout root.
+
+    One file per root at ``state_base()/superclaude/decisions-view/<root_key>.json`` (requirements
+    8.3); ``state_home`` replaces ``state_base``'s default (a test points it at ``tmp_path``). The
+    caller holds ``lock()`` across its read, its print and its write; ``read`` and ``write`` take no
+    lock themselves, because a second ``flock`` in one process would wait for the first.
+    """
+
+    def __init__(self, root: str | Path, state_home: str | Path | None = None):
+        self.root = Path(root).resolve()
+        self.path = (
+            state_base(state_home)
+            / "superclaude"
+            / STATE_FOLDER
+            / f"{root_key(self.root)}.json"
+        )
+
+    @contextlib.contextmanager
+    def lock(self, timeout: float = LOCK_TIMEOUT_SECONDS) -> Iterator[None]:
+        """``decisions-view.lock`` beside the state file; ``LockTimeout`` after ``timeout`` s.
+
+        The private umask is entered first: ``locked`` makes the folder under the process umask.
+        """
+        with private_umask(), locked(self.path, LOCK_NAME, timeout):
+            yield
+
+    def _usable(self, data: Any) -> bool:
+        return (
+            isinstance(data, dict)
+            and data.get("v") == LAST_SHOWN_VERSION
+            and data.get("root") == str(self.root)
+            and isinstance(data.get("fingerprint"), str)
+            and _HEX64.fullmatch(data["fingerprint"]) is not None
+            and isinstance(data.get("shown_at"), str)
+        )
+
+    def read(self, now: datetime) -> Shown | None:
+        """The stored fingerprint, or None for a first run.
+
+        An unreadable, wrong-version or wrong-root file is renamed ``<name>.invalid-<UTC time>``
+        (``-<n>`` is added when that name exists, as ``store._set_aside_damaged`` does, so an
+        earlier invalid file is never overwritten) and None is returned: it is a first run, never
+        "unchanged". A rename that fails raises ``OSError`` and the caller reports
+        ``state_write_failed``.
+        """
+        try:
+            data = json.loads(self.path.read_text(encoding="utf-8"))
+        except FileNotFoundError:
+            return None
+        except (OSError, ValueError):
+            data = None
+        if self._usable(data):
+            return Shown(data["fingerprint"], data["shown_at"])
+        stamp = iso_utc(now).replace("-", "").replace(":", "")
+        target = self.path.with_name(f"{self.path.name}.invalid-{stamp}")
+        n = 0
+        while target.exists():
+            n += 1
+            target = self.path.with_name(f"{self.path.name}.invalid-{stamp}-{n}")
+        self.path.rename(target)
+        return None
+
+    def write(self, fingerprint_hex: str, now: datetime) -> None:
+        """Store ``fingerprint_hex`` with ``write_atomic`` inside ``private_umask`` (mode 0600)."""
+        with private_umask():
+            write_atomic(
+                self.path,
+                {
+                    "v": LAST_SHOWN_VERSION,
+                    "root": str(self.root),
+                    "fingerprint": fingerprint_hex,
+                    "shown_at": iso_utc(now),
+                },
+            )
+
+    def store(self, view: dict, now: datetime) -> None:
+        """Store the fingerprint of ``view``; raise ``ViewIncomplete`` instead when a source is
+        damaged, newer or missing, so a damaged source never advances the stored value."""
+        reason = failure_reason(view)
+        if reason is not None:
+            raise ViewIncomplete(reason)
+        self.write(fingerprint(view), now)
+
+
+# ---------------------------------------------------------------- the renderers (requirements 8.4)
+
+
+def age_text(seconds: int | None) -> str:
+    """``45s``, ``12m``, ``3h`` or ``2d``; ``-`` when the ask has no time."""
+    if seconds is None:
+        return "-"
+    for limit, size, unit in ((60, 1, "s"), (3600, 60, "m"), (86400, 3600, "h")):
+        if seconds < limit:
+            return f"{seconds // size}{unit}"
+    return f"{seconds // 86400}d"
+
+
+def _option_lines(options: list | None) -> list[str]:
+    lines = []
+    for i, option in enumerate(options or [], 1):  # numbered as in the relay body
+        label, description = option.get("label", ""), option.get("description", "")
+        lines.append(
+            sanitize(f"{i}. {label}" + (f" - {description}" if description else ""))
+        )
+    return lines
+
+
+def render_outstanding(view: dict) -> str:
+    """The outstanding list (requirements 8.4), or ``No outstanding decisions.`` when none is open.
+
+    First line ``scan: ...``; then, oldest ``asked_at`` first, ``<code> | <worktree> | <age> |
+    <question, first 160 characters> | <flags or ->`` and the options numbered; a flagged entry adds
+    its candidate words on an indented line; entries that name each other in ``possible_duplicates``
+    share one line naming every code; asks of retired worktrees are one counted last line. No header,
+    no table border, no DONE / NEXT table. Only open entries appear, whatever the view holds.
+    """
+    open_items = [i for i in view["items"] if i["status"] == "open"]
+    if not open_items:
+        return NO_OUTSTANDING_LINE
+    shown = [i for i in open_items if not i["source_retired"]]
+    by_id = {i["ask_id"]: i for i in shown}
+    out = [scan_line(view)]
+    done: set[str] = set()
+    for item in shown:
+        if item["ask_id"] in done:
+            continue
+        group = [by_id[a] for a in item["possible_duplicates"] if a in by_id] or [item]
+        done.update(i["ask_id"] for i in group)
+        flags = [f for f in item["flags"] if f != "source_retired"]
+        out.append(
+            " | ".join(
+                [
+                    ", ".join(i["code"] or i["ask_id"] for i in group),
+                    sanitize(item["worktree"] or "-"),
+                    age_text(item["age_s"]),
+                    sanitize((item["question"] or "-")[:QUESTION_CHARS]),
+                    ",".join(flags) or "-",
+                ]
+            )
+        )
+        out += _option_lines(item["options"])
+        if item["flag_words"]:
+            out.append(
+                "  words: " + " / ".join(sanitize(w) for w in item["flag_words"])
+            )
+    retired = len(open_items) - len(shown)
+    if retired:
+        out.append(retired_line(retired))
+    return "\n".join(out)
diff --git a/tests/asks/test_decision_view.py b/tests/asks/test_decision_view.py
new file mode 100644
index 000000000..0963b3bce
--- /dev/null
+++ b/tests/asks/test_decision_view.py
@@ -0,0 +1,919 @@
+"""The shared read model, the fingerprint, the last-shown state and the renderers of the outstanding-
+decision ledger (issue 989, Task 18; requirements 8.1 to 8.4, 10.2).
+
+Every fold is built with the real fold over real events written by the real ``append`` into files
+under ``tmp_path``; the ``root`` and ``state_home`` fixtures assert that every writable root is
+temporary (M-7). No test here builds a tool result, so none carries ``stand_in``.
+"""
+
+from __future__ import annotations
+
+import builtins
+import hashlib
+import json
+import os
+import stat
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_view as dv
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_record import build_event_id
+from superclaude.cli.asks.decision_store import Source, read_source
+from superclaude.cli.engine.state import LockTimeout, root_key
+from tests.asks.test_decision_store import (
+    ASK,
+    COORD,
+    T2,
+    TRANSCRIPT,
+    W,
+    ask_event,
+    close_event,
+    envelope,
+    write_source,
+)
+
+NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
+OPTIONS = [
+    {"label": "integration", "description": "the testing branch"},
+    {"label": "master", "description": ""},
+]
+
+
+@pytest.fixture
+def root(tmp_path: Path) -> Path:
+    path = tmp_path / "worktrees"
+    path.mkdir()
+    assert (
+        tmp_path.resolve() in path.resolve().parents
+    )  # every writable root is temporary
+    return path
+
+
+@pytest.fixture
+def state_home(tmp_path: Path) -> Path:
+    path = tmp_path / "state"
+    assert (
+        tmp_path.resolve() in path.parents
+    )  # the last-shown state is written only here
+    return path
+
+
+def aid(n: int) -> str:
+    return ASK if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"
+
+
+def hash_of(n: int) -> str:
+    return f"{n:064x}"
+
+
+# ------------------------------------------------------------------ annotation builders
+
+
+def flagged(n: int, reason: str, words: str | None, ref: str, **over) -> dict:
+    line = envelope(
+        "flagged",
+        aid(n),
+        reason=reason,
+        candidates=[aid(n)],
+        words=words,
+        evidence=None,
+    )
+    line["event_id"] = build_event_id("flagged", reason=reason, ask_id=aid(n), ref=ref)
+    line.update(over)
+    return line
+
+
+def classified(n: int, category: str = "scope", complexity: str = "small") -> dict:
+    line = envelope(
+        "classified",
+        aid(n),
+        category=category,
+        complexity=complexity,
+        taxonomy_version="1",
+    )
+    line["event_id"] = build_event_id("classified", ask_id=aid(n), taxonomy_version="1")
+    return line
+
+
+def decided(n: int, pipeline: str, answer: str = "integration", attempt="a1") -> dict:
+    line = envelope(
+        "decided",
+        aid(n),
+        pipeline=pipeline,
+        config="cfg",
+        attempt=attempt,
+        answer=answer,
+        tokens=120,
+        seconds=4.5,
+        result_ref=None,
+        status="succeeded",
+    )
+    line["event_id"] = build_event_id(
+        "decided", ask_id=aid(n), pipeline=pipeline, config="cfg", attempt=attempt
+    )
+    line["by"] = "decide:test"
+    return line
+
+
+def retired(n: int, source: str = W) -> dict:
+    line = envelope(
+        "source_retired", aid(n), source=source, retired_at="2026-12-18T09:00:00Z"
+    )
+    line["event_id"] = build_event_id("source_retired", ask_id=aid(n), source=source)
+    line["by"] = "retire"
+    return line
+
+
+# ------------------------------------------------------------------------------- helpers
+
+
+def read_all(root: Path, files: dict[str, list[dict]]):
+    """Write each event with the real writer and read every file back with the real reader."""
+    return [
+        (name, read_source(write_source(root, name, events)))
+        for name, events in files.items()
+    ]
+
+
+def view_of(pairs, now: datetime = NOW, registered=(), **kw) -> dict:
+    return dv.build_view(
+        fold(pairs, registered=registered),
+        now,
+        annotations=dv.annotations_of(pairs),
+        **kw,
+    )
+
+
+def open_ids(view: dict) -> list[str]:
+    return [i["ask_id"] for i in view["items"] if i["status"] == "open"]
+
+
+def damage(path: Path) -> None:
+    with open(path, "ab") as handle:  # an LF-terminated line that is not JSON
+        handle.write(b"{this is not json\n")
+
+
+def newer(path: Path) -> None:
+    with open(path, "ab") as handle:
+        handle.write(
+            b'{"v":2,"event":"asked","event_id":"x","ask_id":"y",'
+            b'"at":"2026-12-17T19:00:00Z","by":"engine:asks"}\n'
+        )
+
+
+def expected_fingerprint(entries: list) -> str:
+    text = json.dumps(entries, sort_keys=True, separators=(",", ":"))
+    return hashlib.sha256(text.encode()).hexdigest()
+
+
+# ===================================================================== the view keys (Task 18)
+
+
+def test_the_view_has_the_fields_of_requirements_10_2(root):
+    pairs = read_all(root, {W: [ask_event(1), ask_event(2)], COORD: []})
+    view = view_of(
+        pairs,
+        scan_at="2026-12-18T09:55:00Z",
+        labels=["cursor_behind"],
+        locations={W: (str(root / W), "mirror")},
+    )
+
+    assert list(view) == [
+        "schema",
+        "generated_at",
+        "scan_at",
+        "coverage",
+        "sources",
+        "problems",
+        "skipped_newer",
+        "complete",
+        "items",
+    ]
+    assert view["schema"] == "decisions-view/1"
+    assert view["generated_at"] == "2026-12-18T10:00:00Z"
+    assert view["scan_at"] == "2026-12-18T09:55:00Z"
+    assert view["coverage"] == ["cursor_behind"]
+    assert view["sources"] == [
+        {"name": COORD, "path": None, "read_from": "source", "status": "ok"},
+        {"name": W, "path": str(root / W), "read_from": "mirror", "status": "ok"},
+    ]
+    assert (view["problems"], view["skipped_newer"]) == ([], 0)
+    assert view["complete"] is False  # a coverage label is set (requirements 10.2)
+    assert view_of(pairs)["complete"] is True
+    json.dumps(view)  # plain data: ``--json`` prints it
+
+
+def test_each_item_carries_what_the_dashboard_and_decide_need(root):
+    note = ask_event(1, options=OPTIONS, dispatch="msg_42", run="run_7")
+    pairs = read_all(
+        root,
+        {
+            W: [
+                note,
+                classified(1),
+                flagged(1, "unverified_source", "yes, approve it", "r1"),
+            ],
+            COORD: [],
+        },
+    )
+    [item] = view_of(pairs)["items"]
+
+    assert list(item) == [
+        "code",
+        "ask_id",
+        "worktree",
+        "session",
+        "run",
+        "dispatch",
+        "kind",
+        "question",
+        "options",
+        "payload_hash",
+        "source",
+        "asked_at",
+        "age_s",
+        "status",
+        "flags",
+        "flag_words",
+        "possible_duplicates",
+        "source_retired",
+        "category",
+        "complexity",
+        "answer",
+        "decided",
+    ]
+    assert item["code"] == "q-000001" and item["ask_id"] == ASK
+    assert (item["worktree"], item["session"]) == ("issue-989", "6f1c2d40")
+    assert (item["dispatch"], item["run"], item["kind"]) == (
+        "msg_42",
+        "run_7",
+        "marker",
+    )
+    assert item["question"] == "Question 1?" and item["options"] == OPTIONS  # verbatim
+    assert item["payload_hash"] == hash_of(1) and item["source"] == W
+    assert item["asked_at"] == "2026-12-17T19:00:00Z"
+    assert item["age_s"] == 15 * 3600  # 2026-12-17T19:00:00Z to 2026-12-18T10:00:00Z
+    assert item["status"] == "open" and item["answer"] is None
+    assert item["flags"] == ["unverified_source"]
+    assert item["flag_words"] == ["yes, approve it"]
+    assert (item["category"], item["complexity"]) == ("scope", "small")
+
+
+def test_an_answer_carries_its_channel_the_exact_words_and_the_time_to_answer(root):
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(1),
+                close_event("answered", ASK, "rec1", answer="Ünï 'q'\n done"),
+            ]
+        },
+    )
+    [item] = view_of(pairs, history=True)["items"]
+
+    assert item["status"] == "answered" and item["age_s"] is None
+    assert item["answer"] == {
+        "channel": "chat",
+        "answer": "Ünï 'q'\n done",  # exact bytes, never normalised
+        "evidence_at": T2,
+        "match": "bound_code",
+        "evidence": {"record_uuid": "rec1", "transcript": TRANSCRIPT},
+        "time_to_answer_s": 20 * 60 + 41,
+        "time_to_answer_reason": None,
+        "by": "coordinator:COORD",
+        "via": "answered",
+        "event_id": f"answered:{ASK}:rec1",
+    }
+
+
+def test_problems_skipped_newer_and_source_status_come_from_the_fold(root):
+    pairs = read_all(
+        root, {W: [ask_event(1)], "bad.jsonl": [ask_event(2)], "new.jsonl": []}
+    )
+    damage(root / "bad.jsonl")
+    newer(root / "new.jsonl")
+    pairs = [(n, read_source(root / n)) for n, _ in pairs]
+    ghost = Source("ghost", root / "ghost")
+
+    view = view_of(pairs, registered=[ghost])
+
+    status = {s["name"]: s["status"] for s in view["sources"]}
+    assert status == {
+        "bad.jsonl": "damaged",
+        "ghost.jsonl": "missing",
+        "issue-989.jsonl": "ok",
+        "new.jsonl": "newer_version",
+    }
+    assert view["skipped_newer"] == 1 and view["complete"] is False
+    reasons = {(p["source"].rsplit("/", 1)[-1], p["reason"]) for p in view["problems"]}
+    assert ("ghost.jsonl", "missing_source") in reasons
+    assert any(r == "not_json" for _, r in reasons)
+
+
+def test_a_retired_source_is_labelled_retired(root):
+    pairs = read_all(root, {W: [ask_event(1)], COORD: [retired(1)]})
+    status = {s["name"]: s["status"] for s in view_of(pairs)["sources"]}
+    assert status == {COORD: "ok", W: "retired"}
+
+
+# ------------------------------------------------------- resolved history and Decide results
+
+
+def test_resolved_history_only_when_asked(root):
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(1),
+                ask_event(2),
+                ask_event(3),
+                close_event("answered", aid(1), "rec1"),
+                close_event("withdrawn", aid(2), "rec2"),
+            ]
+        },
+    )
+
+    plain = view_of(pairs)
+    assert open_ids(plain) == [aid(3)]
+    assert [i["ask_id"] for i in plain["items"]] == [aid(3)]  # never an answered entry
+    assert all(i["answer"] is None for i in plain["items"])
+
+    full = view_of(pairs, history=True)
+    by_status = {i["ask_id"]: i["status"] for i in full["items"]}
+    assert by_status == {aid(1): "answered", aid(2): "withdrawn", aid(3): "open"}
+    withdrawn = next(i for i in full["items"] if i["ask_id"] == aid(2))
+    assert (
+        withdrawn["answer"]["via"] == "withdrawn"
+    )  # recorded, never counted as an answer
+    assert withdrawn["answer"]["time_to_answer_s"] is None
+    assert open_ids(full) == [aid(3)]
+
+
+def test_decided_results_only_for_closed_entries_or_when_requested(root):
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(1),
+                ask_event(2),
+                close_event("answered", aid(1), "rec1"),
+                decided(1, "deep"),
+                decided(1, "quick"),
+                decided(2, "standard"),
+                decided(2, "quick", attempt="a2"),
+                decided(2, "quick", attempt="a1"),
+            ]
+        },
+    )
+
+    default = view_of(pairs, history=True)
+    closed = next(i for i in default["items"] if i["ask_id"] == aid(1))
+    still_open = next(i for i in default["items"] if i["ask_id"] == aid(2))
+    assert [d["pipeline"] for d in closed["decided"]] == ["quick", "deep"]
+    assert still_open["decided"] == []  # hidden while the ask is open
+
+    asked_for = view_of(pairs, decided=True)
+    [item] = asked_for["items"]
+    assert [(d["pipeline"], d["attempt"]) for d in item["decided"]] == [
+        ("quick", "a1"),
+        ("quick", "a2"),
+        ("standard", "a1"),
+    ]
+    assert set(item["decided"][0]) == {
+        "pipeline",
+        "config",
+        "attempt",
+        "status",
+        "answer",
+        "tokens",
+        "seconds",
+        "result_ref",
+        "at",
+        "by",
+        "event_id",
+    }
+
+
+def test_a_mirror_repeating_a_source_line_does_not_double_a_flag_word_or_a_result(root):
+    events = [
+        ask_event(1),
+        flagged(1, "unverified_source", "yes", "r1"),
+        decided(1, "quick"),
+    ]
+    pairs = read_all(root, {W: events, "issue-989.0a1b2c3d.jsonl": events[1:]})
+    [item] = view_of(pairs, decided=True)["items"]
+    assert item["flag_words"] == ["yes"] and len(item["decided"]) == 1
+
+
+def test_build_view_is_pure_and_opens_no_file(root, monkeypatch):
+    pairs = read_all(
+        root, {W: [ask_event(1), flagged(1, "unverified_source", "x", "r")]}
+    )
+    the_fold = fold(pairs)
+    before = the_fold.to_json()
+    notes = dv.annotations_of(pairs)
+
+    def refuse(*a, **k):
+        raise AssertionError("build_view opened a file")
+
+    with monkeypatch.context() as patch:
+        patch.setattr(builtins, "open", refuse)
+        patch.setattr(Path, "open", refuse)
+        patch.setattr(Path, "read_text", refuse)
+        first = dv.build_view(the_fold, NOW, annotations=notes)
+        again = dv.build_view(the_fold, NOW, annotations=notes)
+        assert dv.fingerprint(first) == dv.fingerprint(again)
+        assert dv.render_outstanding(first)
+    assert first == again and the_fold.to_json() == before
+
+
+# ===================================================================== the fingerprint
+
+
+def test_the_fingerprint_is_the_hash_of_the_canonical_open_entries(root):
+    pairs = read_all(root, {W: [ask_event(1), ask_event(2)], COORD: []})
+    expected = expected_fingerprint(
+        [[aid(2), hash_of(2), "open", []], [ASK, hash_of(1), "open", []]]
+    )
+    assert dv.fingerprint(view_of(pairs)) == expected
+    assert (
+        dv.fingerprint(view_of(pairs, history=True)) == expected
+    )  # history is not in it
+    assert dv.fingerprint(view_of([(W, read_source(root / W))])) == expected
+
+
+def test_a_new_ask_changes_the_fingerprint(root):
+    first = dv.fingerprint(view_of(read_all(root, {W: [ask_event(1)]})))
+    second = dv.fingerprint(view_of(read_all(root, {W: [ask_event(2)]})))
+    assert first != second
+    assert second == expected_fingerprint(
+        [[aid(2), hash_of(2), "open", []], [ASK, hash_of(1), "open", []]]
+    )
+
+
+def test_a_second_candidate_of_an_existing_flag_kind_does_not_change_it(root):
+    base = [ask_event(1), ask_event(2)]
+    before = dv.fingerprint(view_of(read_all(root, {W: base})))
+
+    one = dv.fingerprint(
+        view_of(read_all(root, {W: [flagged(1, "unverified_source", "yes", "r1")]}))
+    )
+    assert one != before  # a new flag kind is a change the owner must see
+
+    two = dv.fingerprint(
+        view_of(
+            read_all(
+                root,
+                {W: [flagged(1, "unverified_source", "no, the other one", "r2")]},
+            )
+        )
+    )
+    assert two == one  # more words of the same kind are shown on request only
+
+    kind = dv.fingerprint(
+        view_of(read_all(root, {W: [flagged(1, "hash_mismatch", "z", "r3")]}))
+    )
+    assert kind not in (one, before)
+
+
+def test_an_invalid_close_adds_one_flag_kind_however_many_repeat(root):
+    base = [ask_event(1), ask_event(2)]
+    plain = dv.fingerprint(view_of(read_all(root, {W: base})))
+    first = close_event("answered", ASK, "d1", channel="dashboard", by="dashboard:x")
+    second = close_event("answered", ASK, "d2", channel="dashboard", by="dashboard:x")
+
+    once = view_of(read_all(root, {W: [first]}))
+    [item] = [i for i in once["items"] if i["ask_id"] == ASK]
+    assert item["status"] == "open" and item["flags"] == ["invalid_close"]
+    twice = view_of(read_all(root, {W: [second]}))
+
+    assert dv.fingerprint(once) != plain
+    assert dv.fingerprint(twice) == dv.fingerprint(once)
+
+
+def test_answering_removes_an_entry_and_changes_the_fingerprint_once(root):
+    pairs = read_all(root, {W: [ask_event(1), ask_event(2)]})
+    both = dv.fingerprint(view_of(pairs))
+
+    answered = view_of(read_all(root, {W: [close_event("answered", ASK, "rec1")]}))
+    only_two = expected_fingerprint([[aid(2), hash_of(2), "open", []]])
+    assert dv.fingerprint(answered) == only_two != both
+    assert open_ids(answered) == [aid(2)]
+
+    # nothing that is not the owner's answer moves it again: not the history flag, a Decide
+    # result, a classification, another reading of the same list
+    more = read_all(root, {W: [decided(1, "quick"), classified(2)]})
+    assert dv.fingerprint(view_of(more, history=True, decided=True)) == only_two
+
+
+def test_what_the_requirements_exclude_does_not_change_it(root):
+    pairs = read_all(root, {W: [ask_event(1), ask_event(2)]})
+    base = dv.fingerprint(view_of(pairs))
+
+    later = datetime(2026, 12, 19, 3, 0, 0, tzinfo=timezone.utc)  # age
+    assert dv.fingerprint(view_of(pairs, now=later)) == base
+    assert (
+        dv.fingerprint(view_of(pairs, scan_at="2026-12-18T09:00:00Z")) == base
+    )  # scan time
+    assert (
+        dv.fingerprint(view_of(pairs, labels=["cursor_behind", "x"])) == base
+    )  # coverage
+    more = read_all(
+        root, {W: [classified(1), decided(2, "deep")]}
+    )  # classification, Decide
+    assert dv.fingerprint(view_of(more, decided=True)) == base
+
+
+def test_a_damaged_source_never_advances_the_stored_fingerprint(root, state_home):
+    last = dv.LastShown(root / "Coordinator-checkout", state_home)
+    good = view_of(read_all(root, {W: [ask_event(1)], "other.jsonl": []}))
+    last.store(good, NOW)
+    stored = last.read(NOW)
+    assert stored is not None and stored.fingerprint == dv.fingerprint(good)
+
+    # a second source gains a readable ask and a damaged line: the fingerprint of what is readable
+    # would be a different value, but the view is not complete and is never stored
+    pairs = read_all(root, {"other.jsonl": [ask_event(2)]})
+    damage(root / "other.jsonl")
+    pairs = [(n, read_source(root / n)) for n in (W, "other.jsonl")]
+    view = view_of(pairs)
+    assert view["complete"] is False and dv.failure_reason(view) == "damaged_source"
+    assert dv.fingerprint(view) != stored.fingerprint
+
+    with pytest.raises(dv.ViewIncomplete) as excinfo:
+        last.store(view, NOW)
+    assert excinfo.value.reason == "damaged_source"
+    assert last.read(NOW) == stored  # the stored value did not advance
+
+
+def test_failure_reason_names_each_unreadable_state_and_no_label_is_one(root):
+    ok = read_all(root, {W: [ask_event(1)]})
+    assert dv.failure_reason(view_of(ok)) is None
+    assert dv.failure_reason(view_of(ok, labels=["cursor_behind"])) is None
+
+    damage(root / W)
+    assert dv.failure_reason(view_of([(W, read_source(root / W))])) == "damaged_source"
+
+    other = read_all(root, {"n.jsonl": [ask_event(2)]})
+    newer(root / "n.jsonl")
+    assert (
+        dv.failure_reason(view_of([("n.jsonl", read_source(root / "n.jsonl"))]))
+        == "newer_version"
+    )
+
+    ghost = Source("ghost", root / "ghost")
+    assert dv.failure_reason(view_of(other, registered=[ghost])) == "missing_source"
+
+
+# ===================================================================== the sentinel lines
+
+
+def test_the_sentinel_lines_have_the_exact_formats():
+    digest = "0123456789abcdef" * 4
+    assert dv.unchanged_line(digest) == "outstanding: unchanged 01234567"
+    assert dv.empty_line(digest) == "outstanding: empty 01234567"
+    for token in dv.FAILURE_TOKENS:
+        assert dv.failed_line(token) == f"outstanding: failed {token}"
+    assert dv.FAILURE_TOKENS == (
+        "exception",
+        "lock_timeout",
+        "damaged_source",
+        "newer_version",
+        "missing_source",
+        "coordinator_checkout_missing",
+        "coordinator_checkout_ambiguous",
+        "state_write_failed",
+    )
+    assert (
+        dv.damaged_line(3, "/x/y.jsonl")
+        == "ledger damaged: 3 unreadable lines in /x/y.jsonl"
+    )
+    assert dv.NO_OUTSTANDING_LINE == "No outstanding decisions."
+    assert dv.retired_line(2) == "2 open questions from retired worktrees"
+
+
+def test_the_check_states_follow_requirements_8_1(root, state_home):
+    """The five states of check D: empty-first, new, unchanged, answered-last, person-requested."""
+    last = dv.LastShown(root, state_home)
+    printed: list[str] = []
+
+    def check(pairs, now=NOW) -> None:
+        view = view_of(pairs)
+        with last.lock():
+            shown = last.read(now)
+            state = dv.change_state(view, shown)
+            if state == "unchanged":
+                printed.append(dv.unchanged_line(dv.fingerprint(view)))
+            else:
+                printed.append(
+                    dv.render_outstanding(view)
+                    if state == "list"
+                    else dv.empty_line(dv.fingerprint(view))
+                )
+                last.store(view, now)
+
+    nothing = read_all(root, {COORD: []})
+    check(nothing)  # empty on the first run
+    check(read_all(root, {W: [ask_event(1)]}))  # a new ask: the list
+    check([(W, read_source(root / W))])  # nothing changed: only the sentinel
+    check(
+        read_all(root, {W: [close_event("answered", ASK, "rec1")]})
+    )  # the last one closed
+    check([(W, read_source(root / W))])  # still empty: only the sentinel
+    request = dv.render_outstanding(
+        view_of([(W, read_source(root / W))])
+    )  # no state touched
+
+    empty = hashlib.sha256(b"[]").hexdigest()[:8]
+    one = expected_fingerprint([[ASK, hash_of(1), "open", []]])[:8]
+    assert printed[0] == f"outstanding: empty {empty}"
+    assert printed[1].startswith("scan: unknown\nq-000001 | issue-989 | ")
+    assert printed[2] == f"outstanding: unchanged {one}"
+    assert printed[3] == f"outstanding: empty {empty}"  # the last question closed
+    assert printed[4] == f"outstanding: unchanged {empty}"  # already shown empty
+    assert (
+        request == "No outstanding decisions."
+    )  # the request path, and it stored nothing
+    assert dv.LastShown(root, state_home).read(NOW).fingerprint[:8] == empty
+
+
+def test_change_state_without_a_stored_value_never_says_unchanged(root):
+    nonempty = view_of(read_all(root, {W: [ask_event(1)]}))
+    assert dv.change_state(nonempty, None) == "list"
+    empty = view_of(read_all(root, {COORD: []}))
+    assert dv.change_state(empty, None) == "empty"
+    same = dv.Shown(dv.fingerprint(nonempty), "2026-12-18T09:00:00Z")
+    assert dv.change_state(nonempty, same) == "unchanged"
+    assert dv.change_state(empty, same) == "empty"  # the last question closed
+    assert dv.change_state(empty, dv.Shown(dv.fingerprint(empty), "x")) == "unchanged"
+
+
+# ===================================================================== the last-shown state
+
+
+def test_the_state_file_is_one_per_root_and_beside_its_lock(root, state_home):
+    first, second = root / "one", root / "two"
+    first.mkdir()
+    second.mkdir()
+    a, b = dv.LastShown(first, state_home), dv.LastShown(second, state_home)
+
+    assert (
+        a.path
+        == state_home / "superclaude" / "decisions-view" / f"{root_key(first)}.json"
+    )
+    assert a.path != b.path
+    digest = "ab" * 32
+    a.write(digest, NOW)
+    assert a.read(NOW) == dv.Shown(digest, "2026-12-18T10:00:00Z")
+    assert b.read(NOW) is None  # another root has no state
+    with a.lock():
+        assert (a.path.parent / "decisions-view.lock").exists()
+
+
+def test_the_default_state_folder_is_the_xdg_state_home(root, tmp_path, monkeypatch):
+    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
+    last = dv.LastShown(root)
+    assert tmp_path.resolve() in last.path.resolve().parents
+    assert last.path.parent == tmp_path / "xdg" / "superclaude" / "decisions-view"
+
+
+def test_the_state_content_and_modes_follow_requirements_8_3(root, state_home):
+    old = os.umask(0o022)  # a caller umask must not widen the files
+    try:
+        last = dv.LastShown(root, state_home)
+        last.write("cd" * 32, NOW)
+        with last.lock():
+            pass
+    finally:
+        os.umask(old)
+
+    assert json.loads(last.path.read_text()) == {
+        "v": 1,
+        "root": str(root.resolve()),
+        "fingerprint": "cd" * 32,
+        "shown_at": "2026-12-18T10:00:00Z",
+    }
+    assert stat.S_IMODE(last.path.stat().st_mode) == 0o600
+    assert stat.S_IMODE(last.path.parent.stat().st_mode) == 0o700
+    assert (
+        stat.S_IMODE((last.path.parent / "decisions-view.lock").stat().st_mode) == 0o600
+    )
+    assert not list(last.path.parent.glob("*.tmp.*"))
+
+
+def test_a_missing_state_is_a_first_run_and_creates_nothing(root, state_home):
+    last = dv.LastShown(root, state_home)
+    assert last.read(NOW) is None
+    assert not state_home.exists()
+
+
+@pytest.mark.parametrize(
+    "content",
+    [
+        b"\xff\xfe not text at all",
+        b"{not json",
+        b'["a", "list"]',
+        json.dumps(
+            {"v": 2, "root": "R", "fingerprint": "ab" * 32, "shown_at": "t"}
+        ).encode(),
+        json.dumps({"fingerprint": "ab" * 32, "shown_at": "t"}).encode(),
+        json.dumps(
+            {"v": 1, "root": "R", "fingerprint": "short", "shown_at": "t"}
+        ).encode(),
+        json.dumps(
+            {"v": 1, "root": "/elsewhere", "fingerprint": "ab" * 32, "shown_at": "t"}
+        ).encode(),
+    ],
+    ids=[
+        "not_utf8",
+        "not_json",
+        "not_object",
+        "wrong_version",
+        "no_version",
+        "bad_fingerprint",
+        "other_root",
+    ],
+)
+def test_an_unusable_state_file_is_renamed_and_treated_as_a_first_run(
+    root, state_home, content
+):
+    last = dv.LastShown(root, state_home)
+    content = content.replace(b'"R"', json.dumps(str(root.resolve())).encode())
+    last.path.parent.mkdir(parents=True)
+    last.path.write_bytes(content)
+
+    assert last.read(NOW) is None  # a first run, never "unchanged"
+    renamed = last.path.with_name(f"{last.path.name}.invalid-20261218T100000Z")
+    assert not last.path.exists() and renamed.read_bytes() == content
+
+
+def test_a_state_file_holding_the_current_fingerprint_but_the_wrong_version_is_not_unchanged(
+    root, state_home
+):
+    view = view_of(read_all(root, {W: [ask_event(1)]}))
+    last = dv.LastShown(root, state_home)
+    last.path.parent.mkdir(parents=True)
+    last.path.write_text(
+        json.dumps(
+            {
+                "v": 2,
+                "root": str(root.resolve()),
+                "fingerprint": dv.fingerprint(view),
+                "shown_at": "2026-12-18T09:00:00Z",
+            }
+        )
+    )
+    shown = last.read(NOW)
+    assert shown is None and dv.change_state(view, shown) == "list"
+
+
+def test_an_invalid_file_is_never_overwritten_by_the_next_rename(root, state_home):
+    last = dv.LastShown(root, state_home)
+    last.path.parent.mkdir(parents=True)
+    names = []
+    for text in (b"first damage", b"second damage", b"third damage"):
+        last.path.write_bytes(text)
+        assert last.read(NOW) is None  # the same second, so the name collides
+        names.append(text)
+    invalid = sorted(p.name for p in last.path.parent.glob("*.invalid-*"))
+    stem = f"{last.path.name}.invalid-20261218T100000Z"
+    assert invalid == [stem, f"{stem}-1", f"{stem}-2"]
+    assert [(last.path.parent / n).read_bytes() for n in invalid] == names
+    assert not last.path.exists()
+
+
+def test_a_valid_state_is_left_alone(root, state_home):
+    last = dv.LastShown(root, state_home)
+    last.write("ab" * 32, NOW)
+    before = last.path.read_bytes()
+    assert last.read(NOW) == dv.Shown("ab" * 32, "2026-12-18T10:00:00Z")
+    assert last.path.read_bytes() == before
+    assert not list(last.path.parent.glob("*.invalid-*"))
+
+
+def test_the_lock_is_decisions_view_lock_and_times_out(root, state_home):
+    last = dv.LastShown(root, state_home)
+    with last.lock():
+        with pytest.raises(LockTimeout):
+            with last.lock(timeout=0.2):
+                pass
+    with last.lock(timeout=0.2):  # free again
+        pass
+
+
+def test_store_writes_the_fingerprint_of_a_complete_view(root, state_home):
+    view = view_of(read_all(root, {W: [ask_event(1)]}), labels=["cursor_behind"])
+    last = dv.LastShown(root, state_home)
+    last.store(view, NOW)  # a coverage label is printed, not a failure (8.2)
+    assert last.read(NOW) == dv.Shown(dv.fingerprint(view), "2026-12-18T10:00:00Z")
+
+
+# ===================================================================== the outstanding list
+
+
+def test_the_outstanding_list_has_the_format_of_requirements_8_4(root):
+    old = "2026-12-18T07:00:00Z"
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(2, question="Question 2?"),
+                ask_event(1, options=OPTIONS, question="Which branch?", asked_at=old),
+                flagged(1, "unverified_source", "yes, approve it", "r1"),
+                ask_event(
+                    3,
+                    question="Dup?",
+                    payload_hash="d" * 64,
+                    asked_at="2026-12-18T09:50:00Z",
+                ),
+                ask_event(
+                    4,
+                    question="Dup?",
+                    payload_hash="d" * 64,
+                    asked_at="2026-12-18T09:55:00Z",
+                ),
+                ask_event(5, question="Gone?", asked_at="2026-12-17T01:00:00Z"),
+            ],
+            COORD: [retired(5)],
+        },
+    )
+    view = view_of(pairs, scan_at="2026-12-18T09:55:00Z", labels=["cursor_behind"])
+    text = dv.render_outstanding(view)
+
+    lines = text.split("\n")
+    assert lines[0] == "scan: 2026-12-18T09:55:00Z cursor_behind"
+    assert lines[1:] == [
+        "q-000002 | issue-989 | 15h | Question 2? | -",
+        "q-000001 | issue-989 | 3h | Which branch? | unverified_source",
+        "1. integration - the testing branch",
+        "2. master",
+        "  words: yes, approve it",
+        "q-000003, q-000004 | issue-989 | 10m | Dup? | possible_duplicate",
+        "1 open questions from retired worktrees",
+    ]
+    for banned in ("DONE", "NEXT", "+--", "---", "answered"):
+        assert banned not in text
+    assert not any(line.startswith("|") for line in lines)
+
+
+def test_the_list_never_shows_a_closed_entry_even_from_a_history_view(root):
+    pairs = read_all(
+        root,
+        {W: [ask_event(1), ask_event(2), close_event("answered", ASK, "rec1")]},
+    )
+    text = dv.render_outstanding(view_of(pairs, history=True))
+    assert "q-000001" not in text and "q-000002" in text
+
+
+def test_an_empty_list_is_the_request_path_line_and_a_missing_scan_is_unknown(root):
+    pairs = read_all(root, {W: [ask_event(1), close_event("answered", ASK, "rec1")]})
+    assert dv.render_outstanding(view_of(pairs)) == "No outstanding decisions."
+    open_pairs = read_all(root, {"b.jsonl": [ask_event(2)]})
+    assert dv.render_outstanding(view_of(open_pairs)).split("\n")[0] == "scan: unknown"
+
+
+def test_the_question_is_cut_at_160_characters_and_sanitized_for_display_only(root):
+    long = "x" * 200
+    tricky = "a|b\n<b>c</b>\x1b[31m red"
+    pairs = read_all(
+        root,
+        {
+            W: [
+                ask_event(1, question=long),
+                ask_event(
+                    2,
+                    question=tricky,
+                    options=[{"label": "p|q", "description": "d\ne"}],
+                ),
+            ]
+        },
+    )
+    view = view_of(pairs)
+    lines = dv.render_outstanding(view).split("\n")
+    # both asks have one asked_at, so the lower ask id comes first
+    assert lines[1].split(" | ")[3] == "a\\|b &lt;b&gt;c&lt;/b&gt; red"
+    assert lines[2] == "1. p\\|q - d e"
+    assert lines[3].split(" | ")[3] == "x" * 160
+    assert "\x1b" not in "".join(lines)
+    # the file and the read model keep the raw text
+    assert next(i for i in view["items"] if i["ask_id"] == aid(2))["question"] == tricky
+    assert next(i for i in view["items"] if i["ask_id"] == ASK)["question"] == long
+
+
+def test_age_text_uses_one_short_unit():
+    assert [
+        dv.age_text(s) for s in (None, 0, 59, 60, 3599, 3600, 86399, 86400, 400000)
+    ] == [
+        "-",
+        "0s",
+        "59s",
+        "1m",
+        "59m",
+        "1h",
+        "23h",
+        "1d",
+        "4d",
+    ]


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/asks/decision_view.py is new (build_view, fingerprint, failure_reason, change_state, annotations_of, LastShown, ViewIncomplete, render_outstanding and the sentinel line functions). It has no production caller yet: Task 19 adds the `outstanding` command in decision_commands.py that calls it, and the dashboard and Decide readers use it later. No existing file was changed in this task.
- Implementer's choices to judge against the acceptance criteria and requirements 10.2 and 8.1/8.2 (merged-requirements.md ~line 530-546 and ~622): the fold carries no annotations, read_from, scan_at or cursor_behind, so build_view takes annotations, scan_at, labels and locations as optional inputs and annotations_of(sources) extracts annotation events from the read results; fingerprint(view) stays a pure function of open entries, and the "damaged source never advances it" guard is failure_reason(view) (damaged_source, newer_version, missing_source) which LastShown.store enforces by raising ViewIncomplete; a source status newer_version is added beside the four named in 10.2; retired asks stay in items and in the fingerprint with flag kind source_retired and render only as the counted line; the caller holds LastShown.lock() across read, print and write (read and write take no lock themselves); the invalid-file rename duplicates the naming rule of store._set_aside_damaged in about 8 lines; a state file with the wrong root or a fingerprint that is not 64 hex characters is treated as invalid (stricter than the requirements text).
- Check in particular: does a view with a damaged, newer-version or missing source really leave the stored fingerprint unchanged, and does an unreadable or wrong-version state file always give a first run (never "unchanged"); does the fingerprint exclude exactly what the plan lists and include exactly [ask_id, payload_hash, status, sorted set of flag kinds].
- Engine pin tests needed no change per the implementer. Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t18-test.log (41 passed in tests/asks/test_decision_view.py; 1291 passed in tests/asks plus tests/engine; ruff check and format pass). The package gate runs after Task 21.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
