feea54470d95983e32206b651efff8864ea7ac13
Review one task for spec compliance.

Task brief: ## Task 6: Size worker detail reads by worker count and read them in a small parallel pool

Depends on: Task 5

In `src/superclaude/cli/sweep/probes.py`, replace the fixed 50-show default of `Budget` and its split in `Budget.share_shows` / `_show_demand` with a demand based on the deduplicated workers collected in Task 5, still bounded by the Budget time limit. Read `worker-show` details for `_run_rows` in a small thread pool (a requested option, not a verified speed-up), with the Budget accounting synchronized and results merged in worker-list order. Revise `test_60_rows_give_50_worker_show_and_bound_reached_10` and `test_two_runs_of_40_rows_get_25_shows_each` in `tests/sweep/test_probes_allowlist.py`.

Acceptance criteria:
- A 101-worker and a 250-worker fixture get one detail read per worker with unique dispatch id (duplicate rows that disagree keep today's no-show handling) when time allows; shows left unread at the time limit are reported as unscanned with the existing reason text.
- Sequential and parallel reads produce identical `OrcaObservation` rows for the same fixture, in the same order.
- The Budget call and show counts are exact under concurrent reads (test with a fake runner and a barrier).
- `uv run pytest tests/sweep/test_probes_allowlist.py` passes.

AC ids (source order):
T6.AC1: A 101-worker and a 250-worker fixture get one detail read per worker with unique dispatch id (duplicate rows that disagree keep today's no-show handling) when time allows; shows left unread at the time limit are reported as unscanned with the existing reason text.
T6.AC2: Sequential and parallel reads produce identical `OrcaObservation` rows for the same fixture, in the same order.
T6.AC3: The Budget call and show counts are exact under concurrent reads (test with a fake runner and a barrier).
T6.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py` passes.
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: feea54470d95983e32206b651efff8864ea7ac13
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index acedca672..0579c1924 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -2,8 +2,9 @@
 
 It holds the two seams (``_git`` and ``_orca``), the argv allowlists, the time budget,
 the readers for disk and git state, and ``collect``, which gathers one ``SweepInput``
-(DESIGN sections 2.1, 7.1 and 7.3). Nothing here writes a file, takes a lock or uses the
-network: every ``open`` is a read, every subprocess is one allowlisted ``git status`` or
+(DESIGN sections 2.1, 7.1 and 7.3). Nothing here writes a file, takes a file lock or uses the
+network (the only lock is the in-process one that keeps the call count exact when the
+``worker-show`` reads run in threads): every ``open`` is a read, every subprocess is one allowlisted ``git status`` or
 one allowlisted ``orca-ide`` read verb.
 """
 
@@ -13,8 +14,10 @@ import json
 import os
 import re
 import subprocess
+import threading
 import time
 from collections.abc import Callable
+from concurrent.futures import ThreadPoolExecutor
 from dataclasses import dataclass, replace
 from datetime import datetime, timezone
 from pathlib import Path
@@ -102,6 +105,9 @@ LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)
 WORKER_LIST_PAGE = 100  # page size from the 1.0a capture; also the largest ``--limit``
 WORKER_LIST_MAX_PAGES = 50  # same page cap as the Run-list builder (ledger.py)
+# Threads that read the ``worker-show`` replies (issue 766 measured 4.6 times faster at five
+# threads with identical answers; a measurement, not a guarantee). 1 reads them one by one.
+SHOW_THREADS = 5
 # A worker-list cursor is opaque: printable ASCII, not empty, not starting with ``-``, at most
 # 2048 bytes (the bound of ``cli/observe/adapter.py``). Stricter than that adapter (no
 # non-ASCII): a cursor outside the form is refused and reported as an unread page.
@@ -151,12 +157,16 @@ class Budget:
 
     def __init__(
         self,
-        shows: int = 50,
+        shows: int | None = None,
         total_s: float = 90.0,
         per_call_s: float = 10.0,
         clock: Callable[[], float] = time.monotonic,
     ) -> None:
-        self.shows = shows
+        # ``shows`` None (the default, issue 766) sizes the show allowance from the workers
+        # the Runs hold (``share_shows``), so only the time budget bounds the shows; an int
+        # is a hard cap that is split across the Runs as before.
+        self._sized = shows is None
+        self.shows = 0 if shows is None else shows
         self.total_s = total_s
         self.per_call_s = per_call_s
         self._clock = clock
@@ -166,16 +176,21 @@ class Budget:
         self._cut = False
         # Orca calls started so far; the first call's failure means unavailable.
         self.orca_calls = 0
+        # Parallel shows start their calls from several threads (``begin_call``).
+        self._lock = threading.Lock()
 
     def share_shows(
         self, runs: tuple[str, ...], wanted: dict[str, int] | None = None
     ) -> None:
-        """Split the show cap evenly across ``runs``; the remainder goes to the first.
+        """Split the show allowance across ``runs``; the remainder goes to the first.
 
         ``wanted`` (shows each Run needs, known once every ``worker-list`` is read) lets
         a Run that needs less than its share hand the rest to the Runs that still need
-        shows, so ``worker-show`` is ``min(D, shows)`` (DESIGN 7.1 counts table).
+        shows, so ``worker-show`` is ``min(D, shows)`` (DESIGN 7.1 counts table). A sized
+        budget (no explicit cap) allows exactly what the Runs want.
         """
+        if self._sized and wanted is not None:
+            self.shows = sum(wanted.get(run, 0) for run in runs)
         self._shares = {}
         if not runs:
             return
@@ -195,6 +210,10 @@ class Budget:
 
     def take_show(self, run: str) -> bool:
         """True and count one show for ``run``; False once its share is spent."""
+        if self._sized and not self._shares:
+            return (
+                True  # no allowance was sized yet: only the time budget bounds a show
+            )
         used = sum(self._taken.values())
         if used >= self.shows:
             return False
@@ -215,6 +234,23 @@ class Budget:
         self._cut = remaining < self.per_call_s
         return min(self.per_call_s, remaining)
 
+    def begin_call(self) -> tuple[float, bool, bool] | None:
+        """Start one Orca call under the lock: ``(timeout, cut, first)``, or None when spent.
+
+        ``cut`` says this call's timeout was cut below ``per_call_s``; ``first`` says it is the
+        very first Orca call. The call count and the cut flag change together, so calls
+        started from several threads never see each other's values.
+        """
+        with self._lock:
+            remaining = self._remaining()
+            if remaining < 1.0:
+                return None
+            cut = remaining < self.per_call_s
+            self._cut = cut
+            first = self.orca_calls == 0
+            self.orca_calls += 1
+            return min(self.per_call_s, remaining), cut, first
+
     def _remaining(self) -> float:
         return self.total_s - (self._clock() - self._start)
 
@@ -393,11 +429,10 @@ _LIST_KEY = {
 
 def _call(budget: Budget, *args: str) -> OrcaResult:
     """One budgeted Orca call. A budget-cut timeout is ``call_failed``, never unavailable."""
-    timeout = budget.call_timeout()
-    if timeout is None:
+    call = budget.begin_call()
+    if call is None:
         return OrcaResult("call_failed", None, budget.budget_reason())
-    first = budget.orca_calls == 0
-    budget.orca_calls += 1
+    timeout, cut, first = call
     result = _orca(*args, timeout=timeout)
     list_key = _LIST_KEY.get(tuple(args[:2]))
     if (
@@ -410,7 +445,7 @@ def _call(budget: Budget, *args: str) -> OrcaResult:
     if (
         result.kind == "unavailable"
         and (result.reason or "").startswith("timeout")
-        and budget.cut()
+        and cut
     ):
         return OrcaResult("call_failed", None, budget.budget_reason())
     if first and result.kind == "call_failed":
@@ -1298,10 +1333,9 @@ def _orca_reads(
             skip(task_name)
         fetched.append((run, workers, ready_tasks, tasks_by_id))
     budget.share_shows(runs, {run: _show_demand(w) for run, w, _, _ in fetched})
+    shows = _read_shows(fetched, budget, state)
     for run, workers, ready_tasks, tasks_by_id in fetched:
-        rows.extend(
-            _run_rows(run, workers, ready_tasks, tasks_by_id, budget, state, sources)
-        )
+        rows.extend(_run_rows(run, workers, ready_tasks, tasks_by_id, shows, sources))
     return rows
 
 
@@ -1320,14 +1354,13 @@ def _run_rows(
     workers: list[dict],
     ready_tasks: list[dict],
     tasks_by_id: dict[str, dict],
-    budget: Budget,
-    state: _OrcaState,
+    shows: dict[tuple[str, str], ShowRead],
     sources: list[SourceCoverage],
 ) -> list[OrcaObservation]:
     raws: dict[str, list[dict]] = {}
     for row in workers:
         raws.setdefault(str(row.get("dispatchId")), []).append(row)
-    shows: dict[str, object | None] = {}
+    shown: set[str] = set()
     rows: list[OrcaObservation] = []
     for index, row in enumerate(workers):
         dispatch = row.get("dispatchId")
@@ -1355,10 +1388,10 @@ def _run_rows(
             )
             rows.append(_with_task(obs, row, tasks_by_id))
             continue
-        show = shows.get(dispatch)
-        if dispatch not in shows:
-            show = _show(dispatch, run, budget, state, sources)
-            shows[dispatch] = show
+        show, source_row = shows[(run, dispatch)]
+        if dispatch not in shown:  # a repeated, agreeing row adds no second source row
+            shown.add(dispatch)
+            sources.append(source_row)
         rows.append(_with_task(parse_worker_show(run, row, show), row, tasks_by_id))
     known = {r.get("taskId") for r in workers}
     for task in ready_tasks:
@@ -1375,32 +1408,83 @@ def _run_rows(
     return rows
 
 
-def _show(
-    dispatch: str,
-    run: str,
-    budget: Budget,
-    state: _OrcaState,
-    sources: list[SourceCoverage],
-) -> object | None:
+ShowRead = tuple[object | None, SourceCoverage]
+
+
+def _show_call(dispatch: str, budget: Budget, state: _OrcaState) -> ShowRead:
+    """One ``worker-show`` call: the reply (or None) and its source row; safe to run in a thread."""
     name = f"orca worker-show {dispatch}"
-    if not state.available:
-        sources.append(SourceCoverage(name, "unscanned", None, "orca unavailable"))
-        return None
-    if not budget.take_show(run):
-        sources.append(
-            SourceCoverage(name, "unscanned", None, budget.show_cap_reason())
-        )
-        return None
+    if not state.available:  # an outage seen by an earlier show stops the later ones
+        return None, SourceCoverage(name, "unscanned", None, "orca unavailable")
     result = _call(
         budget, "orchestration", "worker-show", "--dispatch", dispatch, "--json"
     )
     if result.kind == "ok":
-        sources.append(SourceCoverage(name, "read", None, None))
-        return result.data
-    sources.append(SourceCoverage(name, "unscanned", None, _unscanned(result.reason)))
+        return result.data, SourceCoverage(name, "read", None, None)
     if result.kind == "unavailable":
         state.available = False
-    return None
+    return None, SourceCoverage(name, "unscanned", None, _unscanned(result.reason))
+
+
+def _show_jobs(run: str, workers: list[dict]) -> list[str]:
+    """The Dispatch ids of ``run`` that get a show, in worker order, each once.
+
+    A valid id whose duplicate rows all agree; the same rule ``_show_demand`` counts.
+    """
+    raws: dict[str, list[dict]] = {}
+    for row in workers:
+        raws.setdefault(str(row.get("dispatchId")), []).append(row)
+    jobs: dict[str, None] = {}
+    for row in workers:
+        dispatch = row.get("dispatchId")
+        if (
+            isinstance(dispatch, str)
+            and re.fullmatch(DISPATCH_ID_RE, dispatch)
+            and all(r == raws[dispatch][0] for r in raws[dispatch])
+        ):
+            jobs[dispatch] = None
+    return list(jobs)
+
+
+def _read_shows(
+    fetched: list[tuple[str, list[dict], list[dict], dict[str, dict]]],
+    budget: Budget,
+    state: _OrcaState,
+) -> dict[tuple[str, str], ShowRead]:
+    """Every ``worker-show`` of every Run, read by ``SHOW_THREADS`` threads.
+
+    The show allowance is decided here, in worker order, before any call starts, so the
+    allowance and the rows are the same whatever the thread count. The calls then run in
+    parallel (``SHOW_THREADS`` of 1 runs them one by one) and each result keeps its own
+    slot, so the rows come back in worker order. An outage seen by one show stops the
+    shows that have not started; a call already running finishes.
+    """
+    done: dict[tuple[str, str], ShowRead] = {}
+    todo: list[tuple[str, str]] = []
+    for run, workers, _, _ in fetched:
+        for dispatch in _show_jobs(run, workers):
+            name = f"orca worker-show {dispatch}"
+            if not state.available:
+                done[(run, dispatch)] = (
+                    None,
+                    SourceCoverage(name, "unscanned", None, "orca unavailable"),
+                )
+            elif not budget.take_show(run):
+                done[(run, dispatch)] = (
+                    None,
+                    SourceCoverage(name, "unscanned", None, budget.show_cap_reason()),
+                )
+            else:
+                todo.append((run, dispatch))
+    if SHOW_THREADS > 1 and len(todo) > 1:
+        with ThreadPoolExecutor(max_workers=SHOW_THREADS) as pool:
+            results = list(
+                pool.map(lambda key: _show_call(key[1], budget, state), todo)
+            )
+    else:
+        results = [_show_call(key[1], budget, state) for key in todo]
+    done.update(zip(todo, results))
+    return done
 
 
 def _with_task(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index fc0578070..57c893ce4 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -1099,7 +1099,7 @@ def test_with_20_s_left_the_per_call_timeout_is_at_most_20_s(clock):
 
 
 def test_budget_reason_texts(clock):
-    budget = probes.Budget(clock=clock)
+    budget = probes.Budget(shows=50, clock=clock)
     assert budget.budget_reason() == "unscanned: time budget reached (90 s)"
     assert budget.show_cap_reason() == "show cap reached (50)"
 
@@ -1112,26 +1112,72 @@ def _drain(budget: probes.Budget, run: str) -> int:
 
 
 def test_share_shows_splits_evenly_and_the_remainder_goes_to_the_first_run(clock):
-    budget = probes.Budget(clock=clock)
+    budget = probes.Budget(shows=50, clock=clock)  # an explicit cap, as before
     budget.share_shows(("a", "b", "c"))
 
     assert [_drain(budget, r) for r in ("a", "b", "c")] == [18, 16, 16]
 
 
 def test_share_shows_hands_unneeded_shows_to_the_runs_that_need_more(clock):
-    budget = probes.Budget(clock=clock)
+    budget = probes.Budget(shows=50, clock=clock)
     budget.share_shows(("a", "b"), {"a": 10, "b": 60})
 
     assert [_drain(budget, r) for r in ("a", "b")] == [10, 40]
 
 
 def test_take_show_stops_at_the_cap_without_a_share(clock):
-    budget = probes.Budget(clock=clock)
+    budget = probes.Budget(shows=50, clock=clock)
 
     assert _drain(budget, "a") == 50
     assert budget.take_show("b") is False
 
 
+def test_a_sized_budget_allows_one_show_per_wanted_worker(clock):
+    # Issue 766: with no explicit cap the allowance is the workers the Runs hold.
+    budget = probes.Budget(clock=clock)
+    budget.share_shows(("a", "b"), {"a": 101, "b": 250})
+
+    assert budget.shows == 351
+    assert [_drain(budget, r) for r in ("a", "b")] == [101, 250]
+    assert budget.take_show("a") is False
+
+
+def test_a_sized_budget_before_sizing_allows_every_show(clock):
+    budget = probes.Budget(clock=clock)
+
+    assert all(budget.take_show("a") for _ in range(500))
+
+
+def test_begin_call_counts_calls_and_cut_together_across_threads(clock):
+    # Issue 766: shows are read by several threads; the call count must not lose updates.
+    import threading
+
+    budget = probes.Budget(clock=clock)
+    results: list = []
+
+    def start() -> None:
+        for _ in range(200):
+            results.append(budget.begin_call())
+
+    threads = [threading.Thread(target=start) for _ in range(5)]
+    for t in threads:
+        t.start()
+    for t in threads:
+        t.join()
+
+    assert budget.orca_calls == 1000
+    assert sum(1 for r in results if r is not None and r[2]) == 1  # one first call
+    assert all(r == (10.0, False, r[2]) for r in results)
+
+
+def test_begin_call_is_none_once_the_budget_is_spent(clock):
+    budget = probes.Budget(clock=clock)
+    clock.advance(89.5)
+
+    assert budget.begin_call() is None
+    assert budget.orca_calls == 0
+
+
 def test_budget_cut_timeout_is_call_failed_never_unavailable(patch_orca, clock):
     budget = probes.Budget(clock=clock)
     clock.advance(85)  # 5 s left, so the call's timeout is cut below 10 s
@@ -1175,15 +1221,33 @@ def test_with_20_s_left_every_orca_timeout_is_at_most_20_s(
     assert timeouts[1] == 20.0
 
 
-def test_60_rows_give_50_worker_show_and_bound_reached_10(
+def test_60_rows_give_60_worker_shows_and_bound_reached_0(
     sweep_root, patch_orca, patch_git, clock
 ):
+    # Issue 766: the show allowance is sized from the workers, not fixed at 50.
     ids = [did(i) for i in range(60)]
     _stock_run(patch_orca, RUN1, _rows(ids))
     _stock_ps(patch_orca)
 
     inp = _collect(sweep_root, clock)
 
+    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
+    assert len(shows) == 60
+    assert len(inp.orca_rows) == 60
+    assert not [s for s in inp.sources if s.unscanned and "show cap" in s.unscanned]
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+    assert result.summary["bound_reached"] == 0
+
+
+def test_an_explicit_show_cap_of_50_still_cuts_60_rows_to_50_shows(
+    sweep_root, patch_orca, patch_git, clock
+):
+    ids = [did(i) for i in range(60)]
+    _stock_run(patch_orca, RUN1, _rows(ids))
+    _stock_ps(patch_orca)
+
+    inp = _collect(sweep_root, clock, shows=50)
+
     shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
     assert len(shows) == 50
     assert len(inp.orca_rows) == 60  # a row the cap cut keeps its identity
@@ -1208,7 +1272,7 @@ def test_50_rows_give_50_worker_show_and_bound_reached_0(
     assert result.summary["bound_reached"] == 0
 
 
-def test_two_runs_of_40_rows_get_25_shows_each(
+def test_two_runs_of_40_rows_get_40_shows_each(
     sweep_root, patch_orca, patch_git, clock
 ):
     first = [did(i) for i in range(40)]
@@ -1219,6 +1283,24 @@ def test_two_runs_of_40_rows_get_25_shows_each(
 
     inp = _collect(sweep_root, clock, (RUN1, RUN2))
 
+    shown = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
+    assert len([d for d in shown if d in first]) == 40
+    assert len([d for d in shown if d in second]) == 40
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1, RUN2)))
+    assert result.summary["bound_reached"] == 0
+
+
+def test_two_runs_of_40_rows_get_25_shows_each_under_an_explicit_cap(
+    sweep_root, patch_orca, patch_git, clock
+):
+    first = [did(i) for i in range(40)]
+    second = [did(0x100 + i) for i in range(40)]
+    _stock_run(patch_orca, RUN1, _rows(first))
+    _stock_run(patch_orca, RUN2, _rows(second))
+    _stock_ps(patch_orca)
+
+    inp = _collect(sweep_root, clock, (RUN1, RUN2), shows=50)
+
     shown = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
     assert len([d for d in shown if d in first]) == 25
     assert len([d for d in shown if d in second]) == 25
@@ -1226,6 +1308,142 @@ def test_two_runs_of_40_rows_get_25_shows_each(
     assert result.summary["bound_reached"] == 30
 
 
+@pytest.mark.parametrize("count", [101, 250])
+def test_large_runs_get_one_worker_show_per_worker(
+    sweep_root, patch_orca, patch_git, clock, count
+):
+    # Issue 766: with the pages followed, every worker of a 101 or 250 worker Run is shown.
+    ids = [did(i) for i in range(count)]
+    _stock_paged(patch_orca, RUN1, ids)
+    _stock_ps(patch_orca)
+
+    inp = _collect(sweep_root, clock)
+
+    shown = sorted(
+        c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"
+    )
+    assert shown == sorted(ids)  # one show each, none twice
+    assert len(inp.orca_rows) == count
+    assert not [
+        s for s in inp.sources if s.name.startswith("orca worker-show") and s.unscanned
+    ]
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+    assert result.summary["bound_reached"] == 0
+
+
+def test_sequential_and_parallel_shows_give_equal_rows(
+    sweep_root, patch_orca, patch_git, clock, monkeypatch
+):
+    ids = [did(i) for i in range(101)]
+    _stock_paged(patch_orca, RUN1, ids)
+    _stock_ps(patch_orca)
+    for i, dispatch in enumerate(ids):
+        if i % 7 == 0:  # a failed show keeps its source row and its identity
+            patch_orca.respond(
+                ws(dispatch), kind="call_failed", reason="orca call failed (exit 1)"
+            )
+        elif i % 5 == 0:
+            patch_orca.respond(
+                ws(dispatch), _show_result(dispatch, RUN1, status="failed")
+            )
+
+    results = {}
+    for threads in (1, 5):
+        monkeypatch.setattr(probes, "SHOW_THREADS", threads)
+        patch_orca.calls.clear()
+        results[threads] = _collect(sweep_root, clock)
+
+    one, many = results[1], results[5]
+    assert one.orca_rows == many.orca_rows
+    assert one.sources == many.sources  # same rows in the same order
+    assert len(one.orca_rows) == 101
+    assert any(s.unscanned == "orca call failed (exit 1)" for s in many.sources)
+
+
+def test_worker_shows_run_in_parallel_and_the_budget_counts_stay_exact(
+    sweep_root, patch_orca, patch_git, clock, monkeypatch
+):
+    import threading
+
+    ids = [did(i) for i in range(20)]
+    _stock_paged(patch_orca, RUN1, ids)
+    _stock_ps(patch_orca)
+    barrier = threading.Barrier(5, timeout=10)
+    real = patch_orca
+
+    def waiting(*args, timeout):
+        if args[1] == "worker-show":
+            barrier.wait()  # five shows must be in flight at once, or this breaks
+        return real(*args, timeout=timeout)
+
+    monkeypatch.setattr(probes, "_orca", waiting)
+    monkeypatch.setattr(probes, "SHOW_THREADS", 5)
+    budget = probes.Budget(clock=clock)
+
+    inp = probes.collect(_ctx(sweep_root.root), (RUN1,), sweep_root.root, budget)
+
+    shows = [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-show"]
+    assert len(shows) == 20 and len({a[3] for a in shows}) == 20
+    assert budget.orca_calls == len(patch_orca.calls)  # no lost update under threads
+    assert len(inp.orca_rows) == 20
+    assert not [
+        s for s in inp.sources if s.name.startswith("orca worker-show") and s.unscanned
+    ]
+
+
+def test_shows_the_time_budget_cuts_are_reported_unscanned_with_the_existing_reason(
+    sweep_root, patch_orca, patch_git, clock, monkeypatch
+):
+    ids = [did(i) for i in range(30)]
+    _stock_paged(patch_orca, RUN1, ids)
+    _stock_ps(patch_orca)
+    # Three list calls take 1 s each; then every show takes 40 s of the 90 s: 2 shows fit.
+    _spend(
+        monkeypatch,
+        patch_orca,
+        clock,
+        lambda timeout, args: 40.0 if args[1] == "worker-show" else 1.0,
+    )
+    monkeypatch.setattr(probes, "SHOW_THREADS", 1)  # the fake clock is not thread safe
+
+    inp = _collect(sweep_root, clock)
+
+    read = [
+        s
+        for s in inp.sources
+        if s.name.startswith("orca worker-show") and not s.unscanned
+    ]
+    cut = [
+        s
+        for s in inp.sources
+        if s.name.startswith("orca worker-show")
+        and s.unscanned == "time budget reached (90 s)"
+    ]
+    assert len(read) + len(cut) == 30 and len(read) >= 1 and len(cut) >= 1
+    assert len(inp.orca_rows) == 30  # a row the time budget cut keeps its identity
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+    assert result.summary["bound_reached"] == len(cut)
+
+
+def test_an_outage_seen_by_a_show_stops_the_shows_that_have_not_started(
+    sweep_root, patch_orca, patch_git, clock, monkeypatch
+):
+    ids = [did(i) for i in range(10)]
+    _stock_paged(patch_orca, RUN1, ids)
+    _stock_ps(patch_orca)
+    patch_orca.respond(ws(ids[2]), kind="unavailable", reason="runtime_unavailable")
+    monkeypatch.setattr(probes, "SHOW_THREADS", 1)
+
+    inp = _collect(sweep_root, clock)
+
+    by_name = {s.name: s for s in inp.sources}
+    assert by_name[f"orca worker-show {ids[1]}"].unscanned is None
+    assert by_name[f"orca worker-show {ids[2]}"].unscanned == "runtime_unavailable"
+    for later in ids[3:]:
+        assert by_name[f"orca worker-show {later}"].unscanned == "orca unavailable"
+    assert inp.orca_available is False
+
+
 def test_full_timeout_fakes_finish_under_120_s_and_still_render(
     sweep_root, patch_orca, patch_git, clock, monkeypatch
 ):


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: `Budget` is built without arguments by `run` in src/superclaude/cli/sweep/commands.py:266, so it now takes the sized (no explicit cap) default; `read_worktree` in src/superclaude/cli/sweep/probes.py still uses `call_timeout()` and `cut()` for its git calls, after the Orca reads, unchanged. `_show` was replaced by `_show_call` and `_run_rows` is called only by `_orca_reads`; no test calls either directly. `classify_all` (src/superclaude/cli/sweep/classify.py:876) counts source rows whose unscanned text holds `show cap reached` or `time budget reached` into `bound_reached`; those texts are unchanged. Worker-list paging came in task T5 (already reviewed); this task's diff starts after it.
Plan note: the plan says "a small thread pool (a requested option, not a verified speed-up)"; the issue text measured 5 threads at 4.6 times faster, copied into the SHOW_THREADS comment as a measurement, not a guarantee.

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
