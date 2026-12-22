7b9dad3f65aac6ecf6fcd459992ae05da9af702c
Review one task for spec compliance.

Task brief: ## Task 12: Scope the regraded status in the shared review prompt and its twin

Depends on: Task 4, Task 5

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.5 (second bullet) and DV-4 of section 1. Files: `src/superclaude/rules/prompts/document_review_loop_prompts.md` and its twin `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` (both outside the allowed paths, decision D-3); tests in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R4.

Add one new bullet after line 63 (the `repeat_of` bullet) with the content of T-R4, and the same bytes in the plugin twin. Do not edit line 49 or line 62: the pin `tests/skills/test_review_prompt_overrides.py` line 123 requires "resolved, open or regressed against the revised candidate" in the brief, and the spec-panel callers of this prompt (`src/superclaude/commands/spec-panel.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`) never offer the new status.

Test `test_shared_prompt_scopes_regraded_to_simple_workflow_rereviews`: both prompt copies hold the new bullet with "`/sc:workflow` plan re-reviews of a Simple plan only", the two copies are byte-equal, and `rm._PRIOR_STATUSES` equals `findings.PRIOR_STATUSES + ("regraded",)` (the same assertion style as Task 4, kept here for the prompt).

Acceptance criteria:
- The new test passes and fails on the unchanged prompt; `tests/skills/test_review_prompt_overrides.py` and the review tests that call `findings.parse_block` pass unmodified.
- `src/superclaude/cli/review/findings.py` is byte-identical to its state before the task.
- Start state: none, launch path unchanged: src/superclaude/rules/prompts/document_review_loop_prompts.md:63

AC ids (source order):
T12.AC1: The new test passes and fails on the unchanged prompt; `tests/skills/test_review_prompt_overrides.py` and the review tests that call `findings.parse_block` pass unmodified.
T12.AC2: `src/superclaude/cli/review/findings.py` is byte-identical to its state before the task.
T12.AC3: Start state: none, launch path unchanged: src/superclaude/rules/prompts/document_review_loop_prompts.md:63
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
Start sha: 7b9dad3f65aac6ecf6fcd459992ae05da9af702c
Diff against the start snapshot: diff --git a/plugins/superclaude/rules/prompts/document_review_loop_prompts.md b/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
index c3d094f23..2758120bb 100644
--- a/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
+++ b/plugins/superclaude/rules/prompts/document_review_loop_prompts.md
@@ -61,6 +61,7 @@ The last section of every review report is `## Findings block`: one fenced code
 - Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["AC-0.4"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading check. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate: the text that is wrong; for a contradiction `anchor2` is the other side. `refs` lists the requirement ids and section numbers the finding rests on.
 - Prior line, re-reviews only: `{"prior": "L3", "status": "resolved"}`, with status resolved, open or regressed, one line per prior blocking finding id.
 - `repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else.
+- `regraded`, `/sc:workflow` plan re-reviews of a Simple plan only: a prior line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`) only on a Simple plan, only for a prior blocking finding whose only defect is test method, never for a Safety or data-loss finding. Pair each `regraded` prior line with exactly one finding line of severity MAJOR, `blocking` false, with an `anchor`, that carries `"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`) and is graded `Medium:`; the pair line never carries `repeat_of`. Write `regraded` and `regraded_of` nowhere else.
 - The block restates the findings discussed above it and adds none. The verdict line stays the reviewer's verdict.
 
 ### Fix map
diff --git a/src/superclaude/rules/prompts/document_review_loop_prompts.md b/src/superclaude/rules/prompts/document_review_loop_prompts.md
index c3d094f23..2758120bb 100644
--- a/src/superclaude/rules/prompts/document_review_loop_prompts.md
+++ b/src/superclaude/rules/prompts/document_review_loop_prompts.md
@@ -61,6 +61,7 @@ The last section of every review report is `## Findings block`: one fenced code
 - Finding line: `{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "<text copied exactly from the candidate>", "anchor2": "<optional second exact quote>", "refs": ["AC-0.4"], "claim": "<one sentence naming the wrong outcome>"}`. `severity` is CRITICAL, MAJOR or MINOR. `blocking` is true only for a finding that passes the grading check. `category` is one of contradiction, unpassable-check, data-loss, safety, missing-requirement, other. `anchor` is 12 to 200 characters copied exactly from the candidate: the text that is wrong; for a contradiction `anchor2` is the other side. `refs` lists the requirement ids and section numbers the finding rests on.
 - Prior line, re-reviews only: `{"prior": "L3", "status": "resolved"}`, with status resolved, open or regressed, one line per prior blocking finding id.
 - `repeat_of`, `/sc:workflow` plan re-reviews only: on the finding line of a blocking finding that restates a prior blocking finding marked `open` or `regressed`, write `"repeat_of": "<n>:<id>"`, where `<id>` is that prior finding's id and `<n>` is the number the brief gives; write it nowhere else.
+- `regraded`, `/sc:workflow` plan re-reviews of a Simple plan only: a prior line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`) only on a Simple plan, only for a prior blocking finding whose only defect is test method, never for a Safety or data-loss finding. Pair each `regraded` prior line with exactly one finding line of severity MAJOR, `blocking` false, with an `anchor`, that carries `"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`) and is graded `Medium:`; the pair line never carries `repeat_of`. Write `regraded` and `regraded_of` nowhere else.
 - The block restates the findings discussed above it and adds none. The verdict line stays the reviewer's verdict.
 
 ### Fix map
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 7848976d7..4a9d8b548 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4248,6 +4248,26 @@ def test_misplaced_after_merge_item_graded_missing_on_task():
     assert "A `Blocking (Safety):` finding is never regraded by this rule." in after
 
 
+def test_shared_prompt_scopes_regraded_to_simple_workflow_rereviews():
+    from superclaude.cli.review import findings
+
+    name = "rules/prompts/document_review_loop_prompts.md"
+    src, twin = (
+        _REPO / root / name for root in ("src/superclaude", "plugins/superclaude")
+    )
+    assert src.read_bytes() == twin.read_bytes()
+    text = _squash(src.read_text(encoding="utf-8"))
+    assert (
+        "- `regraded`, `/sc:workflow` plan re-reviews of a Simple plan only: a prior "
+        'line may carry status `regraded` (`{"prior": "L3", "status": "regraded"}`)'
+    ) in text
+    assert '`"regraded_of": "<n>:<id>"` (the same `n` rule as `repeat_of`)' in text
+    assert "the pair line never carries `repeat_of`" in text
+    # the older bullet that the spec-panel callers rely on is not widened
+    assert "with status resolved, open or regressed, one line per prior" in text
+    assert rm._PRIOR_STATUSES == findings.PRIOR_STATUSES + ("regraded",)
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
- document_review_loop_prompts.md: one bullet added after the repeat_of bullet (T-R4 of required-texts.md); line 49 and line 62 are not edited, so the older "with status resolved, open or regressed" bullet that the spec-panel callers rely on is unchanged and the new test pins that. Plugin twin is byte-equal.
- Readers of the prompt: tests/skills/test_review_prompt_overrides.py and the whole tests/review and tests/skills folders passed in a run (7282 passed) before one unrelated failure stopped it: a file-mode failure of build-template.sh (mode 700 in this checkout, recorded 755 in git), fixed by chmod 755 on tracked executables as the plan Constraints allow; that test file now passes (153).
- src/superclaude/cli/review/findings.py is untouched; the new test asserts the two status lists differ only by regraded.
- The new test fails against the Task 12 start prompt text (checked by restoring it temporarily) and passes now.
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
