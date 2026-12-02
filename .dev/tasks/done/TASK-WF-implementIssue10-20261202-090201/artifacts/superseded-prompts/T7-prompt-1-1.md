e2013af227af6832751b7fee7c23f854669a38bf
Review one task for spec compliance.

Task brief:   ## Task 7: Test the load command output and run the baseline gate sequence
  
  Depends on: Task 4, Task 5, Task 6
  
  In `tests/review/test_review_telemetry.py` add a test that runs the `load` command through `click.testing.CliRunner` on `superclaude.cli.review.telemetry_cmd.command` over a directory holding one new-style and one legacy record, and checks the printed JSON keys and `reconciliation` counts. Then run the issue's baseline sequence in this order and save the combined output to `./artifacts/ga-gate.md` together with the output of `git rev-parse HEAD` and `git diff --stat origin/integration...HEAD`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and the count of at least 38 tests in `tests/cli/reflect/test_verdict_mapping.py`. `make sync-dev` and `make verify-sync` must report no change under `.claude/`, and nothing under `.claude/` is staged.
  
  Acceptance criteria:
  - The CliRunner test passes and shows the four old keys plus `reconciliation` in the output.
  - Every command of the sequence exits 0, and the evidence file names the exact commit tested and shows the scoped diff touches only the three allowed files.
  - The failing-test count equals the recorded baseline (no new failure); any difference from the baseline in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` is explained in the evidence file.
Global constraints:   ## Constraints
  
  - Allowed edits are exactly three files: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py` and `tests/review/test_review_telemetry.py`. If a task needs any other file, stop and write that need into the pull request body; do not widen the scope.
  - Do not touch tier files, panel templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders, the lab (issue 487) or the future ledger and parser owners (issues 1040 and 1043). Record the formats actually used; never require a future format to exist.
  - Keep `SCHEMA_VERSION` as `review-telemetry/1`, the required key tuples (`REVIEWER_TOP`, `REVIEWER_GROUPS`, `OUTCOME_KEYS`), append-only files, supersession, the `model_scores` view and stratum separation unchanged. Every addition is optional, validated only when present, and rejected with an error when malformed.
  - No raw transcript, request body, credential or document text may enter a record: every new string is a short label matching the existing `_RUN_ID` pattern or a fixed vocabulary word.
  - Dollar amounts are optional and never part of reconciliation.
  - A grader call is never stored as its own `reviewer_run` row: `model_scores` counts every row of `reviewer_runs` and sums its cost counters, so a grader row would inflate reviewer run and cost cohorts. Grader evidence rides on the reviewer record it graded, in its own optional `grader_evidence` group. No new record kind is added and `_VIEW` stays unchanged.
  - Only gateway (proxy) evidence can make a call `served`. A transcript's model field and a model's self-identification are frontend attribution, not backend proof (`docs/reference/model-aliases.md`, evaluation rule: "A successful text reply or model self-identification does not prove which backend answered"), so transcript evidence can never produce `served`.
  - Size target: about 350 changed lines in total (an estimate, not a cap). If the work needs a producer change or a data migration outside the three files, re-estimate and stop.
Start sha: e2013af227af6832751b7fee7c23f854669a38bf
Diff against the start snapshot (touched files: tests/review/test_review_telemetry.py ):
diff --git a/tests/review/test_review_telemetry.py b/tests/review/test_review_telemetry.py
index 6ca096847..4d54d1724 100644
--- a/tests/review/test_review_telemetry.py
+++ b/tests/review/test_review_telemetry.py
@@ -8,8 +8,10 @@ import sqlite3
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
 from superclaude.cli.review import telemetry as tel
+from superclaude.cli.review import telemetry_cmd
 
 FIX = Path(__file__).parent / "fixtures"
 CLEAN = (FIX / "clean.md").read_text()
@@ -774,3 +776,22 @@ def test_grader_evidence_adds_no_row_and_no_cohort_weight(tmp_path):
         return n, view
 
     assert run(graded, "graded") == run(plain, "plain") == (1, [(1, 100.0)])
+
+
+def test_load_command_prints_the_old_keys_and_the_reconciliation_counts(tmp_path):
+    d = tmp_path / "t"
+    tel.append_record(d, reviewer_record())  # legacy record: no reconciliation
+    tel.append_record(d, full_record())  # new record: a match
+    res = CliRunner().invoke(
+        telemetry_cmd.command,
+        ["load", "--dir", str(d), "--db", str(tmp_path / "t.sqlite")],
+    )
+    assert res.exit_code == 0, res.output
+    out = json.loads(res.output)
+    assert out == {
+        "reviewer_runs": 2,
+        "outcomes": 0,
+        "invalid": 0,
+        "stratum_conflicts": 0,
+        "reconciliation": {"match": 1, "mismatch": 0, "unknown": 0},
+    }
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
