29506abcd4d4dafb08565a94eb3986bc2321fb91
Review one task for spec compliance.

Task brief: ## Task 11: Wire the reader into the collector and the command line

Depends on: Task 10

Gate: same as Task 10.

In `src/superclaude/cli/observe/collector.py`, add one optional field `sweep: SweepRead | None = None` to `CycleResult` (line 38) and carry it in `_carry` (line 193); the constructors at lines 159, 256, 308 and 323 stay valid because of the default. In `Collector.run_once` (line 248) read the file after the Orca read, in the same thread, and skip the read when the chosen file's `st_mtime_ns` and size are unchanged and the previous read succeeded; a skipped read reuses the previous `SweepRead` and the view still recomputes the age on every cycle. A failed read, a deleted file or a different newest file is never reused and is read again on the next cycle. The collector decides nothing about staleness (its own contract, `src/superclaude/cli/observe/collector.py` lines 1 to 5): it only keeps the previous good read as `last_good` when `--sweep-max-age` is set, and keeps nothing when no limit is set. Add the options `--sweep-dir` and `--sweep-max-age` to the `observe` group in `src/superclaude/cli/observe/commands.py` (the option list starts near line 450) and pass them to the collector. A fixture replay (`--fixture`, `FixtureSource` at line 92) switches the automatic folder search off, so it never reads the real `.dev/sweeps` folder, and `FixtureSource` gets matching sweep fixtures, which it hands to the reader as an explicit folder.

Acceptance criteria:
- T11.AC1: `tests/observe/test_collector.py` shows a failed sweep read leaves every Orca-derived field unchanged, shows `last_good` is kept after a failed read only when a limit is set and is empty when no limit is set, and shows no staleness field is added to `CycleResult`.
- T11.AC2: A test shows a skipped read (same `st_mtime_ns` and size) reuses the previous `SweepRead` without opening the file again, and a failed previous read, a deleted file and a different newest file are each read again on the next cycle.
- T11.AC3: `tests/observe/test_adapter.py` (or a new stored-copy test) shows the allowed argv shapes and `FORBIDDEN_PREFIXES` are unchanged and the call cap of 5 per cycle is unchanged.
- T11.AC4: `tests/observe/test_commands.py` shows both new options parse, are optional, and that with neither set (run from a temporary folder with no ancestor `.dev/sweeps`) the reader state is NOT_CONFIGURED; the on-screen text "sweep file: not configured" is checked in Task 12.
- T11.AC5: A test run from inside this repository checkout with `--fixture` shows the sweep state comes from the fixture's own sweep files and the real `.dev/sweeps` folder is never opened.
- T11.AC6: Every existing `CycleResult(` construction in `src/superclaude/cli/observe/collector.py` and `tests/observe/` still passes without edits.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 29506abcd4d4dafb08565a94eb3986bc2321fb91
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/collector.py b/src/superclaude/cli/observe/collector.py
index 4eee1a5a9..2452e3b26 100644
--- a/src/superclaude/cli/observe/collector.py
+++ b/src/superclaude/cli/observe/collector.py
@@ -7,8 +7,10 @@ reads time only from the injected clock and decides nothing about staleness.
 
 from __future__ import annotations
 
+import os
 import threading
 from dataclasses import dataclass
+from pathlib import Path
 from typing import Any, Protocol
 
 from superclaude.cli.observe.adapter import SourceResult
@@ -24,6 +26,17 @@ from superclaude.cli.observe.parse import (
     parse_questions,
 )
 from superclaude.cli.observe.questions import merge_questions, window_is_full
+from superclaude.cli.observe.sweepfile import (
+    OK as SWEEP_OK,
+)
+from superclaude.cli.observe.sweepfile import (
+    SweepRead,
+    _newest,
+    find_sweep_dir,
+    read_sweep,
+)
+
+_SWEEP_FIXTURE_DIR = Path(__file__).parent / "fixtures" / "sweeps"
 
 INTERVAL = 15.0  # seconds between cycle starts
 CYCLE_BUDGET = 15.0  # a cycle never runs longer than this
