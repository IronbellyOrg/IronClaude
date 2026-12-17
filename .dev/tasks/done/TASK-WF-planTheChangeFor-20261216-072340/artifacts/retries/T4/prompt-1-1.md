e53992220e12a727e2166035d4d83f369bbf4cb6
Review one task for spec compliance.

Task brief: ## Task 4: Change refs/remediation.md and add the same-blocker stop

Depends on: Task 3

Edit src/superclaude/skills/sc-workflow-protocol/refs/remediation.md. Row R1 of the section 1 table: "2 fix cycles already run" becomes "3 fix cycles already run". Section 2 fix-cycle paragraph (line 66): "At most 2 fix cycles (3 reviews in all, counting the first review)" becomes "At most 3 fix cycles (4 reviews in all, counting the first review)"; in the same paragraph add the sentence "The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in one re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are \"keep the stop in place if it runs into the same block or twice\". The re-reviewer card says so in its findings block; the script cannot match blockers across reviews, so this stop is applied by the run, not by `route`." Section 2a (line 70): "cap of 2 fix cycles" becomes "cap of 3 fix cycles". Section 4 header bullet (line 99): "`review: N of 3`" becomes "`review: N of 4`"; the final-review bullet (line 100): "`review: final, outside the 3-review cap`" becomes "`review: final, outside the 4-review cap`". Section 5 last bullet (line 111): "after 2 fix cycles" becomes "after 3 fix cycles". Section 6: "Blockers still open after the 2nd fix cycle" becomes "after the 3rd fix cycle, or the same blocker returning twice"; the stop definition for a worker with no user: "after 2 fix cycles" becomes "after 3 fix cycles, or when the same blocker returns twice". Update the pins in tests/skills/test_workflow_remediation.py that read this file (around lines 2617, 2631, 2660, 2738, 2772) to the new sentences, and add one test asserting that the ref contains "same block" and no longer contains "2 fix cycles", "2nd fix cycle", "of 3`" or "3-review cap".

Acceptance criteria:
- T4.AC1: remediation.md contains no "2 fix cycles", "2nd fix cycle", "N of 3" or "3-review cap", and carries the owner's quoted words in the same-blocker sentence.
- T4.AC2: `uv run pytest tests/skills/test_workflow_remediation.py -q -k "ref"` passes.
Global constraints: ## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.
Start sha: e53992220e12a727e2166035d4d83f369bbf4cb6
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index 31577081f..e64354cb5 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -18,7 +18,7 @@ Rows are tried in order; the first match wins:
 
 | Row | Condition | Route |
 |---|---|---|
-| R1 | `B > 0` and 2 fix cycles already run | `escalate` |
+| R1 | `B > 0` and 3 fix cycles already run | `escalate` |
 | R2 | a forced `regenerate` at a later review (not the first review) | dropped: the forced route is cleared and the rows below decide; the printed `forced` is false |
 | R3 | a forced route under an explicit owner order, unless it is a forced `surgical` with `B == 0` | that route, printed as forced |
 | R4 | a forced `surgical` with `B == 0` | `medium` when `M >= 1` and the Medium pass is unused, otherwise `none`; the printed `forced` is false |
@@ -63,11 +63,11 @@ Failed placement undo: when `place` fails, run `REM release --root <root> --new-
 
 Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `archive`, `place`, re-review, then `mark`. `release` runs on a failure before `archive` and after a failed `place` (before `restore`).
 
-Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 2 fix cycles (3 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. Do not edit a placed package in place.
+Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer card says so in its findings block; the script cannot match blockers across reviews, so this stop is applied by the run and not by `route`. Do not edit a placed package in place.
 
 ## 2a. The Medium route
 
-The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 2 fix cycles, together with the one final review that follows it. Steps:
+The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 3 fix cycles, together with the one final review that follows it. Steps:
 
 1. **Read the ids.** Take `ids`, `stale` and `unreadable` from `REM medium-ids --package <package dir> --review <this review's REPORT.md>`, the same output that gave `route` its `--medium` count.
 2. **Nothing readable.** When `ids` is empty, skip the pass: add one `unresolved` line that names the report, leave `medium_pass` unset and go to the final `mark` (section 6).
@@ -96,8 +96,8 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
 - Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, and the prior blocking findings.
 - The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
 - Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
