94490e061607c598c8599968b34e26308055d723
Review one task for spec compliance.

Task brief: 
## Task 2: Close an ask only from a scan that could have seen it (item a)

Depends on: Task 1

Covers: REQ-1324001

Today a manual `superclaude asks relay` run from another checkout of the same Run can close a different root's transcript asks: `src/superclaude/cli/asks/store.py` `observe` closes every pending row of that Run that is missing from a complete scan, and a row stores no project. Design chosen: a row remembers the Claude project folder key (`project_key`) of its ask, and a scan may close only rows whose key it could have seen. A key set is more exact than storing the root string, because `own_project_asks` also admits the sibling folders under the root's parent.

In `src/superclaude/cli/asks/relay.py` split `own_project_asks` into `own_project_keys(payload) -> frozenset[str]` (the root's own key plus its sibling folder keys; an empty set when there is no root, using the helper of Task 1) and the filter that uses it, so both read one set. `relay._scan` passes `scanned_keys=own_project_keys(payload)` to `store.observe`. In `store.observe` add the keyword parameter `scanned_keys: frozenset[str] | None = None` (None keeps today's behaviour for direct callers such as tests/paid/test_terminal_asks_real.py). Store `project_key` on a new row, and fill it in on a re-seen row that lacks one. In the closing loop skip a pending row whose `project_key` is a string that is not in `scanned_keys` (when `scanned_keys` is not None). Rows with no `project_key` (rows of `orca:` workers, and rows stored before this change) keep closing as today, so no data migration is needed; they gain a key the next time a scan sees them. Do not add `project_key` to `payload_hash`. Say this in the `observe` docstring.

Acceptance criteria:
- T2.AC1: New tests in `tests/asks/test_asks.py` fail before the change: a row stored from checkout A (key under one parent folder) stays pending after a complete scan of checkout B (a root under a different parent) of the same Run that does not list it, and closes after a complete scan of checkout A that does not list it. Use real temporary folders so the sibling-folder logic runs, and go through `relay.check` as well as `store.observe`.
- T2.AC2: A stored row with no `project_key` still closes from a complete scan as before, and an `orca:` row still closes through any complete scan of its Run (`test_a_scan_of_one_run_never_closes_another_runs_ask` and the `coverage_excluded` tests still pass).
- T2.AC3: `uv run pytest tests/asks tests/sweep/test_relay_contract.py -q` passes.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: 94490e061607c598c8599968b34e26308055d723
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 0fb4a3d66..76ed830df 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -132,6 +132,26 @@ def _project_key(path: str) -> str:
     return re.sub(r"[^A-Za-z0-9]", "-", path)
 
 
+def own_project_keys(payload: dict) -> frozenset[str]:
+    """The Claude project folder keys this scan could have seen: the checkout's own and that of
+    every folder beside it under the checkout's parent folder. Empty when the payload has no root.
+
+    ``own_project_asks`` keeps only the asks of these keys, and ``store.observe`` closes only the
+    rows of these keys (issue 1324 item a), so both read one set.
+    """
+    root = _scope_root(payload)
+    if not root:
+        return frozenset()
+    # The folder encoding is lossy (`/` and `-` both become `-`), so a prefix test would let
+    # `IronClaude-tools/issue-5` pass: compare against the real sibling folders instead.
+    own = {_project_key(root)}
+    try:
+        own |= {_project_key(str(p)) for p in Path(root).parent.iterdir() if p.is_dir()}
+    except OSError:
+        pass
+    return frozenset(own)
+
+
 def own_project_asks(payload: dict) -> list[dict]:
     """The asks of the destination project only (WC-19): the sweep reads worktrees host-wide.
 
@@ -140,22 +160,11 @@ def own_project_asks(payload: dict) -> list[dict]:
     is kept too. With no known root nothing from a transcript is kept. A dropped ask stays in the
     sweep report; it is only never recorded or relayed here.
     """
