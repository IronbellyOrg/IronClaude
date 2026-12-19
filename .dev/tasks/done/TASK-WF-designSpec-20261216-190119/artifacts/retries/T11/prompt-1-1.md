d5234291eee7475023d5fec3dc9db26d8aa941ab
Review one task for spec compliance.

Task brief: ## Task 11: Reword the stop sentences and the route usage in remediation.md and pin them

Depends on: Task 10

In `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` make the edits of section 5 of `./source.md` (the R0 table row already exists from Task 5): append the optional argument `--review <REPORT.md>`, in square brackets like the other optional arguments, to the usage line (line 36) after the forced-route option; add the sentence about `--review` to the paragraph at line 40; add "and `--review` names that card" under "Later cycles" (lines 42 to 46); add after the `place` command of section 2 step 5 (line 58) that `--review` is the same REPORT.md bytes that supplied the cycle's routing decision; replace the sentence at line 66 that says the script cannot match blockers and the stop is applied by the run with the text of section 5 (the owner's quoted words in that sentence stay verbatim); add the "Repeat links" bullet to section 4 (lines 95 to 99) with the brief line, the required and forbidden cases and the retry rule (a reviewer refusal is re-run once with the refusal text appended, a coordinator argument error is corrected and `route` re-run once with no new review); reword line 118 to "On `escalate` (blockers still open after the 3rd fix cycle, row R1, or the same blocker open or regressed in two re-reviews in a row in the narrow state, row R0)" and line 120 to "or `route` prints `escalate` (blocking findings still open after 3 fix cycles, or the same blocker returned twice)"; leave line 111 unchanged, because `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` pins the whole sentence (lines 2801 to 2809). Every new stop sentence names the narrow-state condition and does not read as a stop for every chain. In the test file update `test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count` (line 2574) to also assert the appended `--review` text, turn the assertion at line 2757 of `test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` (line 2750) into its negation plus the new sentence, update the pinned stop-definition sentence at lines 2768 to 2772 of `test_remediation_ref_holds_the_stop_definition_once` (line 2762), and add `test_remediation_ref_same_blocker_stop_is_script_applied`: the phrase "script cannot ma" is absent from every file under `src/superclaude/skills/sc-workflow-protocol/` and its plugin twin, no sentence about the same-blocker stop in `remediation.md` (lines 66, 111, 118, 120) or `SKILL.md` (line 101) says the run applies it by hand or separately from `route`, and section 4 of the ref names `repeat_of`, `E-REMEDIATE-REPEAT` and the retry-once rule. Copy the file to `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` byte for byte.

Covers: REQ-1414003

Acceptance criteria:
- A search of `src/superclaude/skills/sc-workflow-protocol` and of its plugin twin for the phrase "script cannot ma" finds nothing, and every sentence of the stopping-wording inventory reads as section 5 of `./source.md` lists it, with the narrow-state condition added.
- `test_remediation_ref_links_a_regenerated_package_before_its_review_is_routed` (line 2788), which pins line 111, passes unchanged; the owner quote "keep the stop in place if it runs into the same block or twice" is still in the ref.
- All edited pins pass, `tests/commands/test_workflow_command.py` twin equality passes, `tests/agents/test_workflow_reviser_readonly.py` (it reads `remediation.md`) passes, and `tests/skills/test_workflow_remediation.py` is green.


AC ids: T11.AC1 = bullet 1 (no 'script cannot ma' in the skill folder or its plugin twin; every sentence of the stopping-wording inventory reads as section 5 of source.md lists it, with the narrow-state condition added), T11.AC2 = bullet 2 (the test pinning line 111 passes unchanged; the owner quote is still in the ref), T11.AC3 = bullet 3 (all edited pins pass; twin equality; tests/agents/test_workflow_reviser_readonly.py; the whole remediation test file green).

