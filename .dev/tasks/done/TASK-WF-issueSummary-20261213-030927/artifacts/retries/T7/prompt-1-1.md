cfd7d4dce8ed1ee0ba689f24a031f3d9fd0fc61c
Review one task for spec compliance.

Task brief: 
## Task 7: Check the run-ledger cursor against the shape RUN_LEDGER_ORCA enforces (item g)

Covers: REQ-1324001

`RUN_LEDGER_ORCA` in `src/superclaude/cli/sweep/module.py` types the `<cursor>` placeholder as `probes.CURSOR_RE` (`[!-,.-~][ -~]{0,2047}`: no leading dash, printable ASCII, at most 2048 characters), but `_fetch_workers` in `src/superclaude/cli/sweep/ledger.py` accepts any string `nextCursor` it has not seen before, so a cursor the policy would refuse is sent to Orca unchecked and any future runtime check of these calls would fail on it. `tests/run_ledger/test_imports.py` lets `ledger.py` take only `RUN_ID_RE` and `parse_time` from `.probes`, so keep a local copy of the pattern in `ledger.py` (F-2) and, in `_fetch_workers`, raise `OrcaFailure` (new message, in the style of the existing ones: the cursor for the Run is outside the allowed form) when `re.fullmatch(CURSOR_RE, cursor)` fails. Keep the existing repeated-or-missing cursor failure. Whether real Orca cursors always fit this shape is not verified here (no live call); note that in the guide in Task 8.

Acceptance criteria:
- T7.AC1: A new test in `tests/sweep/test_ledger_input.py` fails before the change: `_fetch_workers` with a runner that returns `hasMore` true and `nextCursor` of `-x`, an empty string, 2049 characters, a string with a newline, and `café` raises `OrcaFailure` before a second `worker-list` call is made; cursors `abc.DEF-123`, `cur_1==` and a 2048-character string are accepted.
- T7.AC2: A new test in `tests/engine/test_allowlist_sweep.py` runs the same cursor list through `check(sweep_module.RUN_LEDGER_ORCA, argv)` and asserts the ledger accepts a cursor exactly when the policy does, so the two cannot drift.
- T7.AC3: A test in `tests/sweep/test_ledger_input.py` asserts the local copy in `ledger.py` equals `probes.CURSOR_RE` (the test may import both; `ledger.py` itself still takes only `RUN_ID_RE` and `parse_time` from probes) (F-2).
- T7.AC4: `tests/engine/test_callsite_inventory.py` (page cursor `c1`) and `tests/engine/test_allowlist_sweep.py` pass; `uv run pytest tests/sweep/test_ledger_input.py tests/engine tests/run_ledger -q` passes, so `tests/run_ledger/test_imports.py` still holds (F-2).

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: cfd7d4dce8ed1ee0ba689f24a031f3d9fd0fc61c
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/ledger.py b/src/superclaude/cli/sweep/ledger.py
index 2ca61b2e7..f378248be 100644
--- a/src/superclaude/cli/sweep/ledger.py
+++ b/src/superclaude/cli/sweep/ledger.py
@@ -230,6 +230,12 @@ def _list_field(result: dict, key: str, shown: str) -> list:
     return rows
 
 
+# A worker-list cursor the ``--cursor`` placeholder of ``RUN_LEDGER_ORCA`` accepts. A local copy of
+# ``probes.CURSOR_RE``: this module may import only ``RUN_ID_RE`` and ``parse_time`` from probes
+# (``tests/run_ledger/test_imports.py``). ``tests/sweep/test_ledger_input.py`` pins the two equal.
+_CURSOR_PATTERN = r"[!-,.-~][ -~]{0,2047}"
+
+
 def _fetch_workers(runner: Runner, run_id: str) -> list:
     """All worker rows of a Run, paging ``worker-list`` by ``result.page``."""
     workers: list = []
@@ -257,6 +263,12 @@ def _fetch_workers(runner: Runner, run_id: str) -> list:
             raise OrcaFailure(
                 f"orca-failure: worker-list for {run_id} repeated or lost its cursor"
             )
