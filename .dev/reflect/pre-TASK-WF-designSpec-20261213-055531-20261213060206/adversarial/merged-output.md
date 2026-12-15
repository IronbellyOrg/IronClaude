<!-- Produced by /sc:adversarial (Step 5, merge-executor) -->
<!-- Base: Variant 1 (variant-1-original.md, analyzer lens), selected in base-selection.md, combined 0.849 against 0.550 -->
<!-- Merge date: 2026-12-13 -->
<!-- Sources incorporated: Variant 1 (base); Variant 2 (variant-2-original.md, qa lens); invariant probe items INV-001 to INV-010, INV-017 and the ADDRESSED items INV-013 to INV-016, INV-019 to INV-022 (invariant-probe.md); Round 2 advocate points R2A1 M-1 (debate/round-2-advocate-1.md); refactor-plan.md (change numbers are those of merge-log.md) -->
<!-- Debate status: convergence 1.00; invariant gate BLOCKED_BY_INVARIANTS on INV-001 (CONFIRMED), INV-002 (CONFIRMED), INV-003 (PARTLY); all three are carried below as findings F7, F4 and F8 -->

persona: merged (analyzer + qa)
model_class: merged

# Reflect Reviewer card: Tier 2 merged review (UC-1, pre-execution)

<!-- Source: base modified (Variant 1 header form); Variant 2 verdict-line form; plan change 1 -->

**Verdict: FAIL, 8 blocking findings, 9 Medium, 3 Notes.**

## What was checked

<!-- Source: base original (Variant 1 "What I checked"); incorporated Variant 2 coverage-matrix note, both advocates' recorded first-review reports, and the orchestrator's invariant-check files; plan change 2 -->

Path keys used below. P = `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`. S = `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`. REF = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. REM = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. MR = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`. All are repo-relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1319`.

I read the brief, the plan, `source.md` and the merged requirements (MR) sections 1.2 to 1.5, 2.2, 3, 5, 6, 7 and 8.

I checked the plan's claims against these repo files:
- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: `route`, `_cmd_route`, `mark`, `place`, `main`, `_count`, `_key_idx`, `_tasks`, `_check_tree`.
- `refs/remediation.md`, `SKILL.md` (lines 90-118) and `refs/return-contract.md`.
- `src/superclaude/commands/workflow.md`, `docs/user-guide/commands.md:829`, `src/superclaude/agents/workflow-reviser.md`, `src/superclaude/output-styles/pragmatic.md:316-325` and the eleven S2 copies.
- `src/superclaude/core/WORKER-CONTRACT.md:325`.
- The tests: `test_workflow_remediation.py` (lines 1-200, 625-710, 1080-1200), `test_review_severity_rule.py`, `test_implement_severity_static.py`, `test_review_severity_mapping.py`, `test_worker_contract.py:4585-4650`, `test_workflow_reviser_readonly.py` and `test_workflow_command.py:93-103`.
- `document_review_loop_prompts.md:36-76`, the reflect `SKILL.md` panel steps and `cli/review/findings.py` and `findings_v2.py`.
- The coverage matrix, where it marks the final verification spans (INF-127, INF-128 against Task 18) and OQ-2 (INF-131 against Task 17) as covered although the work is absent: `.dev/reflect/pre-TASK-WF-designSpec-20261213-055531-20261213060206/artifacts/coverage-matrix.json:1632-1653,1676-1685`.
- The recorded first-review reports `.dev/reflect/pre-designSpec-20261211162724/REPORT.md` and `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md` (both advocates, Round 2).
- `tests/agents/test_agent_frontmatter_policy.py`, `src/superclaude/rules/prompts/document_review_loop_prompts.md` and `src/superclaude/commands/workflow.md` (orchestrator, invariant checks).

I did not run anything.

