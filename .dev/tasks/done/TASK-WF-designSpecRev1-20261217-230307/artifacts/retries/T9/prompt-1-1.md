ea2bd4b189e21ce97311fbb3cfc1d12a17b79cc5
Review one task for spec compliance.

Task brief: ## Task 9: Record each observed ask as an asked event before the relay

Depends on: Task 3, Task 6, Task 7

Create `src/superclaude/cli/asks/decision_ingest.py` with `record_scan(payload, now, *, sources) -> IngestSummary`. For each own-project ask of the scan (the payload shape `relay.own_project_asks` and `relay.own_project_keys` already select, `src/superclaude/cli/asks/relay.py:166` and `:138`), in payload order, append `asked` (envelope plus `code`, `worktree`, `session`, `run`, `dispatch`, `kind`, verbatim `question`, ordered `options`, `payload_hash` computed exactly as `store.payload_hash`, `asked_at` from the ask record never from scan time) to the source of the ask's worktree, resolved through the sweep row that carries the ask (the join field is UNVERIFIED: read the sweep payload shape in `src/superclaude/cli/sweep/` and `tests/sweep` before choosing it); when no registered worktree resolves, append to `Coordinator.jsonl` together with a `flagged unresolved_worktree` line. A repeated observation writes zero lines; a changed payload under one ask id writes one `flagged payload_conflict` and no second `asked`. The function never raises on a lock timeout; it returns it in the summary with the list of asks not written. Create `tests/asks/test_decision_cursor.py` for this module's tests (the file also holds the Task 11 tests).

Covers: REQ-989001, REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check A fixtures: a marker ask observed twice, one selection ask and one Dispatch ask give exactly three `asked` events, the Dispatch ask keeping its `tu:` identity.
- A restart (new process, same files) lists the same open ask ids; an ask that leaves a later scan or is coverage-excluded stays open in the fold (unresolved questions persist on disk and stay in the outstanding view).
- A lock timeout returns a summary naming the unwritten asks and raises nothing.

