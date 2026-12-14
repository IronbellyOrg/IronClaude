92655eb6bdaa0ed446362a82fc2cabe26e77597e
Review one task for spec compliance.

Task brief: ## Task 6: Build the watcher's observation layer

Depends on: Task 4

Create src/superclaude/cli/coord_watch/__init__.py, src/superclaude/cli/coord_watch/observation.py and tests/coord_watch/test_observation.py, following sections 6.1 to 6.4 of .dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md, with these changes for the engine: the input is the dict in `ctx.upstream["sweep"].payload["sweep"]`, not a file, so file-read and age rules (V1, V3) are dropped; the checks kept are a known `schema_version`, `rows` a list with unique string `row_id`, `scope.root` equal to `ctx.root`, one Run in `scope.runs` (DA-5), and a recorded `window` that matches. A failed check gives the reason token `input_unusable` (or `run_mismatch` for the Run). Row fields are those of `WATCH_CONSUMED_FIELDS`. The read flag uses the `NOTE_*` constants of src/superclaude/cli/sweep/classify.py and `SHOW_CAP_REASON` and `TIME_BUDGET_REASON` of the sweep package, imported (so a rename fails an import). A row in `terminal_ask` is frozen as design section 6.4 says.

Acceptance criteria:
- T6.AC1: Tests show each failed check gives its reason token and no rows.
- T6.AC2: Tests show the three pinned read-flag behaviours: one unscanned `transcript ` source marks every `transcript:` row unread; an unscanned `contract <dispatch>` source marks only that dispatch's row; a cut `worker-show` marks only that row.
- T6.AC3: Tests show the terminal-ask rules: running, ask, running gives no change; a row first seen in `terminal_ask` is stored frozen.
- T6.AC4: `uv run pytest tests/coord_watch/test_observation.py -q` passes and `tests/engine/test_import_boundaries.py` still passes.
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: 92655eb6bdaa0ed446362a82fc2cabe26e77597e
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/__init__.py b/src/superclaude/cli/coord_watch/__init__.py
new file mode 100644
index 000000000..6c0ed2336
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/__init__.py
@@ -0,0 +1,6 @@
+"""The change watcher: the third engine module (issue 1347).
+
+It reads the sweep module's payload in the same tick, compares it with the last state it delivered
+and sends at most one ``[SWEEP-CHANGE]`` wake. This package holds no command of its own: the engine
+runs it through ``superclaude engine tick``.
+"""
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
new file mode 100644
index 000000000..0edebf448
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -0,0 +1,306 @@
+"""The watcher's view of one sweep payload (issue 1347, Task 6; design-spec.md sections 6.1 to 6.4).
+
+``observe`` validates the in-process sweep JSON (the dict in ``ctx.upstream["sweep"].payload["sweep"]``)
+and returns the rows the watcher compares, or ``Unusable`` with the reason token the module ends with.
+There is no file read here, so the age and lock rules of the file design do not apply. The names the
+read flag looks for are imported from the sweep package, so a renamed constant breaks an import in the
+unit test instead of silently changing what counts as "read".
+"""
+
+from __future__ import annotations
+
+from dataclasses import dataclass
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.sweep import classify
+from superclaude.cli.sweep.classify import (
+    NOTE_CONTRACT_UNREADABLE,
+    NOTE_EXITED_UNREADABLE,
+    NOTE_INCONSISTENT,
+    NOTE_ORCA_NOT_OBSERVED,
+    NOTE_TRANSCRIPT_UNREADABLE,
+)
+from superclaude.cli.sweep.contract import ASK_SOURCE_PREFIXES
+from superclaude.cli.sweep.models import (
+    JSON_SCHEMA_VERSION,
+    SHOW_CAP_REASON,
+    TIME_BUDGET_REASON,
+)
+
+INPUT_UNUSABLE = "input_unusable"
+RUN_MISMATCH = "run_mismatch"
+KNOWN_SCHEMA_VERSIONS = frozenset({JSON_SCHEMA_VERSION})
+
+# A row note that says the row was not read completely (section 6.3, rule 1): the five named
+# constants and every ``NOTE_ORIGIN_*`` value of the classifier.
+UNREAD_NOTES = (
+    NOTE_CONTRACT_UNREADABLE,
+    NOTE_TRANSCRIPT_UNREADABLE,
+    NOTE_INCONSISTENT,
+    NOTE_EXITED_UNREADABLE,
+    NOTE_ORCA_NOT_OBSERVED,
+    *(
+        value
+        for name, value in sorted(vars(classify).items())
+        if name.startswith("NOTE_ORIGIN_") and isinstance(value, str)
+    ),
+)
+CUT_SHOW_REASONS = (SHOW_CAP_REASON, TIME_BUDGET_REASON)
+TERMINAL_ASK = "terminal_ask"
+# The fields whose change the detector looks at (section 6.2, "in fingerprint").
+FINGERPRINT_FIELDS = (
+    "class",
+    "waiting_kind",
+    "rule",
+    "policy",
+    "person_started",
+    "result",
+)
+
+
+@dataclass(frozen=True)
+class Row:
+    """One row of the sweep, with the fields of section 6.2 and its read flag."""
+
+    row_id: str
+    class_name: str
+    waiting_kind: str | None
+    rule: str
+    policy: str | None
+    person_started: bool | None
+    result: str | None
+    notes: tuple[str, ...]
+    unread: bool
+
+    @property
+    def terminal_ask(self) -> bool:
+        return self.rule == TERMINAL_ASK
+
+    @property
+    def decision(self) -> bool:
+        """In the decision set: waiting on someone, and not through a terminal ask (section 6.5)."""
+        return self.waiting_kind is not None and not self.terminal_ask
+
+    def fields(self) -> dict[str, Any]:
+        return {
+            "class": self.class_name,
+            "waiting_kind": self.waiting_kind,
+            "rule": self.rule,
+            "policy": self.policy,
+            "person_started": self.person_started,
+            "result": self.result,
+        }
+
+
+@dataclass(frozen=True)
+class Observation:
+    """A usable sweep payload. ``complete`` is the positive proof of section 6.3."""
+
+    observed_at: str
+    run: str
+    window: str
+    rows: dict[str, Row]
+    complete: bool
+
+
+@dataclass(frozen=True)
+class Unusable:
+    """An unusable payload: ``reason`` is the engine reason token, ``detail`` a bounded label."""
+
+    reason: str
+    detail: str
+
+
+def _unusable(detail: str, reason: str = INPUT_UNUSABLE) -> Unusable:
+    return Unusable(reason, detail)
+
+
+def _str_or_none(value: object) -> bool:
+    return value is None or isinstance(value, str)
+
+
+def _parse_row(raw: object) -> dict[str, Any] | None:
+    """The fields of one JSON row, or None when the row is malformed."""
+    if not isinstance(raw, dict):
+        return None
+    detail = raw.get("detail")
+    dims = detail.get("dimensions") if isinstance(detail, dict) else None
+    notes = raw.get("notes")
+    fields = {
+        "row_id": raw.get("row_id"),
+        "class_name": raw.get("class"),
+        "waiting_kind": raw.get("waiting_kind"),
+        "rule": raw.get("rule"),
+        "policy": raw.get("policy"),
+        "person_started": raw.get("person_started"),
+        "result": dims.get("result") if isinstance(dims, dict) else None,
+        "notes": notes,
+    }
+    ok = (
+        isinstance(fields["row_id"], str)
+        and fields["row_id"]
+        and isinstance(fields["class_name"], str)
+        and isinstance(fields["rule"], str)
+        and _str_or_none(fields["waiting_kind"])
+        and _str_or_none(fields["policy"])
+        and (
+            fields["person_started"] is None
+            or isinstance(fields["person_started"], bool)
+        )
+        and _str_or_none(fields["result"])
+        and isinstance(notes, list)
+        and all(isinstance(n, str) for n in notes)
+    )
+    return fields if ok else None
+
+
+def _unscanned(sources: list[dict[str, Any]]) -> list[tuple[str, str]]:
+    return [
+        (s["name"], s["unscanned"])
+        for s in sources
+        if isinstance(s.get("name"), str) and isinstance(s.get("unscanned"), str)
+    ]
+
+
+def _unread_rows(
+    rows: list[dict[str, Any]], unscanned: list[tuple[str, str]]
+) -> set[str]:
+    """The ids of rows the sweep did not read completely (section 6.3)."""
+    unread: set[str] = set()
+    transcript_gap = any(name.startswith("transcript ") for name, _ in unscanned)
+    cut_shows = {
+        name.removeprefix("orca worker-show ")
+        for name, why in unscanned
+        if name.startswith("orca worker-show ")
+        and any(reason in why for reason in CUT_SHOW_REASONS)
+    }
+    contract_gaps = {
+        name.removeprefix("contract ")
+        for name, _ in unscanned
+        if name.startswith("contract ")
+    }
+    for row in rows:
+        row_id = row["row_id"]
+        dispatch = row_id.removeprefix("orca:") if row_id.startswith("orca:") else None
+        if any(note.startswith(UNREAD_NOTES) for note in row["notes"]):
+            unread.add(row_id)
+        elif dispatch is not None and (
+            dispatch in cut_shows or dispatch in contract_gaps
+        ):
+            unread.add(row_id)
+        elif row_id.startswith("transcript:") and transcript_gap:
+            unread.add(row_id)  # coarse on purpose: it errs towards unread
+    return unread
+
+
+def observe(
+    payload: object, root: Path, recorded_window: str | None = None
+) -> Observation | Unusable:
+    """Validate ``payload`` and build the observation, or say why it cannot be used.
+
+    Checks in order, the first failure decides: a known ``schema_version``; a non-empty
+    ``observed_at``; ``rows`` a list of well-formed rows with unique ids; ``scope.root`` equal to
+    ``root``; ``window`` equal to ``recorded_window`` when one is recorded; ``sources`` a list;
+    ``scope.runs`` a list of strings that holds exactly one Run (any other count is ``run_mismatch``).
+    """
+    if not isinstance(payload, dict):
+        return _unusable("payload")
+    if payload.get("schema_version") not in KNOWN_SCHEMA_VERSIONS:
+        return _unusable("schema_version")
+    observed_at = payload.get("observed_at")
+    if not isinstance(observed_at, str) or not observed_at:
+        return _unusable("observed_at")
+    raw_rows = payload.get("rows")
+    if not isinstance(raw_rows, list):
+        return _unusable("rows")
+    parsed = [_parse_row(r) for r in raw_rows]
+    if any(p is None for p in parsed):
+        return _unusable("row")
+    rows = [p for p in parsed if p is not None]
+    if len({r["row_id"] for r in rows}) != len(rows):
+        return _unusable("row_id")
+    scope = payload.get("scope")
+    scope_root = scope.get("root") if isinstance(scope, dict) else None
+    if (
+        not isinstance(scope_root, str)
+        or Path(scope_root).resolve() != Path(root).resolve()
+    ):
+        return _unusable("scope_root")
+    window = payload.get("window")
+    if not isinstance(window, str) or (
+        recorded_window is not None and window != recorded_window
+    ):
+        return _unusable("window")
+    sources = payload.get("sources")
+    if not isinstance(sources, list) or not all(isinstance(s, dict) for s in sources):
+        return _unusable("sources")
+    runs = scope.get("runs") if isinstance(scope, dict) else None
+    if not isinstance(runs, list) or not all(isinstance(r, str) for r in runs):
+        return _unusable("runs")
+    if len(runs) != 1:
+        return _unusable("runs", RUN_MISMATCH)
+
+    unscanned = _unscanned(sources)
+    unread = _unread_rows(rows, unscanned)
+    # Positive proof that a row that is absent is really gone: nothing is unread, the Run-level
+    # worker list was read in full and no transcript source was left unscanned.
+    gap = any(
+        name.startswith(("orca worker-list",) + tuple(ASK_SOURCE_PREFIXES))
+        for name, _ in unscanned
+    )
+    return Observation(
+        observed_at=observed_at,
+        run=runs[0],
+        window=window,
+        rows={
+            r["row_id"]: Row(
+                row_id=r["row_id"],
+                class_name=r["class_name"],
+                waiting_kind=r["waiting_kind"],
+                rule=r["rule"],
+                policy=r["policy"],
+                person_started=r["person_started"],
+                result=r["result"],
+                notes=tuple(r["notes"]),
+                unread=r["row_id"] in unread,
+            )
+            for r in rows
+        },
+        complete=not unread and not gap,
+    )
+
+
+# --- the baseline record of one row (sections 6.2 and 6.4) -----------------------------------------
+
+
+def diff_fields(record: dict[str, Any], row: Row) -> list[str]:
+    """The fingerprint fields where ``row`` differs from a stored ``record``."""
+    now = row.fields()
+    return [name for name in FINGERPRINT_FIELDS if record.get(name) != now[name]]
+
+
+def fold(previous: dict[str, Any] | None, row: Row, seen_at: str) -> dict[str, Any]:
+    """The baseline record to keep for ``row`` after this observation.
+
+    A row seen for the first time is stored with its fields and ``first_seen_at``; one first seen in
+    a terminal ask is also stored ``frozen`` and ``entered_in_ask`` (its ``new_row`` is deferred until
+    it leaves the ask). While a row is in a terminal ask its record is frozen: the fields of the last
+    observation outside the ask stay, so running, ask, running compares equal and sends nothing.
+    Outside an ask the record follows the row.
+    """
+    if previous is None:
+        return {
+            **row.fields(),
+            "first_seen_at": seen_at,
+            "frozen": row.terminal_ask,
+            "entered_in_ask": row.terminal_ask,
+        }
+    if row.terminal_ask:
+        return {**previous, "frozen": True}
+    return {
+        **row.fields(),
+        "first_seen_at": previous["first_seen_at"],
+        "frozen": False,
+        "entered_in_ask": previous.get("entered_in_ask", False),
+    }
diff --git a/tests/coord_watch/__init__.py b/tests/coord_watch/__init__.py
new file mode 100644
index 000000000..e69de29bb
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
new file mode 100644
index 000000000..90eb7d224
--- /dev/null
+++ b/tests/coord_watch/test_observation.py
@@ -0,0 +1,319 @@
+"""The watcher's observation layer (issue 1347, Task 6).
+
+The payloads are built by hand, in the shape of ``report.to_json``; ``tests/sweep/test_watch_contract.py``
+pins that shape against the real sweep.
+"""
+
+from __future__ import annotations
+
+import copy
+
+import pytest
+
+from superclaude.cli.coord_watch import observation
+from superclaude.cli.coord_watch.observation import (
+    INPUT_UNUSABLE,
+    RUN_MISMATCH,
+    Observation,
+    Unusable,
+    diff_fields,
+    fold,
+    observe,
+)
+from superclaude.cli.sweep.classify import (
+    NOTE_CONTRACT_UNREADABLE,
+    NOTE_EXITED_UNREADABLE,
+    NOTE_INCONSISTENT,
+    NOTE_ORCA_NOT_OBSERVED,
+    NOTE_ORIGIN_TRUNCATED,
+    NOTE_ORIGIN_UNAVAILABLE,
+    NOTE_TRANSCRIPT_UNREADABLE,
+)
+from superclaude.cli.sweep.models import (
+    JSON_SCHEMA_VERSION,
+    SHOW_CAP_REASON,
+    TIME_BUDGET_REASON,
+)
+
+RUN = "run_aaaaaaaaaaaa"
+T0 = "2026-12-14T10:00:00Z"
+
+
+def row(
+    row_id, *, rule="running", cls="working", kind=None, notes=(), result=None, **kw
+):
+    return {
+        "row_id": row_id,
+        "class": cls,
+        "waiting_kind": kind,
+        "rule": rule,
+        "policy": kw.get("policy"),
+        "person_started": kw.get("person_started", False),
+        "notes": list(notes),
+        "detail": {"dimensions": {"result": result}},
+    }
+
+
+def payload(tmp_path, rows=None, sources=None, runs=(RUN,), window="6h", **extra):
+    base = {
+        "schema_version": JSON_SCHEMA_VERSION,
+        "observed_at": T0,
+        "scope": {"runs": list(runs), "root": str(tmp_path)},
+        "window": window,
+        "sources": [] if sources is None else sources,
+        "rows": [row("orca:d1"), row("transcript:s1")] if rows is None else rows,
+        "ask_coverage": {"complete": True},
+    }
+    base.update(extra)
+    return base
+
+
+def source(name, unscanned=None):
+    return {
+        "name": name,
+        "coverage": "read",
+        "age_seconds": None,
+        "unscanned": unscanned,
+    }
+
+
+def test_a_usable_payload_gives_the_rows_the_run_and_the_window(tmp_path):
+    obs = observe(payload(tmp_path), tmp_path)
+
+    assert isinstance(obs, Observation)
+    assert (obs.observed_at, obs.run, obs.window, obs.complete) == (T0, RUN, "6h", True)
+    assert sorted(obs.rows) == ["orca:d1", "transcript:s1"]
+    assert not any(r.unread for r in obs.rows.values())
+
+
+def test_a_recorded_window_that_matches_is_accepted(tmp_path):
+    assert isinstance(observe(payload(tmp_path), tmp_path, "6h"), Observation)
+
+
+def mutate(tmp_path, change):
+    data = payload(tmp_path)
+    change(data)
+    return data
+
+
+UNUSABLE = {
+    "not a dict": lambda d: None,
+    "unknown schema_version": lambda d: d.update(
+        schema_version=JSON_SCHEMA_VERSION + 1
+    ),
+    "missing schema_version": lambda d: d.pop("schema_version"),
+    "empty observed_at": lambda d: d.update(observed_at=""),
+    "rows not a list": lambda d: d.update(rows={}),
+    "row not a dict": lambda d: d.update(rows=["x"]),
+    "row without class": lambda d: d["rows"][0].pop("class"),
+    "row notes not a list": lambda d: d["rows"][0].update(notes="x"),
+    "row person_started not a bool": lambda d: d["rows"][0].update(
+        person_started="yes"
+    ),
+    "duplicate row_id": lambda d: d["rows"].append(row("orca:d1")),
+    "scope root of another checkout": lambda d: d["scope"].update(root="/elsewhere"),
+    "missing scope": lambda d: d.pop("scope"),
+    "window without a string": lambda d: d.update(window=None),
+    "sources not a list": lambda d: d.update(sources={}),
+    "runs not a list": lambda d: d["scope"].update(runs="run_aaaaaaaaaaaa"),
+}
+
+
+@pytest.mark.parametrize("name", list(UNUSABLE))
+def test_each_failed_check_gives_input_unusable_and_no_rows(tmp_path, name):
+    data = payload(tmp_path)
+    if name == "not a dict":
+        data = ["rows"]
+    else:
+        UNUSABLE[name](data)
+
+    result = observe(data, tmp_path)
+
+    assert isinstance(result, Unusable)
+    assert result.reason == INPUT_UNUSABLE
+    assert not hasattr(result, "rows")
+
+
+def test_a_window_that_differs_from_the_recorded_one_is_unusable(tmp_path):
+    result = observe(payload(tmp_path, window="4h"), tmp_path, "6h")
+
+    assert result == Unusable(INPUT_UNUSABLE, "window")
+
+
+@pytest.mark.parametrize("runs", [(), (RUN, "run_bbbbbbbbbbbb")])
+def test_no_run_or_several_runs_is_run_mismatch(tmp_path, runs):
+    result = observe(payload(tmp_path, runs=runs), tmp_path)
+
+    assert result == Unusable(RUN_MISMATCH, "runs")
+
+
+# --- the read flag (section 6.3) ---------------------------------------------------------------------
+
+
+@pytest.mark.parametrize(
+    "note",
+    [
+        NOTE_CONTRACT_UNREADABLE,
+        NOTE_TRANSCRIPT_UNREADABLE,
+        NOTE_INCONSISTENT,
+        NOTE_EXITED_UNREADABLE,
+        NOTE_ORCA_NOT_OBSERVED,
+        NOTE_ORIGIN_UNAVAILABLE,
+        NOTE_ORIGIN_TRUNCATED,
+        NOTE_CONTRACT_UNREADABLE + ": extra words after the constant",
+    ],
+)
+def test_a_row_note_that_is_or_starts_with_an_unread_constant_marks_that_row_unread(
+    tmp_path, note
+):
+    rows = [row("orca:d1", notes=[note]), row("orca:d2")]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert [r.row_id for r in obs.rows.values() if r.unread] == ["orca:d1"]
+    assert obs.complete is False
+
+
+def test_every_origin_note_of_the_classifier_is_in_the_unread_list():
+    from superclaude.cli.sweep import classify
+
+    origin = {v for k, v in vars(classify).items() if k.startswith("NOTE_ORIGIN_")}
+
+    assert origin and origin <= set(observation.UNREAD_NOTES)
+
+
+def test_a_note_that_is_not_an_unread_note_leaves_the_row_read(tmp_path):
+    rows = [row("orca:d1", notes=["pane moved to a later session"])]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert obs.rows["orca:d1"].unread is False and obs.complete is True
+
+
+def test_one_unscanned_transcript_source_marks_every_transcript_row_unread(tmp_path):
+    rows = [row("transcript:s1"), row("transcript:s2"), row("orca:d1")]
+    sources = [source("transcript /x/y.jsonl", "scan cap")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert {r.row_id for r in obs.rows.values() if r.unread} == {
+        "transcript:s1",
+        "transcript:s2",
+    }
+    assert obs.complete is False
+
+
+def test_an_unscanned_contract_source_marks_only_that_dispatchs_row(tmp_path):
+    rows = [row("orca:d1"), row("orca:d2"), row("transcript:s1")]
+    sources = [source("contract d1", "contract not readable")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert {r.row_id for r in obs.rows.values() if r.unread} == {"orca:d1"}
+
+
+@pytest.mark.parametrize("reason", [SHOW_CAP_REASON, TIME_BUDGET_REASON])
+def test_a_cut_worker_show_marks_only_that_row(tmp_path, reason):
+    rows = [row("orca:d1"), row("orca:d2")]
+    sources = [source("orca worker-show d2", f"{reason} (12 of 40)")]
+
+    obs = observe(payload(tmp_path, rows=rows, sources=sources), tmp_path)
+
+    assert {r.row_id for r in obs.rows.values() if r.unread} == {"orca:d2"}
+
+
+def test_a_worker_show_that_was_not_cut_leaves_the_row_read(tmp_path):
+    sources = [source("orca worker-show d1", "some other reason")]
+
+    obs = observe(payload(tmp_path, sources=sources), tmp_path)
+
+    assert not any(r.unread for r in obs.rows.values())
+
+
+def test_an_unscanned_worker_list_makes_the_observation_incomplete_without_marking_rows(
+    tmp_path,
+):
+    sources = [source(f"orca worker-list {RUN} page 2", "list cut")]
+
+    obs = observe(payload(tmp_path, sources=sources), tmp_path)
+
+    assert not any(r.unread for r in obs.rows.values())
+    assert obs.complete is False
+
+
+def test_a_transcript_source_left_unscanned_makes_a_scan_incomplete_even_with_no_transcript_row(
+    tmp_path,
+):
+    sources = [source("claude project abc file.jsonl", "scan cap")]
+
+    obs = observe(payload(tmp_path, rows=[row("orca:d1")], sources=sources), tmp_path)
+
+    assert obs.complete is False
+
+
+def test_the_decision_set_leaves_out_terminal_asks(tmp_path):
+    rows = [
+        row("orca:d1", kind="a", cls="waiting"),
+        row("transcript:s1", kind="a", rule="terminal_ask", cls="waiting"),
+        row("orca:d2"),
+    ]
+
+    obs = observe(payload(tmp_path, rows=rows), tmp_path)
+
+    assert [r.row_id for r in obs.rows.values() if r.decision] == ["orca:d1"]
+
+
+# --- terminal-ask rows (section 6.4) --------------------------------------------------------------------
+
+
+def as_row(tmp_path, **kw):
+    obs = observe(payload(tmp_path, rows=[row("transcript:s1", **kw)]), tmp_path)
+    return obs.rows["transcript:s1"]
+
+
+def test_running_then_ask_then_running_gives_no_change(tmp_path):
+    running = as_row(tmp_path)
+    asking = as_row(tmp_path, rule="terminal_ask", cls="waiting", kind="a")
+
+    record = fold(None, running, T0)
+    during = fold(record, asking, T0)
+    assert (
+        diff_fields(during, asking) != []
+    )  # the ask itself differs from the frozen fields...
+    assert during["frozen"] is True
+    assert {k: during[k] for k in observation.FINGERPRINT_FIELDS} == {
+        k: record[k] for k in observation.FINGERPRINT_FIELDS
+    }  # ...but the frozen fields stay those of the last non-ask observation
+
+    assert diff_fields(during, running) == []  # leaving the ask: nothing changed
+    after = fold(during, running, T0)
+    assert after["frozen"] is False
+    assert after["first_seen_at"] == record["first_seen_at"]
+
+
+def test_a_row_first_seen_in_a_terminal_ask_is_stored_frozen(tmp_path):
+    asking = as_row(tmp_path, rule="terminal_ask", cls="waiting", kind="a")
+
+    record = fold(None, asking, T0)
+
+    assert record["frozen"] is True
+    assert record["entered_in_ask"] is True
+    assert record["first_seen_at"] == T0
+    assert record["rule"] == "terminal_ask"
+
+
+def test_a_row_that_changes_outside_an_ask_follows_the_row(tmp_path):
+    before = fold(None, as_row(tmp_path), T0)
+    waiting = as_row(tmp_path, cls="waiting", kind="a")
+
+    assert diff_fields(before, waiting) == ["class", "waiting_kind"]
+    assert fold(before, waiting, "2026-12-14T10:05:00Z")["class"] == "waiting"
+
+
+def test_the_fold_never_changes_its_inputs(tmp_path):
+    record = fold(None, as_row(tmp_path), T0)
+    frozen = copy.deepcopy(record)
+
+    fold(record, as_row(tmp_path, rule="terminal_ask"), T0)
+
+    assert record == frozen


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
New package: nothing in the repository imports superclaude.cli.coord_watch yet (Grep of the word-boundary name); no dependent outside the diff.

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
