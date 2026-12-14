391a8cb2e35b841e2452cc84204754d50524ca5f
Review one task for spec compliance.

Task brief: ## Task 9: Update the CLI tests for the new keys and lines

Depends on: Task 8

Edit `tests/issue_watch/test_cli.py`. In `test_status_json_has_exactly_the_design_fields` (line 1189) add `last_discovery` and `skip_counts` to the expected key set and to the full equality with the no-audit-file shapes of Task 7. In `test_status_text_lists_stale_entries_and_the_retry_commands` (line 1264) add the two lines of Task 8 between the streak line and `counts:`. Add a test that pins the paired example exactly in both formats. Fixture: a healthy store (last completed cycle 120 seconds before the fixed clock, no entries, no retry) and an audit tail, oldest first, of real-run lines written with the helpers of `audit.py`: decision for issue 11 with reason `not_approved`, decision for issue 12 with reason `not_approved`, decision for issue 13 with reason `assigned_other`, a `cycle` line (exit 0, reason `cycle_complete`) with `discovery_count` 85, then a `cycle` line (exit 4, reason `truncated`) without a count. Expected `status --json`: `last_discovery` is `{"count": 85, "evidence": "complete", "sample": "previous", "warning": true}`; `skip_counts` is `{"by_reason": {"assigned_other": 1, "not_approved": 2}, "evidence": "complete", "ignored_lines": 0}`; `cycle_streak` has count 1, alert false, last_bad_reason `truncated`, window_complete true, skipped_lines 0, unknown_exits 0 and evidence `complete`. Expected text lines, in this order: `bad cycles in a row: 1`, `last discovery: 85, previous sample (warning: 80 or more)`, `skips in audit tail: assigned_other=1, not_approved=2`, then `counts: none`. Add tests that text and JSON rendered from one fixture agree on count, warning, breakdown and evidence; that the four printed evidence tokens `error`, `missing`, `partial` and `limited` appear on both lines and that evidence `complete` prints no tag on either line (keep this set apart from the five tokens of the JSON; review finding M4); that the `; ignored lines: <n>` tag appears on the skips line only; and that a healthy store with count 85, skips and `limited` or `partial` evidence exits 0. New cases with an audit file present, in both formats, assert unchanged file mtimes and `runner_calls == []`.

Covers: REQ-1105001, REQ-1105003, REQ-1105006, REQ-1105007

