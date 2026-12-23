fc50fe2300ffdb3a03c61f00dd08f93202eb4dbe
Review one task for spec compliance.

Task brief: ## Task 4: Add NOTE_EXITED_CONTRADICTED and the contradiction check to classify.py

In src/superclaude/cli/sweep/classify.py: change line 13 to import timedelta with datetime; add NOTE_EXITED_CONTRADICTED = "exit contradicted: transcript has records after the Dispatch closed" beside the other notes (lines 58 to 94; it must not start with any of the strings that the watcher treats as unread notes, see UNREAD_NOTES in src/superclaude/cli/coord_watch/observation.py); add EXIT_CONTRADICTION_MARGIN = timedelta(seconds=60) with a comment in the form `shortcut: unmeasured, <when to upgrade>`; add a function _exit_contradicted(row, ctx) next to _exit_proof (line 273) that is true only when row.orca is not None, row.orca.liveness_verdict is "exited", row.orca.dispatch_ended is not None, row.transcript_readable is True, row.last_activity is not None and ctx.now >= row.last_activity > row.orca.dispatch_ended + EXIT_CONTRADICTION_MARGIN. Its comment records the known limit: last_activity counts every timestamped record (queue-operation, user and system records included, src/superclaude/cli/sweep/probes.py lines 1064 to 1078) while the contract's third live sign counts assistant records only, and the note text says "records", not "assistant records". In classify() (line 516) append NOTE_EXITED_CONTRADICTED to the notes list beside the _exit_proof(row)[1] call at line 525 when _exit_contradicted(row, ctx) is true; in _rule_orca_exit_proof (line 297) return None when _exit_contradicted(row, ctx) is true, else return _exit_proof(row)[0] as before. Class, rule name, evidence strings, fenced_evidence, the 12 Orca templates and src/superclaude/cli/coord_watch/observation.py stay untouched; the row keeps NOTE_EXITED_UNREADABLE and its fallback class. Dependents that must keep working: _rule_orca_exit_proof (called from RULES at line 491), classify (line 516) and classify_all (line 1052); tests/sweep/test_classify.py lines 788 to 855 (exited rows, exact notes tuples at lines 836 and 843), tests/sweep/test_report.py, tests/sweep/test_probes_allowlist.py and tests/coord_watch/test_observation.py lines 301 to 405.

