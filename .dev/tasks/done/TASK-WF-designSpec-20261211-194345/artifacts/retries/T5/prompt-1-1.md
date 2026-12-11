b0fde8298ce6be50ae1cb27320401e7dbdf9fe04
Review one task for spec compliance.

Task brief: ## Task 5: Add the evidence, discovery and skip-count reducers to `cycle.py`

Depends on: Task 4

Edit `src/superclaude/cli/issue_watch/cycle.py`; add these module-level private functions after `_roles_warning` and before `status_report`. They are pure (no I/O), take `tail` and are not wired into the report yet (design sections 3.2, 4.1, 4.2 and 4.3 of `./source.md`).

`_tail_evidence(tail, ignored_lines)` returns the first match of: `error` when `tail.read_error` is set; `missing` when `tail.files_read == ()`; `partial` when `tail.torn` or `ignored_lines > 0`; `limited` when `tail.exhausted`; else `complete`.

`_discovery_sample(tail)` returns `(count, sample, rejected_cycle_lines)` from one pass over `tail.lines` (oldest first, physical order) over lines with `kind == "cycle"`, first match wins: `classify_cycle(line)` is None adds 1 to rejected; `dry_run` true is ignored; `discovery_count` absent or null marks the sample aged; a present value that fails the test `type(v) is int and v >= 0` (a bool, a string, a list and a negative int all fail it) adds 1 to rejected and marks the sample aged (review finding M7); otherwise it becomes the new sample and clears the aged flag. `sample` is `unknown` when there is none, `previous` when aged, else `latest`. Warning lines are never a source.

`_skip_counts(tail)` returns `(counts, rejected_decision_lines)` from one pass, first match wins: `kind != "decision"` is skipped; `dry_run` not exactly a bool adds 1 to rejected; `dry_run` true is skipped; `predicates.valid_issue_number(line.get("issue"))` false adds 1 to rejected; `reason` not a `str` or not a key of `audit.REASON_TABLE` adds 1 to rejected and the text is never kept; `audit.REASON_TABLE[reason][0] == "skip"` (string equality, so `skip/warning` does not match) increments `counts[reason]`; any other kind is skipped. `counts` is ordered by reason name.

`_tail_facts(tail)` calls both reducers once, adds `tail.skipped` and both rejected counts to get `ignored_lines`, calls `_tail_evidence` once, and returns the two objects: `last_discovery = {count, sample, warning, evidence}` with `warning = count >= DISCOVERY_WARN` (the constant at line 47) or None when `count` is None, and `skip_counts = {by_reason, evidence, ignored_lines}`. When `tail.files_read == ()`, `count` is None, `sample` is `unknown`, `warning` is None and `by_reason` is None; when files were read `by_reason` is an object (possibly empty) even without a sample.

Covers: REQ-1105001, REQ-1105002, REQ-1105003, REQ-1105004, REQ-1105005

Acceptance criteria:
- T5.AC1: A discovery count of 79 gives warning false and 80 gives warning true; a later valid count of 70 gives warning false (the warning clears with the displayed count); a count of 0 on the newest cycle is count 0 with sample `latest`.
- T5.AC2: A later cycle without a count (for example a `truncated` cycle) keeps the older count labelled `previous`, never a new count; with no valid sample the count and warning are null and the sample is `unknown`.
- T5.AC3: Two `not_approved` decisions and one `assigned_other` decision give `by_reason` `{assigned_other: 1, not_approved: 2}` in that order, independent of the cycle's exit code; the same issue skipped in three cycles counts 3.
- T5.AC4: Dry-run decisions and cycle lines, decisions of any other kind (including `launch_unknown` and `operator_reset`), warning lines, unknown or unhashable reasons and malformed records add nothing to `by_reason`; rejected records raise `ignored_lines` and the evidence to `partial`, and no audit text reaches the result.
- T5.AC5: Damage and a budget cut together give `partial`; a zero-byte or missing file gives `missing` with null values, never a zero; a torn ending gives `partial`; an error after data keeps the numbers read and tags them `error`.
- T5.AC6: No function has a parameter named `audit`, no list of reason names appears in the code, and `tests/issue_watch` still passes because nothing is wired into the report yet.
(AC ids: T5.AC1, T5.AC2, T5.AC3, T5.AC4, T5.AC5, T5.AC6)
Global constraints: ## Constraints

- Status stays read-only: no lock, no file write, no GitHub call and no Orca call. Exit codes, health rule, the three-bad-cycles alert and retry text keep their current behaviour. No label code is added and the trigger label stays on claimed issues.
- The reader changes in one way only: a defaulted `torn` field. The 256 KiB budget, the `audit.jsonl.1` boundary, rotation, `REASON_TABLE`, `read_history` and `slo_report` are not touched.
- The skip set is read from `audit.REASON_TABLE` entries of kind `skip` at call time. No list, set or tuple of reason names appears in production code or in the new tests, except the one synthetic reason that a test registers with `monkeypatch.setitem`.
- The runbook lines that tell operators to remove the trigger label from claimed issues (`docs/designs/issue-watcher-setup.md` section 10.1 exit 4 bullet, section 13 label rule and the command under it) wait for an owner ruling and are not edited by this plan.
- New logic is module-level in `src/superclaude/cli/issue_watch/cycle.py` with no parameter named `audit`, because `status_report` and `_streak_for` bind that name to the log and hide the imported module `audit`.
- Work in four revertible steps in this order: share the read, reader field and reducers, output, docs. Run `uv run pytest tests/issue_watch -v` after each phase.
Start sha: b0fde8298ce6be50ae1cb27320401e7dbdf9fe04
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 5a6be42d6..565919655 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -2355,6 +2355,110 @@ def _roles_warning(tail: audit.AuditTail) -> dict | None:
     return pending or settled
 
 