-- Header: the report's first line is `review: N of 3`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
-- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 3-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
+- Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
+- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
 - **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.
 
 ## 5. The regenerate route
@@ -108,16 +108,16 @@ Used when the rule gives `regenerate`, which happens only at the first review of
 - Run Waves 0 to 3 on it to create a new package. `place` is not used (it serves the surgical and Medium routes only).
 - Archive the old package only after the new plan passes the Wave 3 gate: `REM archive --root <root> --package .dev/tasks/to-do/<old-id> --superseded-by <new-id>`. A failed generation archives nothing.
 - Link the new package at once, before its review is routed: right after the new package passes the Wave 3 gate and the old package is archived, run `REM mark --package <new package dir> --supersedes <old-id> --route regenerate --finding-counts '<json>'`, so the new package carries `remediation_route: regenerate` when `route` reads it. It writes `supersedes`, `remediation_route`, `finding_counts` and `regenerations` (the last one is kept for audit only). Wave 5 has not run yet, so the new package may have no `return-contract.yaml`: `mark` then creates the minimal one (`contract_version: "1.1"`, `status: partial`, `slug`, and the keys it marks) and Wave 5 later merges into it and sets the final `status`. The final verdict call of section 6 repeats these flags only when the final package is this regenerated package itself and, on `escalate`, adds `--review-fail --open-blockers <id,id,...>`.
-- Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 2 fix cycles; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited.
+- Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited.
 
 ## 6. Cap, verdict and `mark`
 
 `mark` is the one writer of `review_verdict: FAIL`, `open_blockers`, `superseded_by`, `fix_cycles`, `reviewed_plan_sha256` and, for the regenerate route, `supersedes`, `remediation_route` and `finding_counts`. `reviewed_plan_sha256` is the sha256 of the plan text `<id>.md` at the moment of the call, written with `--review-digest`; the read-only `gate` of `remediate.py` refuses a package whose plan text no longer matches it. `place` does not copy it forward, because a placed plan is new text that is unreviewed until the last review. It replaces the line of a key that exists and otherwise appends it once, so no key is written twice. When the package has no `return-contract.yaml` (regenerate route, before Wave 5), `mark` creates the minimal contract first (`contract_version: "1.1"`, `status: partial`, `slug` = the package directory name). The final verdict is written by one last call, made after the last review of the run (the clean re-review, or the final review when a Medium pass ran), and the link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated in the final `mark` only when the final package is the regenerated package itself; on a later placed package they would overwrite its `remediation_route` and `supersedes`. `regenerations` is an audit counter: on the regenerate route `mark` writes the counter of the superseded package plus one (looked up in the sibling `archive/`, then `to-do/`; a missing package or key counts as 0, a malformed counter refuses), and `place` copies it forward unchanged. `place` also carries `medium_pass`. `route` does not read `regenerations`; it is kept for audit.
 
 - Clean re-review: `REM mark --package <placed package dir> --fix-cycles <n> --review-digest`. After a Medium pass the one call follows the final review, with the same flags. On route `none` (no blocking finding) the one call is `REM mark --package <package dir> --review-digest`.
-- Blockers still open after the 2nd fix cycle (or on `escalate`): the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
+- Blockers still open after the 3rd fix cycle, or the same blocker returning twice (or on `escalate`): the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
 - `mark` takes `--package` but no `--root`.
-- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 2 fix cycles), the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.
+- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 3 fix cycles) or the same blocker returns twice, the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.
 
 ## 7. The standing archive rule
 
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index 31577081f..e64354cb5 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -18,7 +18,7 @@ Rows are tried in order; the first match wins:
 
 | Row | Condition | Route |
 |---|---|---|
-| R1 | `B > 0` and 2 fix cycles already run | `escalate` |
+| R1 | `B > 0` and 3 fix cycles already run | `escalate` |
 | R2 | a forced `regenerate` at a later review (not the first review) | dropped: the forced route is cleared and the rows below decide; the printed `forced` is false |
 | R3 | a forced route under an explicit owner order, unless it is a forced `surgical` with `B == 0` | that route, printed as forced |
 | R4 | a forced `surgical` with `B == 0` | `medium` when `M >= 1` and the Medium pass is unused, otherwise `none`; the printed `forced` is false |
