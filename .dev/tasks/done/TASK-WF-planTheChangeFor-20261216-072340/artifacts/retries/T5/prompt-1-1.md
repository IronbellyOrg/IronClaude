64e4021d5bdbbe14b2216dd7b48e8ab5dd6ced0d
Review one task for spec compliance.

Task brief: ## Task 5: Change the workflow command file, the protocol SKILL.md and the return-contract field note

Depends on: Task 4

Edit src/superclaude/commands/workflow.md: line 54 "for at most 2 fix cycles" becomes "for at most 3 fix cycles"; line 95 "escalation after 2 fix cycles" becomes "escalation after 3 fix cycles or when the same blocker returns twice"; line 100 "at most 2 fix cycles; a regeneration counts as one" becomes "at most 3 fix cycles, stopping earlier when the same blocker returns twice; a regeneration counts as one"; line 102 "beyond 2 fix cycles" becomes "beyond 3 fix cycles". Edit src/superclaude/skills/sc-workflow-protocol/SKILL.md line 101: "at most 2 fix cycles (a regeneration counts as one)" becomes "at most 3 fix cycles (a regeneration counts as one), and the loop stops earlier when the same blocker returns twice". Edit src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md line 25: "fix cycles run (0 to 2)" becomes "fix cycles run (0 to 3)". Update the pins in tests/skills/test_workflow_remediation.py that read these files (around lines 2681, 2720, 2841, 2857) to the new sentences.

Acceptance criteria:
- T5.AC1: A grep for "2 fix cycles" and "0 to 2" in these three files and in remediate.py prints nothing.
- T5.AC2: `uv run pytest tests/skills/test_workflow_remediation.py -q` passes in full.
Global constraints: ## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.
Start sha: 64e4021d5bdbbe14b2216dd7b48e8ab5dd6ced0d
Diff against the start snapshot: diff --git a/src/superclaude/commands/workflow.md b/src/superclaude/commands/workflow.md
index 490e78567..ff5f4e57c 100644
--- a/src/superclaude/commands/workflow.md
+++ b/src/superclaude/commands/workflow.md
@@ -51,7 +51,7 @@ Banned (`E-LEGACY`): `--parallel`, `--validate`, `--depth shallow|normal`, and t
 ## Behavioral Summary
 
 Command file: parse flags → STOP on empty/banned → Activation. Protocol owns waves. Final generation step (after the gate, before any handoff): advisory `/sc:reflect --mode pre` of the plan against the source; its report path/status is printed and recorded in `return-contract.yaml`.
-After that review, Wave 4R routes the findings (`none`, `surgical`, `medium`, `regenerate` or `escalate`): blocking findings are repaired first, for at most 2 fix cycles, and a plan is regenerated only after its first review; once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired. `--revise <package-dir> --review <REPORT.md>` runs the same route for a package reviewed outside workflow. The routing rule and the repair steps are in the protocol (`~/.claude/skills/sc-workflow-protocol/SKILL.md`).
+After that review, Wave 4R routes the findings (`none`, `surgical`, `medium`, `regenerate` or `escalate`): blocking findings are repaired first, for at most 3 fix cycles, and a plan is regenerated only after its first review; once no blocking finding is open, Medium findings get one Medium-only pass and one final review, and Note findings are never repaired. `--revise <package-dir> --review <REPORT.md>` runs the same route for a package reviewed outside workflow. The routing rule and the repair steps are in the protocol (`~/.claude/skills/sc-workflow-protocol/SKILL.md`).
 The protocol runs one codegraph readiness check per run: a fresh index grounds the plan and that pre-check in the real code, otherwise Grep/Read do and the fallback is recorded.
 
 ## Activation
@@ -92,14 +92,14 @@ The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This sect
 - **Handoff.** A `--handoff implement` is skipped (the implement executor accepts the flag only in a later phase) and recorded in the package contract as `partial` with one `unresolved` line. The `design` handoff is text and unchanged.
 - **Gates.** None else, and no person-mode flag.
 - **Nested invocations.** Under `--unattended` the Wave 4 reflect step receives `--unattended --output <report-dir>/nested/reflect-<n>/` (reflect's own directory flag; workflow's `--output` stays retired; `<n>` counts from 1 and is never reused), still without `--remediate`, and its contract is listed in `artifacts`, also when the call failed. A nested contract is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
-- **Remediation.** The `--remediate` and `--revise ... --review ...` routes run without a person. The surgical route runs unattended; escalation after 2 fix cycles ends the run `partial`, lists the open blockers in `unresolved`, and the last placed package keeps `review_verdict: FAIL`. Nested reflect calls for re-reviews use the next unused `nested/reflect-<n>/` directory and each one is listed in `artifacts`.
+- **Remediation.** The `--remediate` and `--revise ... --review ...` routes run without a person. The surgical route runs unattended; escalation after 3 fix cycles, or when the same blocker returns twice, ends the run `partial`, lists the open blockers in `unresolved`, and the last placed package keeps `review_verdict: FAIL`. Nested reflect calls for re-reviews use the next unused `nested/reflect-<n>/` directory and each one is listed in `artifacts`.
 - **Outward actions.** The command does not stage `.dev/tasks` and leaves that to the coordinator; it pushes and commits nothing.
 
 ## Boundaries
 
