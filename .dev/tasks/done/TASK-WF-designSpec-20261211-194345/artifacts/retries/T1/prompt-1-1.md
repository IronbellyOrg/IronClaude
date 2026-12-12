ee4a6eea5567eb61178016c5b559014ef599a936
Review one task for spec compliance.

Task brief: ## Task 1: Add `_status_tail` and give the three status helpers the captured tail

Edit `src/superclaude/cli/issue_watch/cycle.py` (design sections 3.2 and 3.3 of `./source.md`).

Add module-level `_status_tail(log)` just before `_streak_for`. For `log is None` it returns `audit.AuditTail((), 0, (), False, None)`. Otherwise it returns `log.read_tail()`; an `OSError`, `ValueError` or `RecursionError` gives `audit.AuditTail((), 0, (), False, "audit_unreadable")`; any other exception propagates; the read is never retried.

Change `_streak_for` (line 2293), `_last_skip_reasons` (line 2315) and `_roles_warning` (line 2338) to take a parameter named `tail` (an `audit.AuditTail`) instead of a log, and remove their `None` checks and try/except blocks. `_streak_for` passes `tail.lines`, `tail.skipped`, `tail.files_read`, `tail.exhausted` and `tail.read_error` to `cycle_streak` exactly as today. `_last_skip_reasons` gains `type(reason) is str` before the `audit.REASON_TABLE.get(reason, ...)` lookup (line 2332) and otherwise keeps its rules (newest skip per issue, dry runs included). `_roles_warning` keeps its settle logic.

In `status_report` (line 2366) insert `tail = _status_tail(audit)` after `kept = read_prompts(...)` (line 2402) and before `stale: list[dict] = []` (line 2403). Replace `_last_skip_reasons(audit)` (line 2456), `_streak_for(audit)` (line 2468) and `_roles_warning(audit)` (line 2469) with calls on `tail`. Keep the signature and the parameter name `audit`. Add no new report key in this task.

Update the one other caller, `tests/issue_watch/test_cycle.py` line 9143, from `cycle._roles_warning(log)` to `cycle._roles_warning(log.read_tail())` with the same expected value.

Covers: REQ-1105006