+        if re.fullmatch(_CURSOR_PATTERN, cursor) is None:
+            # the run-ledger policy would refuse this ``--cursor``; fail here, with a reason
+            raise OrcaFailure(
+                f"orca-failure: worker-list for {run_id} returned a cursor outside the "
+                "form the policy allows"
+            )
         seen.add(cursor)
     raise OrcaFailure(
         f"orca-failure: worker-list for {run_id} needed more than {MAX_WORKER_PAGES} pages"
diff --git a/tests/engine/test_allowlist_sweep.py b/tests/engine/test_allowlist_sweep.py
index bc1695217..32cc2a8c4 100644
--- a/tests/engine/test_allowlist_sweep.py
+++ b/tests/engine/test_allowlist_sweep.py
@@ -81,6 +81,44 @@ def test_run_list_is_not_in_the_sweep_read_policy():
     assert ("orchestration", "run-list", "--json") not in probes.ALLOWED_ORCA
 
 
+def test_the_ledger_accepts_a_cursor_exactly_when_the_policy_does():
+    """``ledger._fetch_workers`` and ``RUN_LEDGER_ORCA`` judge the same cursor list alike."""
+    import json
+
+    cursors = [
+        "-x",
+        "",
+        "a" * 2049,
+        "ab\ncd",
+        "café",
+        "abc.DEF-123",
+        "cur_1==",
+        "a" * 2048,
+    ]
+    for cursor in cursors:
+        argv = (
+            *("orchestration", "worker-list", "--run", RUN, "--json"),
+            *("--limit", str(ledger.WORKER_PAGE_LIMIT), "--cursor", cursor),
+        )
+        try:
+            check(sweep_module.RUN_LEDGER_ORCA, argv)
+            policy_ok = True
+        except ArgvRejected:
+            policy_ok = False
+
+        def runner(args, cursor=cursor):
+            page = {"hasMore": "--cursor" not in args, "nextCursor": cursor}
+            body = {"ok": True, "result": {"workers": [], "page": page}}
+            return 0, json.dumps(body)
+
+        try:
+            ledger._fetch_workers(runner, RUN)
+            ledger_ok = True
+        except ledger.OrcaFailure:
+            ledger_ok = False
+        assert ledger_ok is policy_ok, cursor
+
+
 def test_the_page_size_ledger_sends_fits_the_policy():
     argv = (
         *("orchestration", "worker-list", "--run", RUN, "--json"),
diff --git a/tests/sweep/test_ledger_input.py b/tests/sweep/test_ledger_input.py
index 7906b70f2..d83d63bf1 100644
--- a/tests/sweep/test_ledger_input.py
+++ b/tests/sweep/test_ledger_input.py
@@ -13,7 +13,8 @@ from types import SimpleNamespace
 import pytest
 
 from superclaude.cli.sweep import commands, probes
-from superclaude.cli.sweep.ledger import compute_counts
+from superclaude.cli.sweep import ledger as run_ledger
+from superclaude.cli.sweep.ledger import OrcaFailure, compute_counts
 from tests.sweep.test_cli_contract import (
     RUN,
     RUN2,
@@ -209,3 +210,42 @@ def test_fresh_ledger_header_has_no_age(env, monkeypatch, tmp_path, generated):
     text = report_text(env)
     assert f"Run ids from the Run ledger built {generated}" in text.splitlines()
     assert "ledger is" not in text
+
+
+# --- the worker-list cursor (issue 1324, item g) --------------------------------------------------
+
+REFUSED_CURSORS = ["-x", "", "a" * 2049, "ab\ncd", "café"]
+ACCEPTED_CURSORS = ["abc.DEF-123", "cur_1==", "a" * 2048]
+
+
+def _paging_runner(cursor: str):
+    """Page 1 says more follows at ``cursor``; any later page ends the list. Records each call."""
+    calls: list[list[str]] = []
+
+    def runner(args):
+        calls.append(list(args))
+        more = "--cursor" not in args
+        page = {"hasMore": True, "nextCursor": cursor} if more else {"hasMore": False}
+        return 0, json.dumps({"ok": True, "result": {"workers": [], "page": page}})
+
+    return runner, calls
+
+
+@pytest.mark.parametrize("cursor", REFUSED_CURSORS)
+def test_a_cursor_outside_the_policy_form_fails_before_the_next_call(cursor):
+    runner, calls = _paging_runner(cursor)
+    with pytest.raises(OrcaFailure, match="cursor outside"):
+        run_ledger._fetch_workers(runner, RUN)
+    assert len(calls) == 1  # the refused cursor is never sent
+
+
+@pytest.mark.parametrize("cursor", ACCEPTED_CURSORS)
+def test_a_cursor_inside_the_policy_form_is_sent_back(cursor):
+    runner, calls = _paging_runner(cursor)
+    assert run_ledger._fetch_workers(runner, RUN) == []
+    assert len(calls) == 2 and calls[1][-2:] == ["--cursor", cursor]
+
+
+def test_the_ledgers_cursor_pattern_is_the_one_the_policy_uses():
+    # ``ledger.py`` may not import it from ``probes`` (tests/run_ledger/test_imports.py)
+    assert run_ledger._CURSOR_PATTERN == probes.CURSOR_RE


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Dependents of ledger._fetch_workers (src/superclaude/cli/sweep/ledger.py), none edited:
- ledger.py build path (the dict comprehension calling `_fetch_workers(runner, run["id"])`) is the only production caller; it already turns OrcaFailure into the "orca-failure:" build failure.
- tests/engine/test_callsite_inventory.py:54 (table row for `_fetch_workers` -> `_call`) and :262 (`_fetch_workers(runner, RUN) == []`, page cursor `c1`) pass unchanged.
- tests/run_ledger/test_build.py:133 counts MAX_WORKER_PAGES worker-list calls (cursors there are valid), passes unchanged.
- tests/run_ledger/test_imports.py allows only RUN_ID_RE and parse_time from probes: ledger.py keeps a local pattern `_CURSOR_PATTERN` and imports nothing new from probes; test passes.
- probes.CURSOR_RE and module.py RUN_LEDGER_ORCA `<cursor>` placeholder are unchanged.
Run: tests/sweep/test_ledger_input.py tests/engine tests/run_ledger = 455 passed; tests/lifecycle run separately (see t7-lifecycle-test.log).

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
