1c051dc70e72d634c3e06db323406e8074dff7d4
Review one task for spec compliance.

Task brief: ## Task 10: Add status-level tests over real audit files

Depends on: Task 9

Edit `tests/issue_watch/test_cycle.py`. Add tests that call `cycle.status_report` with a real `AuditLog` over files in the temporary state directory: an `audit.jsonl` larger than `STATUS_TAIL_BYTES` gives evidence `limited`; an `audit.jsonl` of exactly `STATUS_TAIL_BYTES` with no `.1` gives `limited` (the file is made of complete JSON object lines, each with a string `kind` and ending in a newline, totalling exactly `STATUS_TAIL_BYTES`, so that `torn` is false and `ignored_lines` is 0; review finding M5); a sample in `audit.jsonl.1` with a newer no-count cycle in `audit.jsonl` gives sample `previous`; a torn current ending gives `partial` and a verified-looking `{}` is never `complete`; a failure to open `audit.jsonl.1` after `audit.jsonl` was read gives `error` with the numbers read; a decision-only file gives non-null `by_reason` and `unknown` discovery; and the store-first rule still lets a store error win.

Covers: REQ-1105002, REQ-1105005

Acceptance criteria:
- T10.AC1: Each case asserts the exact `last_discovery` and `skip_counts` objects, including evidence, so budget-limited, torn and unreadable evidence is never reported as a complete zero count.
- T10.AC2: A retained sample older than a newer cycle without a count is labelled `previous`, never shown as a new count.
- T10.AC3: `uv run pytest tests/issue_watch/test_cycle.py -v` passes.
(AC ids: T10.AC1, T10.AC2, T10.AC3)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 1c051dc70e72d634c3e06db323406e8074dff7d4
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 30481fcf7..206db18d6 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -8010,6 +8010,189 @@ def test_no_file_read_gives_null_values_never_a_zero():
     assert skips == {"by_reason": None, "evidence": "missing", "ignored_lines": 0}
 
 
