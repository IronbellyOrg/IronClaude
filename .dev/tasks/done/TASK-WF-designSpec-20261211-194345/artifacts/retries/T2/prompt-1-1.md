64ca5191b5231eb62e74d459b8b52b4168bb7813
Review one task for spec compliance.

Task brief: ## Task 2: Add tests for the single read, behaviour parity and the reason guard

Depends on: Task 1

Edit `tests/issue_watch/test_cycle.py`, next to the existing status tests (lines 7294 to 7388), reusing the helpers `_status_store` and `_bad_audit_line` that those tests use. Every case with a pending retry opens the retry gate for that test only through the existing `gate_open` fixture in the same file (it uses monkeypatch, so the shipped false value of the gate is restored after the test) and seeds the pending entry with the existing helper `_seed_unknown(tmp_state, world, n)`, with a `world` from the `gh_world` fixture; `_status_store` may still stamp the last completed cycle but creates no entry. The `now` passed to `status_report` is less than 24 hours after `_PENDING_AT`, the decision lines use the seeded issue number, and each such test first asserts that the issue's `retry_state` is `pending`, so a closed gate or an incomplete entry turns the test red instead of passing without reaching `_last_skip_reasons`. A test that loops over the four counting cases resets its counter between cases. (review finding M1)

Add `test_status_report_reads_the_tail_once`: a counting wrapper on `audit.AuditLog.read_tail` shows 1 call with a pending retry, 1 call without, 0 with `audit=None` and 0 when the store raises.

Add a spy test whose `read_tail` returns a different tail on each call: it must be called exactly once, and the streak, retry reason and roles warning of the report all come from the first tail.

Add a parity test over one hand-built tail that holds a three-bad-cycle streak, a skip decision for the issue of a pending retry (including a dry-run skip for that issue, which still counts for `retry_reason`), a pending and a settled `approver_roles_unreadable` warning and a dry-run cycle line; it asserts the legacy values literally.

Add a test with decision lines whose `reason` is `["x"]` and `{"a": 1}` (int `issue`) and a pending retry: `status_report` does not raise and `retry_reason` is null for that issue.

Covers: REQ-1105006, REQ-1105004

