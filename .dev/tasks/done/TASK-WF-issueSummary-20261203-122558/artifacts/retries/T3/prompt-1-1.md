94da39a86071c8536b35e22b76e74a4396b7ad21
Review one task for spec compliance.

Task brief: 
## Task 3: Show invalid contracts in the existing report

Depends on: Task 2

In `src/superclaude/cli/sweep/report.py` add a bullet per invalid row in `_retained_problems`, under the existing "## Retained problems" heading (it has no early return), so `SECTIONS` stays at 13 entries and the 13-section test in `tests/sweep/test_report.py` stays unchanged. A row is invalid when any note of the row's classification starts with `NOTE_INVALID_CONTRACT` (not only the first note); each bullet shows ID, Class and the reasons. An unread contract (no contract read) never appears in this list, and an invalid one never appears in the no-contract-read group. Keep the report's `_distinct` row counting and the wording of existing sections unchanged. Mirror the note prefix in `report.py` the way `NO_CONTRACT` mirrors `classify.NOTE_NO_CONTRACT`, and add the same kind of equality check the existing tests use for that pair.

Acceptance criteria:
- A sweep result with one invalid contract prints a bullet for that row and its reasons under "## Retained problems"; with none it prints no such bullet. A row whose invalid-contract note is not its first note is still listed.
- The row of an unread contract still prints only under the existing no-contract-read group, and a row with an invalid contract prints in its own class section as before plus the retained-problems bullet, never in the no-contract-read group.
- `SECTIONS` still has 13 entries; the new case in `tests/sweep/test_report.py` covers the invalid, valid-only and unread-versus-invalid cases, and the existing cases, including the 13-section test, pass unchanged.

AC ids:
T3.AC1: A sweep result with one invalid contract prints a bullet for that row and its reasons under "## Retained problems"; with none it prints no such bullet. A row whose invalid-contract note is not its first note is still listed.
T3.AC2: The row of an unread contract still prints only under the existing no-contract-read group, and a row with an invalid contract prints in its own class section as before plus the retained-problems bullet, never in the no-contract-read group.
T3.AC3: `SECTIONS` still has 13 entries; the new case in `tests/sweep/test_report.py` covers the invalid, valid-only and unread-versus-invalid cases, and the existing cases, including the 13-section test, pass unchanged.
Global constraints: 
## Constraints

