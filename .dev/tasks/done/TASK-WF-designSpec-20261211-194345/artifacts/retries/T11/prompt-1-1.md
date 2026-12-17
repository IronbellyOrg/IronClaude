28cc2825842187ea2fb25817513ab4b767962812
Review one task for spec compliance.

Task brief: ## Task 11: Add the hostile-text canary test for both formats

Depends on: Task 10

Edit `tests/issue_watch/test_no_text.py`, modelled on `test_slo_prints_only_the_closed_key_set_over_audit_lines_that_carry_text` (line 659): build `run = Run(tmp_path, tmp_state, monkeypatch)`, write hand-built JSON lines to `run.state_dir / "audit.jsonl"`, and check every entry of `run.outputs` for the canary `STEM` as that test does. The lines are decision lines whose `reason`, `issue`, `note`, `approver_detail` and an extra key carry the canary `SENT`, decision lines whose `reason` is a list and a dict, one valid `not_approved` decision and one valid cycle line with `discovery_count`. Run `run.command("status", "status")` and `run.command("status --json", "status", "--json")` directly; do not call `run.status()`, because it also runs `slo`, which is outside this change.

Covers: REQ-1105004

Acceptance criteria:
- T11.AC1: The canary string appears in neither the text nor the JSON output; the dropped lines show only as an increase of `skip_counts.ignored_lines`.
- T11.AC2: Arbitrary audit text, unknown reason strings and malformed records cannot inflate `by_reason` or leak into either format.
- T11.AC3: `uv run pytest tests/issue_watch/test_no_text.py -v` passes.
(AC ids: T11.AC1, T11.AC2, T11.AC3)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 28cc2825842187ea2fb25817513ab4b767962812
Diff against the start snapshot: 
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index 87e47e424..4a88b56dc 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -696,6 +696,69 @@ def test_slo_prints_only_the_closed_key_set_over_audit_lines_that_carry_text(
         assert STEM not in text.upper(), f"the canary reached {label}: {text!r}"
 
 
+def test_status_prints_no_audit_text_and_counts_only_valid_skip_decisions(
+    tmp_path, tmp_state, monkeypatch
+):
+    """Issue 1105: the new status lines and keys carry no audit-file text, in both formats."""
+    run = Run(tmp_path, tmp_state, monkeypatch)
+
+    def decision(**fields):
+        line = {
+            "kind": "decision",
+            "ts": "2026-11-07T10:00:00Z",
+            "reason": "not_approved",
+            "issue": 7,
+            "dry_run": False,
+        }
+        return {**line, **fields}
+
+    lines = (
+        decision(reason=SENT),  # an unknown reason string: rejected
+        decision(issue=SENT),  # an issue that is not a number: rejected
+        decision(reason=["x", SENT]),  # an unhashable reason: rejected
+        decision(reason={"a": SENT}),  # an unhashable reason: rejected
+        decision(note=SENT),  # a valid skip: counted, its text never read
+        decision(issue=8, approver_detail=SENT),  # a valid skip: counted
+        decision(issue=9, **{"title": SENT}),  # a valid skip with an extra key
+        decision(issue=10),  # one plain valid skip
+        {
+            "kind": "cycle",
+            "ts": "2026-11-07T11:00:00Z",
+            "reason": "cycle_complete",
+            "exit": 0,
+            "dry_run": False,
+            "discovery_count": 85,
+        },
+    )
+    (run.state_dir / "audit.jsonl").write_text(
+        "".join(json.dumps(ln) + "\n" for ln in lines), encoding="utf-8"
+    )
+
+    # Both formats, called directly: ``run.status()`` also runs ``slo``, outside this change.
+    run.command("status", "status")
+    run.command("status --json", "status", "--json")
+
+    report = json.loads(run.outputs["status --json"])
+    assert report["skip_counts"] == {
+        "by_reason": {"not_approved": 4},  # only the four valid skips
+        "evidence": "partial",
+        "ignored_lines": 4,  # the four rejected lines show only as this number
+    }
+    assert report["last_discovery"] == {
+        "count": 85,
+        "sample": "latest",
+        "warning": True,
+        "evidence": "partial",
+    }
+    shown = run.outputs["status"].splitlines()
+    assert (
+        "skips in audit tail: not_approved=4 [evidence: partial; ignored lines: 4]"
+        in shown
+    )
+    for label, text in run.outputs.items():
+        assert STEM not in text.upper(), f"the canary reached {label}: {text!r}"
+
+
 # ==============================================================================
 # Errors and the crash line
 # ==============================================================================

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: this task adds only test code to tests/issue_watch/test_no_text.py (one new test, `test_status_prints_no_audit_text_and_counts_only_valid_skip_decisions`) and changes no production symbol, so there is no dependent outside the touched set. The test uses the existing `Run` class, `SENT` and `STEM` of the same file without changing them, and calls `status` and `status --json` through `run.command`.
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