@@ -66,6 +79,9 @@ class CycleResult:
     question_retention_wall: float | None = (
         None  # wall time retention started (display only)
     )
+    # The sweep-file read of this cycle (None until the first cycle reads it). Age, stale and
+    # last good are the view's job; there is no staleness field here.
+    sweep: SweepRead | None = None
 
 
 class CycleSource(Protocol):
@@ -99,6 +115,8 @@ class FixtureSource:
         self._fixture = load_fixture(variant)
         self._index = 0
         self.frozen_positions: frozenset = frozenset()  # of the cycle read last
+        # An explicit folder: a replay never searches for the real .dev/sweeps.
+        self.sweep_dir: Path = _SWEEP_FIXTURE_DIR
 
     @property
     def available(self) -> bool:
@@ -142,7 +160,16 @@ class Collector:
         run_id: str | None = None,
         questions: bool = False,
         link: bool = False,
+        sweep_dir: str | os.PathLike[str] | None = None,
+        sweep_max_age: float | None = None,
+        sweep_auto_search: bool = False,
     ) -> None:
+        self._sweep_dir = sweep_dir
+        self._sweep_max_age = sweep_max_age
+        self._sweep_auto = sweep_auto_search
+        # (folder, name, st_mtime_ns, size) and the read it produced; only a successful read.
+        self._sweep_cache: tuple[tuple[Any, ...], SweepRead] | None = None
+        self._sweep_last_good: SweepRead | None = None
         self._source = source
         self._clock = clock
         self._interval = interval
@@ -200,8 +227,50 @@ class Collector:
             "question_last_success_mono": previous.question_last_success_mono,
             "question_run": previous.question_run,
             "question_retention_wall": previous.question_retention_wall,
+            "sweep": previous.sweep,
         }
 
+    # -- the sweep file --------------------------------------------------------------------
+    @property
+    def sweep_last_good(self) -> SweepRead | None:
+        """The previous good read; kept only when a max age is set, else always None."""
+        return self._sweep_last_good
+
+    def _read_sweep(self) -> SweepRead:
+        """Read the newest sweep file, unless its name, mtime and size are those of the last good read."""
+        fixed = getattr(
+            self._source, "sweep_dir", None
+        )  # a replay: explicit, no search
+        folder_arg, auto = (
+            (fixed, False)
+            if fixed is not None
+            else (
+                self._sweep_dir,
+                self._sweep_auto,
+            )
+        )
+        key: tuple[Any, ...] | None = None
+        folder = find_sweep_dir(folder_arg, auto)
+        if folder is not None:
+            name, _ = _newest(folder)
+            if name is not None:
+                try:
+                    info = os.stat(folder / name, follow_symlinks=False)
+                    key = (str(folder), name, info.st_mtime_ns, info.st_size)
+                except OSError:
+                    key = None
+        cache = self._sweep_cache
+        if key is not None and cache is not None and cache[0] == key:
+            return cache[1]
+        read = read_sweep(folder_arg, auto)
+        if read.state == SWEEP_OK:
+            self._sweep_cache = (key, read) if key is not None else None
+            if self._sweep_max_age is not None:
+                self._sweep_last_good = read
+        else:
+            self._sweep_cache = None
+        return read
+
     def _question_fields(
         self, previous: CycleResult, started: float, number: int, namespace: str
     ) -> dict[str, Any]:
@@ -300,6 +369,7 @@ class Collector:
                 "namespace": namespace,
                 "duration": duration,
                 **question_fields,
+                "sweep": self._read_sweep(),  # after the Orca read, same thread
             }
             if not pages:
                 # First page failed: the previous snapshot, coverage and last success stay.
