2b90d1b344c8ae2414c39c6b37513ac19c7b0741
Review one task for spec compliance.

Task brief: ## Task 6: Add unit tests for the reducers

Depends on: Task 5

Edit `tests/issue_watch/test_cycle.py`. Add tests over hand-built `audit.AuditTail` values (no files): a `_tail_evidence` table with one row per rule and the combined cases (damage plus a cut gives `partial`, an error after data gives `error` with numbers, a streak that is `complete` while the tail evidence is `limited`); a `_discovery_sample` table (no sample, explicit 0, 79, 80, above 80, 80 then 79, 80 then 0, a newer `truncated` line with and without an earlier sample, a newer line whose count is `true`, `"85"`, `-1` or a list, a newer cycle line whose `exit` is a string, a malformed cycle line older than the sample, a present null count, dry-run cycles only, a newer dry-run cycle, a warning-only count, reversed timestamps so physical order wins); a `_skip_counts` table with one parametrised row per rule of the ladder in Task 5 (issue values `0`, `-5`, `predicates.MAX_ISSUE_NUMBER + 1`, `true` and `"7"`), the 2-and-1 example, three cycles of one issue, skips inside an exit-0 cycle and decisions with no following `cycle` line, and list and dict reasons; one counted decision per reason of the derived set `{r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}`; and `monkeypatch.setitem(audit.REASON_TABLE, "zz_new_skip", ("skip", 0))` with a raw dict appended through `AuditLog.append`, counted, and the same with kind `entry`, not counted. Add one fixture where `tail.skipped`, decision rejections and cycle rejections add up in `ignored_lines`, and a decisions-only fixture (non-null `by_reason`, null discovery, sample `unknown`).

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105004, REQ-1105005