-    root = _scope_root(payload)
-    own: set[str] | None = None
-    if root:
-        # The folder encoding is lossy (`/` and `-` both become `-`), so a prefix test would let
-        # `IronClaude-tools/issue-5` pass: compare against the real sibling folders instead.
-        own = {_project_key(root)}
-        try:
-            own |= {
-                _project_key(str(p)) for p in Path(root).parent.iterdir() if p.is_dir()
-            }
-        except OSError:
-            pass
+    own = own_project_keys(payload)
     kept = []
     for ask in payload.get("asks") or []:
         key = ask.get("project_key")
-        if isinstance(key, str) and own is not None:
+        if isinstance(key, str):
             if key in own:
                 kept.append(ask)
         elif key is None and str(ask.get("row_id", "")).startswith("orca:"):
@@ -352,6 +361,7 @@ def _scan(
         coverage_complete=complete,
         run_id=single_run(payload),
         excluded=excluded_rows(payload),
+        scanned_keys=own_project_keys(payload),
     )
     return payload, complete, "" if complete else "ask coverage unknown"
 
diff --git a/src/superclaude/cli/asks/store.py b/src/superclaude/cli/asks/store.py
index bd13fd7d5..373c4a50c 100644
--- a/src/superclaude/cli/asks/store.py
+++ b/src/superclaude/cli/asks/store.py
@@ -108,6 +108,7 @@ def observe(
     coverage_complete: bool,
     run_id: str | None = None,
     excluded: frozenset[str] | set[str] = frozenset(),
+    scanned_keys: frozenset[str] | None = None,
 ) -> dict:
     """Record the asks of one scan; return ``{"new": [...], "resolved": [...], "excluded": [...]}``.
 
@@ -117,7 +118,12 @@ def observe(
     only the ``reply_observed`` ones). With unknown coverage no row is ever closed. A reappearing
     resolved ask is pending again. The ledger is shared by every Run, so a row remembers the Run
     of the scan that saw it and only a scan of that same Run (or a row with no Run) can close it:
-    another Run's scan never saw it.
+    another Run's scan never saw it. A row also remembers the Claude project folder key of its ask
+    (``project_key``); with ``scanned_keys`` given (the keys the scan could see), a scan closes only
+    rows whose key is in that set, so a scan from another checkout cannot close this root's
+    transcript asks (issue 1324 item a). A row with no key (an ``orca:`` worker row, or a row stored
+    before this change) keeps closing as before, so no data migration is needed; it gains a key
+    the next time a scan sees it. ``scanned_keys=None`` keeps the old rule for direct callers.
     """
     stamp = iso_utc(now)
     new: list[str] = []