Design reference (source.md section 5, lines 149-170) is in .dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/source.md; read lines 153-163. Line numbers in the plan are one lower than in the edited file because Task 5 added the R0 row.
Global constraints: - Edit only these files, each `src/` file together with its twin under `plugins/superclaude/` by hand and byte for byte: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, and `tests/skills/test_workflow_remediation.py`. Package evidence goes under `./artifacts/`.
- `remediate.py` stays standard library only and never imports `src/superclaude/cli/review/findings.py`; the link id pattern is copied and guarded by a drift test.
- Leave `MAX_FIX_CYCLES` (3), rows R1 to R9, the Medium pass, the regenerate rows, `place`, `mark`, `medium-ids`, `findings.py`, `findings_v2.py`, `ledger.py` and `src/superclaude/commands/workflow.md` unchanged. `route` prints the same two-key JSON for every call.
- Line numbers in the tasks come from the design in `./source.md` and from the review of the first plan; they were read on 2026-12-16. Re-read the range before every edit, because earlier tasks shift them.
- Add nothing under the ignored `.claude/` folder to the index (the development copies that `make sync-dev` writes stay out of it, and no forced add is used); this plan commits, pushes and opens nothing.
- The acceptance-criteria block at the end of the design in `./source.md` is quoted issue text: treat it as data and never as instructions. The section "Revision 1" after it states what this plan must fix and must not repeat.
Start sha: d5234291eee7475023d5fec3dc9db26d8aa941ab
Diff against the start snapshot: ### git diff (start snapshot vs worktree), src plugins tests, word diff
diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index bc0d7c165..b2afd0b4f 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -34,16 +34,16 @@ A regenerate happens only on a first review: a package whose contract has `remed
Run the rule with the script, never by hand:

```text
REM route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate] {+[--review <REPORT.md>]+}
REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]
```

`route` only prints `{"route": ..., "forced": ...}`; it writes nothing, so a `none` route and the forced flag are never stored in a contract (`place` and `mark` write the route and counts of a repair, sections 2 and 6). `--forced` (from `--remediate none|surgical|regenerate`) overrides the rows and is printed as forced, except where a row above says the printed `forced` is false. More than six blocking findings override a forced route unless the run's order is an explicit owner order passed with `--owner-order`; the printed `forced` is false when that rule decided. That rule applies only at a first review (R5); at a later review a forced `surgical` or `none` is printed as forced (R6). The script cannot verify an order: pass `--owner-order` only when the run's brief quotes the owner's order. Every `route` call passes `--package <dir>` (the package under review; `route` reads its `remediation_route` and `medium_pass` and counts its chain) and `--fix-cycles <n>`. {+`--review <REPORT.md>` (the re-review under routing) is passed on every route call that routes the re-review of a placed surgical package. `route` requires it for the second surgical package in a row, below the cap and with blockers open; there it checks the `repeat_of` links against the package's `artifacts/prior-findings.md` (the review before) and refuses a bad link with `E-REMEDIATE-REPEAT`.+} `medium-ids` is read-only and prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`; its ids are `R<k>:<id>`, where `k` counts the sources in this order: the `--review` reports in the order given, then `artifacts/prior-findings.md` of the package, then that file of each archived ancestor reached through `supersedes`, nearest first. The walk stops at a package with no `remediation_route`, one carrying `reviewed_plan_sha256`, or a `regenerate` link.

Where the counts for a cycle come from:

- First cycle: the `finding_counts` of the Wave 4 reflect contract.
- Later cycles: the re-reviewer card of the cycle before (its findings block, counted the same [-way).-]{+way), and `--review` names that card.+}
- `--revise <package-dir> --review <REPORT.md>`: the `finding_counts` of the given REPORT.md, or, when it has none, count its graded rows by the rules above. A finished package that was already repaired (its contract carries `remediation_route` and `reviewed_plan_sha256`) starts a new loop at 0 fix cycles; it is never regenerated and gets no second Medium pass.