Acceptance criteria:
- T2.AC1: The counting wrapper test shows one `read_tail` call with a pending retry, one call without, no call with `audit=None` and no call when the store read raises, and fails if a second read is added. (review finding M2)
- T2.AC2: The different-tails spy test fails if any consumer reads the tail again.
- T2.AC3: The parity test pins the unchanged streak, `retry_reason`, roles-warning values and the dry-run asymmetry (dry-run skips still reach `retry_reason`).
- T2.AC4: The list and dict reason test shows that an unhashable reason no longer raises `TypeError` out of `status_report`, so unknown reasons cannot crash status.
- T2.AC5: `uv run pytest tests/issue_watch/test_cycle.py -v` passes.
(AC ids: T2.AC1, T2.AC2, T2.AC3, T2.AC4, T2.AC5)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 64ca5191b5231eb62e74d459b8b52b4168bb7813
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index c8d241cc1..d7ddb251b 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -7388,6 +7388,197 @@ def test_status_report_does_not_hide_a_programming_error_in_the_audit_read(
         cycle.status_report(store, audit.AuditLog(tmp_state.state_dir), FIXED_NOW)
 
 
+# ------------------------------------------------------------------------------
+# Issue 1105, Task 2: one audit tail read per status call, and the reason guard.
+# Every case with a pending retry opens the retry gate (the ``gate_open`` fixture
+# below) and seeds the entry with ``_seed_unknown``: the shipped gate is closed, so
+# without both the pending branch is never reached.
+# ------------------------------------------------------------------------------
+
+
+def _status_decision(i: int, issue: int, reason: str, *, dry_run: bool = False) -> dict:
+    return audit.decision_line(
+        ts="2026-11-07T12:00:00Z",
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{i:032x}",
+        dry_run=dry_run,
+        reason=reason,
+        issue=issue,
+    )
+
+
+def _status_roles_warning(i: int, kind: str, wait: int | None = None) -> dict:
+    return audit.warning_line(
+        ts="2026-11-07T12:00:00Z",
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{i:032x}",
+        dry_run=False,
+        reason="approver_roles_unreadable",
+        role_read_kind=kind,
+        wait_s=wait,
+    )
+
+
+def _pending_retry_item(report: dict, issue: int = 9) -> dict:
+    """The ``retry`` row of ``issue``; asserts the retry is pending first."""
+    (item,) = [r for r in report["retry"] if r["issue"] == issue]
+    assert item["retry_state"] == "pending"
+    return item
+
+
+def test_status_report_reads_the_tail_once(
+    tmp_path, tmp_state, gh_world, gate_open, monkeypatch
+):
+    world = gh_world()
+    now = FIXED_NOW + timedelta(seconds=120)
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(_bad_audit_line(1, 3, "gh_timeout"))
+    _seed_unknown(tmp_state, world, 9)
+    store = _status_store(tmp_state)
+    real_read_tail = audit.AuditLog.read_tail
+    calls: list[int] = []
+
+    def counting(self, **kwargs):
+        calls.append(1)
+        return real_read_tail(self, **kwargs)
+
+    monkeypatch.setattr(audit.AuditLog, "read_tail", counting)
+
+    _pending_retry_item(cycle.status_report(store, log, now))  # a pending retry
+    assert len(calls) == 1
+    calls.clear()  # the counter restarts for every case
+
+    tmp_state.save(replace(tmp_state.load(), entries={}))  # no retry at all
+    assert cycle.status_report(store, log, now)["retry"] == []
+    assert len(calls) == 1
+    calls.clear()
+
+    cycle.status_report(store, None, now)  # no audit log: nothing to read
+    assert calls == []
+
+    with pytest.raises(record.StoreError):  # the store is read first and wins
+        cycle.status_report(record.FileStore(tmp_path / "no-store"), log, now)
+    assert calls == []
+
+
+def test_status_report_feeds_every_consumer_from_the_one_tail_it_read(
+    tmp_state, gh_world, gate_open, monkeypatch
+):
+    world = gh_world()
+    _seed_unknown(tmp_state, world, 9)
+    store = _status_store(tmp_state)
+    files = ("audit.jsonl",)
+    first = audit.AuditTail(
+        (
+            _status_decision(1, 9, "not_approved"),
+            _bad_audit_line(2, 3, "gh_timeout"),
+            _status_roles_warning(3, "gh_timeout", 30),
+        ),
+        0,
+        files,
+        False,
+        None,
+    )
+    later = audit.AuditTail(
+        (
+            _status_decision(4, 9, "assigned_other"),
+            _bad_audit_line(5, 5, "rate_limited"),
+            _bad_audit_line(6, 7, "spawn_error"),
+            _status_roles_warning(7, "rate_limited", 99),
+        ),
+        0,
+        files,
+        False,
+        None,
+    )
+    tails = iter([first, later, later, later])
+    calls: list[int] = []
+
+    def spy(self, **kwargs):
+        calls.append(1)
+        return next(tails)
+
+    monkeypatch.setattr(audit.AuditLog, "read_tail", spy)
+    report = cycle.status_report(
+        store,
+        audit.AuditLog(tmp_state.state_dir),
+        FIXED_NOW + timedelta(seconds=120),
+    )
+    assert len(calls) == 1  # a consumer that read again would have got `later`
+    assert _pending_retry_item(report)["retry_reason"] == "not_approved"
+    assert (
+        report["cycle_streak"]
+        == cycle.cycle_streak(first.lines, files_read=files).as_json()
+    )
+    assert report["cycle_streak"]["count"] == 1
+    assert report["cycle_streak"]["last_bad_reason"] == "gh_timeout"
+    assert report["approver_roles_warning"] == {
+        "role_read_kind": "gh_timeout",
+        "wait_s": 30,
+    }
+
+
+def test_status_report_keeps_the_streak_retry_reason_and_roles_warning_values(
+    tmp_state, gh_world, gate_open
+):
+    world = gh_world()
+    _seed_unknown(tmp_state, world, 9)
+    store = _status_store(tmp_state)
+    log = audit.AuditLog(tmp_state.state_dir)
+    for line in (
+        audit.cycle_line(  # a dry-run cycle line, oldest
+            ts="2026-11-07T12:00:00Z",
+            host="test-host",
+            login="owner-login",
+            cycle_id=f"{0:032x}",
+            dry_run=True,
+            exit_code=0,
+            reason="cycle_complete",
+            gh_calls=1,
+            duration_ms=1,
+        ),
+        _bad_audit_line(1, 3, "gh_timeout"),
+        _status_decision(2, 9, "not_approved"),
+        _status_roles_warning(3, "rate_limited", 120),  # settled by the next cycle line
+        _bad_audit_line(4, 5, "rate_limited"),
+        _status_decision(5, 9, "assigned_other", dry_run=True),  # a dry-run skip
+        _bad_audit_line(6, 7, "spawn_error"),
+        _status_roles_warning(7, "gh_timeout"),  # pending: no cycle line follows
+    ):
+        log.append(line)
+    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
+    assert report["cycle_streak"] == {
+        "count": 3,
+        "alert": True,
+        "last_bad_reason": "spawn_error",
+        "window_complete": True,
+        "skipped_lines": 0,
+        "unknown_exits": 0,
+        "evidence": "complete",
+    }
+    # the newest skip of the issue wins, and a dry-run skip still counts for it
+    assert _pending_retry_item(report)["retry_reason"] == "assigned_other"
+    assert report["approver_roles_warning"] == {
+        "role_read_kind": "gh_timeout",
+        "wait_s": None,
+    }
+
+
+def test_status_report_ignores_a_list_or_dict_reason_for_a_pending_retry(
+    tmp_state, gh_world, gate_open
+):
+    world = gh_world()
+    _seed_unknown(tmp_state, world, 9)
+    store = _status_store(tmp_state)
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(dict(_status_decision(1, 9, "not_approved"), reason=["x"]))
+    log.append(dict(_status_decision(2, 9, "not_approved"), reason={"a": 1}))
+    report = cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
+    assert _pending_retry_item(report)["retry_reason"] is None
+
+
 # ==============================================================================
 # Issue 819, Task 9: the W11 recovery pass and the replay (source 4.2 to 4.7)
 #

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task adds only test code (four tests and three test helpers `_status_decision`, `_status_roles_warning`, `_pending_retry_item`) to tests/issue_watch/test_cycle.py, and reuses the existing `gate_open`, `_seed_unknown`, `_status_store`, `_bad_audit_line` and the `gh_world` fixture without changing them. No production symbol changed in this task, so there is no dependent outside the touched set.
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