-**Will:** create one new package `.dev/tasks/to-do/<id>/` holding `<id>.md` (schema `workflow-plan/1.2`), `source.md` snapshot and `return-contract.yaml` (1.1). Never overwrites an existing package. Run `/sc:reflect --mode pre` (advisory, read-only on the plan) as the last plan-generation step, before any `--handoff`. Ground the plan in the real code through codegraph when the index is fresh. Run the bounded remediation after Wave 4: repair blocking findings first (surgical route, at most 2 fix cycles; a regeneration counts as one), then Medium findings in the one Medium pass (medium route) followed by one final review, or build one replacement package at the first review (regenerate route); `place` (surgical or medium) or `mark` (regenerate) writes the route and finding counts into the new package contract.
+**Will:** create one new package `.dev/tasks/to-do/<id>/` holding `<id>.md` (schema `workflow-plan/1.2`), `source.md` snapshot and `return-contract.yaml` (1.1). Never overwrites an existing package. Run `/sc:reflect --mode pre` (advisory, read-only on the plan) as the last plan-generation step, before any `--handoff`. Ground the plan in the real code through codegraph when the index is fresh. Run the bounded remediation after Wave 4: repair blocking findings first (surgical route, at most 3 fix cycles, stopping earlier when the same blocker returns twice; a regeneration counts as one), then Medium findings in the one Medium pass (medium route) followed by one final review, or build one replacement package at the first review (regenerate route); `place` (surgical or medium) or `mark` (regenerate) writes the route and finding counts into the new package contract.
 
-**Will Not:** mutate product code; edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; edit a plan outside the surgical and Medium routes or beyond 2 fix cycles; regenerate after a plan's first review.
+**Will Not:** mutate product code; edit a plan for a Note finding, or for a Medium finding outside the one Medium pass; edit a plan outside the surgical and Medium routes or beyond 3 fix cycles; regenerate after a plan's first review.
 
 ## Related Commands
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/SKILL.md b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
index 480765691..4da93b031 100644
--- a/src/superclaude/skills/sc-workflow-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-workflow-protocol/SKILL.md
@@ -98,7 +98,7 @@ This call itself is advisory: the plan is changed only by Wave 4R, only for bloc
 
 **Ref:** `refs/remediation.md`
 
