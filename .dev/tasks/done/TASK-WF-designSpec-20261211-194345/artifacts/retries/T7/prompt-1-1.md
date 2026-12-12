5d56b0b228231a0a88c71dd28d33b1e2f23ce764
Review one task for spec compliance.

Task brief: ## Task 7: Add `last_discovery` and `skip_counts` to `status_report`

Depends on: Task 6

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `status_report` (line 2366) unpack `last_discovery, skip_counts = _tail_facts(tail)` after the entry loop and add both to the returned dict, so the report has twelve keys. `status_report` must not mention the module name `audit` in its body beyond passing its own parameter to `_status_tail`. Update the docstring: one read through `_status_tail`, the two new keys, and the evidence tokens. The signature and the parameter name `audit` do not change.

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105006

Acceptance criteria:
- T7.AC1: `status_report` returns the ten existing keys unchanged plus `last_discovery` and `skip_counts`; with the two new keys removed, the dictionary equals what the code returned before this plan for every existing status test.
- T7.AC2: With no audit file or `audit=None` the objects are `{"count": null, "evidence": "missing", "sample": "unknown", "warning": null}` and `{"by_reason": null, "evidence": "missing", "ignored_lines": 0}`; with a real log holding a skip decision and a cycle line with a sample both objects are filled (no `AttributeError` from the name `audit`).
- T7.AC3: Health, `cycle_streak` and exit selection in `status_command` (`cli.py` line 230) are unchanged: a count of 85, many skips and `limited` or `partial` evidence on a healthy store still exits 0.
- T7.AC4: Reading status creates no audit file and writes nothing.
(AC ids: T7.AC1, T7.AC2, T7.AC3, T7.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 5d56b0b228231a0a88c71dd28d33b1e2f23ce764
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 565919655..6ac5feb65 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -2476,15 +2476,20 @@ def status_report(
     ``argv`` is ``None`` rather than a guessed command.
 
     Reads local files only: ``dispatch.json``, the ``DISABLED`` mtime, the kept
-    prompts beside the store and, through ``audit.read_tail``, the bounded tail of
-    ``audit.jsonl`` and ``audit.jsonl.1`` for the ``cycle_streak`` key. No lock,
-    no write, no probe, no ``gh``; the audit read creates and changes no file.
-    ``audit`` may be ``None`` (the key then holds the default streak). Only typed
-    scalars are returned, never issue text. An unreadable store raises
-    ``StoreError`` before the audit log is touched; an unreadable audit log
-    never raises, it shows as ``cycle_streak.read_error``. The retry argv uses
-    the first ``_ORCA_CLIS`` name ``which`` resolves; with none resolved it uses
-    the bare first name and does not raise (OQ-50).
+    prompts beside the store and, through one ``_status_tail`` read, the bounded
+    tail of ``audit.jsonl`` and ``audit.jsonl.1``. That one tail feeds the
+    ``cycle_streak`` key, the retry reasons, ``approver_roles_warning`` and the two
+    objects ``last_discovery`` (the newest discovery count, its sample, a warning at
+    ``DISCOVERY_WARN`` or more) and ``skip_counts`` (skip decisions per reason, and
+    the lines ignored). Both objects carry one evidence token: ``error``,
+    ``missing``, ``partial``, ``limited`` or ``complete``. No lock, no write, no
+    probe, no ``gh``; the audit read creates and changes no file. ``audit`` may be
+    ``None`` (the keys then hold the default streak and the ``missing`` objects).
+    Only typed scalars are returned, never issue text. An unreadable store raises
+    ``StoreError`` before the audit log is touched; an unreadable audit log never
+    raises, it shows as ``cycle_streak.read_error`` and the ``error`` token. The
+    retry argv uses the first ``_ORCA_CLIS`` name ``which`` resolves; with none
+    resolved it uses the bare first name and does not raise (OQ-50).
     """
     doc = _read_store_doc(store)
     last = doc.last_completed_cycle_at
@@ -2553,6 +2558,7 @@ def status_report(
         skips = _last_skip_reasons(tail)
         for n, item in pending_items.items():
             item["retry_reason"] = skips.get(n)
+    last_discovery, skip_counts = _tail_facts(tail)
     return {
         "healthy": age is not None and age <= HEALTH_AGE_S,
         "last_completed_cycle_age_seconds": age,
@@ -2564,6 +2570,8 @@ def status_report(
         "retry": retry,
         "cycle_streak": _streak_for(tail).as_json(),
         "approver_roles_warning": _roles_warning(tail),
+        "last_discovery": last_discovery,
+        "skip_counts": skip_counts,
     }

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep of `status_report(` over src/: one production caller): `status_command` at src/superclaude/cli/issue_watch/cli.py:220 passes the report to `_print_status` (cli.py:160, reads keys by name) and to `json.dumps(report, sort_keys=True)` for `--json`; it decides its exit code from `report["healthy"]` and `report["cycle_streak"]["alert"]` only, neither changed. The report gains two keys, so a test that compares the whole key set is a dependent outside the touched set: `test_status_json_has_exactly_the_design_fields` in tests/issue_watch/test_cli.py (the plan assigns its update to a later task). The text output of `_print_status` is unchanged by this diff.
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