diff --git a/src/superclaude/cli/observe/commands.py b/src/superclaude/cli/observe/commands.py
index e1d85c2ef..0a3b8f4b7 100644
--- a/src/superclaude/cli/observe/commands.py
+++ b/src/superclaude/cli/observe/commands.py
@@ -127,6 +127,17 @@ class Options:
     run_id: str | None = None
     snapshot: str | None = None
     questions: bool = False  # R2: list the coordinator questions of the one --run Run
+    sweep_dir: str | None = None  # folder of the sweep JSON files
+    sweep_max_age: float | None = None  # seconds; the view derives "stale" from it
+
+
+def _sweep_kwargs(options: Options) -> dict[str, Any]:
+    """Collector arguments for the sweep file; a replay never searches for ``.dev/sweeps``."""
+    return {
+        "sweep_dir": options.sweep_dir,
+        "sweep_max_age": options.sweep_max_age,
+        "sweep_auto_search": not options.fixture,
+    }
 
 
 @dataclass
@@ -250,6 +261,7 @@ def run_once(options: Options, deps: Deps) -> int:
         run_id=options.run_id,
         questions=_questions_on(options),
         link=_link_on(options),
+        **_sweep_kwargs(options),
     )
     result = collector.run_once()
     session = apply_cycle(Session(), result, clock)
@@ -392,6 +404,7 @@ def run_interactive(options: Options, deps: Deps) -> int:
             run_id=options.run_id,
             questions=_questions_on(options),
             link=_link_on(options),
+            **_sweep_kwargs(options),
         )
         directory = deps.state_directory or state_dir()
         live = not options.fixture
@@ -494,6 +507,21 @@ def _check_run(
     "the question text from the payload is shown on screen in place of the subject and "
     "n and p select a question; the text is not written to the record or snapshot.",
 )