+# ------------------------------------------------------------------------------
+# Issue 1105, Task 10: ``status_report`` over real audit files in the state dir.
+# Every case asserts both objects exactly, evidence included.
+# ------------------------------------------------------------------------------
+
+_SKIPS_2_AND_1 = (
+    ("not_approved", 11),
+    ("not_approved", 12),
+    ("assigned_other", 13),
+)
+_BREAKDOWN_2_AND_1 = {"assigned_other": 1, "not_approved": 2}
+
+
+def _skip_lines(first: int = 1) -> list[dict]:
+    return [
+        _status_decision(first + k, issue, reason)
+        for k, (reason, issue) in enumerate(_SKIPS_2_AND_1)
+    ]
+
+
+def _write_audit(path: Path, *lines: dict, raw: bytes = b"") -> None:
+    path.write_bytes(b"".join(audit._encode(line) for line in lines) + raw)
+
+
+def _write_sized_audit(path: Path, size: int, *tail_lines: dict) -> None:
+    """``audit.jsonl`` of exactly ``size`` bytes: whole cycle lines with no count, then
+    ``tail_lines`` last. One filler line carries a longer ``host`` to take the remainder."""
+    tail = b"".join(audit._encode(line) for line in tail_lines)
+    base = len(audit._encode(_status_cycle(1)))
+    whole, extra = divmod(size - len(tail), base)
+    lines = [_status_cycle(i) for i in range(1, whole)]
+    lines.append(_status_cycle(whole, host="h" * (len("test-host") + extra)))
+    _write_audit(path, *lines)
+    with open(path, "ab") as handle:
+        handle.write(tail)
+    assert path.stat().st_size == size
+
+
+def _status_of(tmp_state, log) -> dict:
+    store = _status_store(tmp_state)
+    return cycle.status_report(store, log, FIXED_NOW + timedelta(seconds=120))
+
+
+@pytest.mark.parametrize(
+    "extra",
+    [
+        pytest.param(4096, id="larger-than-the-budget"),
+        pytest.param(0, id="exactly-the-budget"),
+    ],
+)
+def test_a_budget_limited_tail_is_limited_not_complete(tmp_state, extra):
+    path = tmp_state.state_dir / "audit.jsonl"
+    # Complete newline-terminated JSON object lines, so torn is false and nothing is ignored.
+    _write_sized_audit(
+        path,
+        audit.STATUS_TAIL_BYTES + extra,
+        *_skip_lines(),
+        _status_cycle(9, 0, "cycle_complete", count=85),
+    )
+    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
+    assert report["last_discovery"] == {
+        "count": 85,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "limited",
+    }
+    assert report["skip_counts"] == {
+        "by_reason": _BREAKDOWN_2_AND_1,
+        "evidence": "limited",
+        "ignored_lines": 0,
+    }
+
+
+def test_a_sample_in_the_older_file_is_previous_after_a_newer_cycle_without_a_count(
+    tmp_state,
+):
+    older = tmp_state.state_dir / "audit.jsonl.1"
+    _write_audit(
+        older,
+        _status_decision(1, 11, "not_approved"),
+        _status_decision(2, 12, "not_approved"),
+        _status_cycle(3, 0, "cycle_complete", count=85),
+    )
+    _write_audit(
+        tmp_state.state_dir / "audit.jsonl",
+        _status_decision(4, 13, "assigned_other"),
+        _status_cycle(5, 4, "truncated"),
+    )
+    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
+    assert report["last_discovery"] == {
+        "count": 85,
+        "sample": "previous",  # never shown as a new count
+        "warning": True,
+        "evidence": "complete",
+    }
+    assert report["skip_counts"] == {
+        "by_reason": _BREAKDOWN_2_AND_1,
+        "evidence": "complete",
+        "ignored_lines": 0,
+    }
+
+
+def test_a_torn_current_ending_gives_partial_and_an_empty_object_is_never_complete(
+    tmp_state,
+):
+    _write_audit(
+        tmp_state.state_dir / "audit.jsonl",
+        _status_cycle(1, 0, "cycle_complete", count=85),
+        raw=audit._encode(_status_cycle(2, 0, "cycle_complete"))[:-7],  # no newline
+    )
+    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
+    assert report["last_discovery"] == {
+        "count": 85,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "partial",
+    }
+    assert report["skip_counts"] == {
+        "by_reason": {},  # a verified-looking zero is qualified, never complete
+        "evidence": "partial",
+        "ignored_lines": 0,
+    }
+
+
+def test_a_failure_to_open_the_older_file_gives_error_with_the_numbers_read(
+    tmp_state, monkeypatch
+):
+    current = tmp_state.state_dir / "audit.jsonl"
+    _write_audit(
+        current,
+        *_skip_lines(),
+        _status_cycle(9, 0, "cycle_complete", count=85),
+    )
+    _write_audit(tmp_state.state_dir / "audit.jsonl.1", _status_cycle(0))
+
+    def fake_open(path, mode="r", *args, **kwargs):
+        if Path(path).name == "audit.jsonl.1":
+            raise PermissionError("denied")
+        return open(path, mode, *args, **kwargs)
+
+    monkeypatch.setattr(audit, "open", fake_open, raising=False)
+    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
+    assert report["last_discovery"] == {
+        "count": 85,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "error",
+    }
+    assert report["skip_counts"] == {
+        "by_reason": _BREAKDOWN_2_AND_1,
+        "evidence": "error",
+        "ignored_lines": 0,
+    }
+
+
+def test_a_decision_only_file_gives_a_breakdown_and_an_unknown_discovery(tmp_state):
+    _write_audit(tmp_state.state_dir / "audit.jsonl", *_skip_lines())
+    report = _status_of(tmp_state, audit.AuditLog(tmp_state.state_dir))
+    assert report["last_discovery"] == {
+        "count": None,
+        "sample": "unknown",
+        "warning": None,
+        "evidence": "complete",
+    }
+    assert report["skip_counts"] == {
+        "by_reason": _BREAKDOWN_2_AND_1,
+        "evidence": "complete",
+        "ignored_lines": 0,
+    }
+
+
+def test_the_store_is_read_first_so_a_store_error_wins_over_any_audit_file(
+    tmp_path, tmp_state
+):
+    _write_audit(tmp_state.state_dir / "audit.jsonl", *_skip_lines())
+    with pytest.raises(record.StoreError):
+        cycle.status_report(
+            record.FileStore(tmp_path / "no-store"),
+            audit.AuditLog(tmp_state.state_dir),
+            FIXED_NOW,
+        )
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
Q2b dependents: this task adds only test code to tests/issue_watch/test_cycle.py (new helpers `_skip_lines`, `_write_audit`, `_write_sized_audit`, `_status_of` and seven tests) and changes no production symbol, so there is no dependent outside the touched set. The tests call `cycle.status_report` through a real `audit.AuditLog` over files in `tmp_state.state_dir`, and reuse helpers defined earlier in the same file (`_status_cycle`, `_status_decision`, `_status_store`) without changing them.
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