Acceptance criteria:
- T1.AC1: `status_report` calls `AuditLog.read_tail` once per call when an audit log is given, with or without a pending retry, and not at all when `audit` is None or when the store read raises `StoreError` (the existing `test_status_report_reads_the_store_first_so_a_store_error_wins` at `tests/issue_watch/test_cycle.py` line 7333 passes unedited).
- T1.AC2: The existing status tests pass unedited: the error tests at `tests/issue_watch/test_cycle.py` lines 7345, 7362 and 7378 (injected open error and read error give `cycle_streak.evidence` `error`, a `RuntimeError` still propagates), the streak tests at lines 7294, 7300 and 7311, and the status tests of `tests/issue_watch/test_cli.py`.
- T1.AC3: The report has the same ten keys and values as before; the existing read budget and rotation boundary are unchanged because `read_tail()` is still called without arguments.
- T1.AC4: `_streak_for`, `_last_skip_reasons` and `_roles_warning` do no I/O and none has a parameter named `audit`; `status_report` is their only production caller, and a Grep for the three names across `src/` and `tests/` finds no other caller than the test updated here.
(AC ids: T1.AC1, T1.AC2, T1.AC3, T1.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: ee4a6eea5567eb61178016c5b559014ef599a936
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index e784f898e..5a6be42d6 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -2290,19 +2290,23 @@ def _remember_prompt(state_dir: Path, n: int, prompt: str) -> None:
         pass
 
 
-def _streak_for(audit: audit.AuditLog | None) -> CycleStreak:
-    """Return the ``cycle_streak`` of the audit log tail; never raise for a read.
+def _status_tail(log: audit.AuditLog | None) -> audit.AuditTail:
+    """The one audit tail read of a ``status_report`` call; never raise for a read.
 
-    ``audit`` is ``None`` for the default streak (no evidence). ``OSError``,
-    ``ValueError`` and ``RecursionError`` become ``evidence: "error"``; any other
-    exception is a programming error and surfaces.
+    ``log`` is ``None`` for an empty tail with no evidence. ``OSError``,
+    ``ValueError`` and ``RecursionError`` become ``read_error: "audit_unreadable"``;
+    any other exception is a programming error and surfaces. One call, never retried.
     """
-    if audit is None:
-        return cycle_streak(())
+    if log is None:
+        return audit.AuditTail((), 0, (), False, None)
     try:
-        tail = audit.read_tail()
+        return log.read_tail()
     except (OSError, ValueError, RecursionError):
-        return cycle_streak((), read_error="audit_unreadable")
+        return audit.AuditTail((), 0, (), False, "audit_unreadable")
+
+
+def _streak_for(tail: audit.AuditTail) -> CycleStreak:
+    """Return the ``cycle_streak`` of the captured audit tail; no I/O."""
     return cycle_streak(
         tail.lines,
         skipped=tail.skipped,
@@ -2312,43 +2316,31 @@ def _streak_for(audit: audit.AuditLog | None) -> CycleStreak:
     )
 
 
-def _last_skip_reasons(log: audit.AuditLog | None) -> dict[int, str]:
+def _last_skip_reasons(tail: audit.AuditTail) -> dict[int, str]:
     """Issue number to the reason of its newest ``skip`` decision in the audit tail.
 
-    Read-only; an unreadable tail reads as none (same errors as ``_streak_for``).
+    Pure: no I/O. An unreadable or empty tail has no lines and reads as none.
     """
-    if log is None:
-        return {}
-    try:
-        tail = log.read_tail()
-    except (OSError, ValueError, RecursionError):
-        return {}
     out: dict[int, str] = {}
     for item in tail.lines:  # oldest first, so a later line wins
         reason, issue = item.get("reason"), item.get("issue")
         if (
             item.get("kind") == "decision"
             and type(issue) is int
+            and type(reason) is str
             and audit.REASON_TABLE.get(reason, ("",))[0] == "skip"
         ):
             out[issue] = reason
     return out
 
 
-def _roles_warning(log: audit.AuditLog | None) -> dict | None:
+def _roles_warning(tail: audit.AuditTail) -> dict | None:
     """The newest ``approver_roles_unreadable`` warning of the last cycle, or None.
 
     The warning is written before its cycle's ``cycle`` line: a warning still
     pending at the end belongs to a cycle in progress; a ``cycle`` line settles it,
-    and a cycle with no such warning clears the last one. Same errors as
-    ``_last_skip_reasons``.
+    and a cycle with no such warning clears the last one. Pure: no I/O.
     """
-    if log is None:
-        return None
-    try:
-        tail = log.read_tail()
-    except (OSError, ValueError, RecursionError):
-        return None
     pending = settled = None
     for item in tail.lines:  # oldest first
         kind = item.get("kind")
@@ -2400,6 +2392,7 @@ def status_report(
     next_at = doc.next_permitted_at
     orca = _retry_orca(which)
     kept = read_prompts(getattr(store, "state_dir", Path("/nonexistent")))
+    tail = _status_tail(audit)
     stale: list[dict] = []
     retry: list[dict] = []
     pending_items: dict[int, dict] = {}
@@ -2453,7 +2446,7 @@ def status_report(
             if retry_state == "pending":
                 pending_items[n] = retry[-1]
     if pending_items:  # D-11: the issue's last skip reason in the audit tail
-        skips = _last_skip_reasons(audit)
+        skips = _last_skip_reasons(tail)
         for n, item in pending_items.items():
             item["retry_reason"] = skips.get(n)
     return {
@@ -2465,8 +2458,8 @@ def status_report(
         "day_cap_used": record.day_cap_count(doc, now),
         "stale": stale,
         "retry": retry,
-        "cycle_streak": _streak_for(audit).as_json(),
-        "approver_roles_warning": _roles_warning(audit),
+        "cycle_streak": _streak_for(tail).as_json(),
+        "approver_roles_warning": _roles_warning(tail),
     }
 
 

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 34904a379..c8d241cc1 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -9140,7 +9140,10 @@ def test_status_roster_warning_pending_cycle_in_progress__t_status(tmp_state):
             role_read_kind="gh_timeout",
         )
     )
-    assert cycle._roles_warning(log) == {"role_read_kind": "gh_timeout", "wait_s": None}
+    assert cycle._roles_warning(log.read_tail()) == {
+        "role_read_kind": "gh_timeout",
+        "wait_s": None,
+    }
 
 
 def test_read_prompts_is_public_and_the_private_name_is_gone__i770(tmp_state):

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep of `\b<name>\b` over **/*.py, call sites Read): for `_streak_for`, `_last_skip_reasons`, `_roles_warning` (parameter changed from a log to an `audit.AuditTail`) and the new `_status_tail`, every reference is inside the touched files: `status_report` (cycle.py lines 2395, 2449, 2461, 2462) and the one test call at tests/issue_watch/test_cycle.py:9143. No dependent lies outside the touched set. Codegraph callers agreed (status_report, and the test for `_roles_warning`).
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