**What holds.**
<!-- Source: base original (Variant 1 "What holds"); incorporated ADDRESSED probe items INV-013 to INV-016 and INV-019 to INV-022; plan change 3 -->
- The line numbers in Tasks 1 to 18 are correct. This covers the constants at lines 36 and 68, `route` at 71-112, `_cmd_route` at 125-136, `_read_regenerations` at 587, `mark` at 656 and `place` at 702-764.
- The route subparser at 1318-1334 and the place subparser at 1347-1359 are correct. So are the `refs/remediation.md`, `SKILL.md` and `refs/return-contract.md` line numbers.
- The eleven S2 line numbers in Task 15 and the tests' line ranges are correct.
- Plugin twins exist only for the six files Task 18 names.
- The five scenario sequences in Task 7 walk correctly through rows R1 to R9.
- The R1 to R9 text in Task 3 matches the spec.
- The pins on S2, the Medium bullet and O8 stay green under the planned edits.
- INV-013: Task 3's rows R1 to R9, the validation and the constants match the spec section 4.1 and MR 1.1 row for row (R1 ahead of every owner order; R2 drops a later forced `regenerate`; R4 maps forced `surgical` with zero blockers; R7 first-review M >= 10 regenerates).
- INV-014: Task 2's chain-count rule equals MR 1.3 (surgical and regenerate +1, medium +0, stop at no `remediation_route` or digest, refuse missing ancestor, cycle, count above 2), and the root derivation is correct (`tasks = pkg.parent.parent`, `root = tasks.parent.parent`, matching `mark`'s `pkg.resolve().parent.parent`).
- INV-015: Task 15's eleven S2 line numbers are right (`agents/rf-qa.md:109`, `rf-qa-qualitative.md:109`, `reflect-reviewer.md:120` and the eight other copies named at P:232).
- INV-016: The line numbers Tasks 3, 12, 14 and 16 cite are right (`tests/skills/test_workflow_remediation.py:116-117`, `:132-185`, `:1091-1200`; `tests/skills/test_worker_contract.py:4593-4601`; `src/superclaude/core/WORKER-CONTRACT.md:325`; `src/superclaude/output-styles/pragmatic.md:319`, `:323`).
- INV-019: The invariant "medium at most once per lineage" holds. `medium_pass: used` is written only by `place`, so only on packages that carry `remediation_route`; `LINEAGE_KEYS` carries it through every later `place`; `place --route medium` refuses a carried marker.
- INV-020: The invariant "never a fourth blocker review" holds after a Medium pass: the Medium link adds 0, R1 fires on any blocker at C = 2 even under an owner order, and scenario E (`B1, B1, B0M3, final B1` gives surgical, surgical, medium, escalate) is in Task 7.
- INV-021: Task 14's new S2 and Medium-bullet text keeps every pinned substring, stays clear of the scan patterns and does not force a regenerated `pragmatic-helper.md`.
- INV-022: The uncaught `ValueError` (F13) is reachable only by a hand-edited contract: a first review with `--fix-cycles > 0` is refused earlier as `E-REMEDIATE-ARGS` by the chain cross-check, so only `medium_pass: used` with no `remediation_route` reaches `route()`. Medium is the right grade.

## Findings

### F1 (Blocking, Decision): Task 5 contradicts itself, and the spec's byte-equal test cannot pass.
<!-- Source: base original (Variant 1 F1) + incorporated Variant 2 F1 (C-001); plan change 4 -->
- P:91 adds `- route: <surgical|medium>` to the revision log for every `place` call.
- P:94 requires the default route to write package files byte-identical to today's; S:185 requires `--route surgical` output byte-equal to today's.
- `place` today builds `revision-log.md` with no route line (REM:750-757), so the byte-equality test the spec requires cannot pass.
- Requirement: REQ-1319006.

Fix: add the route line only for `--route medium`, or drop the byte-identical claim; capture a golden baseline of today's `place` output before Task 5 edits it.

### F2 (Blocking, Decision): Task 12's wording test needs Task 14's text, yet Task 12 claims a pass after Tasks 3 to 11.
<!-- Source: base original (Variant 1 F2) + incorporated Variant 2 F2 (C-002); plan change 5 -->
- P:189 gives `Depends on: Task 8, Task 9, Task 10, Task 11` and no dependency on Task 14.
- P:191 adds `test_workflow_wording_states_the_medium_pass`, which asserts `pragmatic.md` text (S2 and the Medium bullet) that only Task 14 writes (P:219).
- P:194 says the test file passes after Tasks 3 to 11, so an executor running Task 12 in order sees a failing test.
- Requirements: REQ-1319002, REQ-1319009.

Fix: add `Depends on: Task 14` to Task 12, or move that test into Task 14.

### F3 (Blocking, Decision): Task 13's "existing reviser tests pass" cannot pass until Task 18.
<!-- Source: base original (Variant 1 F3) + incorporated Variant 2 F3 (C-003); plan change 6 -->
- `tests/agents/test_workflow_reviser_readonly.py:52-55` asserts the plugin copy of `workflow-reviser.md` is byte-equal to the source.
- Task 13 edits the source and requires the existing reviser tests to pass unedited (P:210); the plugin copy is refreshed only in Task 18 (P:267).
- After Task 13 that existing test fails until Task 18.
- Requirement: REQ-1319003.