AC ids (source order): T9.AC1; T9.AC2; T9.AC3
T9.AC1 = `uv run pytest tests/asks/test_decision_cursor.py -v` passes with check A fixtures: a marker ask observed twice, one selection ask and one Dispatch ask give exactly three `asked` events, the Dispatch ask keeping its `tu:` identity.
T9.AC2 = A restart (new process, same files) lists the same open ask ids; an ask that leaves a later scan or is coverage-excluded stays open in the fold (unresolved questions persist on disk and stay in the outstanding view).
T9.AC3 = A lock timeout returns a summary naming the unwritten asks and raises nothing.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: ea2bd4b189e21ce97311fbb3cfc1d12a17b79cc5
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/decision_ingest.py b/src/superclaude/cli/asks/decision_ingest.py
new file mode 100644
index 000000000..e97bbafe8
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_ingest.py
@@ -0,0 +1,285 @@
+"""Record each observed ask as an ``asked`` event, before the relay sends it (issue 989).
+
+``record_scan`` is step 1 of the asks module's ``output`` (design section 5.1): for every own-project
+ask of one tick's scan, in payload order, it appends ``asked`` to the source of the ask's worktree
+(requirements 5.3, 6.1, 7.7). It starts no process: the git reads are the lookups of
+``decision_store`` (``registered_sources`` and ``coordinator_checkout``), and the caller passes their
+answers in a ``SourceMap`` (``source_map`` builds one from a git runner).
+
+The join field between an ask and its worktree (requirements 6.1 called it UNVERIFIED) is the
+ask's ``project_key``. The sweep sets it to the name of the Claude project folder of the ask's
+transcript (``sweep/report.py:1058-1062``, from ``probes.py:963``), which is the session's working
+folder written with every non-alphanumeric character as ``-`` (``relay._project_key``), and
+``relay.own_project_asks`` already selects by it (``relay.py:166-183``) and the relay contract pins it
+(``sweep/contract.py:30``). ``rows[].detail.worktree_path`` is not used: it comes only from the Orca
+join (``report.py:877``) and is null for every transcript-only row (``classify.py:1089``).
+
+A repeated observation writes zero lines: the ask is found in the folded ledger first, and a known
+ask keeps the code it was first given. A changed payload under one ask id writes one
+``flagged payload_conflict`` and no second ``asked``. A lock timeout is returned in the summary, never
+raised, and the source that timed out is not tried again in the same call.
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass, field
+from datetime import datetime
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.engine.clock import iso_utc, parse_time
+from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS
+
+from . import relay, store
+from .decision_fold import Fold, fold
+from .decision_match import short_code
+from .decision_record import RECORD_VERSION, build_event_id
+from .decision_store import (
+    COORDINATOR_SOURCE,
+    Checkout,
+    Failure,
+    GitRunner,
+    Source,
+    append,
+    coordinator_checkout,
+    read_registered,
+    read_source,
+    registered_sources,
+)
+
+BY = "engine:asks"  # requirements 5.1: the writer of the tick
+
+
+@dataclass(frozen=True)
+class SourceMap:
+    """What the tick knows about where asks are written (requirements 6.1 and 6.2).
+
+    ``registered`` are the registered checkouts, ``coordinator`` the Coordinator checkout; either
+    is a ``Failure`` with its reason token when git could not answer.
+    """
+
+    registered: list[Source] | Failure
+    coordinator: Checkout | Failure
+
+
+def source_map(git_runner: GitRunner, root: Path | str) -> SourceMap:
+    """The two lookups of ``decision_store`` for ``root``'s repository (no git literal here)."""
+    return SourceMap(
+        registered_sources(git_runner, root), coordinator_checkout(git_runner, root)
+    )
+
+
+@dataclass(frozen=True)
+class Unwritten:
+    """An ask that has no durable ``asked`` line (or no durable flag) after this call, and why."""
+
+    ask_id: str
+    reason: str
+
+
+@dataclass
+class IngestSummary:
+    """The counts of one ``record_scan`` and the asks it could not write.
+
+    ``asked`` and ``flagged`` count lines appended; ``unchanged`` counts asks already in the
+    ledger with the same payload (zero lines); ``unwritten`` lists the asks whose line was refused
+    or not tried, each with the reason token of the refusal; ``lock_timeout`` is True when any
+    source was busy for the whole wait.
+    """
+
+    asked: int = 0
+    flagged: int = 0
+    unchanged: int = 0
+    unwritten: list[Unwritten] = field(default_factory=list)
+    lock_timeout: bool = False
+
+
+def _worktree_of(ask: dict[str, Any], registered: list[Source]) -> Source | None:
+    """The one registered checkout whose project folder name is the ask's ``project_key``."""
+    key = ask.get("project_key")
+    if not isinstance(key, str):
+        return None
+    hits = [s for s in registered if relay._project_key(str(s.root)) == key]
+    return hits[0] if len(hits) == 1 else None  # two roots with one key: unresolved
+
+
+def _destination(
+    source: Source | None, coordinator: Checkout | Failure
+) -> Path | Failure:
+    """The file an ask is appended to: its worktree's source, else ``Coordinator.jsonl``."""
+    if source is None:
+        return (
+            coordinator.source_path
+            if isinstance(coordinator, Checkout)
+            else coordinator
+        )
+    if isinstance(coordinator, Checkout) and source.root == coordinator.root:
+        return coordinator.source_path  # the Coordinator's own source has no mirror
+    return source.path
+
+
+def _read_ledger(
+    registered: list[Source], coordinator: Checkout | Failure
+) -> tuple[Fold, set[str]]:
+    """The folded ledger of every source and the ``event_id`` of every line in it."""
+    checkout = coordinator if isinstance(coordinator, Checkout) else None
+    pairs = [
+        (s.name, read_registered(s, checkout))
+        for s in registered
+        if checkout is None or s.root != checkout.root
+    ]
+    if checkout is not None:
+        pairs.append((COORDINATOR_SOURCE, read_source(checkout.source_path)))
+    return fold(pairs), {e["event_id"] for _, r in pairs for e in r.events}
+
+
+def _asked(
+    ask: dict[str, Any],
+    code: str,
+    source: Source | None,
+    run: str | None,
+    stamp: str,
+) -> dict[str, Any]:
+    ask_id = ask["ask_id"]
+    row_id = ask.get("row_id")
+    recorded = parse_time(ask.get("record_time"))
+    return {
+        "event": "asked",
+        "event_id": build_event_id("asked", ask_id=ask_id),
+        "ask_id": ask_id,
+        "at": stamp,
+        "code": code,
+        "worktree": source.name if source is not None else None,
+        "session": ask_id.split(":", 2)[1] if ask_id.count(":") >= 2 else "",
+        "run": run,
+        "dispatch": row_id.removeprefix("orca:")
+        if isinstance(row_id, str) and row_id.startswith("orca:")
+        else None,
+        "kind": ask.get("kind"),
+        "question": ask.get("question"),
+        "options": ask.get("options") or [],
+        "payload_hash": store.payload_hash(ask),
+        # the time of the ask record, never the scan time (requirements 5.3)
+        "asked_at": iso_utc(recorded) if recorded is not None else None,
+    }
+
+
+def _flag(
+    reason: str, ask_id: str, ref: str, stamp: str, refused: dict | None = None
+) -> dict[str, Any]:
+    flag: dict[str, Any] = {
+        "event": "flagged",
+        "event_id": build_event_id("flagged", reason=reason, ask_id=ask_id, ref=ref),
+        "ask_id": ask_id,
+        "at": stamp,
+        "reason": reason,
+        "candidates": [ask_id],
+        "words": None,
+        "evidence": None,
+    }
+    if refused is not None:
+        flag["refused"] = refused
+    return flag
+
+
+class _Writer:
+    """Appends for one ``record_scan`` call and keeps its summary."""
+
+    def __init__(
+        self, summary: IngestSummary, seen: set[str], lock_timeout: float
+    ) -> None:
+        self.summary = summary
+        self.seen = seen  # event ids already in the ledger, so a repeat writes nothing
+        self.lock_timeout = lock_timeout
+        self.busy: set[Path] = set()  # sources that timed out in this call
+
+    def fail(self, ask_id: str, reason: str) -> bool:
+        self.summary.unwritten.append(Unwritten(ask_id, reason))
+        return False
+
+    def emit(self, dest: Path | Failure, event: dict[str, Any]) -> bool:
+        """True when the line is in the ledger (written now or already there)."""
+        ask_id = event["ask_id"]
+        if event["event_id"] in self.seen:
+            return True
+        if isinstance(dest, Failure):
+            return self.fail(ask_id, dest.reason)
+        if dest in self.busy:
+            return self.fail(ask_id, "lock_timeout")
+        result = append(dest, event, by=BY, lock_timeout=self.lock_timeout)
+        if not result.ok:
+            if result.reason == "lock_timeout":
+                self.busy.add(dest)
+                self.summary.lock_timeout = True
+            return self.fail(ask_id, result.reason or "refused")
+        self.seen.add(event["event_id"])
+        if result.status == "appended":
+            if event["event"] == "asked":
+                self.summary.asked += 1
+            else:
+                self.summary.flagged += 1
+        return True
+
+
+def record_scan(
+    payload: dict[str, Any],
+    now: datetime,
+    *,
+    sources: SourceMap,
+    run_id: str | None = None,
+    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+) -> IngestSummary:
+    """Append an ``asked`` line for each own-project ask of ``payload`` that the ledger lacks.
+
+    ``now`` stamps ``at``; ``run_id`` is the coordinator Run when the caller found it (else the
+    one Run the scan read). An ask whose worktree does not resolve goes to ``Coordinator.jsonl``
+    with a ``flagged unresolved_worktree`` line. Never raises on a lock timeout.
+    """
+    summary = IngestSummary()
+    asks = [
+        a
+        for a in relay.own_project_asks(payload)
+        if isinstance(a.get("ask_id"), str) and a["ask_id"]
+    ]
+    if not asks:
+        return summary
+    registered, coordinator = sources.registered, sources.coordinator
+    if isinstance(registered, Failure):  # git could not list the worktrees
+        summary.unwritten = [Unwritten(a["ask_id"], registered.reason) for a in asks]
+        return summary
+    ledger, seen = _read_ledger(registered, coordinator)
+    rows = {r.ask_id: r for r in ledger.rows if r.code is not None}
+    taken = {r.code for r in rows.values() if r.status == "open"}
+    writer = _Writer(summary, seen, lock_timeout)
+    stamp = iso_utc(now)
+    run = run_id or relay.single_run(payload)
+    for ask in asks:
+        ask_id = ask["ask_id"]
+        source = _worktree_of(ask, registered)
+        dest = _destination(source, coordinator)
+        held = rows.get(ask_id)
+        if held is None:
+            code = short_code(ask_id, taken)
+            taken.add(code)
+            if not writer.emit(dest, _asked(ask, code, source, run, stamp)):
+                continue
+        elif held.payload_hash != store.payload_hash(ask):
+            refused = {
+                **_asked(ask, held.code, source, run, stamp),
+                "v": RECORD_VERSION,
+                "by": BY,
+            }
+            writer.emit(
+                dest,
+                _flag(
+                    "payload_conflict", ask_id, refused["payload_hash"], stamp, refused
+                ),
+            )
+            continue
+        else:
+            summary.unchanged += 1
+        if source is None:
+            # the part of the ask id after the session names the ask record (a record or a tool use)
+            ref = ask_id.split(":", 2)[-1]
+            writer.emit(dest, _flag("unresolved_worktree", ask_id, ref, stamp))
+    return summary
diff --git a/tests/asks/test_decision_cursor.py b/tests/asks/test_decision_cursor.py
new file mode 100644
index 000000000..ec1902cd1
--- /dev/null
+++ b/tests/asks/test_decision_cursor.py
@@ -0,0 +1,562 @@
+"""Recording observed asks in the decision ledger (issue 989, Task 9; Task 11 adds the cursor tests).
+
+``record_scan`` appends one ``asked`` event per own-project ask of a scan to the source of the ask's
+worktree. Every test writes under ``tmp_path``; the ``world`` fixture asserts it (M-7). Check A
+(requirements 14.3) builds its asks with the real detector, so the suppressed marker copy of a
+Dispatch ask is the detector's own doing.
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+import sys
+from dataclasses import dataclass
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.asks import decision_ingest as di
+from superclaude.cli.asks import relay, store
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_ingest import (
+    BY,
+    SourceMap,
+    Unwritten,
+    record_scan,
+    source_map,
+)
+from superclaude.cli.asks.decision_match import short_code
+from superclaude.cli.asks.decision_record import build_event_id
+from superclaude.cli.asks.decision_store import (
+    LOCK_NAME,
+    Checkout,
+    Failure,
+    Source,
+    read_source,
+)
+from superclaude.cli.engine.clock import iso_utc, parse_time
+from superclaude.cli.engine.state import locked
+from superclaude.cli.sweep.asks import detect_asks
+from tests.asks.test_decision_append import lines_of
+from tests.asks.test_decision_rollup import FakeGit, porcelain
+
+NOW = datetime(2026, 12, 18, 9, 0, 0, tzinfo=timezone.utc)
+LATER = datetime(2026, 12, 18, 9, 5, 0, tzinfo=timezone.utc)
+RUN = "run_0123456789ab"
+SESSION = "6f1c2d40"
+
+
+@dataclass
+class World:
+    """A main checkout, three registered worktrees (one the Coordinator) and one stray folder."""
+
+    main: Path
+    w1: Path
+    w2: Path
+    coordinator: Path
+    stray: Path
+
+    @property
+    def registered(self) -> list[Source]:
+        return [
+            Source("IronClaude", self.main, "master"),
+            Source("issue-989", self.w1, "ironbelly/issue-989"),
+            Source("issue-7", self.w2, "ironbelly/issue-7"),
+            Source("Coordinator", self.coordinator, "Coordinator"),
+        ]
+
+    @property
+    def sources(self) -> SourceMap:
+        return SourceMap(self.registered, Checkout(self.coordinator))
+
+    def key(self, folder: Path) -> str:
+        return relay._project_key(str(folder))
+
+    def payload(self, *asks: dict) -> dict:
+        return {"asks": list(asks), "scope": {"runs": [RUN], "root": str(self.main)}}
+
+    def ask(self, ask_id: str, folder: Path | None = None, **over) -> dict:
+        base = {
+            "ask_id": ask_id,
+            "kind": "marker",
+            "row_id": f"transcript:{ask_id.split(':')[1]}",
+            "question": f"Question of {ask_id}?",
+            "options": [],
+            "record_time": "2026-12-18T08:00:00Z",
+            "project_key": self.key(folder or self.w1),
+        }
+        base.update(over)
+        return base
+
+    @property
+    def w1_file(self) -> Path:
+        return self.w1 / ".dev" / "decisions" / "issue-989.jsonl"
+
+    @property
+    def w2_file(self) -> Path:
+        return self.w2 / ".dev" / "decisions" / "issue-7.jsonl"
+
+    @property
+    def coordinator_file(self) -> Path:
+        return self.coordinator / ".dev" / "decisions" / "Coordinator.jsonl"
+
+
+@pytest.fixture
+def world(tmp_path: Path) -> World:
+    base = tmp_path.resolve()
+    made = World(
+        main=base / "IronClaude",
+        w1=base / "worktrees" / "IronClaude" / "issue-989",
+        w2=base / "worktrees" / "IronClaude" / "issue-7",
+        coordinator=base / "worktrees" / "IronClaude" / "Coordinator",
+        stray=base / "worktrees" / "IronClaude" / "stray",
+    )
+    (made.main / ".git").mkdir(parents=True)
+    for folder in (made.w1, made.w2, made.coordinator, made.stray):
+        folder.mkdir(parents=True)
+    for folder in (made.main, made.w1, made.w2, made.coordinator, made.stray):
+        assert base in folder.parents  # every writable root is temporary
+    return made
+
+
+def asked_events(path: Path) -> list[dict]:
+    return [e for e in lines_of(path) if e["event"] == "asked"]
+
+
+def flags_of(path: Path, reason: str) -> list[dict]:
+    return [
+        e for e in lines_of(path) if e["event"] == "flagged" and e["reason"] == reason
+    ]
+
+
+# ---------------------------------------------- check A, through the real detector
+
+
+def record(kind: str, uuid: str, minute: int, content: list[dict]) -> dict:
+    return {
+        "type": kind,
+        "uuid": uuid,
+        "timestamp": f"2026-12-18T08:{minute:02d}:00Z",
+        "message": {"content": content},
+    }
+
+
+def transcript() -> list[dict]:
+    """A marker ask, a selection ask and a Dispatch ask whose marker copy follows it."""
+    text = lambda t: {"type": "text", "text": t}  # noqa: E731
+    return [
+        record(
+            "assistant",
+            "u1",
+            1,
+            [text("DECISION NEEDED: Approve the plan?\n1. yes\n2. no")],
+        ),
+        record(
+            "assistant",
+            "u2",
+            2,
+            [
+                {
+                    "type": "tool_use",
+                    "id": "toolu_sel",
+                    "name": "AskUserQuestion",
+                    "input": {
+                        "questions": [
+                            {
+                                "question": "Which branch should the fix target?",
+                                "options": [
+                                    {"label": "integration", "description": "testing"},
+                                    {"label": "master", "description": "production"},
+                                ],
+                            }
+                        ]
+                    },
+                }
+            ],
+        ),
+        record(
+            "assistant",
+            "u3",
+            3,
+            [
+                {
+                    "type": "tool_use",
+                    "id": "toolu_disp",
+                    "name": "Bash",
+                    "input": {
+                        "command": "orca orchestration ask --to run:x --question 'Use A or B?'"
+                    },
+                }
+            ],
+        ),
+        record("assistant", "u4", 4, [text("DECISION NEEDED: Use A or B?")]),
+    ]
+
+
+def detector_payload(world: World) -> dict:
+    found = detect_asks(transcript(), SESSION, parse_time)
+    asks = [
+        {
+            "ask_id": a.ask_id,
+            "kind": a.kind,
+            "row_id": "orca:disp_1"
+            if a.kind == "dispatch"
+            else f"transcript:{SESSION}",
+            "question": a.question,
+            "options": [{"label": lb, "description": d} for lb, d in a.options],
+            "record_time": iso_utc(a.record_ts),
+            "moved_on": a.moved_on,
+            "multi_select": a.multi_select,
+            "alias": a.alias,
+            "project_key": world.key(world.w1),
+        }
+        for a in found
+    ]
+    return world.payload(
+        *asks, world.ask("ask1:FOREIGN:rec:x#0", project_key="-somewhere-else")
+    )
+
+
+def test_check_a_one_marker_seen_twice_one_selection_one_dispatch_give_three_asked(
+    world,
+):
+    payload = detector_payload(world)
+    assert sorted(a["kind"] for a in payload["asks"][:-1]) == [
+        "dispatch",
+        "marker",
+        "selection",
+    ]  # the detector dropped the marker copy of the Dispatch ask
+
+    first = record_scan(payload, NOW, sources=world.sources)
+    after_first = world.w1_file.read_bytes()
+    again = record_scan(payload, LATER, sources=world.sources)  # the marker seen twice
+
+    assert (first.asked, first.unchanged, first.unwritten) == (3, 0, [])
+    assert (again.asked, again.flagged, again.unchanged) == (0, 0, 3)
+    assert world.w1_file.read_bytes() == after_first  # zero lines for a repeat
+    events = asked_events(world.w1_file)
+    assert len(events) == 3 and len(lines_of(world.w1_file)) == 3
+    by_kind = {e["kind"]: e for e in events}
+    dispatch = by_kind["dispatch"]
+    assert (
+        dispatch["ask_id"] == f"ask1:{SESSION}:tu:toolu_disp"
+    )  # keeps its tu: identity
+    assert dispatch["dispatch"] == "disp_1"
+    assert by_kind["selection"]["ask_id"] == f"ask1:{SESSION}:tu:toolu_sel"
+    assert by_kind["marker"]["ask_id"] == f"ask1:{SESSION}:rec:u1#0"
+    assert not world.coordinator_file.exists()  # the foreign ask went nowhere
+    assert not world.w2_file.exists()
+
+
+def test_an_asked_event_holds_the_ask_verbatim_and_its_own_times(world):
+    payload = detector_payload(world)
+    record_scan(payload, NOW, sources=world.sources)
+
+    wanted = {a["ask_id"]: a for a in payload["asks"][:-1]}
+    for event in asked_events(world.w1_file):
+        ask = wanted[event["ask_id"]]
+        assert event["event_id"] == build_event_id("asked", ask_id=event["ask_id"])
+        assert event["by"] == BY == "engine:asks"
+        assert event["at"] == iso_utc(NOW)  # written at the tick
+        assert event["asked_at"] == ask["record_time"]  # the ask record's time
+        assert event["asked_at"] != event["at"]
+        assert event["question"] == ask["question"]
+        assert event["options"] == ask["options"]
+        assert event["payload_hash"] == store.payload_hash(ask)
+        assert event["code"] == short_code(event["ask_id"], set())
+        assert (event["worktree"], event["session"], event["run"]) == (
+            "issue-989",
+            SESSION,
+            RUN,
+        )
+    selection = next(e for e in asked_events(world.w1_file) if e["kind"] == "selection")
+    assert selection["options"] == [
+        {"label": "integration", "description": "testing"},
+        {"label": "master", "description": "production"},
+    ]
+
+
+def test_an_ask_without_a_usable_record_time_gets_a_null_asked_at_not_scan_time(world):
+    ask = world.ask("ask1:S1:rec:a#0", record_time="not a time")
+    summary = record_scan(world.payload(ask), NOW, sources=world.sources)
+    assert summary.asked == 1
+    [event] = asked_events(world.w1_file)
+    assert event["asked_at"] is None
+
+
+def test_the_run_id_argument_wins_over_the_run_of_the_scan(world):
+    record_scan(
+        world.payload(world.ask("ask1:S1:rec:a#0")),
+        NOW,
+        sources=world.sources,
+        run_id="run_ffffffffffff",
+    )
+    assert asked_events(world.w1_file)[0]["run"] == "run_ffffffffffff"
+
+
+def test_each_ask_goes_to_the_source_of_its_own_worktree(world):
+    payload = world.payload(
+        world.ask("ask1:A:rec:a#0", world.w1),
+        world.ask("ask1:B:rec:b#0", world.w2),
+        world.ask("ask1:C:rec:c#0", world.main),
+        world.ask("ask1:D:rec:d#0", world.coordinator),
+    )
+    summary = record_scan(payload, NOW, sources=world.sources)
+    assert summary.asked == 4
+    assert [e["ask_id"] for e in asked_events(world.w1_file)] == ["ask1:A:rec:a#0"]
+    assert [e["worktree"] for e in asked_events(world.w2_file)] == ["issue-7"]
+    main_file = world.main / ".dev" / "decisions" / "IronClaude.jsonl"
+    assert [e["worktree"] for e in asked_events(main_file)] == ["IronClaude"]
+    # the Coordinator's own asks go to Coordinator.jsonl, whatever its folder is called
+    assert [e["ask_id"] for e in asked_events(world.coordinator_file)] == [
+        "ask1:D:rec:d#0"
+    ]
+    assert not (world.coordinator / ".dev" / "decisions" / "Coordinator.jsonl").is_dir()
+
+
+# ------------------------------------------------------------- restart and leaving
+
+
+RESTART = """
+import json, sys
+from pathlib import Path
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_store import read_source
+pairs = [(Path(p).name, read_source(Path(p))) for p in sys.argv[1:]]
+print(json.dumps([row.ask_id for row in fold(pairs).outstanding]))
+"""
+
+
+def outstanding_in_a_new_process(*files: Path) -> list[str]:
+    done = subprocess.run(
+        [sys.executable, "-I", "-c", RESTART, *map(str, files)],
+        capture_output=True,
+        text=True,
+        check=True,
+    )
+    return json.loads(done.stdout)
+
+
+def test_a_restart_lists_the_same_open_ask_ids(world):
+    payload = detector_payload(world)
+    record_scan(payload, NOW, sources=world.sources)
+    here = fold([("issue-989", read_source(world.w1_file))])
+
+    there = outstanding_in_a_new_process(world.w1_file)
+
+    assert there == [row.ask_id for row in here.outstanding]
+    assert sorted(there) == sorted(a["ask_id"] for a in payload["asks"][:-1])
+
+
+def test_an_ask_that_leaves_a_scan_or_is_coverage_excluded_stays_open_in_the_fold(
+    world, tmp_path
+):
+    ledger = tmp_path / "state" / "asks.json"
+    gone = world.ask(
+        "ask1:S1:rec:a#0"
+    )  # its session is read again and the ask is not there
+    excluded = world.ask("ask1:S2:rec:b#0")  # its session is left out of ask coverage
+    first = world.payload(gone, excluded)
+    record_scan(first, NOW, sources=world.sources)
+    store.observe(ledger, first["asks"], NOW, True, run_id=RUN)
+
+    empty = world.payload()
+    store.observe(
+        ledger,
+        [],
+        LATER,
+        True,
+        run_id=RUN,
+        excluded=frozenset({"transcript:S2"}),
+    )
+    summary = record_scan(empty, LATER, sources=world.sources)
+
+    rows = store.read_store(ledger)["asks"]
+    assert rows["ask1:S1:rec:a#0"]["resolution"] == "reply_observed"
+    assert rows["ask1:S2:rec:b#0"]["resolution"] == "coverage_excluded"
+    assert (summary.asked, summary.unchanged, summary.unwritten) == (0, 0, [])
+    assert sorted(outstanding_in_a_new_process(world.w1_file)) == [
+        "ask1:S1:rec:a#0",
+        "ask1:S2:rec:b#0",
+    ]
+
+
+# ------------------------------------------------------------- lock timeout
+
+
+def test_a_lock_timeout_names_the_unwritten_asks_and_raises_nothing(world, monkeypatch):
+    calls = []
+    real = di.append
+    monkeypatch.setattr(
+        di, "append", lambda dest, *a, **k: calls.append(dest) or real(dest, *a, **k)
+    )
+    payload = world.payload(
+        world.ask("ask1:A:rec:a#0", world.w1),
+        world.ask("ask1:B:rec:b#0", world.w1),
+        world.ask("ask1:C:rec:c#0", world.w2),
+    )
+    world.w1_file.parent.mkdir(parents=True)
+    with locked(world.w1_file, lock_name=LOCK_NAME):
+        summary = record_scan(payload, NOW, sources=world.sources, lock_timeout=0.2)
+
+    assert summary.lock_timeout is True
+    assert summary.unwritten == [
+        Unwritten("ask1:A:rec:a#0", "lock_timeout"),
+        Unwritten("ask1:B:rec:b#0", "lock_timeout"),
+    ]
+    assert summary.asked == 1  # the other worktree's source was free
+    assert not world.w1_file.exists()
+    assert calls.count(world.w1_file) == 1  # the busy source is not waited on twice
+
+    retry = record_scan(payload, LATER, sources=world.sources)  # the next tick
+    assert (retry.asked, retry.unchanged, retry.unwritten) == (2, 1, [])
+    assert len(asked_events(world.w1_file)) == 2
+
+
+# ------------------------------------------------------ unresolved and conflicts
+
+
+def test_an_ask_with_no_registered_worktree_goes_to_the_coordinator_with_a_flag(world):
+    ask = world.ask(
+        "ask1:Z:rec:z#0", world.stray
+    )  # an own folder that is not registered
+    payload = world.payload(ask)
+
+    summary = record_scan(payload, NOW, sources=world.sources)
+    written = world.coordinator_file.read_bytes()
+    again = record_scan(payload, LATER, sources=world.sources)
+
+    assert (summary.asked, summary.flagged) == (1, 1)
+    [event] = asked_events(world.coordinator_file)
+    assert event["worktree"] is None and event["ask_id"] == ask["ask_id"]
+    [flag] = flags_of(world.coordinator_file, "unresolved_worktree")
+    assert flag["ask_id"] == ask["ask_id"] and flag["candidates"] == [ask["ask_id"]]
+    assert flag["by"] == BY
+    assert (again.asked, again.flagged, again.unchanged) == (0, 0, 1)
+    assert world.coordinator_file.read_bytes() == written
+
+
+def test_two_registered_roots_with_one_key_leave_the_ask_unresolved(world):
+    twin = Source("twin", world.stray, "twin")  # same folder under a second name
+    sources = SourceMap(
+        [*world.registered, Source("stray", world.stray), twin],
+        Checkout(world.coordinator),
+    )
+    record_scan(
+        world.payload(world.ask("ask1:Z:rec:z#0", world.stray)), NOW, sources=sources
+    )
+    assert asked_events(world.coordinator_file)[0]["worktree"] is None
+
+
+def test_without_a_coordinator_checkout_local_recording_continues(world):
+    sources = SourceMap(world.registered, Failure("coordinator_checkout_missing"))
+    payload = world.payload(
+        world.ask("ask1:A:rec:a#0", world.w1),
+        world.ask("ask1:Z:rec:z#0", world.stray),
+    )
+
+    summary = record_scan(payload, NOW, sources=sources)
+
+    assert summary.asked == 1 and len(asked_events(world.w1_file)) == 1
+    assert summary.unwritten == [
+        Unwritten("ask1:Z:rec:z#0", "coordinator_checkout_missing")
+    ]
+    assert not world.coordinator_file.exists()
+
+
+def test_a_changed_payload_under_one_ask_id_writes_one_conflict_flag_and_no_second_asked(
+    world,
+):
+    ask = world.ask("ask1:S1:rec:a#0", question="Approve the plan?")
+    record_scan(world.payload(ask), NOW, sources=world.sources)
+    changed = world.payload({**ask, "question": "Approve the revised plan?"})
+
+    first = record_scan(changed, LATER, sources=world.sources)
+    written = world.w1_file.read_bytes()
+    second = record_scan(changed, LATER, sources=world.sources)
+
+    assert (first.asked, first.flagged) == (0, 1)
+    assert (second.asked, second.flagged, second.unchanged) == (0, 0, 0)
+    assert world.w1_file.read_bytes() == written
+    [original] = asked_events(world.w1_file)
+    assert original["question"] == "Approve the plan?"
+    [flag] = flags_of(world.w1_file, "payload_conflict")
+    assert flag["refused"]["question"] == "Approve the revised plan?"
+    assert flag["refused"]["code"] == original["code"]
+    assert flag["event_id"].endswith(f":{store.payload_hash(changed['asks'][0])}")
+
+
+def test_a_code_held_by_another_open_ask_is_lengthened_to_eight_hex(world):
+    seen: dict[str, str] = {}
+    pair = None
+    for i in range(100000):
+        ask_id = f"ask1:S1:tu:{i}"
+        code = short_code(ask_id, set())
+        if code in seen:
+            pair = (seen[code], ask_id)
+            break
+        seen[code] = ask_id
+    assert pair is not None
+    payload = world.payload(
+        *(world.ask(i, kind="selection", row_id="transcript:S1") for i in pair)
+    )
+
+    record_scan(payload, NOW, sources=world.sources)
+    codes = {e["ask_id"]: e["code"] for e in asked_events(world.w1_file)}
+
+    assert codes[pair[0]] == short_code(pair[0], set())
+    assert len(codes[pair[1]]) == len("q-") + 8
+    assert codes[pair[1]].startswith(codes[pair[0]])
+    record_scan(payload, LATER, sources=world.sources)  # a known ask keeps its code
+    assert len(lines_of(world.w1_file)) == 2
+
+
+# ------------------------------------------------------------- the lookups
+
+
+def test_source_map_uses_the_two_lookups_of_the_store(world):
+    git = FakeGit(
+        porcelain(
+            (world.main, "master"),
+            (world.w1, "ironbelly/issue-989"),
+            (world.coordinator, "Coordinator"),
+        )
+    )
+
+    sources = source_map(git, world.main)
+    summary = record_scan(
+        world.payload(world.ask("ask1:A:rec:a#0")), NOW, sources=sources
+    )
+
+    assert [s.name for s in sources.registered] == [
+        "IronClaude",
+        "issue-989",
+        "Coordinator",
+    ]
+    assert sources.coordinator == Checkout(world.coordinator)
+    assert summary.asked == 1 and len(asked_events(world.w1_file)) == 1
+    assert all(
+        argv[0] == "-C" for argv in git.seen
+    )  # reads only, none made by record_scan
+
+
+def test_when_git_cannot_list_the_worktrees_nothing_is_written(world):
+    sources = source_map(FakeGit(1), world.main)
+    payload = world.payload(world.ask("ask1:A:rec:a#0"), world.ask("ask1:B:rec:b#0"))
+
+    summary = record_scan(payload, NOW, sources=sources)
+
+    assert summary.unwritten == [
+        Unwritten("ask1:A:rec:a#0", "worktree_list_failed"),
+        Unwritten("ask1:B:rec:b#0", "worktree_list_failed"),
+    ]
+    assert not (world.w1 / ".dev").exists()
+    assert not (world.coordinator / ".dev").exists()
+
+
+def test_a_scan_with_no_own_asks_writes_and_reads_nothing(world):
+    summary = record_scan(world.payload(), NOW, sources=world.sources)
+    assert summary == di.IngestSummary()
+    assert not (world.w1 / ".dev").exists()


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none listed by the orchestrator for this task.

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