Acceptance criteria:
- T4.AC1: classify.py defines NOTE_EXITED_CONTRADICTED, EXIT_CONTRADICTION_MARGIN (60 seconds, with a shortcut comment) and _exit_contradicted(row, ctx) as described, and classify() and _rule_orca_exit_proof use it as described.
- T4.AC2: A row with verdict exited, dispatch_ended set, a readable transcript and last_activity more than 60 seconds after dispatch_ended gains the note; a row without those conditions gains nothing.
- T4.AC3: uv run pytest tests/sweep/test_classify.py passes unchanged (lines 788 to 855 included) and uv run ruff check src/superclaude/cli/sweep/classify.py reports no new errors.
- T4.AC4: Start state: none, launch path unchanged: src/superclaude/cli/sweep/classify.py:516
Global constraints: ## Constraints
- Only the files named in the tasks change: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, src/superclaude/cli/sweep/classify.py, and the test files tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/coord_watch/test_observation.py, tests/sweep/test_inbox_source.py.
- No pinned wording changes: the contract edits are additive and leave these intact: the first sentence of WC-6 and the phrase "after Orca's positive proof that the worker exited" (line 92), line 94, the L4 row (line 213) and the phrases "A sleeping worker is not dead." and "waits for the person (L5); that alone is never proof of death" (line 216), WC-5 (line 69), WC-14 (line 73), the wait line (line 137), the `[ASK-RELAY]` and `[SWEEP-CHANGE]` clauses of the per-type bullet (line 145), the S9 row prefix, lines 49 and 494. The worker brief (src/superclaude/cli/issue_pipeline/worker-brief.txt) is not changed, because its Report line and line order are pinned in tests/issue_pipeline/test_brief.py.
- The sweep stays read-only and recommends nothing; the 12 Orca read templates are unchanged. The classify.py change is display only: no class, rule result, evidence string or fenced_evidence value changes.
- The exact wording of every contract edit is in the merged fix named in ./source.md; where this plan and that wording differ, the "Self-review adjustments" section of the merged fix wins.
- Never edit anything under .claude/ by hand: edit src/superclaude/ and run make sync-dev.
Start sha: fc50fe2300ffdb3a03c61f00dd08f93202eb4dbe
Diff against the start snapshot: (git diff fc50fe2300ffdb3a03c61f00dd08f93202eb4dbe -- src/superclaude/cli/sweep/classify.py; the only file this task changed)
```
@@ -10,7 +10,7 @@
-from datetime import datetime
+from datetime import datetime, timedelta
@@ -84,6 +84,11 @@ NOTE_WC13 = "WC-13 violation, review"
 NOTE_EXITED_UNREADABLE = "Orca: exited; fenced evidence not readable"
+# Display only (issue 1620). Must not start with any ``observation.UNREAD_NOTES`` string, or a
+# settled row that carries it would block watcher seeding (issue 1443).
+NOTE_EXITED_CONTRADICTED = (
+    "exit contradicted: transcript has records after the Dispatch closed"
+)
 NOTE_FUTURE = "timestamp in the future"
@@ -107,6 +112,9 @@ _REFUSAL_CODES = (...)
 _GUARD_REFUSED = "guard refused:"
+# shortcut: unmeasured, measure the gap between a genuine exit and the next record before
+# tightening or loosening it.
+EXIT_CONTRADICTION_MARGIN = timedelta(seconds=60)
@@ -290,11 +298,33 @@ def _exit_proof(row: SessionRow) -> ...
     return None, (NOTE_EXITED_UNREADABLE,) if unreadable else ()
 
 
+def _exit_contradicted(row: SessionRow, ctx: SweepContext) -> bool:
+    """True when the joined transcript has a record later than the Dispatch close (issue 1620).
+
+    Display only. Known limit: ``last_activity`` counts every timestamped record of the
+    session (queue-operation, user and system records included, ``probes.py`` transcript
+    tail), while the worker contract's third live sign counts assistant records only.
+    So this is a hint for the report, never proof that the worker is alive.
+    """
+    orca = row.orca
+    if orca is None or orca.liveness_verdict != "exited":
+        return False
+    if orca.dispatch_ended is None or row.transcript_readable is not True:
+        return False
+    if row.last_activity is None:
+        return False
+    return (
+        ctx.now >= row.last_activity > orca.dispatch_ended + EXIT_CONTRADICTION_MARGIN
+    )
+
+
 def _rule_orca_exit_proof(row: SessionRow, ctx: SweepContext) -> Classification | None:
+    if _exit_contradicted(row, ctx):
+        return None
     return _exit_proof(row)[0]
@@ -523,6 +553,8 @@ def classify(row: SessionRow, ctx: SweepContext) -> Classification:
     notes = list(_blocked_contract(row)[1] + _exit_proof(row)[1] + result.notes)
+    if _exit_contradicted(row, ctx):
+        notes.append(NOTE_EXITED_CONTRADICTED)
     if row.orca is not None and row.orca.parent is not None:
```
Codegraph context: index_state: fresh; checked_at: 2026-12-22T18:21:18Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1620; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1620. Call codegraph only when index_state: fresh, never to widen scope. Q2b: changed symbols are _exit_proof's neighbour _exit_contradicted (new), _rule_orca_exit_proof and classify. Dependents confirmed by Grep: classify is called by classify_all and the tests of tests/sweep; _rule_orca_exit_proof is called through RULES; UNREAD_NOTES in src/superclaude/cli/coord_watch/observation.py imports NOTE_* constants from classify and was not changed. Q6 ran: uv run pytest tests/sweep/test_classify.py tests/sweep/test_report.py tests/sweep/test_probes_allowlist.py tests/coord_watch/test_observation.py gave 1051 passed; uv run ruff check on classify.py gave All checks passed!; ruff format --check gave 1 file already formatted.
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