Fix: refresh the twin inside Task 13, or move the existing-tests check to Task 18.

### F4 (Blocking, Decision): Task 6 reads only an anchored findings-v1 block, so first-review reports are unreadable and the Medium pass never runs.
<!-- Source: base original (Variant 1 F4, C-004, X-004) + incorporated INV-002 and R2A1 M-1; plan change 7 -->
- P:105 says a Medium row is a line of the report's `findings-v1` block, keyed on `anchor`; P:110 makes a missing findings block or a missing `prior-findings.md` raise `unreadable`.
- First-review reports carry `findings-v2` lines without anchors (panel engine; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:356`; `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188`) or no block at all (Tier 1, `--depth quick`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`).
- `medium-ids` then reports unreadable, the Medium pass skips, a clean plan routes `medium` instead of `none` (S:87 takes `--medium` from `medium-ids` whenever B == 0), and M >= 10 never regenerates.
- Requirements: REQ-1319003, REQ-1319007, REQ-1319008.

Fix: accept the `findings-v1` and `findings-v2` fences; key dedupe and `stale` on the first citation (`quote`, else `path:line_start`) when `anchor` is absent; treat a recognised empty block as zero; define the block-less (Tier 1) report, for example by falling back to reflect's `finding_counts.medium` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:851`); add a real v2 first-review fixture and a clean-plan v2 fixture that routes `none` to P:108's acceptance; and say in Task 8 section 2a which report is passed to `--review` at a first review.