+def _tail_evidence(tail: audit.AuditTail, ignored_lines: int) -> str:
+    """How far the tail can be trusted; the first matching token wins.
+
+    ``error`` (a read error), ``missing`` (no file was read), ``partial`` (a torn
+    ending or ignored lines), ``limited`` (the budget cut the window), else
+    ``complete`` (the read window only, not proof that every record was written).
+    """
+    if tail.read_error is not None:
+        return "error"
+    if tail.files_read == ():
+        return "missing"
+    if tail.torn or ignored_lines > 0:
+        return "partial"
+    if tail.exhausted:
+        return "limited"
+    return "complete"
+
+
+def _discovery_sample(tail: audit.AuditTail) -> tuple[int | None, str, int]:
+    """``(count, sample, rejected_cycle_lines)``: the newest valid discovery count.
+
+    One pass over the ``cycle`` lines, oldest first, in physical order. A dry run
+    is ignored. A cycle line without a count keeps the older count but marks it
+    ``previous``; a present count that is not a non-negative ``int`` is rejected
+    and also ages the sample. Warning lines are never a source. Pure: no I/O.
+    """
+    newest: int | None = None
+    aged = False
+    rejected = 0
+    for line in tail.lines:
+        if line.get("kind") != "cycle":
+            continue
+        if classify_cycle(line) is None:
+            rejected += 1
+            continue
+        if line["dry_run"] is True:
+            continue
+        value = line.get("discovery_count")
+        if value is None:
+            aged = True
+            continue
+        if not (type(value) is int and value >= 0):
+            rejected += 1
+            aged = True
+            continue
+        newest, aged = value, False
+    if newest is None:
+        return None, "unknown", rejected
+    return newest, "previous" if aged else "latest", rejected
+
+
+def _skip_counts(tail: audit.AuditTail) -> tuple[dict[str, int], int]:
+    """``(counts, rejected_decision_lines)``: skip decisions per reason in the tail.
+
+    One pass. Only real (not dry-run) ``decision`` lines with a valid issue number
+    and a reason of the reason table whose kind is exactly ``skip`` are counted;
+    the skip set is read from ``audit.REASON_TABLE`` at call time, never listed
+    here. A rejected line adds to the second value and its text is never kept.
+    """
+    counts: dict[str, int] = {}
+    rejected = 0
+    for line in tail.lines:
+        if line.get("kind") != "decision":
+            continue
+        dry_run = line.get("dry_run")
+        if type(dry_run) is not bool:
+            rejected += 1
+            continue
+        if dry_run:
+            continue
+        if not predicates.valid_issue_number(line.get("issue")):
+            rejected += 1
+            continue
+        reason = line.get("reason")
+        if type(reason) is not str or reason not in audit.REASON_TABLE:
+            rejected += 1
+            continue
+        if audit.REASON_TABLE[reason][0] == "skip":
+            counts[reason] = counts.get(reason, 0) + 1
+    return {name: counts[name] for name in sorted(counts)}, rejected
+
+
+def _tail_facts(tail: audit.AuditTail) -> tuple[dict, dict]:
+    """The ``last_discovery`` and ``skip_counts`` report objects of one tail.
+
+    Pure. Both objects carry the same evidence token. With no file read the count,
+    warning and breakdown are null (never a zero); with a file read the breakdown is
+    an object, possibly empty. ``ignored_lines`` adds the damaged lines of the reader
+    and the lines the two reducers rejected; a torn fragment is not counted.
+    """
+    count, sample, rejected_cycles = _discovery_sample(tail)
+    by_reason, rejected_decisions = _skip_counts(tail)
+    ignored = tail.skipped + rejected_decisions + rejected_cycles
+    evidence = _tail_evidence(tail, ignored)
+    if tail.files_read == ():
+        count, sample, warning, by_reason = None, "unknown", None, None
+    else:
+        warning = None if count is None else count >= DISCOVERY_WARN
+    return (
+        {"count": count, "sample": sample, "warning": warning, "evidence": evidence},
+        {"by_reason": by_reason, "evidence": evidence, "ignored_lines": ignored},
+    )
+
+
 def status_report(
     store: Store,
     audit: audit.AuditLog | None,

Codegraph context
index_state: fresh
checked_at: 2026-12-11T19:50:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1105
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1105
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the diff adds four module-level private functions (`_tail_evidence`, `_discovery_sample`, `_skip_counts`, `_tail_facts`) to src/superclaude/cli/issue_watch/cycle.py and changes no existing symbol, so no existing caller depends on a changed definition. The new code calls existing symbols without changing them: `classify_cycle` (cycle.py, defined after `status_report`), `predicates.valid_issue_number` (predicates.py:63-65), `audit.REASON_TABLE` (audit.py) and the constant `DISCOVERY_WARN` (cycle.py:47). Nothing calls the four new functions yet (they are wired into the report by a later task), so the existing status output is unchanged.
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
