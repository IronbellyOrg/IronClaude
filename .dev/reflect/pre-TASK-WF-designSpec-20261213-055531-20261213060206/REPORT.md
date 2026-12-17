# Reflect report: plan TASK-WF-designSpec-20261213-055531 against its spec (UC-1, pre-execution)

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.79       # mean of the two blind-calibrated reviewer cards (0.80, 0.77); the Tier 1 card calibrated 0.74
citations_total: 63
citations_revalidated: 63
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

**Verdict: the plan is not ready to execute as written. 8 blocking findings, 9 Medium, 3 Notes** (finding_counts: blocking 8, label_high 0, medium 9, note 3).

- Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md` (18 tasks, 8 phases). Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`.
- Tier 2 ran (rule 4: S_domains 4; also coverage_degraded parsed-sparse and calibrated C 0.74 below 0.85). Two reviewers on the `@wonsol` panel (analyzer on the sonnet class, qa on the haiku class), blind calibration by an opus-class agent, adversarial merge through `sc-adversarial-protocol` (convergence 1.00 on 23 diff points; status partial: three HIGH invariants were verified and merged as findings F4, F7 and F8), then the evidence validator re-read all 63 citations: 60 verified, 3 partial, 0 dropped.
- Zero-drop flag: the validator found no dropped citation, so this is flagged for spot check (`zero-drop-flag: true`); it also found three overreaching claims, which are corrected below (F4, F6, F8) or tagged [INFERRED] (F6, F10, F20).

## Coverage (UC-1)

- Parsed requirements: REQ-1319001 to REQ-1319010, all 10 matched on `Covers:` lines (`coverage_pct` 1.0).
- Inferred requirements (Pass 2): 135 rows, 113 matched, 22 unmatched; `coverage_pct_union` 0.8483; `S_dev_density` 0.1517; `coverage_degraded: parsed-sparse` (inferred rows outnumber parsed rows, so no Tier 1 stop was allowed).
- Unmatched union rows: INF-007, INF-008, INF-012, INF-015, INF-016, INF-038, INF-044, INF-045, INF-062, INF-077, INF-089, INF-102, INF-110, INF-111, INF-120, INF-124, INF-125, INF-129, INF-130, INF-133, INF-134, INF-135. Six of them point at real content absent from the plan (INF-007, 125, 129, 130, 134, 135: follow-up issue, order, risks, OQ-1, OQ-2 notes, issue 905); the rest are wording differences with the plan's Constraints or tasks.

## Merged review (Tier 2, adversarial merge of two calibrated reviewer cards)


**Verdict: FAIL, 8 blocking findings, 9 Medium, 3 Notes.**

### What was checked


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

### Findings

#### F1 (Blocking, Decision): Task 5 contradicts itself, and the spec's byte-equal test cannot pass.
- P:91 adds `- route: <surgical|medium>` to the revision log for every `place` call.
- P:94 requires the default route to write package files byte-identical to today's; S:185 requires `--route surgical` output byte-equal to today's.
- `place` today builds `revision-log.md` with no route line (REM:750-757), so the byte-equality test the spec requires cannot pass.
- Requirement: REQ-1319006.

Fix: add the route line only for `--route medium`, or drop the byte-identical claim; capture a golden baseline of today's `place` output before Task 5 edits it.

#### F2 (Blocking, Decision): Task 12's wording test needs Task 14's text, yet Task 12 claims a pass after Tasks 3 to 11.
- P:189 gives `Depends on: Task 8, Task 9, Task 10, Task 11` and no dependency on Task 14.
- P:191 adds `test_workflow_wording_states_the_medium_pass`, which asserts `pragmatic.md` text (S2 and the Medium bullet) that only Task 14 writes (P:219).
- P:194 says the test file passes after Tasks 3 to 11, so an executor running Task 12 in order sees a failing test.
- Requirements: REQ-1319002, REQ-1319009.

Fix: add `Depends on: Task 14` to Task 12, or move that test into Task 14.

#### F3 (Blocking, Decision): Task 13's "existing reviser tests pass" cannot pass until Task 18.
- `tests/agents/test_workflow_reviser_readonly.py:52-55` asserts the plugin copy of `workflow-reviser.md` is byte-equal to the source.
- Task 13 edits the source and requires the existing reviser tests to pass unedited (P:210); the plugin copy is refreshed only in Task 18 (P:267).
- After Task 13 that existing test fails until Task 18.
- Requirement: REQ-1319003.

Fix: refresh the twin inside Task 13, or move the existing-tests check to Task 18.

#### F4 (Blocking, Decision): Task 6 reads only an anchored findings-v1 block, so first-review reports are unreadable and the Medium pass never runs.
- P:105 says a Medium row is a line of the report's `findings-v1` block, keyed on `anchor`; P:110 makes a missing findings block or a missing `prior-findings.md` raise `unreadable`.
- First-review reports carry `findings-v2` lines without anchors (panel engine; `src/superclaude/skills/sc-reflect-protocol/SKILL.md:356`; `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188`) or no block at all (Tier 1, `--depth quick`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md:91`).
- `medium-ids` then reports unreadable, the Medium pass skips, a clean plan routes `medium` instead of `none` (S:87 takes `--medium` from `medium-ids` whenever B == 0), and, at a first review with B == 0, M >= 10 never regenerates (with B > 0 the card count still feeds R8). P:105 also names the panel path (MAJOR with `blocking` false), so the defect is the fence name and the `anchor` key, not the severity mapping.
- Requirements: REQ-1319003, REQ-1319007, REQ-1319008.

Fix: accept the `findings-v1` and `findings-v2` fences; key dedupe and `stale` on the first citation (`quote`, else `path:line_start`) when `anchor` is absent; treat a recognised empty block as zero; define the block-less (Tier 1) report, for example by falling back to reflect's `finding_counts.medium` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:851`); add a real v2 first-review fixture and a clean-plan v2 fixture that routes `none` to P:108's acceptance; and say in Task 8 section 2a which report is passed to `--review` at a first review.

