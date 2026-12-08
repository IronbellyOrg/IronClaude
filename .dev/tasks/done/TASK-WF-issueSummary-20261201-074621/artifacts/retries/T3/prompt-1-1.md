0135c830a6b643347c20b628074b51874f507fb9
Review one task for spec compliance.

Task brief: ## Task 3: Add regression tests for the grouping and the literal

Depends on: Task 2

In `tests/sweep/test_report.py` add three tests next to `test_sp16_literal_is_printed_under_could_not_determine` (line 1272), using its `crow`, `result_of`, `block` and `tables` helpers: (a) a row with the missing-contract note appears under the new heading and not in the first table, and a row without it does the opposite; (b) no heading is printed when no row has the note; (c) the local literal in `report.py` equals `NOTE_NO_CONTRACT` imported from `superclaude.cli.sweep.classify`. In `tests/sweep/test_cli_contract.py` keep the exact JSON key spec at lines 960-967 untouched and add an assertion in the existing JSON test that the missing-contract row keeps `class` equal to `could not determine` and its `notes` list holds the note, so the JSON stays the machine-readable source of the group.

Acceptance criteria (ids Ti.ACk in order):
T3.AC1: `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_classify.py -v` passes, including the three new tests.
T3.AC2: Breaking the literal in `report.py` makes test (c) fail, and removing the second table makes test (a) fail.
T3.AC3: `tests/sweep/test_classify.py` tests at lines 645-673 (`N_NO_CONTRACT` note only on a settled row without a contract) pass unchanged.

Global constraints: - Scope is the sweep subsystem only (`src/superclaude/cli/sweep/`, `tests/sweep/`, the sweep command and skill text). Do not build contract storage or retention; that is open issue 954.
- Do not reimplement the delivered fixes of PRs 937, 945 and 948 (paged worker list, demand-sized reads, relative contract paths, removed-worktree reason). Reuse their tests.
- Keep the eight class names in `src/superclaude/cli/sweep/models.py` (`CLASSES`) and the JSON `summary` key set unchanged: `tests/sweep/test_cli_contract.py` pins both exactly. A settled worker without a parsed contract stays classed "could not determine" and is never reported as finished.
- The sweep stays read-only. Keep the five-minute minimum between coordinator sweeps and no cleanup or retry from a label (WC-16).
- Accepted limitations FIN-F7 and D-01 on parent issue 534 and the 194 contracts accepted as lost on issue 766 stay out of scope.
- Edit `src/superclaude/` sources only, then run `make sync-dev`; never stage `.claude/` mirrors. Primitive text names installed paths, not `src/superclaude/...`.
Start sha: 0135c830a6b643347c20b628074b51874f507fb9
Diff against the start snapshot: diff --git a/tests/sweep/test_report.py b/tests/sweep/test_report.py
index 62cd25f34..f7249b98d 100644
--- a/tests/sweep/test_report.py
+++ b/tests/sweep/test_report.py
@@ -27,6 +27,7 @@ import pytest
 
 from superclaude.cli.sweep import report
 from superclaude.cli.sweep.classify import (
+    NOTE_NO_CONTRACT,
     RULES,
     classify,
     classify_all,
@@ -1278,6 +1279,33 @@ def test_sp16_literal_is_printed_under_could_not_determine(ctx):
     assert SP16 not in report.render(without, ctx)
 
 
+NO_CONTRACT_HEADING = "### Settled workers with no contract read"
+
+
+def test_settled_workers_with_no_contract_read_are_their_own_group(ctx):
+    unread = crow("orca:U1", UNKNOWN, "fallback", notes=(NOTE_NO_CONTRACT,))
+    other = crow("orca:U2", UNKNOWN, "fallback", notes=("some other reason",))
+    section = block(
+        report.render(result_of(ctx, [unread, other]), ctx), "## Could not determine"
+    )
+    head, group = section.split(NO_CONTRACT_HEADING)
+    assert [r["ID"] for r in tables(head)[0][1]] == ["orca:U2"]
+    assert [r["ID"] for r in tables(group)[0][1]] == ["orca:U1"]
+    assert report.NO_CONTRACT_LINE in group
+    assert (
+        "Distinct affected sessions: 2" in group
+    )  # one distinct line covers both tables
+
+
+def test_no_settled_group_heading_when_no_row_has_the_missing_contract_note(ctx):
+    plain = result_of(ctx, [crow("orca:U1", UNKNOWN, "fallback")])
+    assert NO_CONTRACT_HEADING not in report.render(plain, ctx)
+
+
+def test_report_literal_equals_the_classifier_note():
+    assert report.NO_CONTRACT == NOTE_NO_CONTRACT
+
+
 def test_wc13_row_is_listed_under_retained_problems(ctx):
     flagged = crow(
         "orca:D9", WORKING, "working", notes=(WC13,), orca=obs("D9", parent="D0")
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 65afe9767..2cd429c3c 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -36,6 +36,7 @@ import pytest
 from click.testing import CliRunner
 
 from superclaude.cli.sweep import commands, probes, sweep_group
+from superclaude.cli.sweep.classify import NOTE_NO_CONTRACT
 from superclaude.cli.sweep.models import CLASSES
 
 FIXTURES = Path(__file__).parent / "fixtures"
@@ -1172,6 +1173,11 @@ def test_a_captured_finished_worker_is_not_reported_as_working(env):
 
     assert _row(payload, row_id)["class"] != "working"
     assert payload["summary"]["counts"]["working"] == 0
+    # Issue 590: the worker settled with no contract read stays in the could-not-determine
+    # class; the JSON keeps the note that the report's separate group is built from.
+    row = _row(payload, row_id)
+    assert row["class"] == "could not determine"
+    assert NOTE_NO_CONTRACT in row["notes"]
 
 
 # =========================================================================================

Codegraph context: index_state: fresh, checked_at: 2026-12-01T21:33:31Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-590, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-590. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (only test files changed, no symbol definitions). Extras run by the orchestrator: ruff check and format pass; `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py tests/sweep/test_classify.py`: 344 passed (341 before). Mutation checks run and undone by the orchestrator: with the literal in report.py changed, test_settled_workers_with_no_contract_read_are_their_own_group and test_report_literal_equals_the_classifier_note fail; with the second table removed, test_settled_workers_with_no_contract_read_are_their_own_group fails; report.py was restored byte for byte afterwards. tests/sweep/test_classify.py is not in the diff and its tests at lines 645-673 pass.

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