Acceptance criteria:
- T6.AC1: Every row of the tables passes and each row names its expected count, sample, warning, evidence and rejected count exactly.
- T6.AC2: The derived-set test counts one decision per skip reason without naming any reason, and the synthetic-reason test shows a new kind-`skip` reason is counted with no edit to code or tests.
- T6.AC3: No test pins the members or the size of the live skip set: the new tests contain no list, set or tuple of reason names other than the derived expression `{r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}` and the one synthetic reason; single reason names used as fixture data (for example `not_approved` and `assigned_other` in the 2-and-1 example) are allowed.
- T6.AC4: `uv run pytest tests/issue_watch/test_cycle.py -v` passes.
(AC ids: T6.AC1, T6.AC2, T6.AC3, T6.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 2b90d1b344c8ae2414c39c6b37513ac19c7b0741
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index d7ddb251b..30481fcf7 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -21,7 +21,7 @@ from pathlib import Path
 
 import pytest
 
-from superclaude.cli.issue_watch import audit, cycle, github, record
+from superclaude.cli.issue_watch import audit, cycle, github, predicates, record
 from superclaude.cli.issue_watch.launch import LaunchOutcome, RetryOutcome
 from superclaude.cli.issue_watch.predicates import (
     ApproverSnapshot,
@@ -7579,6 +7579,437 @@ def test_status_report_ignores_a_list_or_dict_reason_for_a_pending_retry(
     assert _pending_retry_item(report)["retry_reason"] is None
 
 
+# ------------------------------------------------------------------------------
+# Issue 1105, Task 6: the pure reducers behind ``last_discovery`` and ``skip_counts``.
+# They take hand-built ``audit.AuditTail`` values (no files), except the one case
+# that appends a raw line through ``AuditLog`` to register a synthetic reason.
+# ------------------------------------------------------------------------------
+
+_FILES = ("audit.jsonl",)
+
+
+def _reducer_tail(
+    *lines: dict,
+    skipped: int = 0,
+    files_read: tuple[str, ...] = _FILES,
+    exhausted: bool = False,
+    read_error: str | None = None,
+    torn: bool = False,
+) -> audit.AuditTail:
+    return audit.AuditTail(
+        tuple(lines), skipped, files_read, exhausted, read_error, torn
+    )
+
+
+def _status_cycle(
+    i: int,
+    exit_code: int = 0,
+    reason: str = "cycle_complete",
+    count: int | None = None,
+    *,
+    dry_run: bool = False,
+    **override,
+) -> dict:
+    line = audit.cycle_line(
+        ts="2026-11-07T12:00:00Z",
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{i:032x}",
+        dry_run=dry_run,
+        exit_code=exit_code,
+        reason=reason,
+        gh_calls=1,
+        duration_ms=1,
+        discovery_count=count,
+    )
+    return dict(line, **override)
+
+
+def _truncated(i: int, **override) -> dict:
+    """A newer cycle line with no discovery count (exit 4, ``truncated``)."""
+    return _status_cycle(i, 4, "truncated", **override)
+
+
+def _dec(**override) -> dict:
+    """A valid decision line of issue 7 (reason ``not_approved``) with overrides."""
+    return dict(_status_decision(1, 7, "not_approved"), **override)
+
+
+@pytest.mark.parametrize(
+    ("tail", "ignored", "expected"),
+    [
+        pytest.param(
+            _reducer_tail(files_read=(), read_error="audit_unreadable"),
+            0,
+            "error",
+            id="error-with-no-data",
+        ),
+        pytest.param(
+            _reducer_tail(_status_cycle(1, count=5), read_error="audit_unreadable"),
+            0,
+            "error",
+            id="error-after-data",
+        ),
+        pytest.param(_reducer_tail(files_read=()), 0, "missing", id="missing"),
+        pytest.param(_reducer_tail(torn=True), 0, "partial", id="torn-ending"),
+        pytest.param(_reducer_tail(), 1, "partial", id="one-ignored-line"),
+        pytest.param(_reducer_tail(exhausted=True), 0, "limited", id="budget-cut"),
+        pytest.param(_reducer_tail(), 0, "complete", id="complete"),
+        pytest.param(
+            _reducer_tail(skipped=2, exhausted=True),
+            2,
+            "partial",
+            id="damage-plus-a-cut-is-partial",
+        ),
+        pytest.param(
+            _reducer_tail(torn=True, exhausted=True), 0, "partial", id="torn-plus-a-cut"
+        ),
+        pytest.param(
+            _reducer_tail(files_read=(), read_error="audit_unreadable", torn=True),
+            3,
+            "error",
+            id="error-beats-everything",
+        ),
+        pytest.param(
+            _reducer_tail(files_read=(), torn=True),
+            3,
+            "missing",
+            id="missing-beats-partial",
+        ),
+    ],
+)
+def test_tail_evidence_gives_the_first_matching_token(tail, ignored, expected):
+    assert cycle._tail_evidence(tail, ignored) == expected
+
+
+def test_an_error_after_data_keeps_the_numbers_read_and_tags_them_error():
+    tail = _reducer_tail(
+        _status_cycle(1, count=90),
+        _status_decision(2, 7, "not_approved"),
+        read_error="audit_unreadable",
+    )
+    discovery, skips = cycle._tail_facts(tail)
+    assert discovery == {
+        "count": 90,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "error",
+    }
+    assert skips == {
+        "by_reason": {"not_approved": 1},
+        "evidence": "error",
+        "ignored_lines": 0,
+    }
+
+
+def test_the_streak_can_be_complete_while_the_tail_evidence_is_limited():
+    tail = _reducer_tail(
+        _bad_audit_line(1, 3, "gh_timeout"),
+        _bad_audit_line(2, 5, "rate_limited"),
+        _bad_audit_line(3, 7, "spawn_error"),
+        exhausted=True,
+    )
+    assert cycle._streak_for(tail).as_json()["evidence"] == "complete"
+    assert cycle._tail_evidence(tail, 0) == "limited"
+
+
+def _sample(count, sample, rejected=0):
+    return (count, sample, rejected)
+
+
+@pytest.mark.parametrize(
+    ("lines", "expected"),
+    [
+        pytest.param((), _sample(None, "unknown"), id="no-line-at-all"),
+        pytest.param((_status_cycle(1),), _sample(None, "unknown"), id="no-count"),
+        pytest.param(
+            (_status_cycle(1, count=0),), _sample(0, "latest"), id="explicit-zero"
+        ),
+        pytest.param((_status_cycle(1, count=79),), _sample(79, "latest"), id="79"),
+        pytest.param((_status_cycle(1, count=80),), _sample(80, "latest"), id="80"),
+        pytest.param(
+            (_status_cycle(1, count=95),), _sample(95, "latest"), id="above-80"
+        ),
+        pytest.param(
+            (_status_cycle(1, count=80), _status_cycle(2, count=79)),
+            _sample(79, "latest"),
+            id="80-then-79",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=80), _status_cycle(2, count=0)),
+            _sample(0, "latest"),
+            id="80-then-0",
+        ),
+        pytest.param(
+            (_truncated(1),), _sample(None, "unknown"), id="truncated-no-earlier-sample"
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _truncated(2)),
+            _sample(85, "previous"),
+            id="truncated-after-a-sample",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=True)),
+            _sample(85, "previous", 1),
+            id="newer-bool-count",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, discovery_count="85")),
+            _sample(85, "previous", 1),
+            id="newer-string-count",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=-1)),
+            _sample(85, "previous", 1),
+            id="newer-negative-count",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=[85])),
+            _sample(85, "previous", 1),
+            id="newer-list-count",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _truncated(2, exit="4")),
+            _sample(85, "latest", 1),
+            id="newer-cycle-with-a-string-exit",
+        ),
+        pytest.param(
+            (_truncated(1, exit="4"), _status_cycle(2, count=85)),
+            _sample(85, "latest", 1),
+            id="malformed-cycle-line-older-than-the-sample",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, discovery_count=None)),
+            _sample(85, "previous"),
+            id="present-null-count",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=90, dry_run=True),),
+            _sample(None, "unknown"),
+            id="dry-run-cycles-only",
+        ),
+        pytest.param(
+            (_status_cycle(1, count=85), _status_cycle(2, count=99, dry_run=True)),
+            _sample(85, "latest"),
+            id="newer-dry-run-cycle",
+        ),
+        pytest.param(
+            (
+                audit.warning_line(
+                    ts="2026-11-07T12:00:00Z",
+                    host="test-host",
+                    login="owner-login",
+                    cycle_id=f"{1:032x}",
+                    dry_run=False,
+                    reason="discovery_count",
+                    discovery_count=85,
+                ),
+            ),
+            _sample(None, "unknown"),
+            id="warning-line-only",
+        ),
+        pytest.param(
+            (
+                _status_cycle(1, count=70, ts="2026-11-07T13:00:00Z"),
+                _status_cycle(2, count=85, ts="2026-11-07T11:00:00Z"),
+            ),
+            _sample(85, "latest"),
+            id="reversed-timestamps-physical-order-wins",
+        ),
+    ],
+)
+def test_discovery_sample_follows_the_rules_of_the_design(lines, expected):
+    assert cycle._discovery_sample(_reducer_tail(*lines)) == expected
+
+
+@pytest.mark.parametrize(
+    ("lines", "warning"),
+    [
+        pytest.param((_status_cycle(1, count=79),), False, id="79-is-below"),
+        pytest.param((_status_cycle(1, count=80),), True, id="80-is-at-the-threshold"),
+        pytest.param((_status_cycle(1, count=95),), True, id="above-the-threshold"),
+        pytest.param(
+            (_status_cycle(1, count=80), _status_cycle(2, count=70)),
+            False,
+            id="the-warning-clears-with-the-displayed-count",
+        ),
+        pytest.param((_status_cycle(1, count=0),), False, id="zero-is-no-warning"),
+        pytest.param(
+            (_status_cycle(1, count=85), _truncated(2)),
+            True,
+            id="a-previous-sample-keeps-its-warning",
+        ),
+        pytest.param((_status_cycle(1),), None, id="no-sample-gives-no-verdict"),
+    ],
+)
+def test_the_warning_follows_the_displayed_count_at_the_threshold(lines, warning):
+    discovery, _ = cycle._tail_facts(_reducer_tail(*lines))
+    assert cycle.DISCOVERY_WARN == 80
+    assert discovery["warning"] is warning
+
+
+@pytest.mark.parametrize(
+    ("line", "counts", "rejected"),
+    [
+        pytest.param(_status_cycle(1), {}, 0, id="rule1-cycle-line"),
+        pytest.param(
+            audit.warning_line(
+                ts="2026-11-07T12:00:00Z",
+                host="test-host",
+                login="owner-login",
+                cycle_id=f"{1:032x}",
+                dry_run=False,
+                reason="clock_skew",
+            ),
+            {},
+            0,
+            id="rule1-warning-line",
+        ),
+        pytest.param(_dec(dry_run="yes"), {}, 1, id="rule2-dry-run-a-string"),
+        pytest.param(_dec(dry_run=1), {}, 1, id="rule2-dry-run-an-int"),
+        pytest.param(_dec(dry_run=True), {}, 0, id="rule3-dry-run-is-ignored"),
+        pytest.param(_dec(issue=0), {}, 1, id="rule4-issue-0"),
+        pytest.param(_dec(issue=-5), {}, 1, id="rule4-negative-issue"),
+        pytest.param(
+            _dec(issue=predicates.MAX_ISSUE_NUMBER + 1),
+            {},
+            1,
+            id="rule4-issue-above-the-maximum",
+        ),
+        pytest.param(_dec(issue=True), {}, 1, id="rule4-issue-a-bool"),
+        pytest.param(_dec(issue="7"), {}, 1, id="rule4-issue-a-string"),
+        pytest.param(_dec(issue=1), {"not_approved": 1}, 0, id="rule4-smallest-issue"),
+        pytest.param(
+            _dec(issue=predicates.MAX_ISSUE_NUMBER),
+            {"not_approved": 1},
+            0,
+            id="rule4-largest-issue",
+        ),
+        pytest.param(_dec(reason=["x"]), {}, 1, id="rule5-list-reason"),
+        pytest.param(_dec(reason={"a": 1}), {}, 1, id="rule5-dict-reason"),
+        pytest.param(_dec(reason=5), {}, 1, id="rule5-int-reason"),
+        pytest.param(_dec(reason="not_in_the_table"), {}, 1, id="rule5-unknown-reason"),
+        pytest.param(_dec(), {"not_approved": 1}, 0, id="rule6-skip-reason-counted"),
+        pytest.param(_dec(reason="launch_unknown"), {}, 0, id="rule6-entry-kind"),
+        pytest.param(
+            _dec(reason="operator_reset"), {}, 0, id="rule6-skip-warning-kind-excluded"
+        ),
+    ],
+)
+def test_skip_counts_follows_one_row_per_rule_of_the_ladder(line, counts, rejected):
+    assert cycle._skip_counts(_reducer_tail(line)) == (counts, rejected)
+
+
+def test_skip_counts_gives_two_and_one_in_reason_order():
+    tail = _reducer_tail(
+        _status_decision(1, 11, "not_approved"),
+        _status_decision(2, 12, "not_approved"),
+        _status_decision(3, 13, "assigned_other"),
+    )
+    counts, rejected = cycle._skip_counts(tail)
+    assert counts == {"assigned_other": 1, "not_approved": 2}
+    assert list(counts) == ["assigned_other", "not_approved"]  # ordered by reason name
+    assert rejected == 0
+
+
+def test_skip_counts_counts_occurrences_whatever_the_cycle_exit_code():
+    tail = _reducer_tail(
+        _status_decision(1, 11, "not_approved"),
+        _status_cycle(2, 0, "cycle_complete"),  # the same issue, three cycles
+        _status_decision(3, 11, "not_approved"),
+        _status_cycle(4, 4, "truncated"),
+        _status_decision(5, 11, "not_approved"),
+        _status_cycle(6, 3, "gh_timeout"),
+        _status_decision(7, 12, "assigned_other"),  # a cycle in progress: no line after
+    )
+    assert cycle._skip_counts(tail) == (
+        {"assigned_other": 1, "not_approved": 3},
+        0,
+    )
+
+
+def test_every_reason_the_table_marks_skip_is_counted_without_naming_any():
+    skip_reasons = {r for r, (k, _) in audit.REASON_TABLE.items() if k == "skip"}
+    assert skip_reasons  # the live table has skip reasons
+    tail = _reducer_tail(*(_dec(reason=r) for r in sorted(skip_reasons)))
+    counts, rejected = cycle._skip_counts(tail)
+    assert counts == {r: 1 for r in sorted(skip_reasons)}
+    assert rejected == 0
+
+
+def test_a_new_skip_reason_is_counted_with_no_edit_to_code_or_tests(
+    tmp_state, monkeypatch
+):
+    monkeypatch.setitem(audit.REASON_TABLE, "zz_new_skip", ("skip", 0))
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(_dec(reason="zz_new_skip"))
+    assert cycle._skip_counts(log.read_tail()) == ({"zz_new_skip": 1}, 0)
+
+
+def test_a_new_reason_of_another_kind_is_not_counted(tmp_state, monkeypatch):
+    monkeypatch.setitem(audit.REASON_TABLE, "zz_new_entry", ("entry", 0))
+    log = audit.AuditLog(tmp_state.state_dir)
+    log.append(_dec(reason="zz_new_entry"))
+    assert cycle._skip_counts(log.read_tail()) == ({}, 0)
+
+
+def test_ignored_lines_add_the_reader_damage_and_both_rejection_counts():
+    tail = _reducer_tail(
+        _status_cycle(1, count=85),
+        _truncated(2, exit="x"),  # a rejected cycle line
+        _dec(dry_run="no"),  # a rejected decision line
+        _dec(reason=["x"]),  # a second rejected decision line
+        _status_decision(5, 7, "not_approved"),  # counted
+        skipped=2,  # damaged lines the reader counted
+    )
+    discovery, skips = cycle._tail_facts(tail)
+    assert discovery == {
+        "count": 85,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "partial",
+    }
+    assert skips == {
+        "by_reason": {"not_approved": 1},
+        "evidence": "partial",
+        "ignored_lines": 5,
+    }
+
+
+def test_decisions_only_gives_a_breakdown_and_no_discovery_sample():
+    discovery, skips = cycle._tail_facts(
+        _reducer_tail(_status_decision(1, 11, "not_approved"))
+    )
+    assert discovery == {
+        "count": None,
+        "sample": "unknown",
+        "warning": None,
+        "evidence": "complete",
+    }
+    assert skips == {
+        "by_reason": {"not_approved": 1},
+        "evidence": "complete",
+        "ignored_lines": 0,
+    }
+
+
+def test_a_file_read_with_no_decision_gives_an_empty_object_not_null():
+    discovery, skips = cycle._tail_facts(_reducer_tail(_status_cycle(1)))
+    assert skips == {"by_reason": {}, "evidence": "complete", "ignored_lines": 0}
+    assert discovery["count"] is None and discovery["sample"] == "unknown"
+
+
+def test_no_file_read_gives_null_values_never_a_zero():
+    discovery, skips = cycle._tail_facts(_reducer_tail(files_read=()))
+    assert discovery == {
+        "count": None,
+        "sample": "unknown",
+        "warning": None,
+        "evidence": "missing",
+    }
+    assert skips == {"by_reason": None, "evidence": "missing", "ignored_lines": 0}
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
Q2b dependents: this task adds only test code to tests/issue_watch/test_cycle.py (one import added: `predicates`, plus new helpers `_reducer_tail`, `_status_cycle`, `_truncated`, `_dec`, `_sample` and parametrised tests) and changes no production symbol. The tests call the existing private functions `cycle._tail_evidence`, `cycle._discovery_sample`, `cycle._skip_counts`, `cycle._tail_facts` and `cycle._streak_for`, the table `audit.REASON_TABLE` (read, and changed only through `monkeypatch.setitem`) and the helpers `_status_decision` and `_bad_audit_line` defined earlier in the same file. No dependent lies outside the touched set.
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
