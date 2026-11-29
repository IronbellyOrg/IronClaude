c0a0dec9fe37f083bf6ccb52a69a1f88f6c44815
Review one task for spec compliance.

Task brief: ## Task 5: Follow worker-list pages under a bounded, validated rule

Depends on: Task 3

Per `./artifacts/decision-cursor-paging.md`, change `_orca_reads` in `src/superclaude/cli/sweep/probes.py` (the `worker-list` call, `WORKER_LIST_PAGE`, `_OrcaState.truncated`). If a new form is approved, add it to `ALLOWED_ORCA` and `check_orca_args` with strict value validation (cursor shape and length, limit range); follow pages until `hasMore` is false, with a page limit, refusal of a missing or repeated cursor, duplicate worker ids merged, and the 90-second Budget still enforced. If paging is not approved, keep one page and make any worker beyond it an explicit coverage gap in the source rows. Update `tests/sweep/test_probes_allowlist.py` (`test_collect_worker_list_source_rows_and_truncated` and the exact-template pinning tests) deliberately.

Acceptance criteria:
- Fixtures with 101 and 250 workers, and with several Runs, collect all workers when paging is approved, or report the exact unread count when it is not.
- Malformed, repeated and missing cursors, duplicate worker ids, a timeout mid-paging and an exhausted Budget each end in a reported partial coverage row, never a silent drop.
- `check_orca_args` refuses any cursor or limit value outside the validated form and every form not approved; the other templates are unchanged.
- `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py tests/sweep/test_git_config_hole.py` passes.

