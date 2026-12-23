5a96e9b0676bad996b89e62ce7db14101e44b57d
Review one task for spec compliance.

Task brief: ## Task 8: State the hunk surface and the Simple brief line in remediation.md

Depends on: Task 1, Task 2, Task 5

Covers: REQ-1454001, REQ-1454002, REQ-1454005

Source section: `./source.md` section 3.3 and 4.5, and Revision 1 (row 5). Files: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, their plugin twins, tests in `tests/skills/test_workflow_remediation.py`. Texts: `./artifacts/required-texts.md` sections T-R1 and T-R5.

In `refs/remediation.md` section 4 apply T-R1: the Inputs bullet (line 97), the Scope bullet (line 99) and the final-review bullet (line 102), each with its sentence, and apply T-R5: the appended sentence on the Repeat links bullet (line 101), the one brief line "Simple plan: yes" or "Simple plan: no" in the bullet of section 4 that starts "The reviewer is read-only and runs no commands" (line 98, the bullet that describes the reviewer's brief; finding 2), and the same line in the final-review bullet (line 102), written only from `REM complexity`. In `refs/return-contract.md` change line 36 as T-R1 says. The shared review prompt is not edited here. Keep untouched and passing: the intro (`test_workflow_remediation.py` lines 2677-2682), the owner quote and R0 sentence (lines 2815-2821), the stop definition (lines 2826-2846), the issue 1414 pins (lines 3628-3659) and "The ten remediation fields are additive" (line 2804). Copy both files to their plugin twins.

Tests: `test_remediation_ref_re_review_scope_keeps_the_hunk_surface` (in both skill copies section 4 holds "a new finding outside that surface is never blocking, so it cannot start a fix cycle" and the Inputs line names `changed sections` as input only; both copies of `src/superclaude/rules/prompts/document_review_loop_prompts.md` still hold "a finding outside the surface is never blocking"), `test_rereview_and_final_review_keep_safety_blocking_outside_surface` (the Scope bullet and the final-review bullet both hold "a `Blocking (Safety):` finding blocks wherever it sits"), `test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence` (the Repeat links bullet holds the regraded sentence; that line-98 bullet, taken as that one bullet, holds "Simple plan: no" and "written by the coordinator only from the output of `REM complexity --package <dir>`", which the regraded sentence does not hold; finding 2) and `test_remediation_ref_final_review_bullet_has_the_simple_plan_line` (the bullet that starts "**The final review**", taken as that one bullet and not section 4 as a whole, holds "Simple plan: yes" and `REM complexity`).

Acceptance criteria:
- The four new tests pass and fail on the unchanged files (the sentences are absent at lines 99 and 102); the brief-line test also fails when only the regraded sentence is present (finding 2).
- A reader of section 4 alone learns that a re-review blocks only on changed hunks, direct effects and prior blockers, that every other outside finding is listed under `unresolved`, that a `Blocking (Safety):` finding blocks on both surfaces, and that both the re-review brief and the final-review brief carry the "Simple plan:" line.
- All existing remediation, contract and reviser-read-only tests (`tests/agents/test_workflow_reviser_readonly.py`) pass; both plugin twins are byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:99

AC ids (source order):
T8.AC1: The four new tests pass and fail on the unchanged files (the sentences are absent at lines 99 and 102); the brief-line test also fails when only the regraded sentence is present (finding 2).
T8.AC2: A reader of section 4 alone learns that a re-review blocks only on changed hunks, direct effects and prior blockers, that every other outside finding is listed under `unresolved`, that a `Blocking (Safety):` finding blocks on both surfaces, and that both the re-review brief and the final-review brief carry the "Simple plan:" line.
T8.AC3: All existing remediation, contract and reviser-read-only tests (`tests/agents/test_workflow_reviser_readonly.py`) pass; both plugin twins are byte-equal.
T8.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:99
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
Start sha: 5a96e9b0676bad996b89e62ce7db14101e44b57d
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index 39d6ff560..4e23b8237 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -96,12 +96,12 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
 ## 4. The re-review brief
 
 - Agent type `reflect-reviewer`, started with the Agent tool, read-only.
-- Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, and the prior blocking findings.
-- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
-- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
+- Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, the prior blocking findings, and the `changed sections` line of the placed package's `artifacts/revision-log.md`, as input only.
+- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second). The brief carries one line, "Simple plan: yes" or "Simple plan: no", written by the coordinator only from the output of `REM complexity --package <dir>`.
+- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. The surface is the changed hunks, the dependencies they touch and the prior blockers: a new finding outside that surface is never blocking, so it cannot start a fix cycle (it is listed under `unresolved`); a `Blocking (Safety):` finding blocks wherever it sits. Its card gives the counts for the next routing decision.
 - Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
-- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass.
-- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
+- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass. When the brief says "Simple plan: yes", mark a prior blocking finding `regraded` when the Simple-plan test-method exception of your severity rule covers it, and pair it with one non-blocking MAJOR finding line (graded `Medium:`) that carries `regraded_of`.
+- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. A final-review finding outside that surface is tagged `origin=unchanged`, is not blocking and is listed under `unresolved`, except that a `Blocking (Safety):` finding blocks wherever it sits. The brief carries the same line, "Simple plan: yes" or "Simple plan: no", written the same way, only from the output of `REM complexity --package <dir>`. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
 - **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.
 
 ## 5. The regenerate route
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
index f64a0f580..74e79ea7b 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
@@ -33,7 +33,7 @@ On the regenerate route `mark` runs before Wave 5, so when the new package has n
 
 The ten remediation fields are additive: `contract_version` stays `"1.1"` and `/sc:implement` keeps accepting only `"1.1"`. Only `remediate.py` writes them (by appending or replacing one line, never by re-writing the YAML), and Wave 5 keeps every line of them.
 
-`reflect_*` are additive and advisory: they never change `status`. A generation `failed` contract (reflect never ran) uses `reflect_status: skipped`, `reflect_report_path: null`. For a package that replaced another, `reflect_status` records the re-review verdict and its scope ("changed lines plus prior blockers"), not a full review of the plan.
+`reflect_*` are additive and advisory: they never change `status`. A generation `failed` contract (reflect never ran) uses `reflect_status: skipped`, `reflect_report_path: null`. For a package that replaced another, `reflect_status` records the re-review verdict and its scope ("changed sections plus addressed blockers (blocking stays with the changed hunks of those sections)"), not a full review of the plan.
 
 ## Status
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index 39d6ff560..4e23b8237 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -96,12 +96,12 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
 ## 4. The re-review brief
 
 - Agent type `reflect-reviewer`, started with the Agent tool, read-only.
-- Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, and the prior blocking findings.
-- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
-- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
+- Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, the prior blocking findings, and the `changed sections` line of the placed package's `artifacts/revision-log.md`, as input only.
+- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second). The brief carries one line, "Simple plan: yes" or "Simple plan: no", written by the coordinator only from the output of `REM complexity --package <dir>`.
+- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. The surface is the changed hunks, the dependencies they touch and the prior blockers: a new finding outside that surface is never blocking, so it cannot start a fix cycle (it is listed under `unresolved`); a `Blocking (Safety):` finding blocks wherever it sits. Its card gives the counts for the next routing decision.
 - Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
-- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass.
-- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
+- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass. When the brief says "Simple plan: yes", mark a prior blocking finding `regraded` when the Simple-plan test-method exception of your severity rule covers it, and pair it with one non-blocking MAJOR finding line (graded `Medium:`) that carries `regraded_of`.
+- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. A final-review finding outside that surface is tagged `origin=unchanged`, is not blocking and is listed under `unresolved`, except that a `Blocking (Safety):` finding blocks wherever it sits. The brief carries the same line, "Simple plan: yes" or "Simple plan: no", written the same way, only from the output of `REM complexity --package <dir>`. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
 - **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.
 
 ## 5. The regenerate route
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md b/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
index f64a0f580..74e79ea7b 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
@@ -33,7 +33,7 @@ On the regenerate route `mark` runs before Wave 5, so when the new package has n
 
 The ten remediation fields are additive: `contract_version` stays `"1.1"` and `/sc:implement` keeps accepting only `"1.1"`. Only `remediate.py` writes them (by appending or replacing one line, never by re-writing the YAML), and Wave 5 keeps every line of them.
 
-`reflect_*` are additive and advisory: they never change `status`. A generation `failed` contract (reflect never ran) uses `reflect_status: skipped`, `reflect_report_path: null`. For a package that replaced another, `reflect_status` records the re-review verdict and its scope ("changed lines plus prior blockers"), not a full review of the plan.
+`reflect_*` are additive and advisory: they never change `status`. A generation `failed` contract (reflect never ran) uses `reflect_status: skipped`, `reflect_report_path: null`. For a package that replaced another, `reflect_status` records the re-review verdict and its scope ("changed sections plus addressed blockers (blocking stays with the changed hunks of those sections)"), not a full review of the plan.
 
 ## Status
 
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 46f183ec9..45ff7cf19 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4108,6 +4108,75 @@ def test_repeat_handoff_option_is_recorded_not_built(croot, capsys, monkeypatch)
     assert json.loads(out)["route"] == "handoff"
 
 