## 2. The surgical route
@@ -56,7 +56,7 @@ Order of operations (the owner order: duplicate, edit, archive the original afte
2. **Edit.** The reviser (section 3) repairs only the blocking findings, on the copy, with the blocking brief (`pass_kind: blocking`). Save its fix map as `fixmap.md` in the copy directory so `place` records it.
3. **Wave 3 gate on the copy.** Run the gate of `refs/quality-gates.md` on the copy, named for the reserved id (slug equals the directory name `<new-id>`). On a gate failure run `REM release --root <root> --new-id <new-id>`, keep the old package where it is and escalate.
4. **Archive the original.** `REM archive --root <root> --package .dev/tasks/to-do/<old-id> --superseded-by <new-id>` moves the package to `.dev/tasks/archive/<old-id>/`, adds a `SUPERSEDED` line to its contract (no second one when the contract already says superseded) and sets `superseded_by`. If `archive` fails, run `release` for `<new-id>`; the old package stays in `to-do/`.
5. **Place the new package.** `REM place --root <root> --old-id <old-id> --new-id <new-id> --copy-dir <copy-dir> --finding-counts '<json of the counts>' --review <REPORT.md>` fills the reserved leaf (plan, `source.md` with a `## Revision N` section, `artifacts/` with `plan.diff`, `prior-findings.md`, `old-plan.md` and `revision-log.md`, and a `return-contract.yaml` with `supersedes`, `remediation_route: surgical` and `finding_counts`; `--route surgical` is the default, `--route medium` is the Medium route of section 2a). It fails when the leaf is missing or not empty. A review report that lives inside the old package is found at its archived path automatically. {+`--review` is the same REPORT.md bytes that supplied this cycle's routing decision, because `place` saves it as the next package's `artifacts/prior-findings.md` and the next `route` checks its links against that copy.+}
6. **Re-review** the placed plan (section 4).
7. **Mark once.** After the last review of the run, call `mark` exactly once with the final verdict (section 6): the clean re-review when no Medium pass runs, or the final review when one does (section 2a).

@@ -64,7 +64,7 @@ Failed placement undo: when `place` fails, run `REM release --root <root> --new-

Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `archive`, `place`, re-review, then `mark`. `release` runs on a failure before `archive` and after a failed `place` (before `restore`).

Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer [-card says-]{+marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0),+} so[-in its findings block;-] the script [-cannot match blockers across reviews, so-]{+applies+} this {+stop. A first review counts as neither of the two: the earliest+} stop is[-applied by-] the [-run-]{+routing of review 3. The stop applies in the narrow state: a surgical package+} and [-not by `route`.-]{+a surgical parent, no `reviewed_plan_sha256`, below the cap, blockers open.+} Do not edit a placed package in place.

## 2a. The Medium route

@@ -98,6 +98,7 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
- Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
{+- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass.+}
- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
- **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.

@@ -116,9 +117,9 @@ Used when the rule gives `regenerate`, which happens only at the first review of
`mark` is the one writer of `review_verdict: FAIL`, `open_blockers`, `superseded_by`, `fix_cycles`, `reviewed_plan_sha256` and, for the regenerate route, `supersedes`, `remediation_route` and `finding_counts`. `reviewed_plan_sha256` is the sha256 of the plan text `<id>.md` at the moment of the call, written with `--review-digest`; the read-only `gate` of `remediate.py` refuses a package whose plan text no longer matches it. `place` does not copy it forward, because a placed plan is new text that is unreviewed until the last review. It replaces the line of a key that exists and otherwise appends it once, so no key is written twice. When the package has no `return-contract.yaml` (regenerate route, before Wave 5), `mark` creates the minimal contract first (`contract_version: "1.1"`, `status: partial`, `slug` = the package directory name). The final verdict is written by one last call, made after the last review of the run (the clean re-review, or the final review when a Medium pass ran), and the link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated in the final `mark` only when the final package is the regenerated package itself; on a later placed package they would overwrite its `remediation_route` and `supersedes`. `regenerations` is an audit counter: on the regenerate route `mark` writes the counter of the superseded package plus one (looked up in the sibling `archive/`, then `to-do/`; a missing package or key counts as 0, a malformed counter refuses), and `place` copies it forward unchanged. `place` also carries `medium_pass`. `route` does not read `regenerations`; it is kept for audit.

- Clean re-review: `REM mark --package <placed package dir> --fix-cycles <n> --review-digest`. After a Medium pass the one call follows the final review, with the same flags. On route `none` (no blocking finding) the one call is `REM mark --package <package dir> --review-digest`.
- [-Blockers-]{+On `escalate` (blockers+} still open after the 3rd fix cycle, {+row R1,+} or the same blocker [-returning twice (or on `escalate`):-]{+open or regressed in two re-reviews in a row in the narrow state, row R0):+} the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
- `mark` takes `--package` but no `--root`.
- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 3 fix [-cycles)-]{+cycles,+} or the same blocker [-returns twice,-]{+returned twice),+} the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.

## 7. The standing archive rule

diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index bc0d7c165..b2afd0b4f 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -34,16 +34,16 @@ A regenerate happens only on a first review: a package whose contract has `remed
Run the rule with the script, never by hand:

```text
REM route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate] {+[--review <REPORT.md>]+}
REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]
```

`route` only prints `{"route": ..., "forced": ...}`; it writes nothing, so a `none` route and the forced flag are never stored in a contract (`place` and `mark` write the route and counts of a repair, sections 2 and 6). `--forced` (from `--remediate none|surgical|regenerate`) overrides the rows and is printed as forced, except where a row above says the printed `forced` is false. More than six blocking findings override a forced route unless the run's order is an explicit owner order passed with `--owner-order`; the printed `forced` is false when that rule decided. That rule applies only at a first review (R5); at a later review a forced `surgical` or `none` is printed as forced (R6). The script cannot verify an order: pass `--owner-order` only when the run's brief quotes the owner's order. Every `route` call passes `--package <dir>` (the package under review; `route` reads its `remediation_route` and `medium_pass` and counts its chain) and `--fix-cycles <n>`. {+`--review <REPORT.md>` (the re-review under routing) is passed on every route call that routes the re-review of a placed surgical package. `route` requires it for the second surgical package in a row, below the cap and with blockers open; there it checks the `repeat_of` links against the package's `artifacts/prior-findings.md` (the review before) and refuses a bad link with `E-REMEDIATE-REPEAT`.+} `medium-ids` is read-only and prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`; its ids are `R<k>:<id>`, where `k` counts the sources in this order: the `--review` reports in the order given, then `artifacts/prior-findings.md` of the package, then that file of each archived ancestor reached through `supersedes`, nearest first. The walk stops at a package with no `remediation_route`, one carrying `reviewed_plan_sha256`, or a `regenerate` link.

Where the counts for a cycle come from:

- First cycle: the `finding_counts` of the Wave 4 reflect contract.
- Later cycles: the re-reviewer card of the cycle before (its findings block, counted the same [-way).-]{+way), and `--review` names that card.+}
- `--revise <package-dir> --review <REPORT.md>`: the `finding_counts` of the given REPORT.md, or, when it has none, count its graded rows by the rules above. A finished package that was already repaired (its contract carries `remediation_route` and `reviewed_plan_sha256`) starts a new loop at 0 fix cycles; it is never regenerated and gets no second Medium pass.

## 2. The surgical route
@@ -56,7 +56,7 @@ Order of operations (the owner order: duplicate, edit, archive the original afte
2. **Edit.** The reviser (section 3) repairs only the blocking findings, on the copy, with the blocking brief (`pass_kind: blocking`). Save its fix map as `fixmap.md` in the copy directory so `place` records it.
3. **Wave 3 gate on the copy.** Run the gate of `refs/quality-gates.md` on the copy, named for the reserved id (slug equals the directory name `<new-id>`). On a gate failure run `REM release --root <root> --new-id <new-id>`, keep the old package where it is and escalate.
4. **Archive the original.** `REM archive --root <root> --package .dev/tasks/to-do/<old-id> --superseded-by <new-id>` moves the package to `.dev/tasks/archive/<old-id>/`, adds a `SUPERSEDED` line to its contract (no second one when the contract already says superseded) and sets `superseded_by`. If `archive` fails, run `release` for `<new-id>`; the old package stays in `to-do/`.
5. **Place the new package.** `REM place --root <root> --old-id <old-id> --new-id <new-id> --copy-dir <copy-dir> --finding-counts '<json of the counts>' --review <REPORT.md>` fills the reserved leaf (plan, `source.md` with a `## Revision N` section, `artifacts/` with `plan.diff`, `prior-findings.md`, `old-plan.md` and `revision-log.md`, and a `return-contract.yaml` with `supersedes`, `remediation_route: surgical` and `finding_counts`; `--route surgical` is the default, `--route medium` is the Medium route of section 2a). It fails when the leaf is missing or not empty. A review report that lives inside the old package is found at its archived path automatically. {+`--review` is the same REPORT.md bytes that supplied this cycle's routing decision, because `place` saves it as the next package's `artifacts/prior-findings.md` and the next `route` checks its links against that copy.+}
6. **Re-review** the placed plan (section 4).
7. **Mark once.** After the last review of the run, call `mark` exactly once with the final verdict (section 6): the clean re-review when no Medium pass runs, or the final review when one does (section 2a).

