0003f9b9d24cc4e9100c602907ecab30677ecc31
Review one task for spec compliance.

Task brief: ## Task 10: Allow an optional After merge plan section in the template and the gate text

Covers: REQ-1454004, REQ-1454005

Source section: `./source.md` section 6. Files: `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` (line 32), `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` (line 18), their plugin twins, the byte copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (equality test `tests/commands/test_workflow_command.py` near line 84; it is outside the allowed paths and is part of decision D-3), and tests in `tests/skills/test_workflow_remediation.py` and `tests/skills/test_plan_gate.py`. Text: `./artifacts/required-texts.md` section T-R7.

Apply the T-R7 content for the template comment (line 32) and for `quality-gates.md` (line 18). No gate rule changes (lines 28, 30 and 33 stay). Copy the template to `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (byte-equal) and both changed skill files to their plugin twins. No script changes: the publish gate reads three contract keys (`remediate.py` lines 1757-1760) and `/sc:implement` enumerates tasks from checkbox items, numbered items and `## Task N` headings (`src/superclaude/skills/sc-implement-protocol/SKILL.md` lines 92-98), so the section is invisible to both.

Tests: in `tests/skills/test_workflow_remediation.py`, `test_quality_gates_and_template_define_the_after_merge_section` (`quality-gates.md` body shape, the template comment and its two skill copies name the optional last `## After merge` and forbid requirement ids and launch-context ids there); in `tests/skills/test_plan_gate.py`, `test_gate_passes_a_reviewed_plan_with_an_after_merge_section` (guard: a package whose plan has `## Task 1:` and an `## After merge` bullet, a `"1.1"` contract and the matching digest passes `remediate.py gate`, using the helpers `write_pkg`, `gate`, `assert_pass` near lines 69-102) and `test_after_merge_heading_is_not_an_implement_task` (guard: `archive_workspace._TASK_HEADING` finds only task 1 in that plan).

Acceptance criteria:
- The pin test passes and fails on the unchanged files (line 32 forbids plan-wide verification sections); both guards pass before and after.
- `tests/commands/test_workflow_command.py` template equality and mirror tests pass; the three template copies and the two skill twins are byte-equal.
- The template comment says what belongs in the section (needs the merged default branch, a state a deployed or remote service gets only from this merge, or time after merge; a missing credential is not a reason), that each task keeps a local acceptance bullet, and that `/sc:implement` never runs the section.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:32

AC ids (source order):
T10.AC1: The pin test passes and fails on the unchanged files (line 32 forbids plan-wide verification sections); both guards pass before and after.
T10.AC2: `tests/commands/test_workflow_command.py` template equality and mirror tests pass; the three template copies and the two skill twins are byte-equal.
T10.AC3: The template comment says what belongs in the section (needs the merged default branch, a state a deployed or remote service gets only from this merge, or time after merge; a missing credential is not a reason), that each task keeps a local acceptance bullet, and that `/sc:implement` never runs the section.
T10.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md:32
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
Start sha: 0003f9b9d24cc4e9100c602907ecab30677ecc31
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
index 7f3174d64..61cb9c6be 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
@@ -29,7 +29,7 @@ It carries an `LC-` id on a line that is not a `Start state:` bullet, and the ga
 Delivery files (code, tests, docs) use repo-relative paths and stay canonical in the repo. Evidence or generated output a task owns goes under ./artifacts/ in this package (package-relative, e.g. ./artifacts/t2-test.log); never write operational links that embed an absolute path or a .dev/tasks/to-do/ prefix.
 No bulk tasks ("update all handlers"); name each file or component.
 For multi-item work, list every item explicitly in the plan; do not leave discovery to the executor.
-Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections.
+Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections. One exception: one optional last section `## After merge`, after the last task, of plain `- ` bullets, each of the shape `- Task <N>: <criterion>; why after merge: <reason>; runs: <role>; check: <command or observation>; expected: <result>`. It holds only criteria whose check needs the merged default branch, a state a deployed or remote service gets only from this merge, or time elapsed after merge (a missing credential is not a reason). It carries no requirement id (`REQ-`), no launch-context id (`LC-`) and no checkbox or numbered line. A mixed criterion keeps its locally testable part under its task, and each task keeps at least one local `Acceptance criteria:` bullet. `/sc:implement` never runs the section.
 This is not a task-file checklist; /sc:implement handles per-task review and the progress ledger. -->
 
 Source: [PRD/spec path or feature request]
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
index 35ddf138a..bc0010368 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
@@ -15,7 +15,7 @@ created_date: "YYYY-MM-DD"
 
 Field rules (outside the machine example; write values bare, never with trailing `#` comments): `source` is the package-relative snapshot, never the original absolute path. `slug` equals the package directory name, e.g. `TASK-WF-authLogin-20261001-063000`. `priority` is the source's own priority, else `Medium`; never inferred. `created_date` is today (UTC) from the session date; never invented.
 