+@click.option(
+    "--sweep-dir",
+    "sweep_dir",
+    type=click.Path(file_okay=False),
+    default=None,
+    help="Read the newest sweep JSON file from this folder (default: .dev/sweeps of the "
+    "nearest parent folder, live only).",
+)
+@click.option(
+    "--sweep-max-age",
+    "sweep_max_age",
+    type=click.FloatRange(min=0, min_open=True),
+    default=None,
+    help="Seconds after which the sweep file counts as stale; no limit when not given.",
+)
 @click.pass_context
 def observe_group(
     ctx: click.Context,
@@ -504,6 +532,8 @@ def observe_group(
     run_id: str | None,
     snapshot: str | None,
     questions: bool,
+    sweep_dir: str | None,
+    sweep_max_age: float | None,
 ) -> None:
     if ctx.invoked_subcommand is not None:
         return
@@ -515,6 +545,8 @@ def observe_group(
         run_id=run_id,
         snapshot=snapshot,
         questions=questions,
+        sweep_dir=sweep_dir,
+        sweep_max_age=sweep_max_age,
     )
     code = execute(options)
     if code:
diff --git a/src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json b/src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json
new file mode 100644
index 000000000..75a63f0fb
--- /dev/null
+++ b/src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json
@@ -0,0 +1,28 @@
+{
+  "schema_version": 1,
+  "observed_at": "2026-11-08T12:00:06Z",
+  "collected": {"start": "2026-11-08T12:00:00Z", "end": "2026-11-08T12:00:05Z"},
+  "scope": {"runs": ["run_fixture"], "root": "/fixture", "worktrees": 1},
+  "report_path": "/fixture/.dev/sweeps/20261108-120000-sweep.md",
+  "rows": [
+    {
+      "row_id": "orca:disp_fixture_0001",
+      "class": "working",
+      "rule": "R3",
+      "evidence": "fixture worker active",
+      "notes": [],
+      "policy": "leave-running",
+      "safe_to_close": {"terminal": false, "worktree": false, "reason": "the worker is still running"},
+      "detail": {
+        "worktree_path": "/fixture/worktrees/issue-1",
+        "branch": "fixture/issue-1-words",
+        "links": {"issue": {"number": 1, "url": "https://example.invalid/issues/1", "basis": "branch name"}},
+        "dimensions": {"lifecycle": "running", "health": "ok", "result": "none"},
+        "summary": "working: fixture worker active"
+      }
+    }
+  ],
+  "asks": [],
+  "summary": {"bound_reached": 0, "total_is_lower_bound": false},
+  "safety_net": {"last_scan_at": "2026-11-08T11:59:00Z", "lapsed": false}
+}
diff --git a/tests/observe/test_adapter.py b/tests/observe/test_adapter.py
index ee6adf88e..70d26a215 100644
--- a/tests/observe/test_adapter.py
+++ b/tests/observe/test_adapter.py
@@ -749,3 +749,23 @@ def test_the_question_diagnostic_is_sanitized_and_bounded(argv_log, fake_clock):
     result = read_questions(source, fake_clock)
     assert result.code == "consumer-fenced"
     assert "\x1b" not in result.diagnostic and len(result.diagnostic.encode()) <= 2048
+
+
+# -- issue 706, Task 11: the sweep file adds no call to the worker tool ---------------------------------
+
+
+def test_allowed_shapes_forbidden_prefixes_and_call_cap_are_the_stored_copy():
+    assert adapter.WORKER_LIST_TEMPLATE == (
+        "orchestration", "worker-list", "--json", "--limit", "100",
+    )  # fmt: skip
+    assert adapter.DISCOVERY_TEMPLATE == ("skills", "list", "--json")
+    assert adapter.QUESTION_TEMPLATE == (
+        "orchestration", "check", "--all", "--types", "question",
+    )  # fmt: skip
+    assert FORBIDDEN_PREFIXES == frozenset(
+        {
+            "check", "--ack", "--wait", "--retry-request", "--peek", "dispatch",
+            "inbox", "run-use", "run-create", "send", "ask", "reply", "reset",
+        }
+    )  # fmt: skip
+    assert adapter.MAX_CALLS_PER_CYCLE == 5
diff --git a/tests/observe/test_collector.py b/tests/observe/test_collector.py
index dfa19e850..dec9123b2 100644
--- a/tests/observe/test_collector.py
+++ b/tests/observe/test_collector.py
@@ -714,3 +714,143 @@ def test_link_off_leaves_the_payload_unread(fake_clock, argv_log):
 def test_link_without_questions_is_off(fake_clock, argv_log):
     collector, _, _ = live([reply()], fake_clock, argv_log, run_id=QRUN, link=True)
     assert collector._link is False
+
+
+# -- the sweep file (issue 706, Task 11) --------------------------------------------------------
+
+SWEEP_NAME = "20261203-120000-sweep.json"
+
+
+def sweep_doc(tag="a"):
+    return json.dumps(
+        {
+            "schema_version": 1,
+            "observed_at": "2026-12-03T12:00:06Z",
+            "collected": {
+                "start": "2026-12-03T12:00:00Z",
+                "end": "2026-12-03T12:00:05Z",
+            },
+            "scope": {"runs": ["run_a"], "root": "/repo"},
+            "report_path": f"/repo/{tag}.md",
+            "rows": [],
+        }
+    )
+
+
+def sweep_collector(folder, fake_clock, argv_log, max_age=None):
+    collector, _, _ = live(
+        [reply()], fake_clock, argv_log, sweep_dir=folder, sweep_max_age=max_age
+    )
+    return collector
+
+
+ORCA_FIELDS = (
+    "state", "code", "snapshot", "coverage", "last_success_mono", "namespace",
+    "question_state",
+)  # fmt: skip
+
+
+def test_cycle_result_gains_only_the_sweep_field_with_a_default():
+    names = {f.name for f in dataclasses.fields(CycleResult)}
+    assert "sweep" in names
+    assert not any(
+        "stale" in n or "last_good" in n or n.endswith("_age") for n in names
+    )
+    assert {f.name: f.default for f in dataclasses.fields(CycleResult)}["sweep"] is None
+
+
+def test_a_failed_sweep_read_leaves_every_orca_field_unchanged(
+    tmp_path, fake_clock, argv_log
+):
+    (tmp_path / SWEEP_NAME).write_text(sweep_doc(), encoding="utf-8")
+    good = sweep_collector(tmp_path, fake_clock, argv_log)
+    bad = sweep_collector(tmp_path / "missing", fake_clock, argv_log)
+    first, second = good.run_once(), bad.run_once()
+    assert first.sweep.state == "OK" and second.sweep.state == "ABSENT"
+    for name in ORCA_FIELDS:
+        assert getattr(first, name) == getattr(second, name), name
+
+
+def test_last_good_is_kept_after_a_failed_read_only_when_a_limit_is_set(
+    tmp_path, fake_clock, argv_log
+):
+    path = tmp_path / SWEEP_NAME
+    path.write_text(sweep_doc(), encoding="utf-8")
+    with_limit = sweep_collector(tmp_path, fake_clock, argv_log, max_age=60.0)
+    no_limit = sweep_collector(tmp_path, fake_clock, argv_log)
+    for collector in (with_limit, no_limit):
+        assert collector.run_once().sweep.state == "OK"
+    path.unlink()
+    for collector in (with_limit, no_limit):
+        assert collector.run_once().sweep.state == "ABSENT"
+    assert with_limit.sweep_last_good is not None
+    assert with_limit.sweep_last_good.state == "OK"
+    assert no_limit.sweep_last_good is None
+
+
+def test_an_unchanged_file_is_not_read_again_and_reuses_the_read(
+    tmp_path, fake_clock, argv_log, monkeypatch
+):
+    (tmp_path / SWEEP_NAME).write_text(sweep_doc(), encoding="utf-8")
+    collector = sweep_collector(tmp_path, fake_clock, argv_log)
+    calls = []
+    real = collector_module.read_sweep
+    monkeypatch.setattr(
+        collector_module, "read_sweep", lambda *a, **k: calls.append(a) or real(*a, **k)
+    )
+    first = collector.run_once()
+    second = collector.run_once()
+    assert len(calls) == 1 and second.sweep is first.sweep
+
+
+def test_changed_failed_deleted_and_newer_files_are_read_again(
+    tmp_path, fake_clock, argv_log, monkeypatch
+):
+    path = tmp_path / SWEEP_NAME
+    path.write_text(sweep_doc("a"), encoding="utf-8")
+    collector = sweep_collector(tmp_path, fake_clock, argv_log)
+    calls = []
+    real = collector_module.read_sweep
+    monkeypatch.setattr(
+        collector_module, "read_sweep", lambda *a, **k: calls.append(a) or real(*a, **k)
+    )
+    collector.run_once()
+    path.write_text(sweep_doc("bb"), encoding="utf-8")  # different size
+    assert collector.run_once().sweep.report_path == "/repo/bb.md"
+    assert len(calls) == 2
+    path.write_text("not json at all", encoding="utf-8")  # a failed read
+    assert collector.run_once().sweep.state == "UNAVAILABLE"
+    assert collector.run_once().sweep.state == "UNAVAILABLE"
+    assert len(calls) == 4  # the failed read is never reused
+    path.write_text(sweep_doc("a"), encoding="utf-8")
+    assert collector.run_once().sweep.state == "OK"
+    path.unlink()  # a deleted file
+    assert collector.run_once().sweep.state == "ABSENT"
+    newer = tmp_path / "20261203-130000-sweep.json"
+    newer.write_text(sweep_doc("n"), encoding="utf-8")  # a different newest file
+    assert collector.run_once().sweep.report_path == "/repo/n.md"
+    n = len(calls)
+    assert collector.run_once().sweep.state == "OK" and len(calls) == n
+
+
+def test_a_fixture_collector_reads_its_own_sweep_folder_and_never_searches(
+    fake_clock, monkeypatch, tmp_path
+):
+    seen = []
+    real = collector_module.find_sweep_dir
+    monkeypatch.setattr(
+        collector_module,
+        "find_sweep_dir",
+        lambda d, auto, *a: seen.append((d, auto)) or real(d, auto, *a),
+    )
+    # a real .dev/sweeps above the working folder must stay unopened
+    (tmp_path / ".dev" / "sweeps").mkdir(parents=True)
+    monkeypatch.chdir(tmp_path)
+    collector = Collector(
+        FixtureSource("base"), fake_clock, sweep_dir=tmp_path, sweep_auto_search=True
+    )
+    result = collector.run_once()
+    assert result.sweep.state == "OK" and result.sweep.file_name.endswith("-sweep.json")
+    assert all(
+        d == FixtureSource("base").sweep_dir and auto is False for d, auto in seen
+    )
diff --git a/tests/observe/test_commands.py b/tests/observe/test_commands.py
index 14a99dd45..2b5d2ddb7 100644
--- a/tests/observe/test_commands.py
+++ b/tests/observe/test_commands.py
@@ -886,3 +886,61 @@ def test_the_link_switch_is_off_without_questions_or_with_the_guard_closed(
     once(Options(once=True, run_id=QRUN, questions=True), deps)
     assert [c.link_kwarg for c in built] == [False, False]
     assert {r.question.link for r in built[1].latest().questions.records} == {""}
+
+
+# -- issue 706, Task 11: --sweep-dir and --sweep-max-age -----------------------------------------------
+
+
+def test_sweep_options_are_optional_and_parse(monkeypatch):
+    seen = []
+    monkeypatch.setattr(
+        commands, "execute", lambda options, deps=None: seen.append(options) or 0
+    )
+    assert CliRunner().invoke(observe_group, ["--once"]).exit_code == 0
+    args = ["--once", "--sweep-dir", "/x/y", "--sweep-max-age", "90"]
+    assert CliRunner().invoke(observe_group, args).exit_code == 0
+    assert (seen[0].sweep_dir, seen[0].sweep_max_age) == (None, None)
+    assert (seen[1].sweep_dir, seen[1].sweep_max_age) == ("/x/y", 90.0)
+    assert CliRunner().invoke(observe_group, ["--sweep-max-age", "0"]).exit_code == 2
+
+
+def test_with_neither_option_and_no_sweeps_folder_the_state_is_not_configured(
+    fake_clock, argv_log, tmp_path, monkeypatch
+):
+    monkeypatch.chdir(tmp_path)  # no ancestor .dev/sweeps under the temp root
+    seen = []
+    real = Collector.run_once
+    monkeypatch.setattr(
+        Collector, "run_once", lambda self: seen.append(real(self)) or seen[-1]
+    )
+    deps = deps_for(
+        fake_clock,
+        runner=FakeRunner(argv_log, [(1, "")]),
+        discover=FakeDiscover(argv_log, "/opt/fake/tool"),
+    )
+    execute(Options(once=True), deps)
+    assert seen[0].sweep.state == "NOT_CONFIGURED"
+
+
+def test_fixture_replay_reads_its_own_sweep_files_and_never_the_real_folder(
+    fake_clock, monkeypatch
+):
+    import os
+
+    root = Path(__file__).resolve().parents[2]
+    monkeypatch.chdir(root)  # inside this checkout
+    opened = []
+    real_scandir = os.scandir
+    monkeypatch.setattr(
+        os, "scandir", lambda p=".": opened.append(str(p)) or real_scandir(p)
+    )
+    seen = []
+    real = Collector.run_once
+    monkeypatch.setattr(
+        Collector, "run_once", lambda self: seen.append(real(self)) or seen[-1]
+    )
+    code, _ = once(Options(once=True, fixture="base"), deps_for(fake_clock))
+    assert code == 0 and seen[0].sweep.state == "OK"
+    assert seen[0].sweep.file_name.endswith("-sweep.json")
+    assert all(Path(p) != root / ".dev" / "sweeps" for p in opened)
+    assert any(Path(p) == FixtureSource("base").sweep_dir for p in opened)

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
