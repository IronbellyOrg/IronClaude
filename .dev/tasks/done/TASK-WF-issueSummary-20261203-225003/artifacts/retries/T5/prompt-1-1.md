d6299e5f1bebef85d535d1bcba85d1ef9a7974b3
Review one task for spec compliance.

Task brief: ## Task 5: Add cycle.slo_report that reads the audit set and the store and reduces them

Depends on: Task 3

Change `src/superclaude/cli/issue_watch/cycle.py`, in the Part 3 block next to `slo_numbers` (line 2343) and `status_report` (line 2092). Add `slo_report(store: Store, audit: audit.AuditLog, now: datetime, *, budget_bytes: int | None = None) -> dict` following the pattern of `status_report`: read the store with `_read_store_doc` (raises `StoreError` first, so a store error wins before the audit log is touched), read `audit.read_history()` (passing `budget_bytes` through when it is not None, so a test can cut the read with a small budget; the verb of Task 7 never passes it), catch `OSError`, `ValueError` and `RecursionError` the way `_streak_for` does (line 2030) and turn them into `read_error: "audit_unreadable"`, then call `slo_numbers(tail.lines, doc, now)`. The dict holds the four fields of `SloNumbers` under their own names, `window_days` (from `_SLO_WINDOW`), `lines_read`, `skipped_lines`, `files_read`, `oldest_line_ts` (the earliest `ts` among the lines read, or null) and an `evidence` word with its own rule (B-1): `error` when the reader set `read_error`; else `missing` when no audit file was read; else `limited` when the reader reported `exhausted` (the budget cut a file before its start); else `complete`. The word `short` does not exist for this report. A reader thus knows when the budget cut the seven-day window. Only typed scalars and file names are returned. `slo_numbers` itself is not changed.

Acceptance criteria (ids added):
T5.AC1: `slo_report` returns the same four numbers as `slo_numbers` for the same lines (checked against the fixture of `tests/issue_watch/test_slo_helper.py`).
T5.AC2: With no audit file at all it returns the four fields as `None, None, None` plus the store's stale count, `evidence: "missing"`, and raises nothing; with an unreadable audit file it returns `evidence: "error"` and `read_error: "audit_unreadable"`.
T5.AC3: An unreadable or missing store raises `StoreError` before any audit file is opened.
T5.AC4: `cycle.py` does not import `click` or `cli` (the rule in `tests/issue_watch/test_module_boundaries.py`), and `slo_report` writes no file and takes no lock.
T5.AC5: The callers of `slo_numbers` named in `tests/issue_watch/test_slo_helper.py` (lines 159, 380 to 438) keep working without edits.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: d6299e5f1bebef85d535d1bcba85d1ef9a7974b3
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index bab78f14a..cc41569cc 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -2390,6 +2390,66 @@ def slo_numbers(lines: Iterable[dict], doc: StoreDoc, now: datetime) -> SloNumbe
     )
 
 
+def slo_report(
+    store: Store,
+    audit: audit.AuditLog,
+    now: datetime,
+    *,
+    budget_bytes: int | None = None,
+) -> dict:
+    """Return the SLO report: the four numbers plus how complete their evidence is.
+
+    Reads the store first (``StoreError`` before any audit file is opened), then the
+    whole audit rotation set through ``audit.read_history`` (``budget_bytes``
+    overrides its default budget; a test uses it to cut the read). Reads local files
+    only: no lock, no write, no probe, no ``gh``. Only typed scalars and file names
+    are returned, never issue text. An unreadable audit log never raises: it shows
+    as ``read_error``.
+
+    ``evidence``: ``error`` when the reader set ``read_error``; else ``missing``
+    when no audit file was read; else ``limited`` when the budget cut a file before
+    its start; else ``complete``. ``window_days`` is the window of the exit-0 share
+    only: the p95 wait and the claimed share use every launched line read.
+    ``oldest_line_ts`` is the earliest ``ts`` that parses, or None.
+    """
+    doc = _read_store_doc(store)
+    lines: tuple[dict, ...] = ()
+    skipped, files_read, exhausted, read_error = 0, (), False, None
+    try:
+        if budget_bytes is None:
+            tail = audit.read_history()
+        else:
+            tail = audit.read_history(budget_bytes=budget_bytes)
+    except (OSError, ValueError, RecursionError):
+        read_error = "audit_unreadable"
+    else:
+        lines, skipped, files_read = tail.lines, tail.skipped, tail.files_read
+        exhausted, read_error = tail.exhausted, tail.read_error
+    numbers = slo_numbers(lines, doc, now)
+    stamps = [t for t in (_line_time(ln, "ts") for ln in lines) if t is not None]
+    if read_error is not None:
+        evidence = "error"
+    elif not files_read:
+        evidence = "missing"
+    elif exhausted:
+        evidence = "limited"
+    else:
+        evidence = "complete"
+    return {
+        "approval_to_launch_p95_s": numbers.approval_to_launch_p95_s,
+        "cycle_exit0_share": numbers.cycle_exit0_share,
+        "claimed_within_lease_share": numbers.claimed_within_lease_share,
+        "stale_count": numbers.stale_count,
+        "window_days": _SLO_WINDOW.days,
+        "lines_read": len(lines),
+        "skipped_lines": skipped,
+        "files_read": list(files_read),
+        "oldest_line_ts": format_utc(min(stamps)) if stamps else None,
+        "evidence": evidence,
+        "read_error": read_error,
+    }
+
+
 # The closed list of W6 verdict codes, in the order of the rule table (design 7.1).
 SHADOW_CODES = (
     "unknown_reason",


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: slo_report is a new symbol with no callers yet (Task 6 adds tests, Task 7 adds the verb). slo_numbers is not changed; its callers (tests/issue_watch/test_slo_helper.py:152, :352, :385, :396, :401, :426) are unaffected. The parameter name `audit` shadows the module `audit` inside slo_report, as it already does in status_report (cycle.py:2092); the body does not use the module.
Orchestrator smoke run (script /tmp/impl820/smoke5.py, real FileStore and the five-file fixture of tests/issue_watch/test_slo_helper.py; Task 6 writes the real tests): the report's four numbers equal cycle.slo_numbers on the same lines (cycle_exit0_share 0.7, stale_count 3, p95 and claimed share None on that fixture); evidence "complete" with all five files and lines_read 40; with budget_bytes=600 evidence is "limited"; with no audit file evidence is "missing", nothing is created in the state directory; with no store file StoreError(store_missing) is raised and the state directory stays empty. cycle.py still imports neither click nor cli (tests/issue_watch/test_module_boundaries.py passes: 963 tests passed over test_slo_helper, test_module_boundaries and test_cycle).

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