-Body = `00_mdtm_template_simple_task.md` shape: `# <title>`, `Source: ./source.md`, `Goal:`, optional `## Constraints`, `## Phase N:` group headings, `## Task N:` items with `Acceptance criteria:`.
+Body = `00_mdtm_template_simple_task.md` shape: `# <title>`, `Source: ./source.md`, `Goal:`, optional `## Constraints`, `## Phase N:` group headings, `## Task N:` items with `Acceptance criteria:`, and an optional last `## After merge` of plain bullets.
 
 Operational lookup fields and links are package-relative (`./…`) or repo-relative; none may embed an absolute path or an old `.dev/tasks/to-do/` prefix (the package later moves to `done/`). Quoting source text or forensic paths in prose is fine.
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md b/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
index 7f3174d64..61cb9c6be 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md
@@ -29,7 +29,7 @@ It carries an `LC-` id on a line that is not a `Start state:` bullet, and the ga
 Delivery files (code, tests, docs) use repo-relative paths and stay canonical in the repo. Evidence or generated output a task owns goes under ./artifacts/ in this package (package-relative, e.g. ./artifacts/t2-test.log); never write operational links that embed an absolute path or a .dev/tasks/to-do/ prefix.
 No bulk tasks ("update all handlers"); name each file or component.
 For multi-item work, list every item explicitly in the plan; do not leave discovery to the executor.
-Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections.
+Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections. One exception: one optional last section `## After merge`, after the last task, of plain `- ` bullets, each of the shape `- Task <N>: <criterion>; why after merge: <reason>; runs: <role>; check: <command or observation>; expected: <result>`. It holds only criteria whose check needs the merged default branch, a state a deployed or remote service gets only from this merge, or time elapsed after merge (a missing credential is not a reason). It carries no requirement id (`REQ-`), no launch-context id (`LC-`) and no checkbox or numbered line. A mixed criterion keeps its locally testable part under its task, and each task keeps at least one local `Acceptance criteria:` bullet. `/sc:implement` never runs the section.
 This is not a task-file checklist; /sc:implement handles per-task review and the progress ledger. -->
 
 Source: [PRD/spec path or feature request]
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md b/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
index 35ddf138a..bc0010368 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md
@@ -15,7 +15,7 @@ created_date: "YYYY-MM-DD"
 
 Field rules (outside the machine example; write values bare, never with trailing `#` comments): `source` is the package-relative snapshot, never the original absolute path. `slug` equals the package directory name, e.g. `TASK-WF-authLogin-20261001-063000`. `priority` is the source's own priority, else `Medium`; never inferred. `created_date` is today (UTC) from the session date; never invented.
 
-Body = `00_mdtm_template_simple_task.md` shape: `# <title>`, `Source: ./source.md`, `Goal:`, optional `## Constraints`, `## Phase N:` group headings, `## Task N:` items with `Acceptance criteria:`.
+Body = `00_mdtm_template_simple_task.md` shape: `# <title>`, `Source: ./source.md`, `Goal:`, optional `## Constraints`, `## Phase N:` group headings, `## Task N:` items with `Acceptance criteria:`, and an optional last `## After merge` of plain bullets.
 
 Operational lookup fields and links are package-relative (`./…`) or repo-relative; none may embed an absolute path or an old `.dev/tasks/to-do/` prefix (the package later moves to `done/`). Quoting source text or forensic paths in prose is fine.
 
diff --git a/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md b/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
index 7f3174d64..61cb9c6be 100644
--- a/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
+++ b/src/superclaude/templates/workflow/00_mdtm_template_simple_task.md
@@ -29,7 +29,7 @@ It carries an `LC-` id on a line that is not a `Start state:` bullet, and the ga
 Delivery files (code, tests, docs) use repo-relative paths and stay canonical in the repo. Evidence or generated output a task owns goes under ./artifacts/ in this package (package-relative, e.g. ./artifacts/t2-test.log); never write operational links that embed an absolute path or a .dev/tasks/to-do/ prefix.
 No bulk tasks ("update all handlers"); name each file or component.
 For multi-item work, list every item explicitly in the plan; do not leave discovery to the executor.
-Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections.
+Keep outputs and acceptance criteria inside each Task; no plan-wide Outputs/Success Criteria/Verification sections. One exception: one optional last section `## After merge`, after the last task, of plain `- ` bullets, each of the shape `- Task <N>: <criterion>; why after merge: <reason>; runs: <role>; check: <command or observation>; expected: <result>`. It holds only criteria whose check needs the merged default branch, a state a deployed or remote service gets only from this merge, or time elapsed after merge (a missing credential is not a reason). It carries no requirement id (`REQ-`), no launch-context id (`LC-`) and no checkbox or numbered line. A mixed criterion keeps its locally testable part under its task, and each task keeps at least one local `Acceptance criteria:` bullet. `/sc:implement` never runs the section.
 This is not a task-file checklist; /sc:implement handles per-task review and the progress ledger. -->
 
 Source: [PRD/spec path or feature request]
