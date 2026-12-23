110d123abeeb9d7fdf66d764110aa48e20f7be83
Review one task for spec compliance.

Task brief: ## Task 9: Add the Wave 4 call-site sentence to SKILL.md

Depends on: Task 2

Covers: REQ-1454001, REQ-1454004

Source section: `./source.md` section 4.5 (third bullet), and Revision 1 (row 9). Files: `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, its plugin twin, a test in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R2.

In the Wave 4 section of `SKILL.md`, inside the existing review paragraph that invokes `/sc:reflect --mode pre` (near line 91), add the sentence of T-R2 and the plain statements that follow it there: before the reflect call the coordinator runs `REM complexity --package <pkg>` and states "Simple plan: yes" or "Simple plan: no", and states the same line in every re-review brief and in the final-review brief; a quick first review runs reflect Tier 1 at orchestrator level and does not read `reflect-reviewer.md`; the effect of the sentence on that review is UNVERIFIED and is shown by a recorded quick first-review run; `regraded` bounds a miss to one fix round; `sc-reflect-protocol` is not edited. Do not change the flags of the reflect call. Copy the file to the plugin twin.

Test `test_skill_wave_4_names_the_two_exceptions`: the Wave 4 paragraph holds "Simple plan: yes", "REM complexity" with the step that runs it before the reflect call, and the After-merge criteria rule, and still holds `--mode pre`, `--spec <pkg>/source.md` and `--tasklist <pkg>/<id>.md`.

Acceptance criteria:
- The new test passes and fails on the unchanged file; the existing Wave 4 and Wave 4R pins (for example `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route`) pass.
- The paragraph says in plain words that the effect on a quick first review is unverified and how it will be shown.
- The plugin twin of `SKILL.md` is byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/SKILL.md:91

AC ids (source order):
T9.AC1: The new test passes and fails on the unchanged file; the existing Wave 4 and Wave 4R pins (for example `test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_medium_route`) pass.
T9.AC2: The paragraph says in plain words that the effect on a quick first review is unverified and how it will be shown.
T9.AC3: The plugin twin of `SKILL.md` is byte-equal.
T9.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/SKILL.md:91
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: 110d123abeeb9d7fdf66d764110aa48e20f7be83
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/SKILL.md b/plugins/superclaude/skills/sc-workflow-protocol/SKILL.md
index 5c7c65161..72f0fb238 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/SKILL.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/SKILL.md
@@ -88,7 +88,7 @@ quick = schema-min. standard/deep = full. Fail → STOP `E-GATE`.
 
 **Pre-check (advisory, before the reflect call).** For each task, confirm that the files it names exist, its symbols resolve and its listed dependents are real, and list dependents of the touched symbols that no task names (codegraph when fresh, else Grep, Glob and Read; no new readiness check). Write the result under `## Pre-check` in `<pkg>/artifacts/codegraph-grounding.md` and print a one-line count with the plan path. It never edits `<id>.md` and never changes `status`; a failure of this step is only a `graph:*` note.
 