@@ -140,6 +146,7 @@ def observe(
                     "question": ask.get("question"),
                     "options": ask.get("options") or [],
                     "payload_hash": digest,
+                    "project_key": ask.get("project_key"),
                     "first_seen": stamp,
                     "last_seen": stamp,
                     "run_id": run_id,
@@ -151,6 +158,10 @@ def observe(
             row["last_seen"] = stamp
             if run_id is not None:
                 row["run_id"] = run_id
+            if row.get("project_key") is None and ask.get("project_key") is not None:
+                row["project_key"] = ask[
+                    "project_key"
+                ]  # a row stored before item (a) gains its key
             if row.get("payload_hash") != digest:
                 row["conflict"] = True  # quarantined: never sent again
             if row.get("resolution") != "pending":
@@ -159,9 +170,16 @@ def observe(
         if coverage_complete:
             for ask_id, row in rows.items():
                 in_scope = row.get("run_id") in (None, run_id)
+                key = row.get("project_key")
+                in_view = (
+                    scanned_keys is None
+                    or not isinstance(key, str)
+                    or key in scanned_keys
+                )
                 if (
                     ask_id not in seen
                     and in_scope
+                    and in_view
                     and row.get("resolution") == "pending"
                 ):
                     row["resolved_at"] = stamp
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 21ba733c7..78f872f9b 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -860,3 +860,83 @@ def test_a_payload_without_a_usable_scope_root_is_unknown_coverage(
     assert summary["scan"] == "coverage-unknown"
     assert "last_scan_recorded" not in summary
     assert run_ledger.last_scan(run_file) is None
+
+
+# --- issue 1324 item (a): a scan closes only the rows it could have seen ------------------------
+
+KEY_A, KEY_B, KEY_C = "-key-a", "-key-b", "-key-c"
+ASK_A = "ask1:A:rec:u#0"
+
+
+def row_of(ledger_file, ask_id=ASK_A) -> dict:
+    return store.read_store(ledger_file)["asks"][ask_id]
+
+
+def test_a_scan_closes_only_rows_whose_project_key_it_could_see(tmp_path):
+    ledger_file = tmp_path / "asks.json"
+    ask = an_ask(ASK_A, project_key=KEY_A)
+    store.observe(
+        ledger_file, [ask], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A})
+    )
+    assert row_of(ledger_file)["project_key"] == KEY_A
+    # a complete scan of another checkout (keys without KEY_A) that does not list the ask
+    got = store.observe(
+        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
+    )
+    assert got["resolved"] == [] and row_of(ledger_file)["resolution"] == "pending"
+    # a complete scan that could see KEY_A and does not list the ask closes it
+    got = store.observe(
+        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_A, KEY_C})
+    )
+    assert got["resolved"] == [ASK_A]
+
+
+def test_rows_without_a_project_key_keep_closing_and_gain_a_key_when_seen_again(
+    tmp_path,
+):
+    ledger_file = tmp_path / "asks.json"
+    worker = an_ask("ask1:W:tu:t", row_id="orca:term_1", project_key=None)
+    legacy = an_ask("ask1:L:rec:u#0", project_key=KEY_A)
+    store.observe(ledger_file, [worker, legacy], NOW, True, run_id=RUN)
+    data = store.read_store(ledger_file)
+    data["asks"]["ask1:L:rec:u#0"].pop("project_key")  # a row stored before item (a)
+    ledger_file.write_text(json.dumps(data))
+    # neither row names a key, so a scan of any checkout closes them as before
+    got = store.observe(
+        ledger_file, [], NOW, True, run_id=RUN, scanned_keys=frozenset({KEY_B})
+    )
+    assert sorted(got["resolved"]) == ["ask1:L:rec:u#0", "ask1:W:tu:t"]
+    # a legacy row seen again gains its key
+    store.observe(ledger_file, [legacy], NOW, True, run_id=RUN)
+    assert row_of(ledger_file, "ask1:L:rec:u#0")["project_key"] == KEY_A
+
+
+def test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    root_a = tmp_path / "worktrees" / "IronClaude" / "issue-1"
+    root_b = tmp_path / "main" / "IronClaude"
+    root_a.mkdir(parents=True)
+    root_b.mkdir(parents=True)
+    ask = an_ask(ASK_A, project_key=relay._project_key(str(root_a)))
+
+    def payload_for(root, asks):
+        payload = payload_of(tmp_path, asks)
+        payload["scope"]["root"] = str(root)
+        return payload
+
+    assert (
+        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, [ask])))
+        == 0
+    )
+    # checkout B resolves to the same Run, and its complete scan does not list the ask
+    assert (
+        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_b, []))) == 0
+    )
+    assert row_of(ledger_file)["resolution"] == "pending"
+    # checkout A's own complete scan that no longer lists the ask closes it
+    assert (
+        relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, []))) == 1
+    )
+    assert row_of(ledger_file)["resolution"] == "reply_observed"


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Callers: `relay._scan` is the only product caller of `store.observe` and of `own_project_keys`/`own_project_asks`; tests/paid/test_terminal_asks_real.py calls `store.observe` with the old arguments (the new `scanned_keys` is a keyword with default None, so those calls keep today's rule); tests/asks/test_asks.py, tests/asks/test_failclosed_sentinels.py, tests/asks/test_module_check.py, tests/asks/test_run_discovery.py and tests/sweep/test_relay_contract.py ran and pass. No dependent outside the touched files was found whose behaviour the change breaks.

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