Acceptance criteria:
- T9.AC1: The updated exact-fields test and text test pass, and the JSON values and text lines of the paired example match the expected values above exactly.
- T9.AC2: `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021` (line 1622), `test_status_runs_while_the_lock_is_held_and_changes_nothing` (line 2088), `test_status_with_the_lock_held_and_no_audit_file_creates_none` (line 2099) and `test_an_empty_audit_log_with_a_healthy_store_exits_0_with_missing_evidence` (line 2018) pass unedited; the new cases show status takes no lock, writes no file and makes no GitHub or Orca call.
- T9.AC3: `tests/issue_watch/test_security_invariants.py` passes unedited, which shows the watcher still makes no GitHub write and adds no label code.
- T9.AC4: `uv run pytest tests/issue_watch/test_cli.py -v` passes.
(AC ids: T9.AC1, T9.AC2, T9.AC3, T9.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 391a8cb2e35b841e2452cc84204754d50524ca5f
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index ee3212447..44f8c9707 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -1205,6 +1205,8 @@ def test_status_json_has_exactly_the_design_fields(
         "retry",
         "cycle_streak",
         "approver_roles_warning",
+        "last_discovery",
+        "skip_counts",
     }
     assert report == {
         "healthy": True,
@@ -1257,6 +1259,13 @@ def test_status_json_has_exactly_the_design_fields(
             "evidence": "missing",
         },
         "approver_roles_warning": None,
+        "last_discovery": {  # no audit file: null values, never a zero
+            "count": None,
+            "evidence": "missing",
+            "sample": "unknown",
+            "warning": None,
+        },
+        "skip_counts": {"by_reason": None, "evidence": "missing", "ignored_lines": 0},
     }
     assert runner_calls == []
 
@@ -1276,6 +1285,8 @@ def test_status_text_lists_stale_entries_and_the_retry_commands(
         "next permitted at: 2026-11-07T13:10:00Z\n"
         "day cap used: 2\n"
         "bad cycles in a row: 0 [evidence: missing]\n"
+        "last discovery: unknown [evidence: missing]\n"
+        "skips in audit tail: unknown [evidence: missing]\n"
         "counts: abandoned=1, claimed=1, unknown=2\n"
         "stale: 2\n"
         "  issue 5 unknown launch_unknown updated 2026-11-06T12:00:00Z\n"
@@ -1917,8 +1928,8 @@ def test_status_retry_uses_the_bare_first_name_when_none_is_on_path__oq50(
 # -- W8: three bad cycles in a row (issue 816) -----------------------------------------
 
 
-def _status_cycle(i: int, code: int, reason: str) -> dict:
-    """A valid audit ``cycle`` line with a distinct cycle id."""
+def _status_cycle(i: int, code: int, reason: str, count: int | None = None) -> dict:
+    """A valid audit ``cycle`` line with a distinct cycle id (and a discovery count)."""
     return audit.cycle_line(
         ts="2026-11-07T12:00:00Z",
         host="test-host",
@@ -1929,6 +1940,7 @@ def _status_cycle(i: int, code: int, reason: str) -> dict:
         reason=reason,
         gh_calls=1,
         duration_ms=1,
+        discovery_count=count,
     )
 
 
@@ -2122,6 +2134,195 @@ def test_two_configurations_give_independent_streaks__ac22(
     assert two["cycle_streak"]["evidence"] == "missing"
 
 
+# -- issue 1105: the last discovery count and the skip counts of the audit tail ---
+
+
+def _status_decision(i: int, issue: int, reason: str) -> dict:
+    return audit.decision_line(
+        ts="2026-11-07T12:00:00Z",
+        host="test-host",
+        login="owner-login",
+        cycle_id=f"{i:032x}",
+        dry_run=False,
+        reason=reason,
+        issue=issue,
+    )
+
+
+def _paired_example(config: cycle.Config) -> None:
+    """Two ``not_approved`` and one ``assigned_other`` skip, a count of 85, then a
+    cycle without a count: the paired example of the design (sample ``previous``)."""
+    log = audit.AuditLog(config.state_dir)
+    log.append(_status_decision(1, 11, "not_approved"))
+    log.append(_status_decision(2, 12, "not_approved"))
+    log.append(_status_decision(3, 13, "assigned_other"))
+    log.append(_status_cycle(4, 0, "cycle_complete", count=85))
+    log.append(_status_cycle(5, 4, "truncated"))
+
+
+def _status_both(tmp_path: Path, config_file: Path):
+    """Run ``status`` in both formats; each run fails if any file under ``tmp_path`` changed."""
+    text = run_readonly(tmp_path, "status", "--config", str(config_file))
+    as_json = run_readonly(tmp_path, "status", "--json", "--config", str(config_file))
+    return text, as_json, json.loads(as_json.output)
+
+
+def test_the_paired_example_is_pinned_exactly_in_both_formats(
+    tmp_path, config, config_file, fixed_clock, runner_calls
+):
+    seed_store(config, last_completed=NOW - timedelta(seconds=120))
+    _paired_example(config)
+    text, as_json, report = _status_both(tmp_path, config_file)
+    assert (text.exit_code, as_json.exit_code) == (0, 0)
+    assert report["last_discovery"] == {
+        "count": 85,
+        "evidence": "complete",
+        "sample": "previous",
+        "warning": True,
+    }
+    assert report["skip_counts"] == {
+        "by_reason": {"assigned_other": 1, "not_approved": 2},
+        "evidence": "complete",
+        "ignored_lines": 0,
+    }
+    assert report["cycle_streak"] == {
+        "count": 1,
+        "alert": False,
+        "last_bad_reason": "truncated",
+        "window_complete": True,
+        "skipped_lines": 0,
+        "unknown_exits": 0,
+        "evidence": "complete",
+    }
+    lines = text.output.splitlines()
+    first = lines.index("bad cycles in a row: 1")
+    assert lines[first : first + 4] == [
+        "bad cycles in a row: 1",
+        "last discovery: 85, previous sample (warning: 80 or more)",
+        "skips in audit tail: assigned_other=1, not_approved=2",
+        "counts: none",
+    ]
+    assert runner_calls == []  # status calls neither GitHub nor Orca
+
+
+def _tail_none(config, monkeypatch):  # no audit file at all
+    pass
+
+
+def _tail_error(config, monkeypatch):
+    _paired_example(config)
+
+    def denied(*args, **kwargs):
+        raise PermissionError("denied")
+
+    monkeypatch.setattr(audit, "open", denied, raising=False)
+
+
+def _tail_partial(config, monkeypatch):
+    _paired_example(config)
+    with open(config.state_dir / "audit.jsonl", "ab") as handle:
+        handle.write(b"{damaged\n")  # one complete but damaged line
+
+
+def _tail_limited(config, monkeypatch):
+    path = config.state_dir / "audit.jsonl"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    with open(path, "wb") as handle:
+        for i in range(1, 1600):  # more than the 256 KiB read budget
+            handle.write(audit._encode(_status_cycle(i, 0, "cycle_complete", count=85)))
+    assert path.stat().st_size > audit.STATUS_TAIL_BYTES
+
+
+_EVIDENCE_CASES = [
+    pytest.param("missing", _tail_none, id="missing"),
+    pytest.param("error", _tail_error, id="error"),
+    pytest.param("partial", _tail_partial, id="partial"),
+    pytest.param("limited", _tail_limited, id="limited"),
+    pytest.param(
+        "complete", lambda config, monkeypatch: _paired_example(config), id="complete"
+    ),
+]
+
+
+@pytest.mark.parametrize(("token", "build"), _EVIDENCE_CASES)
+def test_the_evidence_token_shows_on_both_lines_and_never_changes_the_exit(
+    tmp_path, config, config_file, fixed_clock, monkeypatch, runner_calls, token, build
+):
+    seed_store(config, last_completed=NOW - timedelta(seconds=100))
+    build(config, monkeypatch)
+    text, as_json, report = _status_both(tmp_path, config_file)
+    assert report["last_discovery"]["evidence"] == token
+    assert report["skip_counts"]["evidence"] == token
+    by_key = {ln.split(":")[0]: ln for ln in text.output.splitlines()}
+    for line in (by_key["last discovery"], by_key["skips in audit tail"]):
+        if token == "complete":
+            assert "[evidence" not in line  # complete prints no tag at all
+        else:
+            assert f"[evidence: {token}" in line
+    assert (text.exit_code, as_json.exit_code) == (0, 0)  # a healthy store stays 0
+    assert runner_calls == []
+
+
+@pytest.mark.parametrize(("token", "build"), _EVIDENCE_CASES)
+def test_text_and_json_agree_on_count_warning_breakdown_and_evidence(
+    tmp_path, config, config_file, fixed_clock, monkeypatch, token, build
+):
+    seed_store(config, last_completed=NOW - timedelta(seconds=100))
+    build(config, monkeypatch)
+    text, _, report = _status_both(tmp_path, config_file)
+    by_key = {ln.split(":")[0]: ln for ln in text.output.splitlines()}
+
+    found = re.fullmatch(
+        r"last discovery: (unknown|\d+)(, previous sample)?"
+        r"( \(warning: 80 or more\))?(?: \[evidence: (\w+)\])?",
+        by_key["last discovery"],
+    )
+    assert found, by_key["last discovery"]
+    count, previous, warned, evidence = found.groups()
+    discovery = report["last_discovery"]
+    assert (None if count == "unknown" else int(count)) == discovery["count"]
+    assert (previous is not None) is (discovery["sample"] == "previous")
+    assert (warned is not None) is (discovery["warning"] is True)
+    assert (evidence or "complete") == discovery["evidence"]
+
+    found = re.fullmatch(
+        r"skips in audit tail: (unknown|none|\w+=\d+(?:, \w+=\d+)*)"
+        r"(?: \[evidence: (\w+)(?:; ignored lines: (\d+))?\])?",
+        by_key["skips in audit tail"],
+    )
+    assert found, by_key["skips in audit tail"]
+    shown, evidence, ignored = found.groups()
+    skips = report["skip_counts"]
+    if shown == "unknown":
+        assert skips["by_reason"] is None
+    elif shown == "none":
+        assert skips["by_reason"] == {}
+    else:
+        pairs = (part.split("=") for part in shown.split(", "))
+        assert {name: int(n) for name, n in pairs} == skips["by_reason"]
+    assert (evidence or "complete") == skips["evidence"]
+    assert int(ignored or 0) == skips["ignored_lines"]
+
+
+def test_the_ignored_lines_tag_appears_on_the_skips_line_only(
+    tmp_path, config, config_file, fixed_clock, monkeypatch
+):
+    seed_store(config, last_completed=NOW - timedelta(seconds=100))
+    _tail_partial(config, monkeypatch)
+    text, _, report = _status_both(tmp_path, config_file)
+    assert report["skip_counts"]["ignored_lines"] == 1
+    lines = text.output.splitlines()
+    assert (
+        "skips in audit tail: assigned_other=1, not_approved=2"
+        " [evidence: partial; ignored lines: 1]"
+    ) in lines
+    discovery = next(ln for ln in lines if ln.startswith("last discovery"))
+    assert discovery == (
+        "last discovery: 85, previous sample (warning: 80 or more) [evidence: partial]"
+    )
+    assert sum("ignored lines" in ln for ln in lines) == 1
+
+
 # ==============================================================================
 # Part B: init-state and reset with their audit lines (DF-03, DF-04, DF-57)
 # ==============================================================================

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task edits only tests/issue_watch/test_cli.py and changes no production symbol. It edits two existing tests named by the plan (`test_status_json_has_exactly_the_design_fields`, `test_status_text_lists_stale_entries_and_the_retry_commands`), adds a defaulted `count` parameter to the existing test helper `_status_cycle` (its other callers pass three arguments and are unaffected: grep of `_status_cycle(` in that file), and adds new helpers and tests. The four tests the plan says must pass unedited are `test_status_leaves_every_mtime_unchanged_and_creates_no_audit_file__fr021`, `test_status_runs_while_the_lock_is_held_and_changes_nothing`, `test_status_with_the_lock_held_and_no_audit_file_creates_none` and `test_an_empty_audit_log_with_a_healthy_store_exits_0_with_missing_evidence`; `tests/issue_watch/test_security_invariants.py` is not touched.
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
