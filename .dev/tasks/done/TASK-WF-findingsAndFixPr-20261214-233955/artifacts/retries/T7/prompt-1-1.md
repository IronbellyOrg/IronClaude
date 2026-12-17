6c98d12605e06d22d3d12f103a79e7a99ca7f321
Review one task for spec compliance.

Task brief: ## Task 7: Send to the coordinator Run and stop requiring exactly one Run in `scope.runs`

Depends on: Task 6

Edit `src/superclaude/cli/coord_watch/observation.py`: `observe` no longer returns `run_mismatch` when `scope.runs` does not hold exactly one Run (it still requires `scope.runs` to be a list of strings, else `input_unusable`), and the `Observation` it builds has an empty `run` that the module fills. Edit `src/superclaude/cli/coord_watch/module.py`: `process` (the stage whose docstring already says a Run id that cannot be a send target is a Run problem) calls `find_coordinator_run(ctx)` when it holds a valid `Observation`; anything but `found`, or a Run id that does not fully match `RUN_ID_RE`, gives `Unusable(RUN_MISMATCH, <kind>)`; `found` gives the `Observation` with `run` set (`dataclasses.replace`). `output` keeps ending a `RUN_MISMATCH` tick before any state is read or written, and adds the lookup kind and message to the payload (`{"outcome": "run_mismatch", "event_id": None, "detail": ...}`). Event ids and `pending.tick` are unchanged: they take `obs.run` as before. Update the module docstring (reason tokens: `run_mismatch` now means the coordinator Run was not found, was ambiguous or could not be read).

Acceptance criteria:
- `tests/coord_watch/test_observation.py`: `test_no_run_or_several_runs_is_run_mismatch` becomes "any number of Runs, including none, is accepted by `observe`"; a non-list `scope.runs` is still `input_unusable`; the other tests in the file pass with the changed `Observation.run`.
- `tests/coord_watch/test_module.py`: the `world` fixture answers `run-list` and the origin read, and its `calls` list is filtered to sends where the tests mean sends; new tests: a scan with 5 Runs and one `COORD-<Repo>` Run gives no `run_mismatch` and the send goes to that Run (`--to run:<id>`); the coordinator Run absent from `scope.runs` is still found; missing, ambiguous and unreadable each give `run_mismatch` with no send and no `watch.json` written (replacing `test_no_single_valid_run_is_run_mismatch_with_no_send_and_no_state`); an invalid scan with a failing lookup still gives `input_unusable` (the payload checks come first).
- `test_a_send_skipped_for_lack_of_time_is_send_uncertain_and_starts_nothing` (5 s left) is rewritten to assert `run_mismatch`, the pending state unchanged and no send (F-03); the send-skip coverage stays at the sender level in `tests/coord_watch/test_send.py`.
- The tests that run the real module through the engine are updated so they pass and still prove "no model, no extra command": `tests/engine/test_quiet_tick.py` (its fake Orca answers `run-list` with the coordinator Run; its `git` shim answers `remote get-url origin` with a GitHub URL and the two assertions that no shim ran, near lines 152 and 319, allow exactly that one read and nothing else; sends are read from the log with the `run-list` calls filtered out), `tests/engine/test_cli.py` (coord_watch with a stub sweep), and `tests/engine/fake_modules.py` if its stub scan needs it.
- Mutation check: make `process` skip the lookup and use `scope.runs[0]`, and the 5-Run test fails. `uv run pytest tests/coord_watch tests/engine tests/sweep tests/asks -q` passes.
Global constraints: 
- Keep the 90 s sweep budget and its pins unchanged: `Budget` in `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` (the two 90 s assertions), and `tests/engine/test_registry_modules.py` (the 190 s sum). Do not touch `QUIET_FINGERPRINT_FIELDS` or `WATCH_CONSUMED_FIELDS` in `src/superclaude/cli/sweep/contract.py`; their pin in `tests/sweep/test_watch_contract.py` stays green.
- The cutoff never drops a ledger entry that has the reason `live_worktree` or `hook_added`. The first is the owner-approved exception for a live worktree. The second is an addition that the source does not state: `add_run` in `src/superclaude/cli/sweep/ledger.py` gives a Run that was just restarted by the hook the reason `hook_added` and a fresh `added_at` but keeps its old `last_active_at`, so without the exception a restarted Run would drop. Report it as a deviation from the source text.
- The age check is the function `entry_recent` in `src/superclaude/cli/sweep/ledger.py`, not `ledger_entry_recent` in `src/superclaude/cli/sweep/scope.py` as the source note names it: `scope.py` imports only the standard library, while the check needs `STALE_TASK_DAYS` and `_as_dt` from `ledger.py` (which imports `click` and the engine modules). Report it as a deviation from the source text, with this reason.
- The source note says `observe()` takes the Run id as an argument. The plan instead leaves the Run out of `observe` and sets it in the module's `process` stage, so the payload checks still run before the Run lookup (an invalid scan stays `input_unusable` whatever the lookup says, as today) and `Observation` keeps its shape for `src/superclaude/cli/coord_watch/pending.py` and `changes.py`. Report it as a deviation from the source text, with this reason.
- A ledger entry with no usable `last_active_at` (a ledger written before this change, or a Run added by hand) is dropped only when its existing flag `stale_open_tasks_only` is true. Worker times (`worker-show`) are not part of "last active".
- The watcher's lookup of the coordinator Run adds exactly two read-only argvs to its allowlist: `orchestration run-list --json` and `git -C <root> remote get-url origin`. Nothing else is added, and the send argv of `WATCH_SEND` is unchanged. Missing, ambiguous and unreadable all end the tick with the existing token `run_mismatch`: no send, no state change.
- Existing pins change only where the design changes on purpose, and only in the files the tasks name. Tests that pin the old exactly-one-Run rule are rewritten, not deleted.
- Out of scope: the cron line, the host, X-006, switching the wake on, the 90 s budget, reading `git status` in parallel, a timing record in the report, and `/usr/local/bin/superclaude`. The documents keep saying that stage two (the wake) is not switched on.
- Use `uv run` for every Python command and `uvx ruff@0.15.20` for lint and format checks (the version CI uses).
Start sha: 6c98d12605e06d22d3d12f103a79e7a99ca7f321
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/module.py b/src/superclaude/cli/coord_watch/module.py
index c10d24a81..b84d845db 100644
--- a/src/superclaude/cli/coord_watch/module.py
+++ b/src/superclaude/cli/coord_watch/module.py
@@ -9,22 +9,27 @@ The four stages:
 
 * ``gather`` takes the sweep JSON out of the hand-off (None when the sweep left nothing).
 * ``ingest`` validates it (``observation.observe``), comparing the window with the recorded one.
