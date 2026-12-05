67f14051e4f367005557907ccb9de9516f0bcbfd
Review one task for spec compliance.

Task brief: 
## Task 11: Restore the lost `overhead` assertion in the record tests

In `tests/skills/test_issue_estimate_record.py`:
- In `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` (line 486), after the `working_time` assertion (`assert (record["working_time"] is None) == record["thin"]`) add `assert (record["overhead"] is None) == record["thin"]` (T-24). It holds in every phase because `class_figures` always returns an overhead dict for a class that is not thin (LK lines 1087 to 1105) and `_look_up` sets it only then (LK lines 1447 to 1449); with no class lookup `thin` is None and the expression is false.
- Add `test_the_record_has_no_overhead_for_a_thin_class` (T-25): phase 3, `adopted_arm="arm-a"`, a thin class (summary type `Feature`, as `tests/skills/test_issue_estimate_apply.py` lines 1327 to 1330 build it), built with `_write_env` and `_summary_with_type` (add `_summary_with_type` to the names the file already imports from the apply test module, lines 18 to 27) and run through the file's own `_apply(env, out, phase=3)` (line 55). Assert `record["overhead"] is None`, `result["overhead"] is None` and `record["working_time"] is None`.

Acceptance criteria:
- T11.AC1: `uv run pytest tests/skills/test_issue_estimate_record.py -v -k thin_class` passes (the new hermetic test T-25), and `uv run pytest tests/skills/test_issue_estimate_record.py --collect-only -q` lists `test_cli_record_against_the_shipped_files_when_the_real_registry_exists`, which holds the new T-24 assertion. That shipped-files test is expected to stay red until Task 13 regenerates the table: Task 6 changed the definitions hash, `check_table` refuses the stale table and `thin` stays None, so the whole-file run passes only in Task 13.
- T11.AC2: The record schema is unchanged (`RECORD_RESULT_KEYS` in LK, lines 720 to 729, is not edited).

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 67f14051e4f367005557907ccb9de9516f0bcbfd
Diff against the start snapshot: 
diff --git a/tests/skills/test_issue_estimate_record.py b/tests/skills/test_issue_estimate_record.py
index 7fd2b14ec..e50f5b68f 100644
--- a/tests/skills/test_issue_estimate_record.py
+++ b/tests/skills/test_issue_estimate_record.py
@@ -22,6 +22,7 @@ from tests.skills.test_issue_estimate_apply import (
     SUMMARY,
     _cli_args,
     _run,
+    _summary_with_type,
     _write_env,
     el,
 )
@@ -483,6 +484,19 @@ def test_cli_without_out_prints_the_same_keys_and_writes_no_record(tmp_path):
     assert not list(tmp_path.rglob("result.json"))
 
 
+def test_the_record_has_no_overhead_for_a_thin_class(tmp_path):
+    env = _write_env(
+        tmp_path / "env", adopted_arm="arm-a", summary=_summary_with_type("Feature")
+    )
+    out = tmp_path / "run"
+    result = _apply(env, out, phase=3)  # Feature, complex has n=2, below the floor
+    record = _record(out)
+    assert record["thin"] is True
+    assert record["overhead"] is None
+    assert result["overhead"] is None
+    assert record["working_time"] is None
+
+
 def test_cli_record_against_the_shipped_files_when_the_real_registry_exists(tmp_path):
     if not _REAL_REGISTRY.is_file():
         pytest.skip("the real registry .dev/estimation is absent")
@@ -500,6 +514,7 @@ def test_cli_record_against_the_shipped_files_when_the_real_registry_exists(tmp_
     record = _record(out)
     assert (record["projected_hours"] is None) == record["thin"]
     assert (record["working_time"] is None) == record["thin"]
+    assert (record["overhead"] is None) == record["thin"]
     # phase 3: a class with no level at the floor starts with the fallback words
     rest = record["basis"].removeprefix(
         "no adopted reference class: worker breakdown total; "


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the task adds one import name (`_summary_with_type`, already defined in tests/skills/test_issue_estimate_apply.py line 287 and used there), one assertion line and one new test in tests/skills/test_issue_estimate_record.py. No production symbol changed; `RECORD_RESULT_KEYS` in estimate_lookup.py is not part of any diff hunk of this task or the run. The new hermetic test T-25 passes (`-k thin_class`). The whole file shows 38 passed and 1 failed: the failure is `test_cli_record_against_the_shipped_files_when_the_real_registry_exists`, which holds the new T-24 assertion and fails at its earlier working_time assertion because Task 6 changed the definitions hash and the shipped table is refused until Task 13 (the plan says this test stays red until then; collect-only lists it). R2-1 check: `grep -c '(record\["overhead"\] is None) == record\["thin"\]' tests/skills/test_issue_estimate_record.py` prints 1.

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