AC ids (source order):
T5.AC1: Fixtures with 101 and 250 workers, and with several Runs, collect all workers when paging is approved, or report the exact unread count when it is not.
T5.AC2: Malformed, repeated and missing cursors, duplicate worker ids, a timeout mid-paging and an exhausted Budget each end in a reported partial coverage row, never a silent drop.
T5.AC3: `check_orca_args` refuses any cursor or limit value outside the validated form and every form not approved; the other templates are unchanged.
T5.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py tests/sweep/test_readonly.py tests/sweep/test_git_config_hole.py` passes.
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: c0a0dec9fe37f083bf6ccb52a69a1f88f6c44815
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 82640911d..acedca672 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -49,6 +49,20 @@ DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"
 ALLOWED_ORCA: tuple[tuple[str, ...], ...] = (
     ("orchestration", "run-current"),
     ("orchestration", "worker-list", "--run", "<run>", "--json"),
+    # Paging (owner ruling 2026-11-28, issue 766): the same read-only call with a validated
+    # page size and, for pages after the first, a validated opaque cursor.
+    ("orchestration", "worker-list", "--run", "<run>", "--json", "--limit", "<limit>"),
+    (
+        "orchestration",
+        "worker-list",
+        "--run",
+        "<run>",
+        "--json",
+        "--limit",
+        "<limit>",
+        "--cursor",
+        "<cursor>",
+    ),
     ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json"),
     ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
     ("orchestration", "task-list", "--run", "<run>", "--json"),
@@ -57,7 +71,7 @@ ALLOWED_ORCA: tuple[tuple[str, ...], ...] = (
     ("worktree", "current", "--json"),  # pinned, not called in Phase 1
     ("worktree", "ps", "--agent-wait"),  # allowed by R5 (owner 2026-11-08), not called
     ("worktree", "ps", "--agent-wait", "--json"),  # allowed by R5, not called
-)  # 10 templates, 7 verbs (NFR-014)
+)  # 12 templates, 7 verbs (NFR-014; two worker-list paging forms added for issue 766)
 
 FORBIDDEN_TOKENS = frozenset({"--include-remote"})  # rejected in any position
 
@@ -86,9 +100,20 @@ OUTPUT_LIMIT = 8 * 1024 * 1024  # proposed (DESIGN 17 open item 19)
 CONTRACT_LIMIT = LEDGER_LIMIT = 1024 * 1024  # proposed (DESIGN 17 open item 19)
 LEDGER_SPLIT = 512 * 1024  # proposed (DESIGN 17 open item 19)
 TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)
-WORKER_LIST_PAGE = 100  # a full page sets truncated (page size from the 1.0a capture)
-
-_PLACEHOLDERS = {"<run>": RUN_ID_RE, "<dispatch>": DISPATCH_ID_RE}
+WORKER_LIST_PAGE = 100  # page size from the 1.0a capture; also the largest ``--limit``
+WORKER_LIST_MAX_PAGES = 50  # same page cap as the Run-list builder (ledger.py)
+# A worker-list cursor is opaque: printable ASCII, not empty, not starting with ``-``, at most
+# 2048 bytes (the bound of ``cli/observe/adapter.py``). Stricter than that adapter (no
+# non-ASCII): a cursor outside the form is refused and reported as an unread page.
+CURSOR_RE = r"[!-,.-~][ -~]{0,2047}"
+LIMIT_RE = r"[1-9][0-9]?|100"
+
+_PLACEHOLDERS = {
+    "<run>": RUN_ID_RE,
+    "<dispatch>": DISPATCH_ID_RE,
+    "<limit>": LIMIT_RE,
+    "<cursor>": CURSOR_RE,
+}
 _MIB = 1024 * 1024
 _NO_BINDING = "No Run is bound to this terminal."  # captured no-binding sentence
 # The two accepted time forms (DESIGN 7.2): SQLite, or ISO 8601 with seconds.
@@ -1117,6 +1142,96 @@ class _OrcaState:
     truncated: bool = False
 
 
+def _worker_page(data: object) -> tuple[list[dict], int]:
+    """The object rows of one ``worker-list`` page and how many entries it held in all."""
+    raw = _get(data, "workers")
+    if not isinstance(raw, list):
+        return [], 0
+    return [w for w in raw if isinstance(w, dict)], len(raw)
+
+
+def _all_worker_pages(
+    run: str,
+    first: object,
+    budget: Budget,
+    state: _OrcaState,
+    sources: list[SourceCoverage],
+) -> list[dict]:
+    """Every worker row of a Run: the first page plus each page its cursor leads to.
+
+    Pages are followed only while ``page.hasMore`` is true, at most ``WORKER_LIST_MAX_PAGES``
+    in all, each through the budgeted, allowlisted call. Anything that leaves a worker
+    unread (a missing, repeated or refused cursor, a failed or budget-cut call, a page cap,
+    an entry that is not an object, or a ``page.total`` above the rows read) adds one
+    unscanned source row and sets ``state.truncated``; no worker is dropped silently.
+    """
+    workers, entries = _worker_page(first)
+    entries_read = entries
+    page = _get(first, "page")
+    limit = _get(page, "limit")
+    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
+        limit = WORKER_LIST_PAGE
+    seen: set[str] = set()
+    number = 1
+    gap: tuple[str, str] | None = None
+    while gap is None and _get(page, "hasMore") is True:
+        number += 1
+        name = f"orca worker-list {run} page {number}"
+        cursor = _get(page, "nextCursor")
+        if number > WORKER_LIST_MAX_PAGES:
+            gap = (name, f"more than {WORKER_LIST_MAX_PAGES} pages")
+        elif not isinstance(cursor, str) or not cursor:
+            gap = (name, "page cursor missing")
+        elif cursor in seen:
+            gap = (name, "page cursor repeated")
+        else:
+            seen.add(cursor)
+            try:
+                result = _call(
+                    budget,
+                    "orchestration",
+                    "worker-list",
+                    "--run",
+                    run,
+                    "--json",
+                    "--limit",
+                    str(limit),
+                    "--cursor",
+                    cursor,
+                )
+            except ValueError:  # the cursor is outside the validated form
+                gap = (name, "page cursor refused")
+                continue
+            if result.kind != "ok":
+                gap = (name, _unscanned(result.reason) or "orca call failed")
+                if result.kind == "unavailable":
+                    state.available = False
+                continue
+            rows, entries = _worker_page(result.data)
+            workers += rows
+            entries_read += entries
+            sources.append(SourceCoverage(name, "read", None, None))
+            page = _get(result.data, "page")
+    if gap is None:
+        total = _get(page, "total")
+        dropped = entries_read - len(workers)
+        if dropped:
+            gap = (
+                f"orca worker-list {run} rows",
+                f"worker entries that were not objects were dropped: {dropped}",
+            )
+        elif isinstance(total, int) and not isinstance(total, bool):
+            if total > len(workers):
+                gap = (
+                    f"orca worker-list {run} rows",
+                    f"{len(workers)} of {total} workers read",
+                )
+    if gap is not None:
+        sources.append(SourceCoverage(gap[0], "unscanned", None, gap[1]))
+        state.truncated = True
+    return workers
+
+
 def _orca_reads(
     runs: tuple[str, ...],
     budget: Budget,
@@ -1156,15 +1271,7 @@ def _orca_reads(
         listing = _call(budget, "orchestration", "worker-list", "--run", run, "--json")
         workers: list[dict] = []
         if record(list_name, listing):
-            raw = _get(listing.data, "workers")
-            workers = (
-                [w for w in raw if isinstance(w, dict)] if isinstance(raw, list) else []
-            )
-            more = _get(listing.data, "page", "hasMore") is True
-            # The raw row count: a malformed entry dropped above must not hide a full page.
-            raw_count = len(raw) if isinstance(raw, list) else 0
-            if raw_count >= WORKER_LIST_PAGE or more:
-                state.truncated = True
+            workers = _all_worker_pages(run, listing.data, budget, state, sources)
         tasks_by_id: dict[str, dict] = {}
         ready_tasks: list[dict] = []
         if state.available:
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 75bee70aa..05e5a45bf 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -29,7 +29,7 @@ _UNKNOWN = CLASSES[7]  # "could not determine"
 NO_RECORDS = "No matching records. This is not an all-clear."
 DISTINCT = "Distinct affected sessions: {n} (set union, not a sum)"
 BOUND_LINE = "[Show cap or time budget reached; row total is a lower bound]"
-PAGE_LINE = "[Orca rows: 100 shown; total is a lower bound (paging not yet captured)]"
+PAGE_LINE = "[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]"
 WORKTREES_LINE = "[child worktrees not discovered: Orca unavailable; worktree count is a lower bound]"
 # Orca answered, but the ``orca worktree ps`` source is unscanned (DESIGN 7.5): the reason is
 # that source row's ``unscanned`` text, passed through ``sanitize``.
@@ -528,7 +528,8 @@ def _not_determined(result: SweepResult, ctx: SweepContext) -> str:
         )
     if result.truncated:
         lines.append(
-            "- A worker list filled its page; the Orca row total is a lower bound"
+            "- A worker list was not read in full (see its unscanned rows); "
+            "the Orca row total is a lower bound"
         )
     lines.append("- Remote hosts were not scanned; the session count is a lower bound")
     lines.append(
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index d90708428..fc0578070 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -56,6 +56,19 @@ DISPATCH = "ctx_4e3237d227c3"  # a captured Dispatch id
 EXPECTED_TEMPLATES = (
     ("orchestration", "run-current"),
     ("orchestration", "worker-list", "--run", "<run>", "--json"),
+    # Issue 766, owner ruling 2026-11-28: the two paging forms of the same read-only call.
+    ("orchestration", "worker-list", "--run", "<run>", "--json", "--limit", "<limit>"),
+    (
+        "orchestration",
+        "worker-list",
+        "--run",
+        "<run>",
+        "--json",
+        "--limit",
+        "<limit>",
+        "--cursor",
+        "<cursor>",
+    ),
     ("orchestration", "worker-show", "--dispatch", "<dispatch>", "--json"),
     ("orchestration", "task-list", "--ready", "--run", "<run>", "--json"),
     ("orchestration", "task-list", "--run", "<run>", "--json"),
@@ -90,6 +103,8 @@ FORBIDDEN_VERBS = (
 _ID_RES = {
     "<run>": re.compile(r"run_[0-9a-f]{12}"),
     "<dispatch>": re.compile(r"ctx_[0-9a-f]{12}"),
+    "<limit>": re.compile(r"[1-9][0-9]?|100"),
+    "<cursor>": re.compile(r"[!-,.-~][ -~]{0,2047}"),
 }
 GIT_STATUS = (
     "status",
@@ -104,12 +119,14 @@ GIT_LS_FILES = ("ls-files", "-z")
 GIT_CHECK_ATTR = ("check-attr", "--stdin", "-z", "filter")
 GIT_FSMONITOR_OFF = ["-c", "core.fsmonitor=false"]  # after ``-C <path>`` (issue 547)
 
+_VALUES = {
+    "<run>": RUN,
+    "<dispatch>": DISPATCH,
+    "<limit>": "100",
+    "<cursor>": "cur_1==",
+}
 CONCRETE_ARGV = tuple(
-    tuple(
-        RUN if tok == "<run>" else DISPATCH if tok == "<dispatch>" else tok
-        for tok in template
-    )
-    for template in EXPECTED_TEMPLATES
+    tuple(_VALUES.get(tok, tok) for tok in template) for template in EXPECTED_TEMPLATES
 )
 
 
@@ -367,9 +384,13 @@ def _stock_captured(fake_run: FakeRun, worktree_paths) -> list[str]:
 # ===========================================================================================
 
 
-def test_allowed_orca_is_exactly_the_ten_templates():
+def test_allowed_orca_is_exactly_the_twelve_templates():
+    # Ten of the original design plus the two worker-list paging forms (issue 766).
     assert probes.ALLOWED_ORCA == EXPECTED_TEMPLATES
-    assert len(set(probes.ALLOWED_ORCA)) == 10
+    assert len(set(probes.ALLOWED_ORCA)) == 12
+    assert [t for t in probes.ALLOWED_ORCA if "--cursor" in t or "--limit" in t] == [
+        t for t in EXPECTED_TEMPLATES if t[1] == "worker-list" and len(t) > 5
+    ]
 
 
 def test_allowed_orca_names_seven_verbs():
@@ -450,6 +471,26 @@ NEGATIVE_ARGV = {
     "run-id-as-dispatch": ws(RUN),
     "dispatch-id-bad-shape": ws("ctx_xyz"),
     "non-string-token": ("orchestration", 5),
+    # Issue 766: a limit or cursor outside the validated form, and every other new shape.
+    "limit-zero": (*wl(RUN), "--limit", "0"),
+    "limit-101": (*wl(RUN), "--limit", "101"),
+    "limit-leading-zero": (*wl(RUN), "--limit", "05"),
+    "limit-not-a-number": (*wl(RUN), "--limit", "all"),
+    "limit-negative": (*wl(RUN), "--limit", "-1"),
+    "limit-without-value": (*wl(RUN), "--limit"),
+    "cursor-without-limit": (*wl(RUN), "--cursor", "abc"),
+    "cursor-before-limit": (*wl(RUN), "--cursor", "abc", "--limit", "100"),
+    "cursor-empty": (*wl(RUN), "--limit", "100", "--cursor", ""),
+    "cursor-leading-dash": (*wl(RUN), "--limit", "100", "--cursor", "-x"),
+    "cursor-option-like": (*wl(RUN), "--limit", "100", "--cursor", "--include-remote"),
+    "cursor-nul-byte": (*wl(RUN), "--limit", "100", "--cursor", "a\x00b"),
+    "cursor-newline": (*wl(RUN), "--limit", "100", "--cursor", "a\nb"),
+    "cursor-non-ascii": (*wl(RUN), "--limit", "100", "--cursor", "café"),
+    "cursor-over-2048": (*wl(RUN), "--limit", "100", "--cursor", "a" * 2049),
+    "cursor-twice": (*wl(RUN), "--limit", "100", "--cursor", "a", "--cursor", "b"),
+    "cursor-trailing-flag": (*wl(RUN), "--limit", "100", "--cursor", "a", "--json"),
+    "limit-on-task-list": (*tl_all(RUN), "--limit", "100"),
+    "cursor-on-worker-show": (*ws(DISPATCH), "--limit", "100", "--cursor", "a"),
 }
 
 
@@ -1275,19 +1316,37 @@ def test_collect_worker_list_source_rows_and_truncated(
     assert rows[f"orca worker-list {RUN2}"].unscanned is None
     assert rows[f"orca task-list {RUN1}"].unscanned is None
 
-    # A full page of 100 rows sets truncated; 99 rows leave it False.
-    for count, expected in ((100, True), (99, False)):
+    # Issue 766: a full page is complete when the page says there is no more and its total
+    # agrees (hasMore is followed, not guessed from the row count); a total above the rows
+    # read is an unread worker and sets truncated with its own source row.
+    for count, total, expected in (
+        (100, 100, False),
+        (99, 99, False),
+        (100, 101, True),
+    ):
         patch_orca.calls.clear()
-        _stock_run(patch_orca, RUN1, _rows([did(i) for i in range(count)]))
+        rows = _rows([did(i) for i in range(count)])
+        _stock_run(patch_orca, RUN1, rows)
+        patch_orca.respond(
+            wl(RUN1),
+            {
+                "workers": rows,
+                "page": {"limit": 100, "total": total, "hasMore": False},
+            },
+        )
         inp = _collect(sweep_root, clock)
-        assert inp.truncated is expected, count
+        assert inp.truncated is expected, (count, total)
+        gaps = [s for s in inp.sources if s.name == f"orca worker-list {RUN1} rows"]
+        assert [g.unscanned for g in gaps] == (
+            [f"{count} of {total} workers read"] if expected else []
+        )
 
 
-def test_full_worker_page_with_a_malformed_entry_still_sets_truncated(
+def test_worker_page_with_a_malformed_entry_is_reported_and_sets_truncated(
     sweep_root, patch_orca, patch_git, clock
 ):
-    # Issue 547 (review thread on PR 539): 99 valid rows plus one non-object entry is a
-    # full page of 100 raw rows; dropping the bad entry must not hide the full page.
+    # Issue 547 (review thread on PR 539), revised for issue 766: a non-object entry is a
+    # worker that could not be read; dropping it must not look like a complete list.
     good = _rows([did(i) for i in range(99)])
     _stock_run(patch_orca, RUN1, good)
     patch_orca.respond(
@@ -1298,6 +1357,270 @@ def test_full_worker_page_with_a_malformed_entry_still_sets_truncated(
     inp = _collect(sweep_root, clock)
 
     assert inp.truncated is True
+    row = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} rows")
+    assert row.unscanned == "worker entries that were not objects were dropped: 1"
+
+
+# --- Worker-list paging (issue 766, owner ruling 2026-11-28) -----------------------------
+
+
+def wl_page(run: str, cursor: str, limit: str = "100") -> tuple[str, ...]:
+    return (*wl(run), "--limit", limit, "--cursor", cursor)
+
+
+def _stock_paged(orca, run: str, ids, *, size: int = 100, total: int | None = None):
+    """Canned multi-page ``worker-list``: page k holds ``size`` rows and points to ``c<k+1>``."""
+    rows = _rows(ids)
+    chunks = [rows[i : i + size] for i in range(0, len(rows), size)] or [[]]
+    count = len(rows) if total is None else total
+    for k, chunk in enumerate(chunks):
+        more = k + 1 < len(chunks)
+        page: dict = {"limit": 100, "total": count, "hasMore": more}
+        if more:
+            page["nextCursor"] = f"c{k + 1}"
+        orca.respond(
+            wl(run) if k == 0 else wl_page(run, f"c{k}"),
+            {"workers": chunk, "page": page},
+        )
+    orca.respond(tl_ready(run), {"tasks": []})
+    orca.respond(tl_all(run), {"tasks": []})
+    for row in rows:
+        orca.respond(ws(row["dispatchId"]), _show_result(row["dispatchId"], run))
+    return rows
+
+
+def _list_calls(orca) -> list[tuple[str, ...]]:
+    return [c["args"] for c in orca.calls if c["args"][1] == "worker-list"]
+
+
+@pytest.mark.parametrize("count, pages", [(100, 1), (101, 2), (250, 3)])
+def test_every_worker_page_is_followed_for_a_large_run(
+    sweep_root, patch_orca, patch_git, clock, count, pages
+):
+    _stock_paged(patch_orca, RUN1, [did(i) for i in range(count)])
+    _stock_ps(patch_orca)
+
+    inp = _collect(sweep_root, clock)
+
+    assert len(inp.orca_rows) == count
+    assert {o.dispatch for o in inp.orca_rows} == {did(i) for i in range(count)}
+    assert inp.truncated is False
+    calls = _list_calls(patch_orca)
+    assert calls == [wl(RUN1)] + [wl_page(RUN1, f"c{k}") for k in range(1, pages)]
+    read = [
+        s.name for s in inp.sources if s.name.startswith(f"orca worker-list {RUN1}")
+    ]
+    assert read == [f"orca worker-list {RUN1}"] + [
+        f"orca worker-list {RUN1} page {n}" for n in range(2, pages + 1)
+    ]
+    assert all(s.unscanned is None for s in inp.sources if s.name in read)
+
+
+def test_several_runs_are_each_paged(sweep_root, patch_orca, patch_git, clock):
+    first = [did(i) for i in range(150)]
+    second = [did(0x1000 + i) for i in range(120)]
+    _stock_paged(patch_orca, RUN1, first)
+    _stock_paged(patch_orca, RUN2, second)
+    _stock_ps(patch_orca)
+
+    inp = _collect(sweep_root, clock, (RUN1, RUN2))
+
+    assert {o.dispatch for o in inp.orca_rows if o.run == RUN1} == set(first)
+    assert {o.dispatch for o in inp.orca_rows if o.run == RUN2} == set(second)
+    assert inp.truncated is False
+
+
+def test_the_page_size_of_the_first_page_is_used_for_the_later_pages(
+    sweep_root, patch_orca, patch_git, clock
+):
+    rows = _rows([did(i) for i in range(6)])
+    _stock_run(patch_orca, RUN1, rows[:3])
+    patch_orca.respond(
+        wl(RUN1),
+        {
+            "workers": rows[:3],
+            "page": {"limit": 50, "total": 6, "hasMore": True, "nextCursor": "c1"},
+        },
+    )
+    patch_orca.respond(
+        wl_page(RUN1, "c1", "50"),
+        {"workers": rows[3:], "page": {"limit": 50, "total": 6, "hasMore": False}},
+    )
+    for row in rows:
+        patch_orca.respond(ws(row["dispatchId"]), _show_result(row["dispatchId"]))
+
+    inp = _collect(sweep_root, clock)
+
+    assert len(inp.orca_rows) == 6 and inp.truncated is False
+    assert _list_calls(patch_orca)[1] == wl_page(RUN1, "c1", "50")
+
+
+def test_an_unusable_page_size_falls_back_to_100(
+    sweep_root, patch_orca, patch_git, clock
+):
+    rows = _rows([did(i) for i in range(2)])
+    _stock_run(patch_orca, RUN1, rows)
+    patch_orca.respond(
+        wl(RUN1),
+        {
+            "workers": rows[:1],
+            "page": {"limit": 5000, "total": 2, "hasMore": True, "nextCursor": "c1"},
+        },
+    )
+    patch_orca.respond(
+        wl_page(RUN1, "c1"),
+        {"workers": rows[1:], "page": {"limit": 100, "total": 2, "hasMore": False}},
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    assert len(inp.orca_rows) == 2 and inp.truncated is False
+
+
+@pytest.mark.parametrize(
+    "second, reason",
+    [
+        pytest.param(None, "page cursor missing", id="missing-cursor"),
+        pytest.param("c1", "page cursor repeated", id="repeated-cursor"),
+        pytest.param("-x", "page cursor refused", id="refused-cursor"),
+        pytest.param("a" * 2049, "page cursor refused", id="oversized-cursor"),
+    ],
+)
+def test_a_bad_cursor_ends_paging_with_a_reported_gap(
+    sweep_root, patch_orca, patch_git, clock, second, reason
+):
+    # Page 2 must hand over a usable cursor; here it does not, or page 1 hands over a bad one.
+    rows = _rows([did(i) for i in range(4)])
+    _stock_run(patch_orca, RUN1, rows)
+    bad_first = second if second in ("-x", "a" * 2049) else None
+    first_page = {"limit": 100, "total": 4, "hasMore": True}
+    if bad_first is not None:
+        first_page["nextCursor"] = bad_first
+    elif second is not None:
+        first_page["nextCursor"] = "c1"
+    patch_orca.respond(wl(RUN1), {"workers": rows[:2], "page": first_page})
+    if second == "c1":
+        patch_orca.respond(
+            wl_page(RUN1, "c1"),
+            {
+                "workers": rows[2:3],
+                "page": {"limit": 100, "total": 4, "hasMore": True, "nextCursor": "c1"},
+            },
+        )
+
+    inp = _collect(sweep_root, clock)
+
+    assert inp.truncated is True
+    gap = [s for s in inp.sources if s.unscanned == reason]
+    assert len(gap) == 1 and gap[0].coverage == "unscanned"
+    assert gap[0].name.startswith(f"orca worker-list {RUN1} page ")
+    assert inp.orca_available is True
+    assert len(inp.orca_rows) == (3 if second == "c1" else 2)  # the pages read stay
+    # a refused cursor never reaches a process: no call carries it
+    assert all(second not in args for args in _list_calls(patch_orca) if second == "-x")
+
+
+def test_a_failed_page_call_is_a_gap_not_a_silent_drop(
+    sweep_root, patch_orca, patch_git, clock
+):
+    rows = _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
+    patch_orca.respond(
+        wl_page(RUN1, "c1"), kind="call_failed", reason="orca call failed (exit 1)"
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    assert inp.truncated is True
+    assert len(inp.orca_rows) == 100  # page one stays; page two was not read
+    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
+    assert (gap.coverage, gap.unscanned) == ("unscanned", "orca call failed (exit 1)")
+    assert inp.orca_available is True
+    assert len(rows) == 150
+
+
+def test_an_outage_on_a_later_page_marks_orca_unavailable(
+    sweep_root, patch_orca, patch_git, clock
+):
+    _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
+    patch_orca.respond(
+        wl_page(RUN1, "c1"), kind="unavailable", reason="runtime_unavailable"
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    assert inp.orca_available is False and inp.truncated is True
+    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
+    assert gap.unscanned == "runtime_unavailable"
+
+
+def test_the_page_cap_stops_paging_and_reports_the_rest(
+    sweep_root, patch_orca, patch_git, clock
+):
+    # 60 pages of one row each: pages 1 to 50 are read, page 51 is the reported gap.
+    _stock_paged(patch_orca, RUN1, [did(i) for i in range(60)], size=1)
+
+    inp = _collect(sweep_root, clock)
+
+    assert len(inp.orca_rows) == probes.WORKER_LIST_MAX_PAGES == 50
+    assert inp.truncated is True
+    assert len(_list_calls(patch_orca)) == 50
+    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 51")
+    assert gap.unscanned == "more than 50 pages"
+
+
+def test_a_worker_repeated_on_two_pages_is_one_row_after_classification(
+    sweep_root, patch_orca, patch_git, clock
+):
+    rows = _rows([did(i) for i in range(3)])
+    _stock_run(patch_orca, RUN1, rows)
+    patch_orca.respond(
+        wl(RUN1),
+        {
+            "workers": rows[:2],
+            "page": {"limit": 100, "total": 3, "hasMore": True, "nextCursor": "c1"},
+        },
+    )
+    patch_orca.respond(
+        wl_page(RUN1, "c1"),
+        {
+            "workers": rows[1:],  # rows[1] repeats, unchanged
+            "page": {"limit": 100, "total": 3, "hasMore": False},
+        },
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    shows = [c["args"][3] for c in patch_orca.calls if c["args"][1] == "worker-show"]
+    assert sorted(shows) == sorted({did(0), did(1), did(2)})  # one show per worker
+    result = classify_all(inp, _ctx(sweep_root.root, (RUN1,)))
+    ids = [c.row.row_id for c in result.rows if c.row.row_id.startswith("orca:")]
+    assert sorted(ids) == [f"orca:{did(i)}" for i in range(3)]
+    assert all(
+        "conflict: duplicate Dispatch rows disagree" not in c.classification.notes
+        for c in result.rows
+    )
+
+
+def test_a_timeout_budget_spent_before_a_later_page_is_a_gap(
+    sweep_root, patch_orca, patch_git, clock, monkeypatch
+):
+    _stock_paged(patch_orca, RUN1, [did(i) for i in range(150)])
+    _spend(
+        monkeypatch,
+        patch_orca,
+        clock,
+        lambda timeout, args: 89.5 if len(patch_orca.calls) == 1 else 0.0,
+    )
+
+    inp = _collect(sweep_root, clock)
+
+    assert inp.truncated is True and inp.orca_available is True
+    assert len(inp.orca_rows) == 100
+    gap = next(s for s in inp.sources if s.name == f"orca worker-list {RUN1} page 2")
+    assert gap.unscanned == "time budget reached (90 s)"
+    assert [c["args"] for c in patch_orca.calls if c["args"][1] == "worker-list"] == [
+        wl(RUN1)
+    ]  # the later page was never started
 
 
 def test_collect_worker_list_source_rows_budget_spent_before_r2(
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 06ba69960..62cd25f34 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -62,7 +62,7 @@ UNKNOWN = "could not determine"
 
 NO_RECORDS = "No matching records. This is not an all-clear."
 BOUND_LINE = "[Show cap or time budget reached; row total is a lower bound]"
-PAGE_LINE = "[Orca rows: 100 shown; total is a lower bound (paging not yet captured)]"
+PAGE_LINE = "[Orca rows: worker list not read in full; total is a lower bound (see Source coverage)]"
 WORKTREES_BANNER = "[child worktrees not discovered: Orca unavailable; worktree count is a lower bound]"
 # DESIGN 7.5, second form: Orca answered but the ``orca worktree ps`` source is unscanned.
 # ``full_result`` carries that source row with the reason "orca call failed (exit 1)".


Codegraph context
index_state: fresh
checked_at: 2026-11-29T04:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766
Standing line: call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: `_orca_reads` is called only by `collect` (src/superclaude/cli/sweep/probes.py). `ALLOWED_ORCA` and `check_orca_argv` are used by `_orca` (probes.py) and by the test fake in tests/sweep/conftest.py (`OrcaFake.__call__`). `SweepInput.truncated` is read by src/superclaude/cli/sweep/classify.py (NOTE_ORIGIN_TRUNCATED, line ~701) and report.py. src/superclaude/cli/sweep/ledger.py keeps its own runner and page loop and is unchanged. `docs/designs/orchestrator-mode.md:623` quotes the old PAGE_LINE text (a design document, not changed here).
Owner ruling for this task (read it): .dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/decision-cursor-paging.md (option A: one narrow validated cursor form). The plan text names the validator `check_orca_args`; the real function is `check_orca_argv` (src/superclaude/cli/sweep/probes.py).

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