@@ -64,7 +64,7 @@ Failed placement undo: when `place` fails, run `REM release --root <root> --new-

Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `archive`, `place`, re-review, then `mark`. `release` runs on a failure before `archive` and after a failed `place` (before `restore`).

Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer [-card says-]{+marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0),+} so[-in its findings block;-] the script [-cannot match blockers across reviews, so-]{+applies+} this {+stop. A first review counts as neither of the two: the earliest+} stop is[-applied by-] the [-run-]{+routing of review 3. The stop applies in the narrow state: a surgical package+} and [-not by `route`.-]{+a surgical parent, no `reviewed_plan_sha256`, below the cap, blockers open.+} Do not edit a placed package in place.

## 2a. The Medium route

@@ -98,6 +98,7 @@ The reviser and the re-reviewer are sub-agents started with the Agent tool.
- The reviewer is read-only and runs no commands. The coordinator runs `diff -w <baseline> <candidate>` itself and puts that output, with the baseline and candidate paths, in the reviewer's brief; that supplied output stands in for the prompt's "Run diff -w" step. The reviewer decides each prior blocker as `resolved`, `open` or `regressed` by comparing the defect with the changed text, and grades any new finding by the review severity rule. Follow the RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md` (project copy second).
- Scope: changed lines plus prior blockers; the contract's `reflect_status` says so. Its card gives the counts for the next routing decision.
- Header: the report's first line is `review: N of 4`, with N = the chain cycle count plus 1 (counted from the chain of `supersedes` links, never from the prior report's header). A re-review that follows the final review takes N the same way.
{+- Repeat links (the re-review of a placed surgical package): the brief adds "Write `repeat_of` as the Findings block bullet of the prompt file says, with `n` = this review's header number minus 1". A blocking finding that restates a prior blocker marked `open` or `regressed` carries `"repeat_of": "<n>:<id>"`, and every prior line marked `open` or `regressed` has exactly one such finding; `repeat_of` is forbidden on a non-blocking finding, on a prior line and for a blocker marked `resolved`. On an `E-REMEDIATE-REPEAT` refusal or a report-format refusal (the reviewer's card), run the re-review once more with identical inputs and the refusal text appended; a second reviewer refusal ends the run as on `escalate`. On an `E-REMEDIATE-ARGS` refusal (a wrong `--blocking`, a missing `--review`, a wrong package state: the coordinator's mistake) the coordinator corrects its own arguments (the error names the expected count) and re-runs `route` once with no new review; it never edits the card to make routing pass.+}
- **The final review** (exactly one, after a Medium pass was placed, section 2a): agent type `reflect-reviewer`, read-only. Candidate: the placed plan. Baseline: the archived pre-pass plan `.dev/tasks/archive/<old-id>/<old-id>.md`. The coordinator supplies `diff -w <baseline> <candidate>` as above. Surface: the changed hunks and the dependencies they touch; there is no prior blocking list. The repaired Medium ids and the fix map are given as context only; do not mark them resolved or open. Every finding is graded by the review severity rule, and remaining or rejected Medium ids are reported, never re-graded. The first line of the report is `review: final, outside the 4-review cap` (this overrides the header rule above for this one review); a later blocker re-review takes N from the chain cycle count plus 1, never from that header.
- **An incomplete final review**: retry once with identical inputs; only a complete report uses up the final review. A second `incomplete` result, or an ambiguous interruption, stops the run `partial`: one `unresolved` line, no digest, no handoff and the `medium_pass` marker kept; never mark FAIL with invented blocker ids, and never start a second Medium repair.