#### F5 (Blocking, Missing): the plan carries none of the four risks the spec says it must carry.
- S:211 says "Risks that the plan must carry": `medium-ids` parsing and its rollback, legacy-package refusals, a well-formed wrong path passing, and an interrupted final review leaving an unreviewed package that `gate` passes.
- P:17-25 (the plan's constraints) states none of them, and the plan has no risk section.

Fix: add a risks section to the plan that states the four risks of S:211 (the parser and its rollback, the legacy refusals, the well-formed wrong path, the unreviewed-package gate gap).

#### F6 (Blocking, Missing): no task writes the pull request notes or files the OQ-5 follow-up issue.
- S:213-214 require the pull request to name OQ-1 and OQ-2 ("Named in the pull request."); S:217 files the follow-up issue.
- Task 17's PR clause (P:261, "has a recorded disposition in the pull request description") covers wording dispositions only and names no artifact the executor writes; `/sc:implement` opens no pull request.
- [INFERRED] The OQ-5 half of this finding is an inference: S:217 does not say the plan files the follow-up issue.
- Issue 905 is not plan work: S:218 gives it to the coordinator ("the coordinator closes or narrows it after this merges").

Fix: a package artifact (for example `artifacts/pr-notes.md`) written by Task 17 holding the wording dispositions, OQ-1, OQ-2 and the OQ-5 follow-up draft, which the PR step copies.

#### F7 (Blocking, Decision): Tasks 13 and 15 break four agent-body sha256 pins that no task updates.
- `tests/agents/test_agent_frontmatter_policy.py:307-313` asserts the body hash of each agent; `:50` says the change needs the issue 769 owner's yes before the pin is refreshed.
- Task 13 edits body lines of `workflow-reviser.md`; Task 15 edits the S2 line in the bodies of `rf-qa.md`, `rf-qa-qualitative.md` and `reflect-reviewer.md`. Four `test_agent_body_is_unchanged` cases go red.
- P:206 says "the existing four tests stay unedited" and P:237 says "No file outside the eleven is touched by this task"; the plan never names the test file or the owner's yes. S:207 requires `uv run pytest tests/skills tests/agents -q`, which fails.
- Requirements: REQ-1319003, REQ-1319010.

Fix: name `tests/agents/test_agent_frontmatter_policy.py` in Tasks 13 and 15, add the four pin updates, and add the issue 769 owner's yes to the Constraints line next to the OQ-4 scope clearance.

#### F8 (Blocking, Decision): `medium-ids` gathers ids from several reports, but the Medium brief and reviser get one report.
- P:105: ids print as `R<k>:<id>` with k the report order, with no map from k to a file.
- REF:64: the reviser sees only the copy, the review report and the brief; MR:231 names "the copy path, the review report and the finding ids"; P:137 adds section 2a with no report path.
- In Task 6's own case (P:108, `medium: 5` with five ids) the ids sit in `prior-findings.md`, not in the re-review report being routed, and the brief wording names one report with no map from k to a path (validator: the text claims no more than that).
- Requirement: REQ-1319003. Graded on the verified part only: ids from more than one report cannot all be handed over with their text under a one-report brief.

Fix: `medium-ids` prints a `sources` map from k to path, and the Medium brief and the reviser's Triggers name every report that holds a listed id.

#### F9 (Medium): tests-first order is departed from, and Task 7's red check is unscheduled.
- S:207 orders "tests first (red)"; the plan writes `remediate.py` in Phases 1 to 3 and the scenario test in Task 7 (P:119, `Depends on: Task 4, Task 5, Task 6`).
- Task 7's acceptance, "The scenario test fails on the code before Tasks 3 to 6" (P:124), is never scheduled; it can still be run against the base commit.
- Requirement: REQ-1319001. Graded Medium: it binds only where an acceptance rests on it.

Fix: schedule Task 7's red run against the base commit before Tasks 3 to 6.

#### F10 (Medium): Task 18 omits the spec's eight-file run, the broad run and `make lint`.
- S:207 lists a run of eight named test files, `uv run pytest tests/skills tests/agents -q` and `make lint`; Task 18 (P:272-274) runs three test files plus the sync checks.
- The broad run is the one that would expose F7.
- [INFERRED] Medium holds because the executor's extras step and the launch gate run tests and lint (not checked by the validator).

Fix: extra bullets in Task 18's acceptance, not a new task (`refs/quality-gates.md:22`).

#### F11 (Medium): Task 7 omits the all-ids-rejected failure-injection case.
- S:188 requires "an all-ids-rejected pass runs `release` with no placement and no final review"; Task 7's failure-injection list (P:121) has no such case.
- Requirement: REQ-1319003.

Fix: add the all-ids-rejected case to Task 7's failure-injection list.

#### F12 (Medium): old counter and link-flag sentences stay in `refs/remediation.md`, pinned by a test Task 12 does not list.
- REF:83 keeps "so the counter is on the new package when `route` reads it" and REF:88 keeps "on the regenerate route that call repeats the link flags unchanged".
- `tests/skills/test_workflow_remediation.py:1166-1168` pins "repeats the link flags unchanged"; Task 12 (P:151 states the new rule, "only when the final package is the regenerated package itself") does not list that test.
- The old text can stay beside Task 9's rule that link flags repeat only for a regenerated final package; following it on a regenerate-then-surgical chain makes the final `mark` overwrite `remediation_route` and `supersedes`.
- Requirements: REQ-1319002, REQ-1319006.

Fix: rewrite REF:83 and :88, and update the pin at `tests/skills/test_workflow_remediation.py:1166-1168` in Task 12.

#### F13 (Medium): a `ValueError` from `route()` becomes a traceback, not an `E-REMEDIATE-*` exit.
- P:75 says refusals exit 1 with the `E-REMEDIATE-*` code; P:61 makes `first_review` together with `fix_cycles > 0` or `medium_pass_used` raise `ValueError`.
- `main` catches only `RemediateError` and `OSError` (REM:1417-1424), and Task 4 does not say how `_cmd_route` converts the error.
- Reachable only by a hand-edited contract with `medium_pass: used` and no `remediation_route`.
- Requirement: REQ-1319008.

Fix: state in Task 4 how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1.

#### F14 (Medium): Task 6 reconciles a "stated Medium count" that the re-review format does not state.
- P:105: "Each report's stated Medium count is reconciled with its parsed rows".
- The re-review format states no Medium count, only the held count of critical or major findings (`src/superclaude/rules/prompts/document_review_loop_prompts.md:46`).
- The plan does not say what a missing count means; reading it as a gap makes a clean re-review route `medium`.
- Requirement: REQ-1319007.

Fix: say in Task 6 what a re-review with no stated Medium count means, so that it is not read as a gap.

#### F15 (Medium): the `medium-ids` walk does not say whether the stop package's own `prior-findings.md` is read.
- P:105: "a placed ancestor without `prior-findings.md` adds to `unreadable`".
- Only `place` writes that file (REM:748); a regenerated package never uses `place` (REF:81), and a loop-start package never has the file.
- An inclusive reading adds `unreadable` and routes a clean later review to `medium`.
- Requirement: REQ-1319007.

Fix: state whether the stop package's own `prior-findings.md` is read, and that a package which never had one does not add to `unreadable`.

#### F16 (Medium): section 2 keeps "mark once after the re-review" while the Medium pass needs the mark after the final review.
- REF:51: "After the re-review, call `mark` exactly once"; P:157 keeps section 2's steps (re-review, mark once) unchanged; Task 2 treats a package carrying `reviewed_plan_sha256` as finished, adding nothing to the chain count (P:47).
- A coordinator that marks the clean re-review after a blocker cycle writes the digest early, and the Medium package's route then refuses `E-REMEDIATE-ARGS`.
- Requirements: REQ-1319004, REQ-1319006.

Fix: make section 2's "mark exactly once" agree with section 2a, where the mark follows the final review.

#### F17 (Medium): `commands/workflow.md` lines 100 and 44 keep the old rule, but Task 11 rewrites only lines 54 and 102.
- `src/superclaude/commands/workflow.md:100` still says "repair only blocking findings (surgical route, at most 2 fix cycles)"; `:44` still says a forced route "is printed as forced and not stored in any contract field", which R2 and R4 make false.
- Task 11 (P:178, "(lines 54 and 102)") lists only the other two lines; Task 18 copies the file to the plugin twin.
- Requirement: REQ-1319001.

Fix: add lines 100 and 44 of `src/superclaude/commands/workflow.md` to Task 11's rewrites.

#### F18 (Note): Task 3's range 20-185 includes the CLI tests Task 4 owns.
- P:67 claims the route tests at lines 20-185; P:81 gives the CLI tests (lines 132-185) to Task 4.
- Those tests cannot pass at Task 3 because `_cmd_route` (REM:125-136) still makes the old call. No acceptance claims green at Task 3, so this is a range label only.

Fix: limit Task 3's range to the route tests and leave lines 132-185 to Task 4.

#### F19 (Note): Task 8's whole-file `rg` check matches lines 84 and 88 until Task 9.
- P:143 runs the check on all of `refs/remediation.md`; REF:84 ("Otherwise pass `--regenerated-already` to `route`.") and :88 keep the old flags until Task 9.
- The words "in the routing text" keep the intent.

Fix: scope the check to the routing text, as its own wording already says.

#### F20 (Note): Task 4's first acceptance reuses `--fix-cycles 1` for a contract-free package, which refuses.
- [INFERRED] P:78 (read as including `--fix-cycles 1`): "the same counts for a package with no contract print `regenerate`"; a package with no contract has chain count 0, so the literal `--fix-cycles 1` refuses `E-REMEDIATE-ARGS`.
- The intended `--fix-cycles 0` has to be guessed.
- Requirement: REQ-1319002.

Fix: give the contract-free command with `--fix-cycles 0`.

### Correctness gaps (advisory, non-gating)


None beyond the findings above.

### Changes not made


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

## Validator notes

- 63 citations: 60 VERIFIED, 3 PARTIAL (F4 `.dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188` stops before the first finding line; F6 `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:217` does not say who files the issue; F20 `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md:78` is an interpretation), 0 DROPPED. Artifact: `artifacts/evidence-validation.md`.
- The validator re-checked F7, F4 and F1 from the primary files and confirmed all three.
- Overreach corrected in the text above: F8 ("one-report wording and no path map" instead of "the reviser is not given their text"), F4 (the M >= 10 consequence holds at a first review with B == 0), F6 (OQ-5 half marked [INFERRED]).

## Process notes (not findings)

- Executor class not resolved (no `--executor-model`, no `EXECUTOR_MODEL_CLASS`): the anti-self-confirmation guarantee is weakened; the plan's author ran in the same gateway tier as the sonnet-class reviewer.
- Vendor diversity single (all aliases are gateway tiers of one vendor), identity source `requested-pinned`; reviewer self-reports (claude-gw-tier1b, claude-gw-tier2) differ from the pinned ids (claude-sonnet-5-5, claude-haiku-5-5), so `identity_mismatch_suspected: true`; no claim of verified independence.
- The panel resolved 2 of 3 requested reviewers (`--env anthropic-only`), which meets the floor of 2. Reviewer 1's first findings block failed the parser (an 11-character quote and a stray empty fence); one bounded re-ask returned a valid block (`findings_block_compliance_rate` 0.5). Messaging a running agent is blocked in this session, so the re-ask ran as a fresh reviewer-class agent given the card path (recorded in `panel/notes.md`).
- Dispatch and collection attempts were recorded in the panel manifest after the reviewers returned.

## Inferred requirements (Pass 2)

Rows are quote-pinned: each quote was sliced verbatim from the cited spec line by `artifacts/coverage_pass.py`. No row was dropped by the validator step (the validator's scope was the report's citations; the quote check is deterministic).

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | A regeneration can only follow the first review of a package lineage; every later review with blockers is repaired surgically, whatever the counts. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:11 | task 16 (containment 0.75) |
| INF-002 | The cap of three regenerations is removed. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:11 | task 12 (containment 1.00) |
| INF-003 | A plan with no blocker and at least one Medium finding gets one Medium-only surgical pass on a copy, then exactly one final review, both outside the cap of 2 fix cycles and 3 reviews. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:12 | task 8 (containment 0.89) |
| INF-004 | A first review with zero blockers and ten or more Medium findings regenerates. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:13 | task 3 (containment 0.88) |
| INF-005 | The shared wording "a Medium finding never triggers a fix pass" changes for the workflow plan review only; `/sc:implement` keeps its own severity model. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:14 | task 14 (containment 0.82) |
| INF-006 | Out of scope: any change to `gate`, `mark`, the `/sc:implement` severity model, `document_review_loop_prompts.md`, and `tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:16 | task 6 (containment 0.67) |
| INF-007 | The pre-existing gap that `gate` passes a placed package that was never re-reviewed goes to a follow-up issue (section 11). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:16 | UNMATCHED (best ratio 0.53, task 6) |
| INF-008 | This document is the component design; MR holds the long replacement prose for the protocol, command and doc files, which the plan must apply word for word where this document says "MR n". | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:5 | UNMATCHED (best ratio 0.41, task 8) |
| INF-009 | generalised into one strict contract-key reader \| `mark` (`:659`), `place` (`:736`) \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:33 | task 1 (containment 0.90) |
| INF-010 | new parameter `route` (`surgical` default, or `medium`); writes `remediation_route: <route>` and `medium_pass: used`; carries lineage keys | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:34 | task 5 (containment 1.00) |
| INF-011 | `medium-ids` (new subcommand, read-only) \| loop-wide Medium finding set | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:35 | task 6 (containment 0.67) |
| INF-012 | verdict writer; publish gate \| none \| `/sc:implement`, `/sc:pr-submit`, the launch guard \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:36 | UNMATCHED (best ratio 0.27, task 8) |
| INF-013 | protocol text \| rewritten (MR 6) \| the coordinator model, `/sc:workflow` users \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:37 | task 3 (containment 0.70) |
| INF-014 | text for two passes; tools unchanged \| Wave 4R (Agent tool) \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:38 | task 13 (containment 0.78) |
| INF-015 | shared severity rule \| one exception clause \| every reviewer; pinned by three test files \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:39 | UNMATCHED (best ratio 0.55, task 15) |
| INF-016 | new text, same prefix \| governed workers \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:40 | UNMATCHED (best ratio 0.40, task 3) |
| INF-017 | FORCED_ROUTES = ("none", "surgical", "regenerate")   # argparse choices of --forced and its validation | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:47 | task 3 (containment 0.75) |
| INF-018 | ROUTES = FORCED_ROUTES + ("medium",)                 # every route a package can take | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:48 | task 4 (containment 0.83) |
| INF-019 | PRINTED_ROUTES = ROUTES + ("escalate",)              # every value route can print | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:49 | task 3 (containment 0.83) |
| INF-020 | MAX_FIX_CYCLES = 2                                   # replaces REGEN_CAP (3) | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:50 | task 3 (containment 0.88) |
| INF-021 | def route(blocking, label_high, medium, *, first_review, fix_cycles=0, | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:52 | task 3 (containment 0.91) |
| INF-022 | Return (route, forced). Rows R1-R9, first match wins. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:54 | task 3 (containment 0.89) |
| INF-023 | # validation: counts and fix_cycles non-negative ints (bool refused); first_review, | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:55 | task 3 (containment 0.91) |
| INF-024 | medium_pass_used, owner_order bools; fix_cycles <= MAX_FIX_CYCLES; forced in FORCED_ROUTES | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:56 | task 3 (containment 1.00) |
| INF-025 | first_review together with fix_cycles > 0 or medium_pass_used -> ValueError | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:57 | task 3 (containment 1.00) |
| INF-026 | if blocking and fix_cycles >= MAX_FIX_CYCLES: return "escalate", False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:58 | task 3 (containment 0.86) |
| INF-027 | if forced == "regenerate" and not first_review: forced = None | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:59 | task 3 (containment 1.00) |
| INF-028 | if forced is not None and owner_order and not (forced == "surgical" and blocking == 0): | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:60 | task 3 (containment 1.00) |
| INF-029 | if forced == "surgical" and blocking == 0:                                      # R4 | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:62 | task 3 (containment 1.00) |
| INF-030 | return ("medium" if medium >= 1 and not medium_pass_used else "none"), False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:63 | task 3 (containment 0.86) |
| INF-031 | if first_review and blocking > 6: return "regenerate", False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:64 | task 3 (containment 0.86) |
| INF-032 | if forced is not None: return forced, True                                      # R6 | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:65 | task 3 (containment 0.80) |
| INF-033 | if medium == 0: return "none", False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:67 | task 3 (containment 0.80) |
| INF-034 | if first_review and medium >= 10: return "regenerate", False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:68 | task 3 (containment 0.86) |
| INF-035 | return ("none" if medium_pass_used else "medium"), False | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:69 | task 3 (containment 0.83) |
| INF-036 | if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10): | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:70 | task 3 (containment 1.00) |
| INF-037 | return "surgical", False                                                        # R9 | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:72 | task 3 (containment 0.75) |
| INF-038 | `first_review` is required and keyword-only so an old positional call fails loudly. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:75 | UNMATCHED (best ratio 0.44, task 8) |
| INF-039 | Whenever a row changes a forced route the printed `forced` is false (the existing clamp rule, `refs/remediation.md:31`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:75 | task 8 (containment 0.64) |
| INF-040 | Truth table of 22 rows: MR 1.2; it is the oracle for the row test. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:75 | task 3 (containment 0.80) |
| INF-041 | remediate.py route --blocking <B> --label-high <H> --medium <M> --package <dir> --fix-cycles <n> [--owner-order] [--forced none\|surgical\|regenerate] | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:80 | task 4 (containment 0.81) |
| INF-042 | remediate.py medium-ids --package <dir> --review <REPORT.md> [--review <REPORT.md> ...] | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:81 | task 6 (containment 1.00) |
| INF-043 | remediate.py place ... --route surgical\|medium      # default surgical | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:82 | task 5 (containment 1.00) |
| INF-044 | `route` prints `{"route": <PRINTED_ROUTES value>, "forced": <bool>}` (the shape at `:135`) and writes nothing. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:85 | UNMATCHED (best ratio 0.55, task 3) |
| INF-045 | `--regenerated-already` and `--regenerations` are removed (`:1322`, `:1324-1329`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:85 | UNMATCHED (best ratio 0.43, task 4) |
| INF-046 | `--forced medium` is an argparse error (exit 2). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:85 | task 4 (containment 1.00) |
| INF-047 | The checkout root is derived from the package path the way `mark` derives `tasks_dir` (`pkg.resolve().parent.parent`, `:656`) | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:86 | task 2 (containment 0.86) |
| INF-048 | then the existing `_tasks(root)` and `_check_tree(root, tasks)` checks (`:150-168`) run on that. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:86 | task 2 (containment 0.89) |
| INF-049 | `--medium`: the review card's own Medium count at a first review with blockers; the `medium` printed by `medium-ids` whenever B == 0. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:87 | task 3 (containment 0.67) |
| INF-050 | `medium-ids` prints `{"medium": n, "ids": [...], "stale": [...], "unreadable": k}`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:88 | task 6 (containment 1.00) |
| INF-051 | `place --route medium`: only valid when the old package's contract has no `medium_pass: used`; it writes the contract with the same single `_write_new` as today (`:758-763`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:89 | task 5 (containment 0.76) |
| INF-052 | Exit codes: 0 ok; 1 refusal with `E-REMEDIATE-*` on stderr; 2 argparse error. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:90 | task 4 (containment 0.75) |
| INF-053 | `place` (`surgical`, `medium`); link `mark` (`regenerate`) \| `route` (first review = key absent), chain walk \| adds `medium` \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:96 | task 2 (containment 0.86) |
| INF-054 | `place --route medium`; carried by later `place` calls through `LINEAGE_KEYS = ("regenerations", "medium_pass")` | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:97 | task 5 (containment 0.80) |
| INF-055 | `route` stops reading it \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:98 | task 2 (containment 0.67) |
| INF-056 | meaning documented: a regeneration counts as one; the Medium pass counts none \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:99 | task 3 (containment 0.75) |
| INF-057 | `refs/return-contract.md:20,24,27,33,47` and the Wave 5 keep-list (`SKILL.md:109`, seven keys today) gain the new key and meaning (MR 2.2). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:102 | task 10 (containment 0.79) |
| INF-058 | One strict reader replaces `_read_regenerations`: a key at most once, `medium_pass` only `used`, `remediation_route` only a `ROUTES` value, `regenerations` an integer; anything else refuses `E-REMEDIATE-CONTRACT` before anything is written. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:102 | task 1 (containment 0.91) |
| INF-059 | Refuse `E-REMEDIATE-SOURCE` unless: `--package` is a real non-symlink directory; its name matches `ID_RE` (`:38`); its parent is `.dev/tasks/to-do` of this checkout; | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | task 2 (containment 1.00) |
| INF-060 | it holds a regular non-symlink `<name>.md` (a fresh package has its plan from Wave 3 before Wave 4 routes it, so no contract is required | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | task 2 (containment 0.80) |
| INF-061 | only when a `slug` key exists, the slug equals the name (`place` writes a contract with no `slug`, `:758-763`). A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | task 2 (containment 0.65) |
| INF-062 | A package under `archive/` or with `superseded_by` also refuses `E-REMEDIATE-SOURCE`. A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). Residual risk accepted: a well-formed path to a different live package passes, the same trust `mark --package` already needs. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | UNMATCHED (best ratio 0.56, task 2) |
| INF-063 | A contract that would read as a first review while some `archive/*/return-contract.yaml` names this id in `superseded_by` refuses `E-REMEDIATE-CONTRACT` (an `archive` that was never linked). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | task 2 (containment 0.93) |
| INF-064 | `first_review` together with `fix_cycles > 0` refuses (in `route()` as `ValueError`, in the CLI as exit 1). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:106 | task 4 (containment 0.83) |
| INF-065 | Cycle count (CLI, `E-REMEDIATE-ARGS` when `--fix-cycles` differs): start at the package under review and follow `supersedes`, looking each ancestor up in the sibling `archive/` and then `to-do/` (the lookup `mark` already uses, `:656-664`); | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:110 | task 2 (containment 0.67) |
| INF-066 | add 1 for each package whose `remediation_route` is `surgical` or `regenerate`, 0 for `medium`; stop at the loop start, the first package with no `remediation_route` or one carrying `reviewed_plan_sha256` (it adds nothing). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:110 | task 2 (containment 0.95) |
| INF-067 | A missing ancestor, a cycle, or a count above 2 refuses `E-REMEDIATE-STATE`; it never defaults to zero. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:110 | task 2 (containment 1.00) |
| INF-068 | A new `--revise` of a finished package therefore starts at 0. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:110 | task 2 (containment 0.71) |
| INF-069 | `medium-ids`: sources are every `--review` report plus `artifacts/prior-findings.md` of the package and of each archived ancestor (`place` saves the repaired report there, `:748`); | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 0.94) |
| INF-070 | the walk stops at a package with no `remediation_route`, one with `reviewed_plan_sha256`, or a `regenerate` link (the regenerate source already lists those findings as text the new plan must not repeat, `refs/remediation.md:80`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 0.81) |
| INF-071 | A Medium row is a findings-block line (`document_review_loop_prompts.md:57-67`) graded `Medium:` or, on the panel path, MAJOR with `blocking` false. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 1.00) |
| INF-072 | Ids print as `R<k>:<id>`. A repeated source row counts once; two lines with the same `anchor` and the same `category` keep the latest report's id. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 1.00) |
| INF-073 | Each report's stated Medium count is reconciled with its parsed rows; a gap, a missing findings block, or a placed ancestor without `prior-findings.md` adds to `unreadable` (never zero); an empty block is zero. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 1.00) |
| INF-074 | `stale` lists ids whose `anchor` is no longer in the live `<id>.md`; they stay in `ids` and in the brief. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:112 | task 6 (containment 0.91) |
| INF-075 | Blocking brief: first line `pass_kind: blocking`, then today's REVISE prompt; `{{IDS}}` = blocking ids only. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:116 | task 8 (containment 1.00) |
| INF-076 | Medium brief: first line `pass_kind: medium`, then the text of MR 4.2 word for word (it must not use the REVISE prompt, which says to leave Medium findings alone, `document_review_loop_prompts.md:54`), plus the `stale` sentence when `medium-ids` printed stale ids. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:117 | task 8 (containment 0.76) |
| INF-077 | After the reviser returns and before `archive`: the `fixmap-v1` ids must equal the brief's ids (no extra, missing or duplicate); otherwise `release` and escalate. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:118 | UNMATCHED (best ratio 0.47, task 8) |
| INF-078 | Final-review brief (exactly one review): candidate = the placed plan, baseline = the archived pre-pass plan, coordinator-supplied `diff -w`; surface = the changed hunks and the dependencies they touch; no prior blocking list; | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:119 | task 9 (containment 1.00) |
| INF-079 | the repaired Medium ids and the fix map are "context only; do not mark them resolved or open"; first report line `review: final, outside the 3-review cap`; a later blocker re-review takes N from the chain cycle count plus 1. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:119 | task 9 (containment 1.00) |
| INF-080 | Reviser agent: one agent, tools `Read, Edit, Grep, Glob` unchanged (`workflow-reviser.md:5`); | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:120 | task 13 (containment 0.92) |
| INF-081 | description, Triggers, Role, Method 2 and Output change to `pass_kind` (MR 4.1); a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy (pinned by `tests/agents/test_workflow_reviser_readonly.py:52-55`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:120 | task 13 (containment 0.81) |
| INF-082 | a brief naming both grades makes it edit nothing and reject every id with the reason `mixed brief`; plugin twin byte copy | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:120 | task 13 (containment 0.79) |
| INF-083 | `mark --package <pkg> --review-digest` (with `--fix-cycles C` after any repair) | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:129 | task 9 (containment 0.78) |
| INF-084 | `refs/remediation.md` section 5 as today, link `mark`; C += 1; review the new package | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:130 | task 9 (containment 0.85) |
| INF-085 | `reserve`, `prepare`, reviser with the blocking brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route surgical`; C += 1; re-review (header `review: N of 3`, N = C + 1) | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:131 | task 8 (containment 0.82) |
| INF-086 | `mark --review-fail --open-blockers <ids> --fix-cycles 2 --review-digest`; a session with a user reports; a worker applies the stop definition | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:132 | task 9 (containment 0.82) |
| INF-087 | no readable id: skip, one `unresolved` line, `medium_pass` unset; else `reserve`, `prepare`, reviser with the Medium brief, fix-map check, Wave 3 gate on the copy, `archive`, `place --route medium`; C unchanged; every id rejected: `release`, no placement, no final review | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:133 | task 8 (containment 0.73) |
| INF-088 | read-only `reflect-reviewer` with the final-review brief; `incomplete`: retry once with identical inputs; a second `incomplete` or an ambiguous interruption: stop `partial`, one `unresolved` line, no digest, no handoff, marker kept, never mark FAIL with invented ids, never a second Medium repair | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:134 | task 9 (containment 0.93) |
| INF-089 | `surgical` goes to step 4 with the remaining budget and can never print `medium` again (U carries); Medium findings of any later review are reported, not repaired | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:135 | UNMATCHED (best ratio 0.59, task 9) |
| INF-090 | `mark --package <final pkg> --fix-cycles C --review-digest`; the link flags `--supersedes --route regenerate --finding-counts` repeat only when the final package is the regenerated package itself (they would overwrite `remediation_route` and `supersedes` of a placed package, `:644-652`) | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:136 | task 9 (containment 0.76) |
| INF-091 | Reviews counted against the cap: first review, then at most two re-reviews (a regeneration is one cycle); the final review is outside it, so the longest chain is four reviews. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 9 (containment 0.69) |
| INF-092 | `[B5 first, B7, B0M2, final B0M1]` gives regenerate, surgical, medium, none; | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 7 (containment 0.64) |
| INF-093 | `[B0M3, final B1, re-review B0M4]` gives medium, surgical, none (no second Medium pass); | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 7 (containment 0.75) |
| INF-094 | `[B2, B2, B1]` gives surgical, surgical, escalate; | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 3 (containment 0.60) |
| INF-095 | `[B0M10, B0M10, B0M10]` gives regenerate, medium, none; | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 3 (containment 0.80) |
| INF-096 | `[B1, B1, B0M3, final B1]` gives surgical, surgical, medium, escalate. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:138 | task 7 (containment 0.71) |
| INF-097 | package path invalid (4.4), archived or superseded \| refuse, nothing written \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:144 | task 2 (containment 0.89) |
| INF-098 | malformed or duplicated `medium_pass`, `remediation_route` or `regenerations`; unlinked replacement \| refuse before any write \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:145 | task 1 (containment 0.73) |
| INF-099 | `--fix-cycles` differs from the chain count \| refuse \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:146 | task 4 (containment 0.83) |
| INF-100 | missing ancestor, cycle in the chain, count above 2 \| refuse; never default to zero \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:147 | task 2 (containment 0.91) |
| INF-101 | same `release` and `restore` undo as the surgical route (`refs/remediation.md:53`) \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:148 | task 8 (containment 0.67) |
| INF-102 | `release`; `medium_pass` unset; the run report lists the declined ids \| | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:149 | UNMATCHED (best ratio 0.56, task 9) |
| INF-103 | `partial` stop, marker kept; `gate` still passes the unreviewed placed package (case A22), so the follow-up issue owns the fix | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:150 | task 9 (containment 0.62) |
| INF-104 | Pins to keep green: S2 opening and the substrings "never starts a fix pass", "Medium and Note findings are not rechecked in later rounds", "Only blocking findings produce FAIL." (`tests/skills/test_implement_severity_static.py:508-511`); | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:154 | task 14 (containment 0.79) |
| INF-105 | S2 verbatim in 11 files (`tests/skills/test_review_severity_rule.py:181-204`); the Medium bullet strings (`tests/skills/test_review_severity_mapping.py:123-133`); S3 and S4 untouched. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:154 | task 15 (containment 0.68) |
| INF-106 | Everything else is recorded and never blocks, never starts a fix pass and never appears in a reviser brief, except that the `/sc:workflow` plan review repairs its Medium findings in one separate Medium pass after no blocking finding is open, and then runs one final review outside the cap of 2 fix cycles. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:156 | task 14 (containment 1.00) |
| INF-107 | Medium bullet (`:323`): MR 5.2 word for word (only the repair-prohibition clause changes; the consent tail stays). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:157 | task 14 (containment 0.93) |
| INF-108 | O8 (`core/WORKER-CONTRACT.md:325`): MR 6 word for word; prefix `- 2026-12-03 (O8):` and key phrase "no plan is pushed with any open blocker" stay | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:158 | task 16 (containment 1.00) |
| INF-109 | the limits tuple at `:4592-4601` is replaced by the three new phrases. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:158 | task 16 (containment 0.75) |
| INF-110 | Scan hazards: no "after 3 fix cycles"; no "if findings remain" without "blocking" on the line (`test_review_severity_rule.py:310-315`, `:409-416`). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:159 | UNMATCHED (best ratio 0.58, task 14) |
| INF-111 | No consumer breaks that the plan does not already list: the stale pins in `test_workflow_remediation.py` (`:20-185`, `:1091-1200`) and the O8 limits are updated in the same change. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:177 | UNMATCHED (best ratio 0.37, task 10) |
| INF-112 | All new route tests pass `first_review` and `fix_cycles` by keyword; tests that fail on today's code are marked (F). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:181 | task 4 (containment 0.60) |
| INF-113 | `test_route_rows` (F): the 22 rows of MR 1.2, ids R1 to R9. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:182 | task 3 (containment 0.91) |
| INF-114 | `test_route_issue_cases` (F): B 7 after a regeneration gives `surgical`; M 10 after a regeneration gives `medium`; B 0 M 3 gives `medium`; B 0 M 0 gives `none`; first B 0 M 10 gives `regenerate`; U with B 0 M 4 gives `none`; first B 0 H 6 M 0 gives `none`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:183 | task 3 (containment 0.73) |
| INF-115 | `test_route_rejects_inconsistent_state` (F), `test_cli_route_reads_lineage_from_the_package` (F), `test_cli_route_validates_the_package` (F), `test_cli_route_derives_the_cycle_count` (F), `test_cli_old_package_with_regenerations_3_routes_surgical` (F). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:184 | task 2 (containment 0.63) |
| INF-116 | `test_place_medium_route_writes_route_and_marker`, `test_place_surgical_route_carries_the_marker`, `test_place_refuses_a_malformed_marker_before_writing` (F); `--route surgical` output byte-equal to today's. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:185 | task 5 (containment 0.71) |
| INF-117 | `test_medium_ids_*` (F): first B 2/M 5 then scoped B 0/M 0 selects 5 ids; a rewritten anchor lands in `stale` and still gets a fix-map line; same anchor and category collapses; a regenerate link cuts the walk; a missing findings block is `unreadable`, never zero. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:186 | task 6 (containment 0.64) |
| INF-118 | `test_route_scenarios` (F): walks the five sequences of section 5; invariants: `regenerate` only at step 1 of a loop, `medium` at most once. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:187 | task 7 (containment 0.81) |
| INF-119 | Failure injection (F for the Medium cases): interruption after `reserve`, after `archive`, after `place`; a repeated `place` on a filled leaf; legacy contracts without the keys; a malformed key; an all-ids-rejected pass runs `release` with no placement and no final review. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:188 | task 7 (containment 0.77) |
| INF-120 | `test_remediation_ref_rows_match_route`, `test_remediation_ref_final_review_retry_then_partial`, `test_workflow_wording_states_the_medium_pass` (F), `test_remediate_script_plugin_twin_is_byte_equal` (guard), `test_agent_names_both_passes_and_rejects_a_mixed_brief` (F), the O8 row update. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:189 | UNMATCHED (best ratio 0.59, task 12) |
| INF-121 | Updated, not deleted: every existing `route` caller and CLI test (`test_workflow_remediation.py:20-185`), the prose pins (`:1091-1134`, clamp pin `:1102-1106`, stop pin `:1152` still counting 2), the chain test (`:1172-1200`); `test_the_regeneration_cap_is_three` (`:116-117`) is deleted. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:190 | task 12 (containment 0.73) |
| INF-122 | Must pass unedited: `test_implement_severity_static.py`, `test_review_severity_rule.py`, `test_review_severity_mapping.py`, `tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:191 | task 14 (containment 0.93) |
| INF-123 | Edit only under `src/`, `tests/`, `docs/` and the plugin twins; never stage `.claude/` or `.dev/issues/`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:195 | task 18 (containment 0.64) |
| INF-124 | Files marked "no" are outside the issue's allowed list (`.dev/issues/1319/issue-body.md:51`) and need the owner's clearance (section 11, OQ-4). | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:195 | UNMATCHED (best ratio 0.35, task 17) |
| INF-125 | Order: tests first (red), then `remediate.py`, REF/SKILL/return-contract/command, the reviser, O8, S2 and the Medium bullet with the 11 copies, docs, plugin twins. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:207 | UNMATCHED (best ratio 0.57, task 18) |
| INF-126 | No Makefile target writes `plugins/` (grep of the Makefile), so twins are refreshed by byte copy and checked with `cmp`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:207 | task 18 (containment 0.73) |
| INF-127 | Verification: `uv run pytest tests/skills/test_workflow_remediation.py tests/agents/test_workflow_reviser_readonly.py tests/skills/test_worker_contract.py tests/skills/test_review_severity_rule.py tests/skills/test_review_severity_mapping.py tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py tests/commands/test_workflow_command.py -q` | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:207 | task 18 (containment 0.88) |
| INF-128 | then `uv run pytest tests/skills tests/agents -q`, `make lint`, `make sync-dev`, `make verify-sync`, and an empty `git diff --stat origin/integration -- tests/skills/test_implement_severity_static.py tests/skills/test_plan_gate.py`. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:207 | task 18 (containment 0.96) |
| INF-129 | Risks that the plan must carry: `medium-ids` parses review reports (highest risk; rollback is to drop the subcommand and skip the pass visibly); the chain count and package checks can refuse a legacy package that routes today (visible and fixable, nothing written); a well-formed wrong path passes the package check; an interrupted final review leaves a placed, unreviewed package that `gate` passes. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:211 | UNMATCHED (best ratio 0.33, task 2) |
| INF-130 | B == 0 with H >= 6 at a first review: no new trigger (row 4 gives `none`), because today's HIGH trigger needs a blocker (`refs/remediation.md:19-21`) and the owner added only M >= 10 for zero blockers. Named in the pull request. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:213 | UNMATCHED (best ratio 0.50, task 8) |
| INF-131 | The Medium pass once per package history (this design) or once per run. Named in the pull request. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:214 | task 17 (containment 0.70) |
| INF-132 | What `--revise` of an already repaired package may do: it never regenerates, starts a new loop at 0 when finished, and gets no second Medium pass. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:215 | task 8 (containment 0.60) |
| INF-133 | Scope clearance in chat before `/sc:implement`: every file marked "no" in section 10, the new `medium-ids` subcommand, and the updated wording pins. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:216 | UNMATCHED (best ratio 0.50, task 12) |
| INF-134 | Follow-up issue, filed from `~/.claude/ISSUE-BACKLOG.md`, draft title "A placed repair package that was never re-reviewed passes the plan gate". | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:217 | UNMATCHED (best ratio 0.53, task 6) |
| INF-135 | Issue 905 (opt-in Medium repair) overlaps; the coordinator closes or narrows it after this merges. | .dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md:218 | UNMATCHED (best ratio 0.30, task 9) |

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 63` = 0.05

## Recommendations

### Recommendation R-001: Resolve F1 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** add the route line only for `--route medium`, or drop the byte-identical claim; capture a golden baseline of today's `place` output before Task 5 edits it.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F1 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F1)
- **Priority:** P0

### Recommendation R-002: Resolve F2 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** add `Depends on: Task 14` to Task 12, or move that test into Task 14.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F2 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F2)
- **Priority:** P0

### Recommendation R-003: Resolve F3 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** refresh the twin inside Task 13, or move the existing-tests check to Task 18.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F3 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F3)
- **Priority:** P0

### Recommendation R-004: Resolve F4 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** accept the `findings-v1` and `findings-v2` fences; key dedupe and `stale` on the first citation (`quote`, else `path:line_start`) when `anchor` is absent; treat a recognised empty block as zero; define the block-less (Tier 1) report, for example by falling back to reflect's `finding_counts.medium` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:851`); add a real v2 first-review fixture and a clean-plan v2 fixture that routes `none` to P:108's acceptance; and say in Task 8 section 2a which report is passed to `--review` at a first review.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F4 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F4)
- **Priority:** P0

### Recommendation R-005: Resolve F5 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** add a risks section to the plan that states the four risks of S:211 (the parser and its rollback, the legacy refusals, the well-formed wrong path, the unreviewed-package gate gap).
- **Verifier:** re-read the changed plan lines and re-run the plan review: F5 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F5)
- **Priority:** P0

### Recommendation R-006: Resolve F6 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** a package artifact (for example `artifacts/pr-notes.md`) written by Task 17 holding the wording dispositions, OQ-1, OQ-2 and the OQ-5 follow-up draft, which the PR step copies.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F6 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F6)
- **Priority:** P0

### Recommendation R-007: Resolve F7 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** name `tests/agents/test_agent_frontmatter_policy.py` in Tasks 13 and 15, add the four pin updates, and add the issue 769 owner's yes to the Constraints line next to the OQ-4 scope clearance.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F7 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F7)
- **Priority:** P0

### Recommendation R-008: Resolve F8 (P0)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** `medium-ids` prints a `sources` map from k to path, and the Medium brief and the reviser's Triggers name every report that holds a listed id.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F8 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F8)
- **Priority:** P0

### Recommendation R-009: Resolve F9 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** schedule Task 7's red run against the base commit before Tasks 3 to 6.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F9 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F9)
- **Priority:** P1

### Recommendation R-010: Resolve F10 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** extra bullets in Task 18's acceptance, not a new task (`refs/quality-gates.md:22`).
- **Verifier:** re-read the changed plan lines and re-run the plan review: F10 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F10)
- **Priority:** P1

### Recommendation R-011: Resolve F11 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** add the all-ids-rejected case to Task 7's failure-injection list.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F11 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F11)
- **Priority:** P1

### Recommendation R-012: Resolve F12 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** rewrite REF:83 and :88, and update the pin at `tests/skills/test_workflow_remediation.py:1166-1168` in Task 12.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F12 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F12)
- **Priority:** P1

### Recommendation R-013: Resolve F13 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** state in Task 4 how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F13 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F13)
- **Priority:** P1

### Recommendation R-014: Resolve F14 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** say in Task 6 what a re-review with no stated Medium count means, so that it is not read as a gap.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F14 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F14)
- **Priority:** P1

### Recommendation R-015: Resolve F15 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** state whether the stop package's own `prior-findings.md` is read, and that a package which never had one does not add to `unreadable`.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F15 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F15)
- **Priority:** P1

### Recommendation R-016: Resolve F16 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** make section 2's "mark exactly once" agree with section 2a, where the mark follows the final review.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F16 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F16)
- **Priority:** P1

### Recommendation R-017: Resolve F17 (P1)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** add lines 100 and 44 of `src/superclaude/commands/workflow.md` to Task 11's rewrites.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F17 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F17)
- **Priority:** P1

### Recommendation R-018: Resolve F18 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** limit Task 3's range to the route tests and leave lines 132-185 to Task 4.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F18 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F18)
- **Priority:** P2

### Recommendation R-019: Resolve F19 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** scope the check to the routing text, as its own wording already says.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F19 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F19)
- **Priority:** P2

### Recommendation R-020: Resolve F20 (P2)

- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- **Change:** give the contract-free command with `--fix-cycles 0`.
- **Verifier:** re-read the changed plan lines and re-run the plan review: F20 is not raised again.
- **Linked deviation(s):** none (UC-1 gap F20)
- **Priority:** P2

## Findings block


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