diff --git a/tests/skills/test_plan_gate.py b/tests/skills/test_plan_gate.py
index 115c00cc7..5a544d62f 100644
--- a/tests/skills/test_plan_gate.py
+++ b/tests/skills/test_plan_gate.py
@@ -673,3 +673,36 @@ def test_a_record_for_another_repository_name_is_refused(tmp_path):
     store = write_record(tmp_path, head_of(root), repository="acme/other")
     rc, out, err = with_record(root, store)
     assert rc == 1 and "acme/other" in out["record"]["reason"]
+
+
+# --------------------------------------------------------------------------
+# Issue 1454: an optional last ``## After merge`` section is invisible to both
+# the publish gate and the implement executor's task enumeration.
+# --------------------------------------------------------------------------
+AFTER_MERGE_PLAN = (
+    "# plan\n\n## Task 1: Do it\n\nAcceptance criteria:\n- a local check\n\n"
+    "## After merge\n\n- Task 1: the service shows it; why after merge: needs the "
+    "deployed service; runs: operator; check: open the page; expected: it shows\n"
+)
+
+
+def test_gate_passes_a_reviewed_plan_with_an_after_merge_section(tmp_path):
+    root = make_repo(tmp_path)
+    digest = hashlib.sha256(AFTER_MERGE_PLAN.encode()).hexdigest()
+    write_pkg(
+        root,
+        c(HEAD, "review_verdict: PASS", f"reviewed_plan_sha256: {digest}"),
+        plan=AFTER_MERGE_PLAN,
+    )
+    assert_pass(gate(root), unreviewed=False)
+
+
+def test_after_merge_heading_is_not_an_implement_task():
+    import importlib.util
+
+    path = _SCRIPT.parents[2] / "sc-implement-protocol/scripts/archive_workspace.py"
+    spec = importlib.util.spec_from_file_location("archive_workspace_probe", path)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    found = [m.group(1) for m in module._TASK_HEADING.finditer(AFTER_MERGE_PLAN)]
+    assert found == ["1"]
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 373a5b280..89308d50a 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4168,6 +4168,35 @@ def test_remediation_ref_final_review_bullet_has_the_simple_plan_line():
     assert '"Simple plan: yes"' in final and "`REM complexity" in final
 
 
+def test_quality_gates_and_template_define_the_after_merge_section():
+    gates = _squash((_SKILL_DIR / "refs/quality-gates.md").read_text(encoding="utf-8"))
+    assert (
+        "items with `Acceptance criteria:`, and an optional last `## After merge` "
+        "of plain bullets."
+    ) in gates
+    name = "00_mdtm_template_simple_task.md"
+    copies = (
+        _SKILL_DIR / "refs" / name,
+        _TWIN_DIR / "refs" / name,
+        _REPO / "src/superclaude/templates/workflow" / name,
+    )
+    for path in copies:
+        text = _squash(path.read_text(encoding="utf-8"))
+        for needle in (
+            "one optional last section `## After merge`, after the last task",
+            "why after merge: <reason>; runs: <role>; check:",
+            "the merged default branch",
+            "(a missing credential is not a reason)",
+            "no requirement id (`REQ-`), no launch-context id (`LC-`)",
+            "each task keeps at least one local `Acceptance criteria:` bullet",
+            "`/sc:implement` never runs the section",
+        ):
+            assert needle in text, (path.name, needle)
+        # the old rule stays; the section is the one named exception
+        assert "no plan-wide Outputs/Success Criteria/Verification sections" in text
+    assert len({p.read_bytes() for p in copies}) == 1
+
+
 def test_skill_wave_4_names_the_two_exceptions():
     (para,) = [x for x in _skill().split("\n") if x.startswith("Final step of plan")]
     para = _squash(para)

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- Text only: the comment line of refs/00_mdtm_template_simple_task.md (line 32) and the Body sentence of refs/quality-gates.md (line 18). The gate rules at lines 28, 30 and 33 are untouched; no script changed (the publish gate reads three contract keys and /sc:implement enumerates tasks from checkbox items, numbered items and ## Task N headings, so an ## After merge section is invisible to both; two guard tests in tests/skills/test_plan_gate.py show that).
- Byte copies: the template is also at src/superclaude/templates/workflow/00_mdtm_template_simple_task.md (equality test in tests/commands/test_workflow_command.py passes) and in the plugin twin; quality-gates.md has its plugin twin. All five copies equal their sources.
- Other readers of these files (tests/unit/test_cli_install.py, tests/skills/test_workflow_criteria_citation.py, tests/skills/test_workflow_launch_context.py, tests/commands/test_workflow_command.py, the whole remediation test file) pass.
- The new pin test fails against the Task 10 start files (the old line 32 forbids the section) by construction: the new strings are absent there. The two plan-gate tests are guards that pass before and after.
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