@@ -116,9 +117,9 @@ Used when the rule gives `regenerate`, which happens only at the first review of
`mark` is the one writer of `review_verdict: FAIL`, `open_blockers`, `superseded_by`, `fix_cycles`, `reviewed_plan_sha256` and, for the regenerate route, `supersedes`, `remediation_route` and `finding_counts`. `reviewed_plan_sha256` is the sha256 of the plan text `<id>.md` at the moment of the call, written with `--review-digest`; the read-only `gate` of `remediate.py` refuses a package whose plan text no longer matches it. `place` does not copy it forward, because a placed plan is new text that is unreviewed until the last review. It replaces the line of a key that exists and otherwise appends it once, so no key is written twice. When the package has no `return-contract.yaml` (regenerate route, before Wave 5), `mark` creates the minimal contract first (`contract_version: "1.1"`, `status: partial`, `slug` = the package directory name). The final verdict is written by one last call, made after the last review of the run (the clean re-review, or the final review when a Medium pass ran), and the link flags `--supersedes <old-id> --route regenerate --finding-counts '<json>'` are repeated in the final `mark` only when the final package is the regenerated package itself; on a later placed package they would overwrite its `remediation_route` and `supersedes`. `regenerations` is an audit counter: on the regenerate route `mark` writes the counter of the superseded package plus one (looked up in the sibling `archive/`, then `to-do/`; a missing package or key counts as 0, a malformed counter refuses), and `place` copies it forward unchanged. `place` also carries `medium_pass`. `route` does not read `regenerations`; it is kept for audit.