### F5 (Blocking, Missing): the plan carries none of the four risks the spec says it must carry.
<!-- Source: base original (Variant 1 F5, risk part) + incorporated Variant 2 F6 (C-007); plan change 8 -->
- S:211 says "Risks that the plan must carry": `medium-ids` parsing and its rollback, legacy-package refusals, a well-formed wrong path passing, and an interrupted final review leaving an unreviewed package that `gate` passes.
- P:17-25 (the plan's constraints) states none of them, and the plan has no risk section.

Fix: add a risks section to the plan that states the four risks of S:211 (the parser and its rollback, the legacy refusals, the well-formed wrong path, the unreviewed-package gate gap).

### F6 (Blocking, Missing): no task writes the pull request notes or files the OQ-5 follow-up issue.
<!-- Source: base original (Variant 1 F5, PR part) + incorporated Variant 2 F7 (C-008) and INV-008; plan change 9 -->
- S:213-214 require the pull request to name OQ-1 and OQ-2 ("Named in the pull request."); S:217 files the follow-up issue.
- Task 17's PR clause (P:261, "has a recorded disposition in the pull request description") covers wording dispositions only and names no artifact the executor writes; `/sc:implement` opens no pull request.
- Issue 905 is not plan work: S:218 gives it to the coordinator ("the coordinator closes or narrows it after this merges").

Fix: a package artifact (for example `artifacts/pr-notes.md`) written by Task 17 holding the wording dispositions, OQ-1, OQ-2 and the OQ-5 follow-up draft, which the PR step copies.

### F7 (Blocking, Decision): Tasks 13 and 15 break four agent-body sha256 pins that no task updates.
<!-- Source: incorporated INV-001 (not in either original card); plan change 10 -->
- `tests/agents/test_agent_frontmatter_policy.py:307-313` asserts the body hash of each agent; `:50` says the change needs the issue 769 owner's yes before the pin is refreshed.
- Task 13 edits body lines of `workflow-reviser.md`; Task 15 edits the S2 line in the bodies of `rf-qa.md`, `rf-qa-qualitative.md` and `reflect-reviewer.md`. Four `test_agent_body_is_unchanged` cases go red.
- P:206 says "the existing four tests stay unedited" and P:237 says "No file outside the eleven is touched by this task"; the plan never names the test file or the owner's yes. S:207 requires `uv run pytest tests/skills tests/agents -q`, which fails.
- Requirements: REQ-1319003, REQ-1319010.

Fix: name `tests/agents/test_agent_frontmatter_policy.py` in Tasks 13 and 15, add the four pin updates, and add the issue 769 owner's yes to the Constraints line next to the OQ-4 scope clearance.

### F8 (Blocking, Decision): `medium-ids` gathers ids from several reports, but the Medium brief and reviser get one report.
<!-- Source: incorporated INV-003 (real part only, PARTLY confirmed); plan change 11 -->
- P:105: ids print as `R<k>:<id>` with k the report order, with no map from k to a file.
- REF:64: the reviser sees only the copy, the review report and the brief; MR:231 names "the copy path, the review report and the finding ids"; P:137 adds section 2a with no report path.
- In Task 6's own case (P:108, `medium: 5` with five ids) the ids sit in `prior-findings.md`, not in the re-review report being routed, so the reviser is not given their text.
- Requirement: REQ-1319003. Graded on the verified part only: ids from more than one report cannot all be handed over with their text under a one-report brief.

Fix: `medium-ids` prints a `sources` map from k to path, and the Medium brief and the reviser's Triggers name every report that holds a listed id.

### F9 (Medium): tests-first order is departed from, and Task 7's red check is unscheduled.
<!-- Source: base original (Variant 1 F7) + incorporated Variant 2 F4 (C-005, X-001) and INV-010 grading note; plan change 12 -->
- S:207 orders "tests first (red)"; the plan writes `remediate.py` in Phases 1 to 3 and the scenario test in Task 7 (P:119, `Depends on: Task 4, Task 5, Task 6`).
- Task 7's acceptance, "The scenario test fails on the code before Tasks 3 to 6" (P:124), is never scheduled; it can still be run against the base commit.
- Requirement: REQ-1319001. Graded Medium: it binds only where an acceptance rests on it.

Fix: schedule Task 7's red run against the base commit before Tasks 3 to 6.

### F10 (Medium): Task 18 omits the spec's eight-file run, the broad run and `make lint`.
<!-- Source: base original (Variant 1 F6, verification part) + incorporated Variant 2 F5 (C-006, X-002) and INV-010; plan change 13 -->
- S:207 lists a run of eight named test files, `uv run pytest tests/skills tests/agents -q` and `make lint`; Task 18 (P:272-274) runs three test files plus the sync checks.
- The broad run is the one that would expose F7. Medium holds because the executor's extras step and the launch gate run tests and lint.

Fix: extra bullets in Task 18's acceptance, not a new task (`refs/quality-gates.md:22`).

### F11 (Medium): Task 7 omits the all-ids-rejected failure-injection case.
<!-- Source: base original (Variant 1 F6, failure-injection part, C-006b); plan change 14 -->
- S:188 requires "an all-ids-rejected pass runs `release` with no placement and no final review"; Task 7's failure-injection list (P:121) has no such case.
- Requirement: REQ-1319003.

Fix: add the all-ids-rejected case to Task 7's failure-injection list.

### F12 (Medium): old counter and link-flag sentences stay in `refs/remediation.md`, pinned by a test Task 12 does not list.
<!-- Source: base original (Variant 1 F8, C-009) + incorporated INV-009; plan change 15 -->
- REF:83 keeps "so the counter is on the new package when `route` reads it" and REF:88 keeps "on the regenerate route that call repeats the link flags unchanged".
- `tests/skills/test_workflow_remediation.py:1166-1168` pins "repeats the link flags unchanged"; Task 12 (P:151 states the new rule, "only when the final package is the regenerated package itself") does not list that test.
- The old text can stay beside Task 9's rule that link flags repeat only for a regenerated final package; following it on a regenerate-then-surgical chain makes the final `mark` overwrite `remediation_route` and `supersedes`.
- Requirements: REQ-1319002, REQ-1319006.

Fix: rewrite REF:83 and :88, and update the pin at `tests/skills/test_workflow_remediation.py:1166-1168` in Task 12.

### F13 (Medium): a `ValueError` from `route()` becomes a traceback, not an `E-REMEDIATE-*` exit.
<!-- Source: base original (Variant 1 F11, C-012); plan change 16 -->
- P:75 says refusals exit 1 with the `E-REMEDIATE-*` code; P:61 makes `first_review` together with `fix_cycles > 0` or `medium_pass_used` raise `ValueError`.
- `main` catches only `RemediateError` and `OSError` (REM:1417-1424), and Task 4 does not say how `_cmd_route` converts the error.
- Reachable only by a hand-edited contract with `medium_pass: used` and no `remediation_route`.
- Requirement: REQ-1319008.

Fix: state in Task 4 how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1.

### F14 (Medium): Task 6 reconciles a "stated Medium count" that the re-review format does not state.
<!-- Source: incorporated INV-004; plan change 17 -->
- P:105: "Each report's stated Medium count is reconciled with its parsed rows".
- The re-review format states no Medium count, only the held count of critical or major findings (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`).
- The plan does not say what a missing count means; reading it as a gap makes a clean re-review route `medium`.
- Requirement: REQ-1319007.

Fix: say in Task 6 what a re-review with no stated Medium count means, so that it is not read as a gap.

### F15 (Medium): the `medium-ids` walk does not say whether the stop package's own `prior-findings.md` is read.
<!-- Source: incorporated INV-005; plan change 18 -->
- P:105: "a placed ancestor without `prior-findings.md` adds to `unreadable`".
- Only `place` writes that file (REM:748); a regenerated package never uses `place` (REF:81), and a loop-start package never has the file.
- An inclusive reading adds `unreadable` and routes a clean later review to `medium`.
- Requirement: REQ-1319007.

Fix: state whether the stop package's own `prior-findings.md` is read, and that a package which never had one does not add to `unreadable`.

### F16 (Medium): section 2 keeps "mark once after the re-review" while the Medium pass needs the mark after the final review.
<!-- Source: incorporated INV-006; plan change 19 -->
- REF:51: "After the re-review, call `mark` exactly once"; P:157 keeps section 2's steps (re-review, mark once) unchanged; Task 2 treats a package carrying `reviewed_plan_sha256` as finished, adding nothing to the chain count (P:47).
- A coordinator that marks the clean re-review after a blocker cycle writes the digest early, and the Medium package's route then refuses `E-REMEDIATE-ARGS`.
- Requirements: REQ-1319004, REQ-1319006.

Fix: make section 2's "mark exactly once" agree with section 2a, where the mark follows the final review.

### F17 (Medium): `commands/workflow.md` lines 100 and 44 keep the old rule, but Task 11 rewrites only lines 54 and 102.
<!-- Source: incorporated INV-007; plan change 20 -->
- `src/superclaude/commands/workflow.md:100` still says "repair only blocking findings (surgical route, at most 2 fix cycles)"; `:44` still says a forced route "is printed as forced and not stored in any contract field", which R2 and R4 make false.
- Task 11 (P:178, "(lines 54 and 102)") lists only the other two lines; Task 18 copies the file to the plugin twin.
- Requirement: REQ-1319001.

Fix: add lines 100 and 44 of `src/superclaude/commands/workflow.md` to Task 11's rewrites.

### F18 (Note): Task 3's range 20-185 includes the CLI tests Task 4 owns.
<!-- Source: base original (Variant 1 F9, C-010); plan change 21 -->
- P:67 claims the route tests at lines 20-185; P:81 gives the CLI tests (lines 132-185) to Task 4.
- Those tests cannot pass at Task 3 because `_cmd_route` (REM:125-136) still makes the old call. No acceptance claims green at Task 3, so this is a range label only.

Fix: limit Task 3's range to the route tests and leave lines 132-185 to Task 4.

### F19 (Note): Task 8's whole-file `rg` check matches lines 84 and 88 until Task 9.
<!-- Source: base original (Variant 1 F10, C-011); plan change 22 -->
- P:143 runs the check on all of `refs/remediation.md`; REF:84 ("Otherwise pass `--regenerated-already` to `route`.") and :88 keep the old flags until Task 9.
- The words "in the routing text" keep the intent.

Fix: scope the check to the routing text, as its own wording already says.

### F20 (Note): Task 4's first acceptance reuses `--fix-cycles 1` for a contract-free package, which refuses.
<!-- Source: incorporated INV-017; plan change 23 -->
- P:78: "the same counts for a package with no contract print `regenerate`"; a package with no contract has chain count 0, so the literal `--fix-cycles 1` refuses `E-REMEDIATE-ARGS`.
- The intended `--fix-cycles 0` has to be guessed.
- Requirement: REQ-1319002.

Fix: give the contract-free command with `--fix-cycles 0`.

## Correctness gaps (advisory, non-gating)

<!-- Source: base original (Variant 1 section); plan change 24 -->

None beyond the findings above.

## Changes not made

<!-- Source: refactor-plan.md section 4; plan change 25 -->

| Item | Reason |
|---|---|
| V1 F12 (Task 18 has no `Covers:` line, C-013) | Not a defect: the quality gate needs each REQ on some `Covers:` line, not one per task; withdrawn by its own advocate. |
| Issue 905 as plan work (V2 F7 part, X-003) | S:218 gives it to the coordinator after the merge; F6 states this in one clause. |
| V1 F1's "no golden baseline" as a second defect | A fix suggestion, not a defect; kept as part of F1's Fix line. |
| V2's "Drift" category and HIGH/MEDIUM table labels | Post-execution taxonomy in a pre-execution audit, and they contradict V2's own block (S-002). |
| V2's adherence counts (17 units, 9 adherent) | The count marks the Task 6 unit adherent, which F4 shows is wrong; only V2's coverage-matrix false-positive note is carried. |
| F10 raised to Blocking (INV-010) | Both advocates agreed Medium on the executor extras and the launch gate; the probe questions the rationale, not the substance; F7 carries the consequence on its own. |
| F5 lowered to Medium (INV-011, LOW) | The spec names the plan as the carrier; the rollback and the wrong-path risk are absent in substance; the possible over-grade is in the safe direction. |
| C-007 and C-008 merged | Different carriers (the plan file against the PR text) and different fixes; kept as F5 and F6. |
| INV-002, INV-008, INV-009, INV-010 as separate findings | Folded into F4, F6, F12 and F10, where each changes the same fix. |
| INV-003's stronger claim ("never given", "come back rejected") | Only the verified part is carried in F8 (INV-003 PARTLY). |
| INV-018 (truth-table rows 18-19, LOW) | Not in the requested probe set; Task 3's validation rule (P:61) already makes those combinations raise, so an implementer has the oracle. |
| ADDRESSED probe items INV-012 to INV-016, INV-019 to INV-023 | No defect; the useful ones go into "What holds". |
| The reviewers' `reviewer_model_self_report` lines and calibration blocks | Per-reviewer data; the merged card ends at its findings block. |

## Findings block

<!-- Source: refactor-plan.md section 3, copied verbatim; plan change 26 -->

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 adds a '- route:' line to every revision log yet requires the default route to write files byte-identical to today's; today's log has no such line, so the byte-equality test the spec requires cannot pass.","refs":["REQ-1319006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":91,"line_end":91,"quote":"The revision log line gains `- route: <surgical|medium>`."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":94,"line_end":94,"quote":"byte-identical to what it writes today"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":185,"line_end":185,"quote":"`--route surgical` output byte-equal to today's"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":750,"line_end":757}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 adds test_workflow_wording_states_the_medium_pass, which asserts pragmatic.md text only Task 14 writes, yet says the test file passes after Tasks 3 to 11 and does not depend on Task 14.","refs":["REQ-1319002","REQ-1319009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":189,"line_end":189,"quote":"Depends on: Task 8, Task 9, Task 10, Task 11"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":194,"line_end":194,"quote":"passes after Tasks 3 to 11"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":219,"line_end":219,"quote":"S2 at line 319, the Medium bullet at line 323"}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 13 edits workflow-reviser.md and requires the existing reviser tests to pass unedited, but the plugin byte-equality test fails until Task 18 copies the twin.","refs":["REQ-1319003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":210,"line_end":210,"quote":"the existing reviser tests pass unedited"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":267,"line_end":267,"quote":"Depends on: Task 4, Task 5, Task 6, Task 9, Task 10, Task 11, Task 13"},{"role":"spec","path":"tests/agents/test_workflow_reviser_readonly.py","line_start":52,"line_end":55,"quote":"plugin.read_bytes() == _AGENT.read_bytes()"}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 6 reads only a findings-v1 block keyed on anchor, but first-review reports carry findings-v2 lines without anchors (panel) or no block (Tier 1, --depth quick); medium-ids then reports unreadable, the Medium pass skips, a clean plan routes medium, not none, and M>=10 never regenerates.","refs":["REQ-1319003","REQ-1319007","REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":105,"line_end":105,"quote":"A Medium row is a line of the report's `findings-v1` block"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":110,"line_end":110,"quote":"A missing findings block or a missing `prior-findings.md` raises `unreadable`"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":87,"line_end":87,"quote":"the `medium` printed by `medium-ids` whenever B == 0"},{"role":"spec","path":"src/superclaude/skills/sc-reflect-protocol/SKILL.md","line_start":356,"line_end":356,"quote":"a findings-v2 block in every card"},{"role":"spec","path":".dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md","line_start":186,"line_end":188,"quote":"## Findings block (merged, findings-v2)"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/SKILL.md","line_start":91,"line_end":91,"quote":"so the review stays in Tier 1"}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The spec lists risks the plan must carry (medium-ids parsing and its rollback, legacy-package refusals, a well-formed wrong path passing, an interrupted final review leaving an unreviewed package that gate passes); the plan states none of them.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":211,"line_end":211,"quote":"Risks that the plan must carry"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":17,"line_end":25}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No task writes the pull request notes the spec requires for OQ-1 and OQ-2 or files the OQ-5 follow-up issue; Task 17's one PR clause covers wording dispositions and names no artifact the executor writes. Issue 905 stays the coordinator's job.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":213,"line_end":214,"quote":"Named in the pull request."},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":217,"line_end":217,"quote":"Follow-up issue, filed from"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":218,"line_end":218,"quote":"the coordinator closes or narrows it after this merges"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":261,"line_end":261,"quote":"has a recorded disposition in the pull request description"}]}
{"id":"F7","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Tasks 13 and 15 edit the bodies of workflow-reviser, rf-qa, rf-qa-qualitative and reflect-reviewer, whose sha256 body pins in tests/agents/test_agent_frontmatter_policy.py then fail; no task updates the pins or gets the issue 769 owner's yes that refreshing them requires.","refs":["REQ-1319003","REQ-1319010"],"citations":[{"role":"spec","path":"tests/agents/test_agent_frontmatter_policy.py","line_start":307,"line_end":313,"quote":"the agent body changed"},{"role":"spec","path":"tests/agents/test_agent_frontmatter_policy.py","line_start":50,"line_end":50,"quote":"the change needs the issue 769 owner's yes before the pin is refreshed"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":206,"line_end":206,"quote":"the existing four tests stay unedited"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":237,"line_end":237,"quote":"No file outside the eleven is touched by this task"},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":207,"line_end":207,"quote":"uv run pytest tests/skills tests/agents -q"}]}
{"id":"F8","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"medium-ids collects Medium ids from several reports, printed R<k>:<id> with no map from k to a file, but the Medium brief and the reviser get one review report; in Task 6's own case the five ids sit in prior-findings.md, so the reviser is not given their text.","refs":["REQ-1319003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":105,"line_end":105,"quote":"Ids print as `R<k>:<id>` with k the report order"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":108,"line_end":108,"quote":"yields `medium: 5` with five ids"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":64,"line_end":64,"quote":"the reviser sees only the copy, the review report and this brief"},{"role":"spec","path":".dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md","line_start":231,"line_end":231,"quote":"the copy path, the review report and the finding ids"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":137,"line_end":137,"quote":"Add a new section 2a"}]}
{"id":"F9","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The spec orders tests first (red); the plan writes remediate.py in Phases 1 to 3 and the scenario test in Task 7, whose 'fails on the code before Tasks 3 to 6' check is never scheduled; it can still be run against the base commit.","refs":["REQ-1319001"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":207,"line_end":207,"quote":"Order: tests first (red)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":119,"line_end":119,"quote":"Depends on: Task 4, Task 5, Task 6"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":124,"line_end":124,"quote":"The scenario test fails on the code before Tasks 3 to 6"}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 18 runs three test files and the sync checks but omits the spec's eight-file run, uv run pytest tests/skills tests/agents -q and make lint; the broad run is the one that would expose F7. The executor's extras and the launch gate still run tests and lint.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":207,"line_end":207,"quote":"uv run pytest tests/skills tests/agents -q"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":272,"line_end":274,"quote":"uv run pytest tests/commands/test_workflow_command.py"}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 7's failure-injection list omits the spec's case that an all-ids-rejected Medium pass runs release with no placement and no final review.","refs":["REQ-1319003"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md","line_start":188,"line_end":188,"quote":"an all-ids-rejected pass runs `release` with no placement and no final review"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":121,"line_end":121,"quote":"a malformed key refuses before any write"}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"refs/remediation.md:83 and :88 keep 'when route reads it' and 'repeats the link flags unchanged', pinned at test_workflow_remediation.py:1166-1168, which Task 12 does not list; the old text can stay beside Task 9's rule that link flags repeat only for a regenerated final package.","refs":["REQ-1319002","REQ-1319006"],"citations":[{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":83,"line_end":83,"quote":"so the counter is on the new package when `route` reads it"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":88,"line_end":88,"quote":"on the regenerate route that call repeats the link flags unchanged"},{"role":"spec","path":"tests/skills/test_workflow_remediation.py","line_start":1166,"line_end":1168,"quote":"repeats the link flags unchanged"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":151,"line_end":151,"quote":"only when the final package is the regenerated package itself"}]}
{"id":"F13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 does not say how a ValueError from route() (a hand-edited contract with medium_pass: used and no remediation_route) becomes an E-REMEDIATE exit; main catches only RemediateError and OSError, so the result is a traceback.","refs":["REQ-1319008"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":75,"line_end":75,"quote":"Refusals exit 1 with the `E-REMEDIATE-*` code on stderr."},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":61,"line_end":61,"quote":"`first_review` together with `fix_cycles > 0` or `medium_pass_used`"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":1417,"line_end":1424,"quote":"except RemediateError as exc:"}]}
{"id":"F14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 6 reconciles each report's stated Medium count with its rows, but the re-review format states no Medium count (only the held critical or major count); the plan does not say what a missing count means, and reading it as a gap makes a clean re-review route medium.","refs":["REQ-1319007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":105,"line_end":105,"quote":"Each report's stated Medium count is reconciled with its parsed rows"},{"role":"spec","path":"src/superclaude/rules/prompts/document_review_loop_prompts.md","line_start":46,"line_end":46,"quote":"counts the critical or major findings deferred, demoted or withdrawn in this review"}]}
{"id":"F15","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The medium-ids walk does not say whether the stop package's own prior-findings.md is read; a regenerated or loop-start package never has one (only place writes it), so an inclusive reading adds unreadable and routes a clean later review to medium.","refs":["REQ-1319007"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":105,"line_end":105,"quote":"a placed ancestor without `prior-findings.md` adds to `unreadable`"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":81,"line_end":81,"quote":"`place` is not used"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":748,"line_end":748}]}
{"id":"F16","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 9 keeps section 2's 'after the re-review, call mark exactly once' while section 2a needs mark after the final review; a coordinator that marks the clean re-review after a blocker cycle writes the digest early, and the Medium package's route then refuses E-REMEDIATE-ARGS.","refs":["REQ-1319004","REQ-1319006"],"citations":[{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":51,"line_end":51,"quote":"After the re-review, call `mark` exactly once"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":157,"line_end":157,"quote":"re-review, mark once) are unchanged"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":47,"line_end":47,"quote":"or one carrying `reviewed_plan_sha256`, which adds nothing"}]}
{"id":"F17","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 11 rewrites only lines 54 and 102 of commands/workflow.md; line 100 still says only blocking findings are repaired, and line 44 still says a forced route prints as forced, which R2 and R4 make false; Task 18 copies both to the plugin twin.","refs":["REQ-1319001"],"citations":[{"role":"spec","path":"src/superclaude/commands/workflow.md","line_start":100,"line_end":100,"quote":"repair only blocking findings (surgical route, at most 2 fix cycles)"},{"role":"spec","path":"src/superclaude/commands/workflow.md","line_start":44,"line_end":44,"quote":"which is printed as forced and not stored in any contract field"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":178,"line_end":178,"quote":"(lines 54 and 102)"}]}
{"id":"F18","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 3 claims the route tests at lines 20-185, but lines 132-185 are the CLI tests Task 4 rewrites, and they cannot pass at Task 3 because _cmd_route still makes the old call; a range label only.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":67,"line_end":67,"quote":"the route tests of that file (lines 20-185)"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":81,"line_end":81,"quote":"The CLI tests of `tests/skills/test_workflow_remediation.py` (lines 132-185)"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py","line_start":125,"line_end":136}]}
{"id":"F19","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 8's rg check scans all of refs/remediation.md, where lines 84 and 88 keep the old flags until Task 9; the words 'in the routing text' keep the intent.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":143,"line_end":143,"quote":"finds no old flag in the routing text"},{"role":"spec","path":"src/superclaude/skills/sc-workflow-protocol/refs/remediation.md","line_start":84,"line_end":84,"quote":"Otherwise pass `--regenerated-already` to `route`."}]}
{"id":"F20","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4's first acceptance reuses --fix-cycles 1 for a package with no contract, whose chain count is 0, so the literal command refuses E-REMEDIATE-ARGS; the intended --fix-cycles 0 has to be guessed.","refs":["REQ-1319002"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md","line_start":78,"line_end":78,"quote":"the same counts for a package with no contract print `regenerate`"}]}
```
