cbf1c07a2b5cfa17032055edd213c6dd004a85e2
Review one task for spec compliance.

Task brief: ## Task 6: Test slo_report in test_slo_helper.py

Depends on: Task 5

Add tests to `tests/issue_watch/test_slo_helper.py` using its helpers (`_write_rotated`, `_cycle_lines`, `_doc`, `_stale_entries`, `NOW`). Write the five-file fixture to a temporary state directory with a real `FileStore` document, call `cycle.slo_report` with `audit.AuditLog(tmp_path)`, and compare with literals worked out by hand in a comment beside the fixture, as the module docstring requires. Update the module docstring and the test `test_read_tail_lines_feed_slo_numbers_like_hand_parsed_lines` only if their wording becomes false (the test itself stays).

Acceptance criteria (ids added):
T6.AC1: A fixture spread over all five files (the `_slo` spread of that file) gives the four hand-computed numbers through `slo_report`, and `evidence` is `complete` (B-1: every file read from its start, `exhausted` false).
T6.AC2: A fixture whose oldest file is cut by a small `budget_bytes` passed to `slo_report` gives `evidence: "limited"` (B-1: `exhausted` true), and the numbers are those of the lines that were read (hand-computed).
T6.AC3: The missing-audit, unreadable-audit, missing-store and unreadable-store cases of Task 5 each have a test; the two store cases assert that `StoreError` is raised and that no audit file was opened.
T6.AC4: The existing test `test_read_tail_lines_feed_slo_numbers_like_hand_parsed_lines` still passes unchanged.
T6.AC5: `uv run pytest tests/issue_watch/test_slo_helper.py -v` passes.
Global constraints: - The seven-day review itself is not part of this plan: it needs the first live enable, and `docs/designs/issue-watcher-live-test.md` still records U5, U9 and U11 as NOT RUN. No task sets an enable date, changes `enabled`, or edits that live-test record (the agent that runs the live test writes it).
- Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date. This plan builds the reader as a new read-only verb `issue-watch slo` over a function `cycle.slo_report`, so the owner's later choice of a `status` field instead changes only the CLI wrapper of Task 7. Documents say these decisions are open; no document states them as decided.
- `AuditLog.read_tail` keeps its current default behavior (budget `STATUS_TAIL_BYTES`, only `audit.jsonl` and `audit.jsonl.1` opened) for `status`, which a poller runs every cycle: the larger budget and the older files are reached only through the new entry point of Task 3.
- Output of the new code carries typed scalars only (counts, shares, seconds, file names of the audit set, closed words), never issue text, as `tests/issue_watch/test_no_text.py` requires.
- The review result is recorded by a person as an issue comment or a ledger line; no code in this plan writes to GitHub, and the keep-or-switch-off decision is given by the owner in chat.
- No path under `.claude/` is changed, and the gate `launch.AUTO_RETRY_ALLOWED` stays as it is.
Start sha: cbf1c07a2b5cfa17032055edd213c6dd004a85e2
Diff against the start snapshot: diff --git a/tests/issue_watch/test_slo_helper.py b/tests/issue_watch/test_slo_helper.py
index 956d97299..11dca6099 100644
--- a/tests/issue_watch/test_slo_helper.py
+++ b/tests/issue_watch/test_slo_helper.py
@@ -1,15 +1,20 @@
-"""Tests for ``cycle.slo_numbers``: NFR-013's four SLO numbers (plan step 6.9, AC-24).
-
-Every case writes a synthetic ``audit.jsonl.4`` to ``audit.jsonl`` (oldest
-first) under ``tmp_path``, reads it back the way an operator script would (one
-``json.loads`` per line, text that is not JSON dropped) and reduces it with a
-hand-built ``StoreDoc``. Every expected number is a literal worked out by hand
-in the comment beside the fixture; none is computed with the code under test.
+"""Tests for ``cycle.slo_numbers`` and ``cycle.slo_report``: NFR-013's four SLO
+numbers (plan step 6.9, AC-24; the report is issue 820).
+
+Every ``slo_numbers`` case writes a synthetic ``audit.jsonl.4`` to
+``audit.jsonl`` (oldest first) under ``tmp_path``, reads it back the way an
+operator script would (one ``json.loads`` per line, text that is not JSON
+dropped) and reduces it with a hand-built ``StoreDoc``. The ``slo_report`` cases
+at the end of the file instead write a real store file with ``record.init_state``
+and read the audit files through ``AuditLog.read_history``. Every expected number
+is a literal worked out by hand in the comment beside the fixture; none is
+computed with the code under test.
 """
 
 from __future__ import annotations
 
 import json
+from dataclasses import replace
 from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
@@ -438,3 +443,187 @@ def test_read_tail_lines_feed_slo_numbers_like_hand_parsed_lines(tmp_path):
     assert cycle.slo_numbers(tail.lines, doc, NOW) == cycle.slo_numbers(
         _read_log(tmp_path), doc, NOW
     )
+
+
+# -- slo_report: the reader of the four numbers (issue 820) ---------------------
+
+REPORT_KEYS = {
+    "approval_to_launch_p95_s",
+    "cycle_exit0_share",
+    "claimed_within_lease_share",
+    "stale_count",
+    "window_days",
+    "lines_read",
+    "skipped_lines",
+    "files_read",
+    "oldest_line_ts",
+    "evidence",
+    "read_error",
+}
+
+
+def _make_store(state_dir: Path, entries: list[record.Entry]) -> record.FileStore:
+    """A real store file whose entries pass the store's own validation."""
+    store = record.init_state(state_dir, _ago(days=60))
+    stored = {
+        e.issue: replace(e, consumed_at=e.updated_at, pending_at=e.updated_at)
+        for e in entries
+    }
+    store.save(replace(store.load(), entries=stored))
+    return store
+
+
+def _spread(tmp_path: Path, lines: list[dict]) -> None:
+    """Spread ``lines`` over all five files in time order."""
+    ordered = sorted(lines, key=lambda ln: ln["ts"])
+    n = len(ordered)
+    _write_rotated(tmp_path, [ordered[k * n // 5 : (k + 1) * n // 5] for k in range(5)])
+
+
+def test_slo_report_gives_the_four_numbers_and_complete_evidence(tmp_path):
+    t = _ago(hours=5)
+    lines = _cycle_lines() + [
+        _launched(31, t, 120),
+        _claimed(31, t + timedelta(minutes=20)),  # in time
+        _launched(32, t + timedelta(minutes=1), 600),
+        _claimed(32, t + timedelta(minutes=70)),  # 69 min after launch: late
+        _launched(33, t + timedelta(minutes=2), 1800),  # never claimed
+    ]
+    _spread(tmp_path, lines)
+    store = _make_store(tmp_path, _stale_entries())
+
+    report = cycle.slo_report(store, audit.AuditLog(tmp_path), NOW)
+
+    # The four numbers are those of test_the_four_numbers_from_one_rotated_fixture_log:
+    # (a) waits 120, 600, 1800 give 1800 s, (b) 7 of 10 counted cycles, (c) 1 of 3
+    # launches claimed in time, (d) issues 1, 2 and 9 are stale.
+    assert set(report) == REPORT_KEYS
+    assert report["approval_to_launch_p95_s"] == 1800.0
+    assert report["cycle_exit0_share"] == 0.7
+    assert report["claimed_within_lease_share"] == pytest.approx(1 / 3)
+    assert report["stale_count"] == 3
+    # 40 fixture lines and 5 launched or claimed lines, none damaged, all five
+    # files read from their start. The oldest line is the cycle 10 days ago.
+    assert report["window_days"] == 7
+    assert report["lines_read"] == 45
+    assert report["skipped_lines"] == 0
+    assert report["files_read"] == list(LOG_NAMES)
+    assert report["oldest_line_ts"] == "2026-10-28T12:00:00Z"
+    assert report["evidence"] == "complete"
+    assert report["read_error"] is None
+    assert json.loads(json.dumps(report)) == report  # plain JSON scalars only
+
+
+def test_slo_report_with_a_cut_read_says_limited_and_reduces_what_was_read(tmp_path):
+    older = [_launched(41, _ago(hours=30), 900)]  # never claimed
+    current = [
+        _launched(42, _ago(hours=5), 300),
+        _claimed(42, _ago(hours=4, minutes=50)),  # in time
+        _cycle(_ago(hours=2)),  # exit 0
+        _cycle(_ago(hours=1), 3, "gh_timeout"),  # failure
+    ]
+    _write_rotated(tmp_path, [older, current])  # ``.1`` and the current file
+    store = _make_store(tmp_path, _stale_entries())
+    log = audit.AuditLog(tmp_path)
+    budget = (tmp_path / "audit.jsonl").stat().st_size  # exactly the current file
+
+    cut = cycle.slo_report(store, log, NOW, budget_bytes=budget)
+    full = cycle.slo_report(store, log, NOW)
+
+    # Cut: only the four current lines were read. Wait 300 s; 1 of 2 counted cycles
+    # exit 0 is 0.5; launch 42 claimed in time is 1 of 1; three stale entries.
+    assert cut["evidence"] == "limited"
+    assert cut["lines_read"] == 4
+    assert cut["files_read"] == ["audit.jsonl"]
+    assert cut["oldest_line_ts"] == "2026-11-07T07:00:00Z"
+    assert cut["approval_to_launch_p95_s"] == 300.0
+    assert cut["cycle_exit0_share"] == 0.5
+    assert cut["claimed_within_lease_share"] == 1.0
+    assert cut["stale_count"] == 3
+    assert cut["read_error"] is None
+    # Full read adds launch 41: waits 300 and 900 give 900 s; claimed 1 of 2.
+    assert full["evidence"] == "complete"
+    assert full["lines_read"] == 5
+    assert full["files_read"] == ["audit.jsonl.1", "audit.jsonl"]
+    assert full["approval_to_launch_p95_s"] == 900.0
+    assert full["claimed_within_lease_share"] == 0.5
+
+
+def test_slo_report_without_any_audit_file_says_missing_and_creates_nothing(tmp_path):
+    store = _make_store(tmp_path, _stale_entries())
+    before = sorted(p.name for p in tmp_path.iterdir())
+
+    report = cycle.slo_report(store, audit.AuditLog(tmp_path), NOW)
+
+    assert report["approval_to_launch_p95_s"] is None
+    assert report["cycle_exit0_share"] is None
+    assert report["claimed_within_lease_share"] is None
+    assert report["stale_count"] == 3  # from the store alone
+    assert report["evidence"] == "missing"
+    assert report["lines_read"] == 0
+    assert report["files_read"] == []
+    assert report["oldest_line_ts"] is None
+    assert report["read_error"] is None
+    assert sorted(p.name for p in tmp_path.iterdir()) == before
+
+
+def test_slo_report_with_an_unreadable_audit_file_says_error(tmp_path):
+    store = _make_store(tmp_path, _stale_entries())
+    (tmp_path / "audit.jsonl").mkdir()  # opening it for reading raises OSError
+
+    report = cycle.slo_report(store, audit.AuditLog(tmp_path), NOW)
+
+    assert report["evidence"] == "error"
+    assert report["read_error"] == "audit_unreadable"
+    assert report["files_read"] == []
+    assert report["approval_to_launch_p95_s"] is None
+    assert report["stale_count"] == 3
+
+
+def test_slo_report_catches_an_oserror_raised_by_the_reader(tmp_path, monkeypatch):
+    store = _make_store(tmp_path, _stale_entries())
+
+    def broken(self, **kwargs):
+        raise OSError("disk gone")
+
+    monkeypatch.setattr(audit.AuditLog, "read_history", broken)
+
+    report = cycle.slo_report(store, audit.AuditLog(tmp_path), NOW)
+
+    assert report["evidence"] == "error"
+    assert report["read_error"] == "audit_unreadable"
+    assert report["lines_read"] == 0
+    assert report["stale_count"] == 3
+
+
+def _break_store(state_dir: Path, how: str) -> None:
+    path = state_dir / record.STORE_FILE
+    if how == "invalid":
+        path.write_bytes(b"{")
+    elif how == "unreadable":
+        path.mkdir()  # opening it for reading raises OSError
+
+
+@pytest.mark.parametrize(
+    ("how", "reason"),
+    [
+        ("missing", "store_missing"),
+        ("invalid", "store_invalid"),
+        ("unreadable", "store_invalid"),
+    ],
+)
+def test_slo_report_raises_store_error_before_any_audit_file_is_opened(
+    tmp_path, monkeypatch, how, reason
+):
+    _write_rotated(tmp_path, [[_cycle(_ago(hours=1))]])  # an audit file exists
+    _break_store(tmp_path, how)
+
+    def forbidden(self, **kwargs):
+        raise AssertionError("the audit log was read before the store")
+
+    monkeypatch.setattr(audit.AuditLog, "read_history", forbidden)
+
+    with pytest.raises(record.StoreError) as raised:
+        cycle.slo_report(record.FileStore(tmp_path), audit.AuditLog(tmp_path), NOW)
+
+    assert raised.value.reason == reason


Codegraph context
index_state: fresh
checked_at: 2026-12-04T02:04:33Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-820
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-820
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task only adds test code, one import and a rewritten module docstring in tests/issue_watch/test_slo_helper.py. No production symbol changed. The tests call cycle.slo_report (src/superclaude/cli/issue_watch/cycle.py:2393), added by Task 5.
Orchestrator checks: all 30 tests of the file pass (22 existing, 8 new). Mutation check: replacing `elif exhausted:` by `elif False:` in cycle.py fails test_slo_report_with_a_cut_read_says_limited_and_reduces_what_was_read (file restored byte for byte afterwards).
This is the second review of this task. The first review found no blocking finding; its only finding was a note that the module docstring was untrue for the new slo_report cases. The docstring has since been rewritten (the first 13 lines of the diff); nothing else changed.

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