@@ -63,11 +63,11 @@ Failed placement undo: when `place` fails, run `REM release --root <root> --new-
 
 Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `archive`, `place`, re-review, then `mark`. `release` runs on a failure before `archive` and after a failed `place` (before `restore`).
 
-Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 2 fix cycles (3 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. Do not edit a placed package in place.
+Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer card says so in its findings block; the script cannot match blockers across reviews, so this stop is applied by the run and not by `route`. Do not edit a placed package in place.
 
 ## 2a. The Medium route
 
-The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 2 fix cycles, together with the one final review that follows it. Steps:
+The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 3 fix cycles, together with the one final review that follows it. Steps:
 
 1. **Read the ids.** Take `ids`, `stale` and `unreadable` from `REM medium-ids --package <package dir> --review <this review's REPORT.md>`, the same output that gave `route` its `--medium` count.
 2. **Nothing readable.** When `ids` is empty, skip the pass: add one `unresolved` line that names the report, leave `medium_pass` unset and go to the final `mark` (section 6).
@@ -96,8 +96,8 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
 - Inputs: the placed plan (candidate), the archived original `.dev/tasks/archive/<old-id>/<old-id>.md` as baseline, the prior review report, and the prior blocking findings.
 - The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
 - Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
-- Header: the report's first line is `review: N of 3`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
-- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 3-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
+- Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
+- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
 - **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.
 
 ## 5. The regenerate route
@@ -108,16 +108,16 @@ Used when the rule gives `regenerate`, which happens only at the first review of
 - Run Waves 0 to 3 on it to create a new package. `place` is not used (it serves the surgical and Medium routes only).
 - Archive the old package only after the new plan passes the Wave 3 gate: `REM archive --root <root> --package .dev/tasks/to-do/<old-id> --superseded-by <new-id>`. A failed generation archives nothing.
 - Link the new package at once, before its review is routed: right after the new package passes the Wave 3 gate and the old package is archived, run `REM mark --package <new package dir> --supersedes <old-id> --route regenerate --finding-counts '<json>'`, so the new package carries `remediation_route: regenerate` when `route` reads it. It writes `supersedes`, `remediation_route`, `finding_counts` and `regenerations` (the last one is kept for audit only). Wave 5 has not run yet, so the new package may have no `return-contract.yaml`: `mark` then creates the minimal one (`contract_version: "1.1"`, `status: partial`, `slug`, and the keys it marks) and Wave 5 later merges into it and sets the final `status`. The final verdict call of section 6 repeats these flags only when the final package is this regenerated package itself and, on `escalate`, adds `--review-fail --open-blockers <id,id,...>`.
-- Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 2 fix cycles; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited.
+- Wave 4 reviews the new package; its contract now carries `remediation_route: regenerate`, so `route` never regenerates it again and every later review is surgical, whatever the counts. When `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice; the regeneration counts as one), stop, report the open blocker ids to the user (a worker with no user applies the stop definition of section 6) and mark the package FAIL (section 6). The old plan is never edited.
 
 ## 6. Cap, verdict and `mark`
 
 `mark` is the one writer of `review_verdict: FAIL`, `open_blockers`, `superseded_by`, `fix_cycles`, `reviewed_plan_sha256` and, for the regenerate route, `supersedes`, `remediation_route` and `finding_counts`. `reviewed_plan_sha256` is the sha256 of the plan text `<id>.md` at the moment of the call, written with `--review-digest`; the read-only `gate` of `remediate.py` refuses a package whose plan text no longer matches it. `place` does not copy it forward, because a placed plan is new text that is unreviewed until the last review. It replaces the line of a key that exists and otherwise appends it once, so no key is written twice. When the package has no `return-contract.yaml` (regenerate route, before Wave 5), `mark` creates the minimal contract first (`contract_version: "1.1"`, `status: partial`, `slug` = the package directory name). The final verdict is written by one last call, made after the last review of the run (the clean re-review, or the final review when a Medium pass ran), and the link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated in the final `mark` only when the final package is the regenerated package itself; on a later placed package they would overwrite its `remediation_route` and `supersedes`. `regenerations` is an audit counter: on the regenerate route `mark` writes the counter of the superseded package plus one (looked up in the sibling `archive/`, then `to-do/`; a missing package or key counts as 0, a malformed counter refuses), and `place` copies it forward unchanged. `place` also carries `medium_pass`. `route` does not read `regenerations`; it is kept for audit.
 
 - Clean re-review: `REM mark --package <placed package dir> --fix-cycles <n> --review-digest`. After a Medium pass the one call follows the final review, with the same flags. On route `none` (no blocking finding) the one call is `REM mark --package <package dir> --review-digest`.
-- Blockers still open after the 2nd fix cycle (or on `escalate`): the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
+- Blockers still open after the 3rd fix cycle, or the same blocker returning twice (or on `escalate`): the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
 - `mark` takes `--package` but no `--root`.
-- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 2 fix cycles), the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.
+- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 3 fix cycles) or the same blocker returns twice, the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.
 
 ## 7. The standing archive rule
 
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 8ebe6bba3..33e6230a9 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -2633,7 +2633,7 @@ def test_remediation_ref_states_the_routing_rule_after_issue_1319():
     assert "no fix pass touches text for a Medium or Note finding" not in ref
     assert "whatever `H` and `M` are" not in ref
     assert (
-        "At most 2 fix cycles (3 reviews in all, counting the first review); a "
+        "At most 3 fix cycles (4 reviews in all, counting the first review); a "
         "regeneration counts as one cycle. The Medium pass and its final review sit "
         "outside this cap."
     ) in _squash(ref)
@@ -2647,7 +2647,7 @@ def test_remediation_ref_medium_route_and_briefs():
         "finding"
     ) in sec2a
     assert "once per package history" in sec2a
-    assert "outside the cap of 2 fix cycles" in sec2a
+    assert "outside the cap of 3 fix cycles" in sec2a
     assert "`REM medium-ids" in sec2a and "`place --route medium`" in sec2a
     assert "`release`" in sec2a and "declined <id>" in sec2a
     sec3 = _between(ref, "## 3. The reviser brief", "## 4.")