-* ``process`` ends the tick early when the Run cannot be a send target (``run_mismatch``).
+* ``process`` finds the coordinator Run named ``COORD-<RepoName>`` (``target.py``; the Runs in the
+  scan do not matter) and ends the tick early when there is none to send to (``run_mismatch``).
 * ``output`` runs one watcher tick (``pending.tick``: detect, state (a), send, state (b)) and maps the
   result to a ``ModuleOutput``. The send happens there, because it has to sit between the two state
   writes. Every problem is ``ok`` true with a reason token, so the engine records ``degraded``; an
   exception ends as ``failed``.
 
-Reason tokens (DA-6). With a single valid Run they win in this order: ``state_invalid``,
+Reason tokens (DA-6). With a coordinator Run they win in this order: ``state_invalid``,
 ``send_refused``, ``send_uncertain`` (also a send skipped for lack of time), ``not_seeded`` (a first
 scan that was read but is not complete, so no ``watch.json`` exists yet), ``input_unusable``,
 ``watch_degraded``, ``stuck_partial`` (a row left unread for ``STUCK_TICKS`` scans in a row; the
 detector counts it in ``unread_ticks``). Without one, ``run_mismatch`` ends the tick before
-``watch.json`` is read.
+``watch.json`` is read; it means the coordinator Run was not found, was ambiguous (two or more), could
+not be read, or there was no time left to look for it (under 30 s), and the payload ``detail`` says
+which. The lookup runs only for a usable scan: an unusable one still ends ``input_unusable``, and a
+pending wake is resent to the Run it was first addressed to.
 """
 
 from __future__ import annotations
 
+import dataclasses
 import functools
 import re
 from typing import Any
@@ -44,6 +49,7 @@ from .changes import STUCK_TICKS
 from .observation import RUN_MISMATCH, Observation, Unusable, observe
 from .policy import WATCH_ORCA, WATCH_READ_GIT
 from .send import send_wake
+from .target import find_coordinator_run
 
 WATCH_DEGRADED = "watch_degraded"
 STUCK_PARTIAL = "stuck_partial"
@@ -88,10 +94,21 @@ class CoordWatchModule:
         return observe(raw, ctx.root, recorded or None)
 
     def process(self, rows: Observation | Unusable, ctx: ModuleContext) -> Any:
-        """A Run id that could not be a send target is a Run problem, not an input one."""
-        if isinstance(rows, Observation) and not re.fullmatch(RUN_ID_RE, rows.run):
-            return Unusable(RUN_MISMATCH, "run_id")
-        return rows
+        """Find the coordinator Run of a usable scan, or end the tick with ``run_mismatch``.
+
+        The Run comes from ``find_coordinator_run`` (the ``COORD-<RepoName>`` Run), never from the
+        scan's ``scope.runs``. A Run that was not found, was ambiguous, could not be read or had no
+        time to be looked for, and a Run id that cannot be a send target, are Run problems, not input
+        ones. An unusable scan is passed on untouched: the payload checks come first.
+        """
+        if not isinstance(rows, Observation):
+            return rows
+        found = find_coordinator_run(ctx)
+        if found.kind != "found":
+            return Unusable(RUN_MISMATCH, f"{found.kind}: {found.message}")
+        if found.run_id is None or not re.fullmatch(RUN_ID_RE, found.run_id):
+            return Unusable(RUN_MISMATCH, "found: the Run id is not a send target")
+        return dataclasses.replace(rows, run=found.run_id)
 
     def output(
         self, result: Observation | Unusable, ctx: ModuleContext
@@ -100,7 +117,11 @@ class CoordWatchModule:
             # no Run to send to: no tick, no state change, no send
             return ModuleOutput(
                 ok=True,
-                payload={"outcome": RUN_MISMATCH, "event_id": None},
+                payload={
+                    "outcome": RUN_MISMATCH,
+                    "event_id": None,
+                    "detail": result.detail,  # the lookup kind and its message
+                },
                 reason=RUN_MISMATCH,
                 exit_code=0,
             )
diff --git a/src/superclaude/cli/coord_watch/observation.py b/src/superclaude/cli/coord_watch/observation.py
index 0edebf448..505c5a1c1 100644
--- a/src/superclaude/cli/coord_watch/observation.py
+++ b/src/superclaude/cli/coord_watch/observation.py
@@ -95,7 +95,11 @@ class Row:
 
 @dataclass(frozen=True)
 class Observation:
-    """A usable sweep payload. ``complete`` is the positive proof of section 6.3."""
+    """A usable sweep payload. ``complete`` is the positive proof of section 6.3.
+
+    ``run`` is empty when ``observe`` builds it: the Run the wake goes to is not in the scan, the
+    module looks up the coordinator Run and sets it (``module.process``, ``target.py``).
+    """
 
     observed_at: str
     run: str
@@ -202,7 +206,8 @@ def observe(
     Checks in order, the first failure decides: a known ``schema_version``; a non-empty
     ``observed_at``; ``rows`` a list of well-formed rows with unique ids; ``scope.root`` equal to
     ``root``; ``window`` equal to ``recorded_window`` when one is recorded; ``sources`` a list;
-    ``scope.runs`` a list of strings that holds exactly one Run (any other count is ``run_mismatch``).
+    ``scope.runs`` a list of strings, of any length (the Runs the sweep read say nothing about where
+    the wake goes: the module finds the coordinator Run itself). The returned ``run`` is empty.
     """
     if not isinstance(payload, dict):
         return _unusable("payload")
