6dff83189980a10cc2633799edd310b398ced2bf
Review one task for spec compliance.

Task brief: ## Task 8: Print the two new lines in `_print_status`

Depends on: Task 7

Edit `src/superclaude/cli/issue_watch/cli.py` (design sections 3.4 and 5.2 of `./source.md`). Add private `_evidence_tag(evidence, ignored=0)` returning an empty string for `complete`, else ` [evidence: <token>]`, or ` [evidence: <token>; ignored lines: <n>]` when `ignored > 0`. In `_print_status` (line 160), after the `approver roles unreadable` block (lines 175 to 180) and before `counts:` (line 181), print `last discovery: ` followed by `unknown` when the count is null else the count, then `, previous sample` when the sample is `previous`, then ` (warning: <cycle.DISCOVERY_WARN> or more)` when the warning is true, then the evidence tag (no ignored count); and `skips in audit tail: ` followed by `unknown` when `by_reason` is null, `none` when it is empty, else `reason=n` pairs in ascending reason order joined by `, `, then the evidence tag with the ignored count. Read only keys of the report dict; print the threshold from the constant, never a literal 80.

Covers: REQ-1105001, REQ-1105003

Acceptance criteria:
- T8.AC1: With no audit file the output holds exactly `last discovery: unknown [evidence: missing]` and `skips in audit tail: unknown [evidence: missing]` between `bad cycles in a row: 0 [evidence: missing]` and `counts:`.
- T8.AC2: The example of two `not_approved` and one `assigned_other` prints `skips in audit tail: assigned_other=1, not_approved=2` with no tag when the evidence is `complete`; a retained earlier sample prints `last discovery: 85, previous sample (warning: 80 or more)`.
- T8.AC3: An empty `by_reason` with evidence `partial` prints `none [evidence: partial]` and with ignored lines prints `[evidence: partial; ignored lines: 1]`, so a qualified observation is never shown as a verified zero.
- T8.AC4: `status_command` and the exit rule are unchanged, and no text from an audit file is printed.
(AC ids: T8.AC1, T8.AC2, T8.AC3, T8.AC4)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: 6dff83189980a10cc2633799edd310b398ced2bf
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cli.py b/src/superclaude/cli/issue_watch/cli.py
index a7083952b..e8d640a43 100644
--- a/src/superclaude/cli/issue_watch/cli.py
+++ b/src/superclaude/cli/issue_watch/cli.py
@@ -157,6 +157,18 @@ def once_command(dry_run: bool, config_path: Path) -> None:
     sys.exit(result.exit_code)
 
 
+def _evidence_tag(evidence: str, ignored: int = 0) -> str:
+    """The `` [evidence: <token>]`` suffix of a status line; empty for ``complete``.
+
+    ``ignored`` (the skips line only) adds ``; ignored lines: <n>`` when above 0.
+    """
+    if evidence == "complete":
+        return ""
+    if ignored > 0:
+        return f" [evidence: {evidence}; ignored lines: {ignored}]"
+    return f" [evidence: {evidence}]"
+
+
 def _print_status(report: dict) -> None:
     """The text form of ``status`` (design 10.2)."""
     age = report["last_completed_cycle_age_seconds"]
@@ -178,6 +190,24 @@ def _print_status(report: dict) -> None:
         if roles["wait_s"] is not None:
             line += f" (wait {roles['wait_s']}s)"
         click.echo(line)
+    discovery = report["last_discovery"]
+    count = discovery["count"]
+    line = f"last discovery: {'unknown' if count is None else count}"
+    if discovery["sample"] == "previous":
+        line += ", previous sample"
+    if discovery["warning"]:
+        line += f" (warning: {cycle.DISCOVERY_WARN} or more)"
+    click.echo(line + _evidence_tag(discovery["evidence"]))
+    skips = report["skip_counts"]
+    by_reason = skips["by_reason"]
+    if by_reason is None:
+        shown = "unknown"
+    else:
+        shown = ", ".join(f"{k}={by_reason[k]}" for k in sorted(by_reason)) or "none"
+    click.echo(
+        f"skips in audit tail: {shown}"
+        + _evidence_tag(skips["evidence"], skips["ignored_lines"])
+    )
     counts = report["counts"]
     click.echo(
         "counts: " + (", ".join(f"{k}={counts[k]}" for k in sorted(counts)) or "none")

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep of `_print_status` over **/*.py): `_print_status` has one production caller, `status_command` at src/superclaude/cli/issue_watch/cli.py (the `else` branch of `--json`), which is unchanged and still decides its exit code from `report["healthy"]` and `report["cycle_streak"]["alert"]` only. No test calls `_print_status` directly. Two existing tests compare the whole text or the whole key set and sit outside the touched set: `test_status_text_lists_stale_entries_and_the_retry_commands` and `test_status_json_has_exactly_the_design_fields` in tests/issue_watch/test_cli.py (the plan assigns both updates to a later task). `_evidence_tag` is new and private to cli.py. The report keys `last_discovery` and `skip_counts` are produced by `cycle.status_report` (cycle.py, completed earlier).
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