@@ -2676,7 +2676,7 @@ def test_remediation_ref_medium_route_and_briefs():
 def test_remediation_ref_final_review_retry_then_partial():
     ref = _ref()
     sec = _between(ref, "## 4. The re-review brief", "## 5.")
-    assert "review: final, outside the 3-review cap" in sec
+    assert "review: final, outside the 4-review cap" in sec
     assert "context only; do not mark them resolved or open" in sec
     assert "takes N from the chain cycle count plus 1" in sec
     assert "retry once with identical inputs" in sec
@@ -2746,6 +2746,18 @@ def test_return_contract_documents_the_route_values_and_the_marker():
     assert "`medium_pass`" in rc.split("Handoff relocation rule", 1)[1]
 
 
+def test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop():
+    """Issue 1350: 3 fix cycles (4 reviews) and a stop when the same blocker returns twice."""
+    ref = _ref()
+    for old in ("2 fix cycles", "2nd fix cycle", "N of 3", "3-review cap"):
+        assert old not in ref, old
+    squashed = _squash(ref)
+    assert "keep the stop in place if it runs into the same block or twice" in squashed
+    assert "applied by the run and not by `route`" in squashed
+    assert "never put to the owner first" in squashed
+    assert "`review: N of 4`" in ref
+
+
 def test_remediation_ref_holds_the_stop_definition_once():
     """Issue 1147: a worker with no user stops by this one definition."""
     ref = _ref()
@@ -2754,7 +2766,8 @@ def test_remediation_ref_holds_the_stop_definition_once():
     sec = sec.split("\n", 1)[0]
     assert (
         "When the plan gate (`REM gate --root .`) refuses, or `route` prints "
-        "`escalate` (blocking findings still open after 2 fix cycles)"
+        "`escalate` (blocking findings still open after 3 fix cycles) or the same "
+        "blocker returns twice"
     ) in sec
     assert "regeneration cap" not in sec
     assert "does not push and does not run `/sc:pr-submit`" in sec
@@ -2788,8 +2801,8 @@ def test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed
         "Wave 4 reviews the new package; its contract now carries "
         "`remediation_route: regenerate`, so `route` never regenerates it again and "
         "every later review is surgical, whatever the counts. When `route` prints "
-        "`escalate` (blocking findings still open after 2 fix cycles; the "
-        "regeneration counts as one), stop, report the open blocker ids to the user "
+        "`escalate` (blocking findings still open after 3 fix cycles, or the same "
+        "blocker returned twice; the regeneration counts as one), stop, report the open blocker ids to the user "
         "(a worker with no user applies the stop definition of section 6) and mark "
         "the package FAIL (section 6). The old plan is never edited."
     ) in sec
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