+# ------------------------------------- issue 1454: the hunk surface and the Simple plan line
+_SIMPLE_LINE = "written by the coordinator only from the output of `REM complexity --package <dir>`"
+_SAFETY_BLOCKS = "a `Blocking (Safety):` finding blocks wherever it sits"
+
+
+def _bullet(ref, start):
+    """The one line of section 4 of ``remediation.md`` that starts with ``start``."""
+    sec4 = ref.split("## 4. The re-review brief", 1)[1].split("## 5.", 1)[0]
+    (line,) = [x for x in sec4.split("\n") if x.startswith(start)]
+    return _squash(line)
+
+
+_TWIN_DIR = _REPO / "plugins/superclaude/skills/sc-workflow-protocol"
+
+
+def test_remediation_ref_re_review_scope_keeps_the_hunk_surface():
+    for root in (_SKILL_DIR, _TWIN_DIR):
+        ref = (root / "refs/remediation.md").read_text(encoding="utf-8")
+        sec4 = _between(ref, "## 4. The re-review brief", "## 5.")
+        assert (
+            "a new finding outside that surface is never blocking, so it cannot "
+            "start a fix cycle"
+        ) in sec4
+        assert (
+            "the `changed sections` line of the placed package's "
+            "`artifacts/revision-log.md`, as input only"
+        ) in _bullet(ref, "- Inputs:")
+        assert "unresolved" in _bullet(ref, "- Scope:")
+    prompt = "rules/prompts/document_review_loop_prompts.md"
+    for root in (_REPO / "src/superclaude", _REPO / "plugins/superclaude"):
+        text = _squash((root / prompt).read_text(encoding="utf-8"))
+        assert "a finding outside the surface is never blocking" in text
+
+
+def test_rereview_and_final_review_keep_safety_blocking_outside_surface():
+    ref = _ref()
+    assert _SAFETY_BLOCKS in _bullet(ref, "- Scope:")
+    assert _SAFETY_BLOCKS in _bullet(ref, "- **The final review**")
+
+
+def test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence():
+    ref = _ref()
+    repeat = _bullet(ref, "- Repeat links")
+    assert (
+        'When the brief says "Simple plan: yes", mark a prior blocking finding '
+        "`regraded` when the Simple-plan test-method exception of your severity rule "
+        "covers it, and pair it with one non-blocking MAJOR finding line (graded "
+        "`Medium:`) that carries `regraded_of`."
+    ) in repeat
+    brief = _bullet(ref, "- The reviewer is read-only")
+    assert '"Simple plan: no"' in brief and _SIMPLE_LINE in brief
+    # the regraded sentence alone does not satisfy the brief line
+    assert _SIMPLE_LINE not in repeat
+
+
+def test_remediation_ref_final_review_bullet_has_the_simple_plan_line():
+    final = _bullet(_ref(), "- **The final review**")
+    assert '"Simple plan: yes"' in final and "`REM complexity" in final
+
+
+def test_return_contract_scope_names_changed_sections():
+    text = _squash((_SKILL_DIR / "refs/return-contract.md").read_text(encoding="utf-8"))
+    assert (
+        "changed sections plus addressed blockers (blocking stays with the changed "
+        "hunks of those sections)"
+    ) in text
+    assert "changed lines plus prior blockers" not in text
+
+
 # ------------------------------------------------------ issue 1414: the protocol text

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- refs/remediation.md section 4 (bullets Inputs, reviewer read-only, Scope, Repeat links, The final review) and refs/return-contract.md line 36 changed; text only, word for word from T-R1 and T-R5 of required-texts.md (the surface sentence in the Scope bullet is worded around them).
- Readers: the existing pins on section 4 and the owner quote in tests/skills/test_workflow_remediation.py (all still pass), tests/agents/test_workflow_reviser_readonly.py, tests/commands/test_workflow_command.py and tests/skills/test_plan_gate.py (pass). The only other file that quotes the old return-contract phrase "changed lines plus prior blockers" is docs/designs/surgical-remediation.md, a design record that is not a protocol file and is left alone.
- The shared review prompt (document_review_loop_prompts.md) is not edited by this task; the new test only reads that both copies already hold "a finding outside the surface is never blocking".
- The five new tests fail against the Task 8 start text (checked by restoring the old files temporarily) and pass now. The plan names four tests; a fifth pins the return-contract.md line. Plugin twins of both files are byte-equal.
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