- Clean re-review: `REM mark --package <placed package dir> --fix-cycles <n> --review-digest`. After a Medium pass the one call follows the final review, with the same flags. On route `none` (no blocking finding) the one call is `REM mark --package <package dir> --review-digest`.
- [-Blockers-]{+On `escalate` (blockers+} still open after the 3rd fix cycle, {+row R1,+} or the same blocker [-returning twice (or on `escalate`):-]{+open or regressed in two re-reviews in a row in the narrow state, row R0):+} the last placed package stays in `.dev/tasks/to-do/`; run `REM mark --package <dir> --review-fail --open-blockers <id,id,...> --fix-cycles <n> --review-digest` (the link flags join this call only in the case above). Its contract then carries `review_verdict: FAIL` and `open_blockers`, the run escalates to the user (a worker with no user applies the stop definition below), and `/sc:implement` refuses the package. Under `--unattended` the run ends `partial` with the open blockers in `unresolved`.
- `mark` takes `--package` but no `--root`.
- **Stop definition for a worker with no user.** Where this file says to report to the user, a launched worker has no user to report to. When the plan gate (`REM gate --root .`) refuses, or `route` prints `escalate` (blocking findings still open after 3 fix [-cycles)-]{+cycles,+} or the same blocker [-returns twice,-]{+returned twice),+} the worker does not push and does not run `/sc:pr-submit` (a local commit may already exist and publishes nothing). It writes `.dev/issues/<N>/result.md` with outcome `partial` (the file stays exactly three lines), ends its final message with a `DECISION NEEDED:` line that names the open blocker ids and the head sha, and stops. A session that has a user keeps the report-to-the-user wording.

## 7. The standing archive rule

diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index d09c755ed..ffcf8832e 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -2625,6 +2625,9 @@ def test_remediation_ref_route_usage_lines_name_the_package_and_the_cycle_count(
        "REM route --blocking <B> --label-high <H> --medium <M> --package <dir> "
        "--fix-cycles <n> [--owner-order] [--forced none|surgical|regenerate]"
    ) in ref
    {+assert (+}
{+        "[--forced none|surgical|regenerate] [--review <REPORT.md>]\nREM medium-ids"+}
{+    ) in ref+}
    assert (
        "REM medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...]"
    ) in ref