-Final step of plan generation; runs only after Wave 3 passed, and **before** the Wave 5 contract and any `--handoff` (so an unreflected plan is never implemented). Invoke `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` via Skill (`sc:reflect-protocol`), defaults for every other flag, no `--remediate`. **Depth:** when this run's depth is `quick`, the call also passes `--depth quick`, so the review stays in Tier 1 (reflect's Step 1B.2b lets an explicit `--depth quick` override the `parsed-sparse` rule that otherwise forces Tier 2). For `standard` and `deep` the call passes no `--depth`: `deep` would force Tier 2 and `standard` is reflect's default. Record reflect's `status` and `report_path` (from its `return-contract.yaml`) as `reflect_status` / `reflect_report_path`, and print both with the plan path.
+Final step of plan generation; runs only after Wave 3 passed, and **before** the Wave 5 contract and any `--handoff` (so an unreflected plan is never implemented). Invoke `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` via Skill (`sc:reflect-protocol`), defaults for every other flag, no `--remediate`. **Depth:** when this run's depth is `quick`, the call also passes `--depth quick`, so the review stays in Tier 1 (reflect's Step 1B.2b lets an explicit `--depth quick` override the `parsed-sparse` rule that otherwise forces Tier 2). For `standard` and `deep` the call passes no `--depth`: `deep` would force Tier 2 and `standard` is reflect's default. Record reflect's `status` and `report_path` (from its `return-contract.yaml`) as `reflect_status` / `reflect_report_path`, and print both with the plan path. Before the reflect call the coordinator runs `REM complexity --package <pkg>` (`REM` is the script of Wave 4R, `refs/remediation.md`) and states "Simple plan: yes" or "Simple plan: no", and it states the same line in every re-review brief and in the final-review brief. The review applies the Simple-plan test-method exception of the review severity rule when the coordinator has stated "Simple plan: yes" for this plan from `REM complexity`, and the After-merge criteria rule of that severity rule for every plan. A quick first review runs reflect Tier 1 at orchestrator level and does not read `reflect-reviewer.md`; the effect of this sentence on that review is UNVERIFIED and is shown by a recorded quick first-review run. `regraded` (a prior status of the re-review card) bounds a miss to one fix round. `sc-reflect-protocol` is not edited.
 
 Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) that call passes `--unattended --output <report-dir>/nested/reflect-<n>/` (reflect's own directory flag; workflow's `--output` stays retired; `<n>` counts from 1 and is never reused), still without `--remediate` (and with `--depth quick` when this run's depth is `quick`, as above), and the nested contract is listed in `artifacts`, also when the call failed.
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/SKILL.md b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
index 5c7c65161..72f0fb238 100644
--- a/src/superclaude/skills/sc-workflow-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
@@ -88,7 +88,7 @@ quick = schema-min. standard/deep = full. Fail → STOP `E-GATE`.
 
 **Pre-check (advisory, before the reflect call).** For each task, confirm that the files it names exist, its symbols resolve and its listed dependents are real, and list dependents of the touched symbols that no task names (codegraph when fresh, else Grep, Glob and Read; no new readiness check). Write the result under `## Pre-check` in `<pkg>/artifacts/codegraph-grounding.md` and print a one-line count with the plan path. It never edits `<id>.md` and never changes `status`; a failure of this step is only a `graph:*` note.
 
-Final step of plan generation; runs only after Wave 3 passed, and **before** the Wave 5 contract and any `--handoff` (so an unreflected plan is never implemented). Invoke `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` via Skill (`sc:reflect-protocol`), defaults for every other flag, no `--remediate`. **Depth:** when this run's depth is `quick`, the call also passes `--depth quick`, so the review stays in Tier 1 (reflect's Step 1B.2b lets an explicit `--depth quick` override the `parsed-sparse` rule that otherwise forces Tier 2). For `standard` and `deep` the call passes no `--depth`: `deep` would force Tier 2 and `standard` is reflect's default. Record reflect's `status` and `report_path` (from its `return-contract.yaml`) as `reflect_status` / `reflect_report_path`, and print both with the plan path.
+Final step of plan generation; runs only after Wave 3 passed, and **before** the Wave 5 contract and any `--handoff` (so an unreflected plan is never implemented). Invoke `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` via Skill (`sc:reflect-protocol`), defaults for every other flag, no `--remediate`. **Depth:** when this run's depth is `quick`, the call also passes `--depth quick`, so the review stays in Tier 1 (reflect's Step 1B.2b lets an explicit `--depth quick` override the `parsed-sparse` rule that otherwise forces Tier 2). For `standard` and `deep` the call passes no `--depth`: `deep` would force Tier 2 and `standard` is reflect's default. Record reflect's `status` and `report_path` (from its `return-contract.yaml`) as `reflect_status` / `reflect_report_path`, and print both with the plan path. Before the reflect call the coordinator runs `REM complexity --package <pkg>` (`REM` is the script of Wave 4R, `refs/remediation.md`) and states "Simple plan: yes" or "Simple plan: no", and it states the same line in every re-review brief and in the final-review brief. The review applies the Simple-plan test-method exception of the review severity rule when the coordinator has stated "Simple plan: yes" for this plan from `REM complexity`, and the After-merge criteria rule of that severity rule for every plan. A quick first review runs reflect Tier 1 at orchestrator level and does not read `reflect-reviewer.md`; the effect of this sentence on that review is UNVERIFIED and is shown by a recorded quick first-review run. `regraded` (a prior status of the re-review card) bounds a miss to one fix round. `sc-reflect-protocol` is not edited.
 
 Under `--unattended` (shared rules: `~/.claude/WORKER-CONTRACT.md`) that call passes `--unattended --output <report-dir>/nested/reflect-<n>/` (reflect's own directory flag; workflow's `--output` stays retired; `<n>` counts from 1 and is never reused), still without `--remediate` (and with `--depth quick` when this run's depth is `quick`, as above), and the nested contract is listed in `artifacts`, also when the call failed.
 
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 45ff7cf19..373a5b280 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4168,6 +4168,20 @@ def test_remediation_ref_final_review_bullet_has_the_simple_plan_line():
     assert '"Simple plan: yes"' in final and "`REM complexity" in final
 
 
+def test_skill_wave_4_names_the_two_exceptions():
+    (para,) = [x for x in _skill().split("\n") if x.startswith("Final step of plan")]
+    para = _squash(para)
+    assert 'states "Simple plan: yes" or "Simple plan: no"' in para
+    assert (
+        "Before the reflect call the coordinator runs `REM complexity --package <pkg>`"
+        in para
+    )
+    assert "the After-merge criteria rule of that severity rule for every plan" in para
+    assert "UNVERIFIED" in para and "`sc-reflect-protocol` is not edited" in para
+    for call in ("--mode pre", "--spec <pkg>/source.md", "--tasklist <pkg>/<id>.md"):
+        assert call in para, call
+
+
 def test_return_contract_scope_names_changed_sections():
     text = _squash((_SKILL_DIR / "refs/return-contract.md").read_text(encoding="utf-8"))
     assert (

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- SKILL.md Wave 4 paragraph (the single line that holds the reflect call) got the T-R2 sentence and the plain statements after "print both with the plan path." The line still holds the call text once and no --t2-engine, so tests/review/test_review_loop_end_to_end.py (documented_path_problems: exactly one line with the call, defaults and no --remediate, quick-depth clause) passes; tests/commands/test_workflow_command.py and the whole remediation test file pass.
- No script, no other protocol file and no command file changed. sc-reflect-protocol is not edited (the sentence says so). The plugin twin of SKILL.md is byte-equal.
- The new test fails against the Task 9 start text (checked by restoring the old file temporarily) and passes now.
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
