46a49b4101500ef3cdde181fe22c2875498f4d4e
Review one task for spec compliance.

Task brief: 
## Task 3: Stamp last_scan_at in check only when nothing is left to relay (item d)

Covers: REQ-1324001

In `src/superclaude/cli/asks/relay.py` `check` calls `run_ledger.record_scan` on a complete scan before it knows whether anything is pending, so the safety net looks healthy while an ask still waits for a send that may never run. Change `check` to compute `pending` first and call `run_ledger.record_scan(run_ledger_file, now)` only when the scan is complete and `pending` is empty (the one case where `check` exits 1 and no `send` follows). When asks are pending, `check` exits 0 and the `send` pass that follows stamps the time itself after its own complete scan, so `send` is left as it is. Keep the call inside the existing single `try` with its five exception classes: `tests/asks/test_failclosed_sentinels.py` pins that handler and requires that a `LockTimeout` from `record_scan` still ends in exit 0. Correct the module docstring sentence "Both record the time of a complete scan".

Acceptance criteria:
- T3.AC1: New tests in `tests/asks/test_asks.py` fail before the change: `relay.check` on a complete payload with one unrelayed ask exits 0 and `run_ledger.last_scan(run_file)` is None; running `relay.send` on the same payload then records `NOW`.
- T3.AC2: `relay.check` on a complete empty payload still exits 1 and records `NOW` (`test_a_complete_scan_records_the_time_and_an_incomplete_one_does_not`), and `tests/asks/test_failclosed_sentinels.py` passes unchanged.
- T3.AC3: `uv run pytest tests/asks -q` passes.

Global constraints: 
- Issue 1330 is merged (PR 1335), so the checkout root rule it set is already in the code this plan reads: `src/superclaude/cli/asks/module.py` passes `root=Path(".")` and ignores it, and a sweep payload gets `scope.root` from `_find_root(Path.cwd())` in `src/superclaude/cli/sweep/commands.py`. Do not touch the per-variable environment cleaning in `src/superclaude/cli/engine/worker.py`.
- Do not switch on `engine tick` (no crontab line, no automation change) and do not switch the ask-net automation on. No task starts a paid or live Orca session; every test uses fakes.
- Never pass Orca link flags; any pull request goes only to IronbellyOrg/IronClaude.
- The seven fixes are independent; keep each one a separate commit-sized change. A change to the retry bound (D1) or to the degraded classification (D2) is out of scope: only the owner's answer is recorded here.
- Edit only `src/superclaude/`, `tests/` and `docs/`; never stage or edit `.claude/` copies.

Start sha: 46a49b4101500ef3cdde181fe22c2875498f4d4e
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/asks/relay.py b/src/superclaude/cli/asks/relay.py
index 76ed830df..caaf004f3 100644
--- a/src/superclaude/cli/asks/relay.py
+++ b/src/superclaude/cli/asks/relay.py
@@ -5,8 +5,10 @@ coverage unknown, or the scan failed), exit 1 means a complete scan found nothin
 error fails open (exit 0), so a broken scan never looks like "nothing to relay". ``send`` relays
 each unrelayed ask to the Run's coordinator with ``orca orchestration send --to run:<id> --type
 status`` (``escalation`` is refused for a sender that is not an active Dispatch: live paid run,
-``sender_not_assignee``). Both record the time of a complete scan in the run ledger (``last_scan_at``), which
-the sweep report shows and flags when it is older than the delivery limit.
+``sender_not_assignee``). ``send`` records the time of a complete scan in the run ledger
+(``last_scan_at``); ``check`` records it only when it exits 1, because then no ``send`` follows
+(issue 1324 item d). The sweep report shows that time and flags it when it is older than the
+delivery limit.
 """
 
 from __future__ import annotations
@@ -377,9 +379,11 @@ def check(
         payload, complete, _ = _scan(sweep, ledger_file, now)
         if payload is None:
             return 0
-        if complete:
-            run_ledger.record_scan(run_ledger_file, now)
         pending = store.pending_relays(ledger_file, now, single_run(payload))
+        if complete and not pending:
+            # The one case where check exits 1 and no send follows. With asks pending the send
+            # pass stamps the time itself, so the safety net never looks healthy before a send.
+            run_ledger.record_scan(run_ledger_file, now)
         return 0 if (pending or not complete) else 1
     except (LockTimeout, OSError, ValueError, KeyError, TypeError):
         return 0  # fail open: an error is never "nothing to relay"
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 78f872f9b..340e4e51a 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -940,3 +940,22 @@ def test_a_relay_from_another_checkout_cannot_close_this_roots_transcript_ask(
         relay.check(NOW, ledger_file, run_file, sweep_of(payload_for(root_a, []))) == 1
     )
     assert row_of(ledger_file)["resolution"] == "reply_observed"
+
+
+# --- issue 1324 item (d): check stamps last_scan_at only when no send follows --------------------
+
+
+def test_check_with_a_pending_ask_records_no_scan_time_and_send_then_records_it(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    payload = payload_of(tmp_path, [an_ask()])
+    # a complete scan with one unrelayed ask: check exits 0 and must not claim a healthy net
+    assert relay.check(NOW, ledger_file, run_file, sweep_of(payload)) == 0
+    assert run_ledger.last_scan(run_file) is None
+    # the send pass that follows records the time after its own complete scan
+    summary = relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload), lambda *a: (True, "m")
+    )
+    assert summary["last_scan_recorded"] is True
+    assert run_ledger.last_scan(run_file) == NOW


Codegraph context: index_state: fresh; checked_at: 2026-12-13T03:31:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1324; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1324. Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff (context only): Callers of `relay.check`: `AsksModule.process` in src/superclaude/cli/asks/module.py (unchanged signature and exit codes), tests/asks/test_asks.py, tests/asks/test_failclosed_sentinels.py (the single try with five classes is unchanged; the LockTimeout-from-record_scan case still reaches record_scan for a complete empty scan), tests/sweep/test_relay_contract.py; all ran and pass. Readers of last_scan_at (net_status, sweep report) read the Run ledger only; docs that describe the stamping are Task 8. No dependent outside the touched files was found whose behaviour the change breaks.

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