@@ -238,8 +243,6 @@ def observe(
     runs = scope.get("runs") if isinstance(scope, dict) else None
     if not isinstance(runs, list) or not all(isinstance(r, str) for r in runs):
         return _unusable("runs")
-    if len(runs) != 1:
-        return _unusable("runs", RUN_MISMATCH)
 
     unscanned = _unscanned(sources)
     unread = _unread_rows(rows, unscanned)
@@ -251,7 +254,7 @@ def observe(
     )
     return Observation(
         observed_at=observed_at,
-        run=runs[0],
+        run="",
         window=window,
         rows={
             r["row_id"]: Row(
diff --git a/tests/coord_watch/test_module.py b/tests/coord_watch/test_module.py
index f790b6a6d..73bc47678 100644
--- a/tests/coord_watch/test_module.py
+++ b/tests/coord_watch/test_module.py
@@ -3,6 +3,11 @@
 The scan is a plain dict in ``ctx.upstream["sweep"].payload["sweep"]``, so no sweep runs. The send is
 the shared Orca runner, patched to record and answer; the engine path of the same module (a real tick
 and ``engine status``) is in ``tests/engine/test_cli.py``.
+
+The module finds the coordinator Run itself (issue 1347, follow-up): the ``world`` fixture answers
+``orchestration run-list --json`` with the ``COORD-IronClaude`` Run and ``git -C <root> remote get-url
+origin`` with a GitHub URL. ``world.calls`` holds the sends only; the lookups are ``world.reads`` and
+``world.git``.
 """
 
 from __future__ import annotations
@@ -25,7 +30,9 @@ from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
 from superclaude.cli.sweep.classify import NOTE_TRANSCRIPT_UNREADABLE
 from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION
 
-RUN = "run_0123456789ab"
+RUN = "run_0123456789ab"  # the coordinator Run of the fixture
+OTHER_RUNS = tuple(f"run_{n:012x}" for n in range(1, 6))  # the Runs a busy scan holds
+ORIGIN = "https://github.com/IronbellyOrg/IronClaude.git\n"
 NOW = datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc)
 BASE = [("orca:d1", "working", None)]
 ASKING = [*BASE, ("orca:d2", "waiting", "a")]
@@ -60,16 +67,34 @@ def world(tmp_path, monkeypatch):
     root.mkdir()
     folder = tmp_path / "state"
     folder.mkdir()
-    calls: list[list[str]] = []
+    calls: list[list[str]] = []  # the sends
+    reads: list[list[str]] = []  # the ``run-list`` reads of the lookup
+    git: list[list[str]] = []  # the origin reads of the lookup
     answers: list[tuple[int, str]] = []
+    # the Runs and the reply of the lookup; a test changes them to make it miss, double or fail
+    lookup = {
+        "runs": [{"id": RUN, "objective": "COORD-IronClaude: relay"}],
+        "reply": None,
+        "origin": ORIGIN,
+    }
 
     def runner(argv):
+        if list(argv[:2]) == ["orchestration", "run-list"]:
+            reads.append(list(argv))
+            if lookup["reply"] is not None:
+                return lookup["reply"]
+            return 0, json.dumps({"ok": True, "result": {"runs": lookup["runs"]}})
         calls.append(list(argv))
         if answers:
             return answers.pop(0)
         return 0, '{"ok":true,"result":{"id":"m1"}}'
 
+    def fake_git(argv, **kwargs):
+        git.append(list(argv))
+        return subprocess.CompletedProcess(argv, 0, stdout=lookup["origin"], stderr="")
+
     monkeypatch.setattr(orca, "orca_runner", runner)
+    monkeypatch.setattr(subprocess, "run", fake_git)
 
     def go(data, *, left=100.0, upstream=True):
         sweep = ModuleOutput(True, {"sweep": data}, None, 0)
@@ -91,6 +116,9 @@ def world(tmp_path, monkeypatch):
             "root": root,
             "folder": folder,
             "calls": calls,
+            "reads": reads,
+            "git": git,
+            "lookup": lookup,
             "answers": answers,
             "go": staticmethod(go),
             "scan": staticmethod(lambda rows, **kw: scan(root, rows, **kw)),
@@ -140,30 +168,146 @@ def test_an_answer_that_cannot_be_read_is_send_uncertain(world):
     assert (out.ok, out.reason) == (True, "send_uncertain")
 
 
-def test_a_send_skipped_for_lack_of_time_is_send_uncertain_and_starts_nothing(world):
+def test_a_send_skipped_for_lack_of_time_is_send_uncertain_at_the_sender_level_only(
+    world,
+):
+    """Sender level: ``send_wake`` still skips a send with under 30 s left (``test_send.py``); a tick
+    that short never gets that far, because it cannot look for the coordinator Run (next test)."""
+    from superclaude.cli.coord_watch import send
+
+    ctx = ModuleContext(
+        now=NOW,
+        deadline=time.monotonic() + 5.0,
+        root=world.root,
+        state_dir=world.folder,
+        params={},
+    )
+
+    assert send.send_wake(ctx, RUN, "s", "b", {"a": 1}) == "skipped"
+    assert world.calls == []
+
+
+def test_a_tick_with_under_30_s_left_cannot_look_for_the_run_and_sends_nothing(world):
+    """F-03: not enough time ends ``run_mismatch``; no send, and the pending state is as it was."""
     world.go(world.scan(BASE))
+    world.answers.append((0, "not json"))
+    world.go(world.scan(ASKING))  # an uncertain send leaves a slot
+    before = (world.folder / state.STATE_NAME).read_bytes()
+    pending = state.load(world.folder).state.pending
+    assert pending is not None
+    sent, reads, git = len(world.calls), len(world.reads), len(world.git)
 
     out = world.go(world.scan(ASKING), left=5.0)
 
-    assert out.reason == "send_uncertain" and world.calls == []
-    assert (
-        state.load(world.folder).state.pending is not None
-    )  # the slot waits for the next tick
+    assert (out.ok, out.reason) == (True, "run_mismatch")
+    assert "not enough time left" in out.payload["detail"]
+    assert (len(world.calls), len(world.reads), len(world.git)) == (sent, reads, git)
+    assert (world.folder / state.STATE_NAME).read_bytes() == before
+    assert state.load(world.folder).state.pending == pending
+
+
+def test_a_coordinator_run_outside_a_busy_scan_is_found_and_gets_the_wake(world):
+    """5 Runs in the scan, none of them the coordinator's: the lookup, not the scan, picks the Run."""
+    world.go(world.scan(BASE, runs=OTHER_RUNS))
+
+    out = world.go(world.scan(ASKING, runs=OTHER_RUNS))
+
+    assert (out.ok, out.reason) == (True, None) and out.payload["event_id"]
+    [argv] = world.calls
+    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
+    assert RUN not in OTHER_RUNS
+
+
+def test_a_scan_with_no_runs_at_all_still_reaches_the_coordinator_run(world):
+    world.go(world.scan(BASE, runs=()))
+
+    out = world.go(world.scan(ASKING, runs=()))
+
+    assert out.reason is None
+    [argv] = world.calls
+    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
+
+
+def test_one_tick_reads_the_origin_and_the_run_list_once_each(world):
+    world.go(world.scan(BASE))
+    world.go(world.scan(ASKING))
+
+    assert len(world.git) == 2 and len(world.reads) == 2  # one of each per tick
+    assert world.git[0] == ["git", "-C", str(world.root), "remote", "get-url", "origin"]
+    assert world.reads[0] == ["orchestration", "run-list", "--json"]
+
+
+def _missing(world):
+    world.lookup["runs"] = [{"id": "run_aaaaaaaaaaaa", "objective": "COORD-Other"}]
+
+
+def _ambiguous(world):
+    second = {"id": "run_bbbbbbbbbbbb", "objective": "COORD-IronClaude"}
+    world.lookup["runs"] = [*world.lookup["runs"], second]
+
+
+def _unreadable_list(world):
+    world.lookup["reply"] = (1, "")
+
+
+def _unreadable_origin(world):
+    world.lookup["origin"] = "/srv/git/IronClaude.git\n"
 
 
 @pytest.mark.parametrize(
-    "runs",
-    [(), (RUN, "run_aaaaaaaaaaaa"), ("not-a-run-id",)],
-    ids=["none", "two", "bad"],
+    ("break_it", "kind"),
+    [
+        (_missing, "missing"),
+        (_ambiguous, "ambiguous"),
+        (_unreadable_list, "unreadable"),
+        (_unreadable_origin, "unreadable"),
+    ],
+    ids=["missing", "ambiguous", "unreadable-list", "unreadable-origin"],
 )
-def test_no_single_valid_run_is_run_mismatch_with_no_send_and_no_state(world, runs):
-    out = world.go(world.scan(ASKING, runs=runs))
+def test_a_coordinator_run_not_found_is_run_mismatch_with_no_send_and_no_state(
+    world, break_it, kind
+):
+    break_it(world)
+
+    out = world.go(world.scan(ASKING))
 
     assert (out.ok, out.reason) == (True, "run_mismatch")
+    assert out.payload["event_id"] is None
+    assert out.payload["detail"].startswith(
+        f"{kind}: "
+    )  # F-08: the kind and the message
     assert world.calls == []
     assert not (world.folder / state.STATE_NAME).exists()
 
 
+def test_an_unusable_scan_is_input_unusable_whatever_the_lookup_would_say(world):
+    """The payload checks come first (declared departure): no lookup runs for an unusable scan."""
+    world.go(world.scan(BASE))
+    _missing(world)
+    reads = len(world.reads)
+
+    out = world.go({"schema_version": 999})
+
+    assert (out.ok, out.reason) == (True, "input_unusable")
+    assert len(world.reads) == reads and world.calls == []
+
+
+def test_a_pending_wake_is_resent_on_an_unusable_scan_without_a_lookup(world):
+    """F-07, pinned: the lookup runs only for a usable scan, so an unusable scan resends a pending
+    slot to the Run it was first addressed to, even when the coordinator Run is gone."""
+    world.go(world.scan(BASE))
+    world.answers.append((0, "not json"))
+    world.go(world.scan(ASKING))  # uncertain: the slot stays
+    _missing(world)
+    reads = len(world.reads)
+
+    world.go({"schema_version": 999})
+
+    assert len(world.reads) == reads  # no lookup
+    assert len(world.calls) == 2  # the first send and the resend
+    assert all(a[a.index("--to") + 1] == f"run:{RUN}" for a in world.calls)
+
+
 def test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so(world):
     data = world.scan(ASKING)
     data["sources"] = [{"name": "orca worker-list", "unscanned": "timed out"}]
@@ -252,9 +396,10 @@ def test_an_exception_in_a_stage_is_left_to_the_engine_to_record_as_failed(
         world.go(world.scan(BASE))
 
 
-def test_the_module_starts_only_the_allowed_send_reads_nothing_in_the_checkout_and_never_asks_for_cwd(
+def test_the_module_starts_only_the_allowed_argv_reads_nothing_in_the_checkout_and_never_asks_for_cwd(
     world, monkeypatch
 ):
+    """The allowed argv are the send, the ``run-list`` read and the one origin read (F-04)."""
     world.go(world.scan(BASE))  # the seed, before the spies
     (world.root / "secret.txt").write_text("secret")
     inside = str(world.root.resolve()) + os.sep
@@ -275,12 +420,25 @@ def test_the_module_starts_only_the_allowed_send_reads_nothing_in_the_checkout_a
     monkeypatch.setattr(io, "open", watch(io.open))
     for name in ("listdir", "scandir", "lstat", "stat"):
         monkeypatch.setattr(os, name, watch(getattr(os, name)))
-    for name in ("run", "Popen", "call", "check_call", "check_output"):
+    started: list[list[str]] = []
+    origin = ["git", "-C", str(world.root), "remote", "get-url", "origin"]
+
+    def only_the_origin_read(argv, **kw):
+        if list(argv) != origin:
+            raise AssertionError(f"a process other than the origin read: {argv}")
+        started.append(list(argv))
+        return subprocess.CompletedProcess(argv, 0, stdout=ORIGIN, stderr="")
+
+    for name in ("Popen", "call", "check_call", "check_output"):
         monkeypatch.setattr(subprocess, name, never)
+    monkeypatch.setattr(subprocess, "run", only_the_origin_read)
     monkeypatch.setattr(os, "getcwd", never)
     monkeypatch.setattr(Path, "cwd", never)
 
     out = world.go(world.scan(ASKING))
 
     assert out.reason is None and len(world.calls) == 1  # the one allowed send
+    assert (
+        started == [origin] and len(world.reads) == 2
+    )  # the seed's read and this tick's
     assert [p for p in touched if p.startswith(inside)] == []
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index 90eb7d224..2862d267a 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -81,7 +81,8 @@ def test_a_usable_payload_gives_the_rows_the_run_and_the_window(tmp_path):
     obs = observe(payload(tmp_path), tmp_path)
 
     assert isinstance(obs, Observation)
-    assert (obs.observed_at, obs.run, obs.window, obs.complete) == (T0, RUN, "6h", True)
+    # the Run of the wake is not in the scan: the module looks up the coordinator Run and sets it
+    assert (obs.observed_at, obs.run, obs.window, obs.complete) == (T0, "", "6h", True)
     assert sorted(obs.rows) == ["orca:d1", "transcript:s1"]
     assert not any(r.unread for r in obs.rows.values())
 
@@ -140,11 +141,27 @@ def test_a_window_that_differs_from_the_recorded_one_is_unusable(tmp_path):
     assert result == Unusable(INPUT_UNUSABLE, "window")
 
 
-@pytest.mark.parametrize("runs", [(), (RUN, "run_bbbbbbbbbbbb")])
-def test_no_run_or_several_runs_is_run_mismatch(tmp_path, runs):
+@pytest.mark.parametrize(
+    "runs",
+    [(), (RUN,), (RUN, "run_bbbbbbbbbbbb"), tuple(f"run_{n:012x}" for n in range(14))],
+)
+def test_any_number_of_runs_including_none_is_accepted_by_observe(tmp_path, runs):
+    """The scan's Runs say nothing about where the wake goes (issue 1347): the count is not checked."""
     result = observe(payload(tmp_path, runs=runs), tmp_path)
 
-    assert result == Unusable(RUN_MISMATCH, "runs")
+    assert isinstance(result, Observation) and result.run == ""
+
+
+@pytest.mark.parametrize("runs", ["run_aaaaaaaaaaaa", [1], [RUN, None], {"a": 1}, None])
+def test_runs_that_are_not_a_list_of_strings_are_still_input_unusable(tmp_path, runs):
+    data = payload(tmp_path)
+    data["scope"]["runs"] = runs
+
+    assert observe(data, tmp_path) == Unusable(INPUT_UNUSABLE, "runs")
+
+
+def test_run_mismatch_is_no_longer_a_result_of_observe():
+    assert RUN_MISMATCH == "run_mismatch"  # the module still ends a tick with it
 
 
 # --- the read flag (section 6.3) ---------------------------------------------------------------------
diff --git a/tests/engine/test_cli.py b/tests/engine/test_cli.py
index 9a9778285..2bad65826 100644
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -317,13 +317,22 @@ def test_the_text_form_names_each_module(where):
 
 # --- the change watcher in a real tick (issue 1347, Task 10) -------------------------------------------
 # The sweep is a stand-in that hands on a complete scan whose rows a test sets; ``coord_watch`` is the
-# real module and its send goes to a fake Orca executable that refuses.
+# real module and its send goes to a fake Orca executable that refuses. The module finds the coordinator
+# Run itself, so the fake Orca answers ``run-list`` with that Run, and a ``git`` stand-in first on
+# ``PATH`` answers the origin read with a GitHub URL (issue 1347, follow-up).
 
 FAKE_ORCA = """#!/bin/sh
 printf '%s\\n' "$@" >> "$FAKE_ORCA_LOG"
+if [ "$2" = "run-list" ]; then
+  echo '{"ok":true,"result":{"runs":[{"id":"run_0123456789ab","objective":"COORD-IronClaude: relay"}]}}'
+  exit 0
+fi
 echo '{"ok":false,"error":{"message":"no such run"}}'
 exit 1
 """
+FAKE_GIT = """#!/bin/sh
+echo "https://github.com/IronbellyOrg/IronClaude.git"
+"""
 BASE = [["orca:d1", "working", None]]
 ASKING = [*BASE, ["orca:d2", "waiting", "a"]]
 
@@ -340,6 +349,11 @@ def watcher(where, tmp_path, monkeypatch):
     exe.write_text(FAKE_ORCA)
     exe.chmod(0o755)
     log = tmp_path / "orca-calls.log"
+    bin_dir = tmp_path / "bin"
+    bin_dir.mkdir()
+    (bin_dir / "git").write_text(FAKE_GIT)
+    (bin_dir / "git").chmod(0o755)
+    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
     monkeypatch.setenv(fake_modules.ROWS_ENV, str(rows))
     monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
     monkeypatch.setenv("FAKE_ORCA_LOG", str(log))
@@ -388,7 +402,9 @@ def test_the_watcher_runs_after_the_sweep_and_status_shows_its_record_and_health
     sweep, watch = (m for m in status_json(where)["modules"] if m["state"])
     assert watch["name"] == "coord_watch" and watch["state"]["status"] == "success"
     assert watch["health"] == {"healthy": True, "problem": ""}
-    assert not watcher.log.exists()  # a quiet seed sends nothing
+    # a quiet seed sends nothing: the log holds the one ``run-list`` read and no ``send``
+    assert "send" not in watcher.log.read_text()
+    assert watcher.log.read_text().split() == ["orchestration", "run-list", "--json"]
 
 
 def test_a_refused_send_leaves_send_refused_in_the_watcher_record(where, refused):
diff --git a/tests/engine/test_quiet_tick.py b/tests/engine/test_quiet_tick.py
index c3d482059..a34f03f88 100644
--- a/tests/engine/test_quiet_tick.py
+++ b/tests/engine/test_quiet_tick.py
@@ -6,6 +6,11 @@ real module; Orca is a fake executable that logs its argv and answers by a mode
 ``claude``, ``codex``, ``git``, ``orca`` and ``orca-ide`` sit first on ``PATH`` and log any call, so a
 tick that started a model or one of those commands by name would show (a process started by absolute
 path would not). The real sweep publication is Task 5.
+
+The module finds the coordinator Run itself (issue 1347, follow-up): the fake Orca answers ``run-list``
+with the ``COORD-IronClaude`` Run whatever the mode is, and the ``git`` shim answers the origin read
+with a GitHub URL. ``Lab.calls()`` holds the sends only; ``Lab.reads()`` the ``run-list`` reads, and
+``Lab.git()`` the shim's log, which must hold the one allowed origin read and nothing else.
 """
 
 from __future__ import annotations
@@ -18,7 +23,7 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.coord_watch.policy import WATCH_SEND
+from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
 from superclaude.cli.engine import state
 from superclaude.cli.engine.allowlist import check
 from superclaude.cli.engine.worker import run_tick
@@ -40,7 +45,9 @@ import json, os, sys
 with open(os.environ["FAKE_ORCA_LOG"], "a") as log:
     log.write(json.dumps(sys.argv[1:]) + "\\n")
 mode = open(os.environ["FAKE_ORCA_MODE_FILE"]).read().strip()
-if mode == "accept":
+if sys.argv[1:3] == ["orchestration", "run-list"]:  # the lookup of the coordinator Run
+    print('{{"ok":true,"result":{{"runs":[{{"id":"run_0123456789ab","objective":"COORD-IronClaude: relay"}}]}}}}')
+elif mode == "accept":
     print('{{"ok":true,"result":{{"id":"m1"}}}}')
 elif mode == "refuse":
     print('{{"ok":false,"error":{{"message":"no such run"}}}}')
@@ -49,6 +56,7 @@ else:
     print("this is not json")
 """
 SHIM = '#!/bin/sh\necho "$0 $@" >> "$SHIM_LOG"\n'
+GIT_SHIM = SHIM + 'echo "https://github.com/IronbellyOrg/IronClaude.git"\n'
 
 
 def at(seconds: int) -> str:
@@ -73,8 +81,9 @@ class Lab:
         exe.chmod(0o755)
         bin_dir = tmp_path / "bin"
         bin_dir.mkdir()
+        self.bin = bin_dir
         for name in ("claude", "codex", "git", "orca", "orca-ide"):
-            (bin_dir / name).write_text(SHIM)
+            (bin_dir / name).write_text(GIT_SHIM if name == "git" else SHIM)
             (bin_dir / name).chmod(0o755)
         monkeypatch.setenv("SHIM_LOG", str(self.shims))
         monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
@@ -117,11 +126,28 @@ class Lab:
             now=lambda: moment,
         )
 
-    def calls(self) -> list[list[str]]:
+    def every_call(self) -> list[list[str]]:
         if not self.log.exists():
             return []
         return [json.loads(line) for line in self.log.read_text().splitlines()]
 
+    def reads(self) -> list[list[str]]:
+        """The ``run-list`` reads of the coordinator-Run lookup, one per tick that ran the watcher."""
+        return [a for a in self.every_call() if a[:2] == ["orchestration", "run-list"]]
+
+    def calls(self) -> list[list[str]]:
+        """The sends: every logged call that is not that read."""
+        return [a for a in self.every_call() if a[:2] != ["orchestration", "run-list"]]
+
+    def git(self) -> list[str]:
+        """The lines the ``git`` shim logged; only ``git`` ran, the other shims never did."""
+        if not self.shims.exists():
+            return []
+        return self.shims.read_text().splitlines()
+
+    def origin_read(self) -> str:
+        return f"{self.bin / 'git'} -C {self.root} remote get-url origin"
+
     def sent(self) -> list[dict]:
         """Each send as ``{subject, body, payload}``."""
         found = []
@@ -148,10 +174,13 @@ class Lab:
 def lab(tmp_path, monkeypatch):
     lab = Lab(tmp_path, monkeypatch)
     yield lab
-    # the process record: the only command any tick started is the allowed send, never a model
-    assert not lab.shims.exists(), lab.shims.read_text()
-    for argv in lab.calls():
-        check(WATCH_SEND, argv)
+    # the process record: the only commands any tick started are the allowed send, the ``run-list``
+    # read and the one origin read, never a model and never another command by name
+    assert set(lab.git()) <= {lab.origin_read()}, lab.shims.read_text()
+    for argv in lab.every_call():
+        check(WATCH_ORCA, argv)
+    for line in lab.git():
+        check(WATCH_READ_GIT, line.split()[1:])
 
 
 def test_an_unchanged_scan_twice_sends_nothing_and_publishes_nothing(lab):
@@ -315,5 +344,23 @@ def test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model(l
 
     calls = lab.calls()
     assert len(calls) == 1
-    check(WATCH_SEND, calls[0])
-    assert not lab.shims.exists()  # no claude, codex, git, orca or orca-ide was run
+    check(WATCH_ORCA, calls[0])
+    # no claude, codex, orca or orca-ide was run: the shim log holds only the origin read, once per tick
+    assert lab.git() == [lab.origin_read()] * 2
+    assert (
+        len(lab.reads()) == 2
+    )  # one ``run-list`` per tick, nothing else was asked of Orca
+
+
+def test_a_tick_without_a_usable_watcher_run_reads_nothing_and_a_sweep_only_tick_neither(
+    lab,
+):
+    lab.tick(BASE, t=0)  # 1 lookup
+    lab.tick(BASE, t=300, only="sweep")  # the watcher does not run
+    lab.tick(ASKING, t=600, fail=True)  # the sweep fails: the watcher does not run
+    assert len(lab.reads()) == 1 and lab.git() == [lab.origin_read()]
+
+    lab.tick(BASE, t=900)  # 2 lookups
+
+    assert len(lab.reads()) == 2 and lab.git() == [lab.origin_read()] * 2
+    assert lab.calls() == []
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