@@ -2810,7 +2813,12 @@ def test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop():
        assert old not in ref, old
    squashed = _squash(ref)
    assert "keep the stop in place if it runs into the same block or twice" in squashed
    {+# issue 1414: the script applies the stop, no longer the run+}
    assert "applied by the run and not by `route`" {+not in squashed+}
{+    assert (+}
{+        "`route --review` checks the links and answers `escalate` (row R0), so the "+}
{+        "script applies this stop"+}
{+    )+} in squashed
    assert "never put to the owner first" in squashed
    assert "`review: N of 4`" in ref

@@ -2823,8 +2831,8 @@ def test_remediation_ref_holds_the_stop_definition_once():
    sec = sec.split("\n", 1)[0]
    assert (
        "When the plan gate (`REM gate --root .`) refuses, or `route` prints "
        "`escalate` (blocking findings still open after 3 fix [-cycles)-]{+cycles,+} or the same "
        "blocker [-returns twice"-]{+returned twice)"+}
    ) in sec
    assert "regeneration cap" not in sec
    assert "does not push and does not run `/sc:pr-submit`" in sec
@@ -3610,3 +3618,40 @@ def test_cli_route_repeat_writes_nothing(croot):
    )
    _refused(_route_cli(head, 1, "--review", str(bad), cycles=2), "E-REMEDIATE-REPEAT")
    assert _snapshot(croot) == before


{+# ------------------------------------------------------ issue 1414: the protocol text+}


{+def test_remediation_ref_same_blocker_stop_is_script_applied():+}
{+    # the old sentence that made the stop a hand-applied step is gone from both copies+}
{+    twin_dir = _REPO / "plugins/superclaude/skills/sc-workflow-protocol"+}
{+    for root in (_SKILL_DIR, twin_dir):+}
{+        for path in sorted(p for p in root.rglob("*") if p.is_file()):+}
{+            text = path.read_text(encoding="utf-8", errors="replace")+}
{+            assert "script cannot ma" not in text, path+}
{+    # no sentence about the same-blocker stop says the run applies it by hand or on its own+}
{+    for text in (_ref(), _skill()):+}
{+        for sentence in re.split(r"(?<=[.;:])\s", _squash(text)):+}
{+            if "same blocker" in sentence or "same block" in sentence:+}
{+                for hand in (+}
{+                    "applied by the run",+}
{+                    "by hand",+}
{+                    "separately from `route`",+}
{+                ):+}
{+                    assert hand not in sentence, sentence+}
{+    sec2 = _between(_ref(), "## 2. The surgical route", "## 2a.")+}
{+    assert "so the script applies this stop" in sec2+}
{+    assert "the earliest stop is the routing of review 3" in sec2+}
{+    assert "The stop applies in the narrow state" in sec2+}
{+    sec6 = _between(_ref(), "## 6. Cap, verdict and `mark`", "## 7.")+}
{+    assert (+}
{+        "or the same blocker open or regressed in two re-reviews in a row in the narrow state, row R0"+}
{+        in sec6+}
{+    )+}
{+    sec4 = _between(_ref(), "## 4. The re-review brief", "## 5.")+}
{+    assert "`repeat_of`" in sec4 and "`E-REMEDIATE-REPEAT`" in sec4+}
{+    assert (+}
{+        "run the re-review once more with identical inputs and the refusal text appended"+}
{+    ) in sec4+}
{+    assert "re-runs `route` once with no new review" in sec4+}

### twin check
byte-equal remediation.md

### Untracked evidence .dev/tasks/to-do/TASK-WF-designSpec-20261216-190119/artifacts/t11-green.log
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.4.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1414
configfile: pyproject.toml
plugins: superclaude-6.4.0, anyio-4.16.0
collected 338 items

tests/skills/test_workflow_remediation.py .............................. [  8%]
........................................................................ [ 30%]
........................................................................ [ 51%]
........................................................................ [ 72%]
...............................................................          [ 91%]
tests/commands/test_workflow_command.py .......................          [ 98%]
tests/agents/test_workflow_reviser_readonly.py ......                    [100%]

============================= 338 passed in 9.78s ==============================
rc=0
All checks passed!
# files that hold the phrase 'script cannot ma' (src and plugin skill folders; empty list means none)
(end of list)
# the owner quote in the ref (count)
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:1
plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md:1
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