-Runs after Wave 4 by default (`--remediate none` prints the counts and the chosen route and changes nothing; `--remediate surgical|regenerate` forces a route, which `route` prints as forced (no contract field stores the forced flag), except that at a first review, more than six blocking findings override a forced route unless the run's order is an explicit owner order passed with `--owner-order`, which the script cannot verify, and a forced `regenerate` after the first review is dropped; `--revise <package-dir> --review <REPORT.md>` runs it for a package reviewed outside workflow). Read `finding_counts` from the Wave 4 reflect contract, run `remediate.py route` (`~/.claude/skills/sc-workflow-protocol/scripts/remediate.py`, project copy `.claude/skills/sc-workflow-protocol/scripts/remediate.py` second) and follow the chosen route of the ref: `none` changes nothing; `surgical` repairs a copy and places it as a new package after archiving the original; `medium` repairs the Medium findings in one separate pass on a copy and is followed by one final review; `regenerate` runs Waves 0 to 3 once more (only on the first review); `escalate` stops and marks the package `review_verdict: FAIL`. Blocking findings are repaired first, at most 2 fix cycles (a regeneration counts as one); then one Medium pass and one final review, outside that cap. Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no blocker is open the Medium count comes from `remediate.py medium-ids`. The package contract carries `remediation_route`, `supersedes` and `finding_counts` only for a package that `place` (surgical or medium) or `mark` (regenerate) wrote. The final `mark` call of the run, made after the last review of the final package on every route including route `none` (on the regenerate route a link call right after each regeneration comes first, `refs/remediation.md` section 5), carries `--review-digest`: it writes `reviewed_plan_sha256`, the sha256 of the plan text, which the `gate` of `remediate.py` compares before a publish.
+Runs after Wave 4 by default (`--remediate none` prints the counts and the chosen route and changes nothing; `--remediate surgical|regenerate` forces a route, which `route` prints as forced (no contract field stores the forced flag), except that at a first review, more than six blocking findings override a forced route unless the run's order is an explicit owner order passed with `--owner-order`, which the script cannot verify, and a forced `regenerate` after the first review is dropped; `--revise <package-dir> --review <REPORT.md>` runs it for a package reviewed outside workflow). Read `finding_counts` from the Wave 4 reflect contract, run `remediate.py route` (`~/.claude/skills/sc-workflow-protocol/scripts/remediate.py`, project copy `.claude/skills/sc-workflow-protocol/scripts/remediate.py` second) and follow the chosen route of the ref: `none` changes nothing; `surgical` repairs a copy and places it as a new package after archiving the original; `medium` repairs the Medium findings in one separate pass on a copy and is followed by one final review; `regenerate` runs Waves 0 to 3 once more (only on the first review); `escalate` stops and marks the package `review_verdict: FAIL`. Blocking findings are repaired first, at most 3 fix cycles (a regeneration counts as one), and the loop stops earlier when the same blocker returns twice; then one Medium pass and one final review, outside that cap. Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no blocker is open the Medium count comes from `remediate.py medium-ids`. The package contract carries `remediation_route`, `supersedes` and `finding_counts` only for a package that `place` (surgical or medium) or `mark` (regenerate) wrote. The final `mark` call of the run, made after the last review of the final package on every route including route `none` (on the regenerate route a link call right after each regeneration comes first, `refs/remediation.md` section 5), carries `--review-digest`: it writes `reviewed_plan_sha256`, the sha256 of the plan text, which the `gate` of `remediate.py` compares before a publish.
 
 File operations of this wave: `mktemp -d /tmp/sc-workflow-revise.XXXXXXXX`, and every copy and move through `remediate.py` only (no `mv`, `cp` or `rm` by hand). The reviser (agent type `workflow-reviser`, Read/Edit/Grep/Glob only; if it is unavailable the wave stops, runs `release` and escalates, never falling back to another agent type) and the re-reviewer (`reflect-reviewer`) are sub-agents started with the Agent tool (Task is the same tool under its other name).
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md b/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
index 46843484f..dd399fd77 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md
@@ -22,7 +22,7 @@ medium_pass: used                             # written by `place --route medium
 supersedes: <old-id>                          # written by `place` or `mark`, on the new package
 superseded_by: <new-id> | none                # written by `archive` (and `mark`), on the archived package
 finding_counts: {blocking: <n>, label_high: <n>, medium: <n>, note: <n>}   # the counts the route was chosen from; written with `remediation_route`
-fix_cycles: <n>                               # fix cycles run (0 to 2); a regeneration counts as one, the Medium pass none; written by `mark`
+fix_cycles: <n>                               # fix cycles run (0 to 3); a regeneration counts as one, the Medium pass none; written by `mark`
 review_verdict: FAIL                          # written by `mark` only when blockers stay open after the last cycle; absent otherwise
 open_blockers: [<finding id>, ...]            # written by `mark` together with `review_verdict: FAIL`
 regenerations: <n>                            # regenerations run in a row: `mark` on the regenerate route writes the superseded package's counter plus one (a missing counter counts as 0), in a link call made right after each regeneration; `place` copies the counter forward unchanged; audit only; `route` does not read it
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 33e6230a9..20d824085 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -2697,8 +2697,9 @@ def test_skill_wave_4r_names_regeneration_only_after_the_first_review_and_the_me
     assert "a forced `regenerate` after the first review is dropped" in skill
     assert "(only on the first review)" in skill
     assert (
-        "Blocking findings are repaired first, at most 2 fix cycles (a regeneration "
-        "counts as one); then one Medium pass and one final review, outside that cap"
+        "Blocking findings are repaired first, at most 3 fix cycles (a regeneration "
+        "counts as one), and the loop stops earlier when the same blocker returns "
+        "twice; then one Medium pass and one final review, outside that cap"
     ) in skill
     assert (
         "Every `route` call passes `--package <dir>` and `--fix-cycles <n>`; when no "
@@ -2736,7 +2737,7 @@ def test_return_contract_documents_the_route_values_and_the_marker():
     assert "remediation_route: surgical | regenerate | medium" in rc
     assert "medium_pass: used" in rc
     assert (
-        "fix cycles run (0 to 2); a regeneration counts as one, the Medium pass none"
+        "fix cycles run (0 to 3); a regeneration counts as one, the Medium pass none"
         in rc
     )
     assert "audit only; `route` does not read it" in rc
@@ -2886,7 +2887,7 @@ def test_workflow_wording_states_the_medium_pass():
     assert (
         "After that review, Wave 4R routes the findings (`none`, `surgical`, "
         "`medium`, `regenerate` or `escalate`): blocking findings are repaired first, "
-        "for at most 2 fix cycles, and a plan is regenerated only after its first "
+        "for at most 3 fix cycles, and a plan is regenerated only after its first "
         "review; once no blocking finding is open, Medium findings get one "
         "Medium-only pass and one final review, and Note findings are never repaired."
     ) in command
@@ -2895,7 +2896,7 @@ def test_workflow_wording_states_the_medium_pass():
     )  # the forced flag is printed false there
     assert (
         "edit a plan for a Note finding, or for a Medium finding outside the one "
-        "Medium pass; edit a plan outside the surgical and Medium routes or beyond 2 "
+        "Medium pass; edit a plan outside the surgical and Medium routes or beyond 3 "
         "fix cycles; regenerate after a plan's first review."
     ) in command
     guide = _squash((_REPO / "docs/user-guide/commands.md").read_text(encoding="utf-8"))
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