- Issue 792 scope only: add no module, no worker_done receiver, no duplicate-finish or identity-quarantine check, no PR, branch or regression field, and no new owner-maintained file.
- Keep the safeguards of `_contract` in `src/superclaude/cli/sweep/probes.py`: safe YAML load, path check, size limit, stable read and project scope.
- An unread contract (no ContractRecord, the group added by issue 1036) stays distinct from a parsed invalid one.
- Contract preservation after a worktree is gone belongs to issue 954 and is not taken on here.
- No live Orca run; the work is reader evidence, classification, report wiring and tests.
Start sha: 94da39a86071c8536b35e22b76e74a4396b7ad21
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/report.py b/src/superclaude/cli/sweep/report.py
index 3aa69e914..a7587dc80 100644
--- a/src/superclaude/cli/sweep/report.py
+++ b/src/superclaude/cli/sweep/report.py
@@ -55,6 +55,8 @@ WORKTREES_PS_LINE = (
 COULD_NOT_JOIN = "could not join Orca workers to transcripts (tab map empty or stale)"
 # Must equal ``classify.NOTE_NO_CONTRACT``.
 NO_CONTRACT = "no contract read for this row; finished needs a parsed contract"
+# Must equal ``classify.NOTE_INVALID_CONTRACT``: a parsed contract that failed validation.
+INVALID_CONTRACT = "invalid contract:"
 NO_CONTRACT_HEADING = "### Settled workers with no contract read ({n})"
 NO_CONTRACT_LINE = (
     "These workers have settled in Orca but no parsed contract was read for them, so "
@@ -562,6 +564,17 @@ def _retained_problems(result: SweepResult, ctx: SweepContext) -> str:
     for r in sorted(result.rows, key=lambda r: r.row.row_id):
         if WC13_NOTE in r.classification.notes:
             lines.append(f"{sanitize(r.row.row_id)}: {WC13_NOTE}")
+    # A parsed contract that failed validation, in whatever class its row is. Any note may
+    # carry the prefix (it is not always the first note); an unread contract never does.
+    for r in sorted(result.rows, key=lambda r: r.row.row_id):
+        invalid = next(
+            (n for n in r.classification.notes if n.startswith(INVALID_CONTRACT)), None
+        )
+        if invalid is not None:
+            lines.append(
+                f"{sanitize(r.row.row_id)} ({sanitize(r.classification.class_name)}): "
+                f"{sanitize(invalid)}"
+            )
     bound = int(result.summary["bound_reached"])  # type: ignore[call-overload]
     if bound >= 1:
         lines.append(
diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 7eba73b2d..cc503bee8 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -27,6 +27,7 @@ import pytest
 
 from superclaude.cli.sweep import report
 from superclaude.cli.sweep.classify import (
+    NOTE_INVALID_CONTRACT,
     NOTE_NO_CONTRACT,
     RULES,
     classify,
@@ -1508,6 +1509,37 @@ def test_no_settled_group_heading_when_no_row_has_the_missing_contract_note(ctx)
 
 def test_report_literal_equals_the_classifier_note():
     assert report.NO_CONTRACT == NOTE_NO_CONTRACT
+    assert report.INVALID_CONTRACT == NOTE_INVALID_CONTRACT
+
+
+def test_invalid_contract_rows_of_any_class_are_listed_under_retained_problems(ctx):
+    reasons = f"{NOTE_INVALID_CONTRACT} missing keys reason"
+    finished = crow(
+        "orca:D1",
+        FINISHED,
+        "finished",
+        notes=("partial: usable not yet judged", reasons),  # not the first note
+    )
+    waiting = crow("orca:D2", WAITING, "waiting_signal", kind="a", notes=(reasons,))
+    valid = crow("orca:D3", FINISHED, "finished")
+    unread = crow("orca:U1", UNKNOWN, "fallback", notes=(NOTE_NO_CONTRACT,))
+    text = report.render(result_of(ctx, [finished, waiting, valid, unread]), ctx)
+
+    retained = block(text, "## Retained problems").splitlines()
+    assert f"- orca:D1 ({FINISHED}): {reasons}" in retained
+    assert f"- orca:D2 ({WAITING}): {reasons}" in retained
+    assert not any("orca:D3" in line or "orca:U1" in line for line in retained)
+    assert NO_RECORDS not in retained
+    # the unread row stays in its own group, and no invalid row joins it
+    group = block(text, "## Could not determine").split(NO_CONTRACT_HEADING)[1]
+    assert "orca:U1" in group and "orca:D1" not in group and "orca:D2" not in group
+    assert len(report.SECTIONS) == 13
+
+
+def test_no_invalid_contract_bullet_when_no_row_has_the_note(ctx):
+    plain = result_of(ctx, [crow("orca:D1", FINISHED, "finished")])
+    retained = block(report.render(plain, ctx), "## Retained problems")
+    assert NOTE_INVALID_CONTRACT not in retained
 
 
 def test_wc13_row_is_listed_under_retained_problems(ctx):

Codegraph context
index_state: fresh
checked_at: 2026-12-03T12:30:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-792
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-792
call codegraph only when index_state: fresh, never to widen scope
Dependents of changed symbols not in the touched set (Q2b): _retained_problems has no direct callers; it is listed in the SECTIONS tuple of src/superclaude/cli/sweep/report.py (in the touched file) and rendered by report.render. The classifier note it filters on, NOTE_INVALID_CONTRACT, is defined in src/superclaude/cli/sweep/classify.py (changed by the previous task and not part of this diff).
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
