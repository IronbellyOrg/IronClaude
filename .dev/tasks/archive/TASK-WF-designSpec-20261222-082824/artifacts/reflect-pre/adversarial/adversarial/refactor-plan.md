# Refactoring Plan: Merge into Base (Variant V1)

## Overview
- Base: Variant V1 (`variant-1-original.md`, reviewer 1, persona analyzer, verdict FAIL)
- Incorporating strengths from: Variant V2 (`variant-2-original.md`, reviewer 2, persona qa, verdict PASS), plus the round 2.5 invariant probe (`invariant-probe.md`) and the merged findings of the debate (`debate-transcript.md`, section "Merged findings (from the debate)")
- Planned changes: 13
- Risk level: Medium (overall). One Blocking (Decision) item is restated and one is new; the rest are additive Medium items and Notes.

What the merged artifact is: ONE merged review verdict of the plan `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md` (called "plan" below) against its spec snapshot `.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md` (called "source" below). Verdict: FAIL until the two Blocking (Decision) items are corrected. Every finding is graded by the review severity rule, one of: Blocking (Decision), Blocking (Missing), Blocking (Safety), Medium, Note. Every finding carries four parts, in this order: the grade; file:line evidence in the plan and in the spec (or in the repo file the spec governs); the consequence of correcting it (what changes in the plan, its checks or its counts); the suggested correction. The merged artifact keeps V1's layout: a verdict line, `## Deviations and gaps` (findings ordered Blocking, then Medium, then Note), V1's "What I checked, with no defect found" list and its "Not verified" line, then `## Findings block` (a findings-v2 block whose rows match the prose grades). No finding is graded Blocking (Missing) or Blocking (Safety): neither the debate nor the probe settled any item at those grades.

Line facts re-read for this plan (read-only): plan line 20 holds "The coordinator stages `.dev/tasks`."; plan line 26 holds "The new test is committed red before any template edit"; plan line 61 holds the eight T-mut mutations; plan lines 205-206 hold the `git diff --name-only origin/integration...HEAD` scope gate and the measured-total line; `.dev/issues/1301/launch-prompt.md` line 21 says "Make no commit, push no branch", line 23 says the commit and push come "After the last step", and line 28 is the commit step. All other line facts come from `invariant-probe.md` (which read the live files), `base-selection.md` and the two round 2 rebuttals.

## Planned Changes

### Change 1: Verdict line softened, FAIL kept (from Variant V1, debate consensus)
- **Source**: Variant V1, card_text line 1 ("verdict: FAIL. ... so the Task 8 acceptance check cannot pass for `ISSUE-FULL.md` as written")
- **Target**: Base, verdict line (replace)
- **Rationale**: Both advocates keep FAIL and drop the absolute "cannot pass" (debate C-001, X-001; round-2-advocate-1 section 1.2; round-2-advocate-2 "Merged verdict and severity", line 102). Base-selection "Base Weaknesses to Repair" item 5.
- **Integration point**: Replace the verdict sentence with: "verdict: FAIL. The plan restates the closing-heading rule without its level-2 limit, so its written acceptance checks conflict with `ISSUE-FULL.md`, and its Task 13 scope gate compares commits only, so it cannot catch an out-of-scope working-tree edit. Both must be corrected before execution." The verdict field stays `FAIL`.
- **Risk**: Low. Wording only; the verdict value does not change.

### Change 2: Heading-level finding kept as Blocking (Decision), narrow form (from Variant V1, restated)
- **Source**: Variant V1, `## Deviations and gaps` item 1 and findings-block row F1
- **Target**: Base, item 1 (restructure in place); findings-block F1 (replace claim and citations)
- **Rationale**: Merged finding 1 of the debate; round-2-advocate-1 section 5 (Blocking, narrow, about 60-65 percent); round-2-advocate-2 line 106 (Blocking, narrowly scoped to plan readiness; one root defect, not four blockers). INV-001 confirms the bold labels. Merged finding 2 (the checker may use every classified item) is folded in here, not reported separately (round-2-advocate-2 line 107, line 115). V1's "only FULL is affected" sentence is withdrawn (debate C-007, U-002; round-2-advocate-1 section 1.1).
- **Integration point**: Item 1 keeps its four parts:
  - Grade: Blocking (Decision), narrow form: the plan's written acceptance text is false for the FULL template; it is not a claim that no correct implementation can pass.
  - Evidence: spec `source.md:48` ("the non-wrapper level-2 headings after Priority equal the template's closing set"). Plan line 21 (Constraints: "after `## Priority` only the template's closing headings follow"), line 34 (Task 1 message `headings after Priority are {found}, expected {row.closing}`; it does not say which classified items form the closing set), line 123 (Task 7 acceptance) and line 136 (Task 8 acceptance: "`Pick-up note` is the only non-wrapper heading after `## Priority`"). Repo: `src/superclaude/core/ISSUE-FULL.md` lines 265-301 (`## Pick-up note` at 265, then `###` at 267, 271, 278, 293, 297, 301) and the full-line bold label at `ISSUE-FULL.md:284`; the full-line bold label at `src/superclaude/core/ISSUE-STANDARD.md:66`. The reader's `_classify` returns kind and level (`issue_criteria.py:173-181`) and `_BOLD_LINE` (`issue_criteria.py:76`) matches both bold labels, so a checker that counts every classified item would count them. The STANDARD case is a conditional risk, not an observed failure.
  - Consequence of correcting: the required behaviour of `layout_problems` (Task 1) and the wording of the Task 7 and Task 8 acceptance checks change; the test counts do not change by this item alone (see Change 4 for the mutation it touches).
  - Correction: at plan lines 21, 34, 123 and 136 say "non-wrapper level-2 (`##`) headings only; `###` headings and full-line bold labels are not counted", and keep bold labels in the criteria-source detection (rule L2).
- Findings-block F1: severity `MAJOR`, `blocking: true`, category `unpassable-check` kept; add citations for plan lines 34 and 123, `ISSUE-FULL.md:284` and `ISSUE-STANDARD.md:66`, each with its quote.
- **Risk**: Medium. The grade rests on the narrow reading; if the gate requires "no correct implementation can pass", the debate settled it as Medium that must still be fixed before execution (round-2-advocate-2 line 115). The merged text records that condition in one sentence.

### Change 3: "Committed red" finding regraded to Note, citation and label fixed (from Variant V1, corrected)
- **Source**: Variant V1, item 2 ("Medium: the plan asks for a commit ... the next bullet says the coordinator stages") and findings-block F2 (`"severity":"MAJOR"`)
- **Target**: Base, item 2 (replace; moves to the Note group, after the Medium items); findings-block F2 (replace severity)
- **Rationale**: Merged findings 3 and 8 of the debate; round-2-advocate-1 section 1.3 and section 5 (Note, not MAJOR); round-2-advocate-2 lines 108 and 113. Base-selection "Base Weaknesses to Repair" items 1 and 2 (CORR-1, CORR-3, CORR-4, S-004). INV-011 adds that the launch rule forbids any commit until after the last step.
- **Integration point**:
  - Grade: Note (prose heading and block row agree).
  - Evidence: plan line 26 ("The new test is committed red before any template edit"); spec `source.md:97` ("Write the new test first; run it alone"); `.dev/issues/1301/launch-prompt.md` line 21 ("Make no commit, push no branch"), line 23 (commit and push only "After the last step") and line 28 (the commit step). Replace "the next bullet says the coordinator stages" with "plan line 20 says the coordinator stages `.dev/tasks`". Drop any wording that calls a local commit incompatible with "push nothing" (round-2-advocate-2 line 108).
  - Consequence of correcting: no acceptance check and no count changes; the red run is still recorded in `./artifacts/t3-red-run.txt`.
  - Correction: change plan line 26 to "written and run red before any template edit".
- Findings-block F2: severity from `MAJOR` to `MINOR`, `blocking: false`; add citations for `launch-prompt.md` lines 21 and 23.
- **Risk**: Low. A downgrade plus a citation fix.

### Change 4: Add the mutation-level gap as Medium (from invariant probe INV-002)
- **Source**: `invariant-probe.md`, row INV-002
- **Target**: Base, `## Deviations and gaps`, first Medium item, placed after the two Blocking items (item 1 and Change 7's item) (insert); findings block, new row (append)
- **Rationale**: INV-002 (UNADDRESSED, MEDIUM): the consensus repair set of plan lines 21, 34, 123, 136 is incomplete. Neither card nor the debate raised it.
- **Integration point**:
  - Grade: Medium.
  - Evidence: plan line 61 (T-mut "add an extra heading after Priority (the closing-set message)") names no heading level; spec `source.md:48` (level-2 limit).
  - Consequence of correcting: without it, after Change 2's repair a `###` mutation no longer fires the closing-set message, the red run shows 6 failures instead of 5, and the stop rule at plan line 67 halts Task 3 with no pointer to the cause. With it, the 28-item and 5-failure predictions hold.
  - Correction: at plan line 61 write "an extra `##` heading after Priority".
- **Risk**: Low. Additive; coupled to Change 2 and stated as its companion.

### Change 5: Add the missing phrase-line mutation as Medium (from invariant probe INV-005)
- **Source**: `invariant-probe.md`, row INV-005
- **Target**: Base, new Medium item after Change 4's item (insert); findings block, new row (append)
- **Rationale**: INV-005 (UNADDRESSED, MEDIUM). Plan line 40 (Task 1 acceptance) requires each of the 7 checker messages to be produced by a body that breaks only that rule; the 8 mutations at plan line 61 cover criteria sources (2), order, closing set, bold line, criteria count (2) and Priority count, and none breaks the phrase line.
- **Integration point**:
  - Grade: Medium.
  - Evidence: plan line 40 against plan line 61; spec counts at `source.md:66` and `:97`; plan lines 66-67 (28 items, exactly 5 failures, 23 passed).
  - Consequence of correcting: adding the mutation makes 29 items; the 28 and 23 predictions at plan lines 66-67 (and the matching spec counts) must change to 29 and 24, or the stop rule halts Task 3.
  - Correction: add a ninth T-mut item that removes or breaks the Priority value line, and update the counts to 29 items and 24 passed in the plan; or, if the counts must stay, state in Task 1 acceptance that the phrase message is proven by an in-memory check outside the 28 items.
- **Risk**: Medium. It changes predicted counts that the plan turns into a stop rule; the correction must change every count site together.

### Change 6: Add the unmeasured diff size as Medium (from invariant probe INV-010)
- **Source**: `invariant-probe.md`, row INV-010
- **Target**: Base, new Medium item after Change 5's item (insert); findings block, new row (append)
- **Rationale**: INV-010 (UNADDRESSED, MEDIUM).
- **Integration point**:
  - Grade: Medium.
  - Evidence: plan line 198 and line 206 ("The measured total of changed lines is recorded; if it exceeds 300 ...") give no method; plan line 69 (Task 3 adds the untracked test file's line count to `git diff --shortstat origin/integration`); `launch-prompt.md:21` (nothing committed or staged before the last step), so `git diff` omits the new untracked test file.
  - Consequence of correcting: the recorded total can rise by the new test file's size and may cross the 300-line limit, which triggers the two-pull-request note at plan line 206.
  - Correction: at plan line 206 state the method: `git diff --shortstat origin/integration` plus the line count of every untracked file in scope (the same method as plan line 69).
- **Risk**: Low. Additive; affects only the recorded number.

### Change 7: Add the vacuous scope gate as Blocking (Decision) (from invariant probe INV-009)
- **Source**: `invariant-probe.md`, row INV-009
- **Target**: Base, `## Deviations and gaps`, new Blocking item 2, directly after item 1 (insert; it precedes the Medium items of Changes 4-6); findings block, new row F3 (append)
- **Rationale**: INV-009 (UNADDRESSED, HIGH), the only HIGH item neither card nor the debate found. The gate passes whatever the working tree holds, so the plan's only guard of the byte-identical rule cannot fail.
- **Integration point**:
  - Grade: Blocking (Decision).
  - Evidence: plan line 205 (Task 13: "`git diff --name-only origin/integration...HEAD` lists only the ten scope files ..."); `HEAD` and `origin/integration` both resolve to `d865ad2fc` (no branch commit); `launch-prompt.md` line 21 ("Make no commit, push no branch") and line 23 (commit only "After the last step"). A three-dot diff compares commits only, so at Task 13 it is empty. Spec: the out-of-scope list kept byte-identical (`source.md:28`; plan line 22): the four create templates, `refs/create.md`, `SKILL.md`, `core/CLAUDE.md` and `tests/skills/test_issue_protocol.py` have no working-tree check; only `issue_criteria.py` gets one (plan line 82).
  - Consequence of correcting: the Task 13 gate becomes able to fail; an out-of-scope edit or a stray file now stops the run before the commit step.
  - Correction: at plan line 205 replace the command with `git diff --name-only origin/integration` (working tree against the base) plus `git status --short` (for untracked files), with the same expected list.
- Findings-block F3: severity `MAJOR`, `blocking: true`, category `vacuous-check` (not `unpassable-check`: this check cannot fail, rather than cannot pass); citations for plan line 205, `launch-prompt.md` lines 21 and 23, and `source.md:28`, each with its quote.
- **Risk**: Medium. New Blocking item not debated by the advocates; its evidence is a read-only git fact and the launch rule, both re-read.

### Change 8: Add V2's four coverage-evidence omissions as one Note (from Variant V2)
- **Source**: Variant V2, `## Deviations and gaps` F1 and its four bullets
- **Target**: Base, Note group (append); findings block, new row (append, severity `MINOR`)
- **Rationale**: Merged finding 4 of the debate (round-2-advocate-2 line 109; round-2-advocate-1 section 5); base-selection "Strengths to Incorporate" items 1-4 (C-004, U-007, U-009). X-004: the four-item assertion is true locally.
- **Integration point**:
  - Grade: Note.
  - Evidence: the coverage record `artifacts/reflect-pre/artifacts/coverage-matrix.json` has no row for spec `source.md:28` (out-of-scope list kept byte-identical; plan line 22), `source.md:52` (classify heading and criteria lines with the reader; plan line 34), `source.md:66` (each broken example starts from a body first checked as valid; plan line 61) and `source.md:93` (whole-line heading check against the 20,000-character limit; plan line 159).
  - Consequence of correcting: only the coverage record changes; no plan task, check or count changes.
  - Correction: add the four rows to the coverage record.
- **Risk**: Low. Additive Note.

### Change 9: Add delivery outside the plan as a Note (from invariant probe INV-019)
- **Source**: `invariant-probe.md`, row INV-019
- **Target**: Base, Note group (append); findings block, new row (append, `MINOR`)
- **Rationale**: INV-019 shows REQ-1301001 reaches people who file issues only through steps the plan does not own. Graded Note here (not the probe's MEDIUM) because the plan is not asked to own those steps and no plan check changes.
- **Integration point**:
  - Grade: Note.
  - Evidence: the installed copies `~/.claude/ISSUE-HANDOFF.md:21`, `~/.claude/ISSUE-BACKLOG.md:21`, `~/.claude/ISSUE-STANDARD.md:51`, `~/.claude/ISSUE-FULL.md:222` still read `## Done when`; plan line 198 only writes a note; steps outside the plan: commit and push (`launch-prompt.md` lines 23-28), pull request review and CI, merge into `integration`, release to `master`, and each user running `superclaude update`.
  - Consequence of correcting: none to the plan's tasks; the pull request notes gain one sentence.
  - Correction: in the Task 13 notes (plan line 198) state that the change reaches filed issues only after release and `superclaude update`.
- **Risk**: Low. Additive Note.

### Change 10: Nested-reader row gets its opening heading (from Variant V1 note 3, with INV-018)
- **Source**: Variant V1, item 3 (Note on `full_style_nested_criteria`)
- **Target**: Base, item 3 (replace; stays in the Note group)
- **Rationale**: Merged finding 6 of the debate (round-2-advocate-1 section 5; round-2-advocate-2 line 111); base-selection "Base Weaknesses to Repair" item 4 (RISK-2 reconciliation); INV-018 shows the reader returns zero items without an opening heading.
- **Integration point**:
  - Grade: Note.
  - Evidence: plan line 75 (Task 4 row `full_style_nested_criteria` names no opening criteria heading); `_starts_section` needs a name starting "acceptance" or in `_SECTION_EQUALS` (`issue_criteria.py:165-166`); reader rules at `issue_criteria.py:184-213`.
  - Consequence of correcting: the expected items of that one reader row become defined; no count changes.
  - Correction: name the opening criteria heading in that row at plan line 75, for example `## Acceptance Criteria`.
- **Risk**: Low.

### Change 11: Low probe items as Notes (from invariant probe INV-003, INV-006, INV-012, INV-013)
- **Source**: `invariant-probe.md`, rows INV-003, INV-006, INV-012, INV-013 (all UNADDRESSED, LOW)
- **Target**: Base, Note group, one Note per INV id (append); findings block, one `MINOR` row each
- **Rationale**: Each is a real gap whose failure is loud (caught by the red run or a later check), so none rises above Note.
- **Integration point**:
  - INV-003. Evidence: plan lines 21 and 34 give `WRAPPER_TOKENS` as `[HUMAN]`, `[/AGENT]` and closing names as `Fix approach`; `_normalise_heading` casefolds (`issue_criteria.py:162`); plan line 34 casefolds only `extra_criteria`. Consequence: none to counts. Correction: say at plan line 34 that tokens and closing names are compared casefolded.
  - INV-006. Evidence: plan lines 40-41 (Task 1 acceptance) against the fixed 28-item total (plan lines 66-67). Consequence: Task 1 acceptance is unproven until Task 3. Correction: say in Task 1 that its acceptance is checked in memory, adding no pytest items.
  - INV-012. Evidence: plan line 144 (Task 9 "Depends on: Task 8") against plan line 152 (needs all 28 passed, which needs Tasks 5, 6, 7); plan line 157 (Task 10 depends on Task 9) against plan line 164. Consequence: safe only under strict number order. Correction: list Tasks 5-8 as dependencies of Tasks 9 and 10.
  - INV-013. Evidence: plan line 48 (T-base core-wrapper body) need not hold a `###` heading or full-line bold label under its closing heading. Consequence: the level filter of Change 2 is first proven only by the FULL T-real case after Task 8. Correction: put one `###` heading and one full-line bold label under the closing heading of the T-base core body.
- **Risk**: Low. Additive Notes.

### Change 12: Tiers prose level wording as a Note (debate merged finding 7, INV-024)
- **Source**: `debate-transcript.md`, merged finding 7; `invariant-probe.md`, row INV-024
- **Target**: Base, Note group (append)
- **Rationale**: Round-2-advocate-2 line 112; round-2-advocate-1 section 5 (Note, prose, not a gate).
- **Integration point**: Grade: Note. Evidence: `source.md:89` and plan line 146 say "only the route's closing headings follow" with no level. Consequence: prose only, no check changes. Correction: add "level-2" when Change 2's wording is applied.
- **Risk**: Low.

### Change 13: Sparse coverage record as a Note (debate merged finding 5)
- **Source**: `debate-transcript.md`, merged finding 5
- **Target**: Base, Note group (append)
- **Rationale**: Neither card raised it; both advocates agree on a Note (round-2-advocate-2 lines 40 and 110; round-2-advocate-1 section 5). The causal claim is excluded (see Changes NOT Being Made).
- **Integration point**: Grade: Note. Evidence: the coverage record is `parsed-sparse` with 20 unmapped inferred rows, and INF-014 marks the closing-set rule as matched by containment (0.7273) although the plan lost "level-2". Consequence: limits how far the record can be trusted as proof of coverage; no plan task changes. Correction: treat containment matches as unverified when the record is sparse.
- **Risk**: Low.

Kept from the base unchanged: V1's "What I checked, with no defect found" list (base-selection "Strengths to Preserve" item 4), its "Not verified" line, extended with "no checker, test or `/sc:implement` run; the owner-decision state and the live GitHub issue body were not checked" (debate merged findings, last paragraph; probe summary "Not run"), and verbatim `quote` fields on every findings-block citation (S-005, S-007).

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-001, C-001 | V2's verdict PASS ("I found no blocking plan defect") | Withdrawn by V2's own advocate in round 2 ("Merged verdict: FAIL until the closing-heading acceptance wording is repaired", round-2-advocate-2 line 102); refuted by plan line 136 against `ISSUE-FULL.md` 265-301 and `source.md:48`. |
| X-004 | V2's blanket claim that the plan "already includes the missing obligations" | Dropped by both advocates (debate merged findings, "Dropped by both advocates"); it holds only for the four listed coverage items, which Change 8 keeps as a Note, and it is false for the level-2 limit (Change 2) and for the scope gate (Change 7). |
| C-001 | V1's absolute headline "cannot pass ... as written" and an unconditional Blocking grade for the heading finding | Both advocates settled the narrow form only (round-2-advocate-1 section 1.2; round-2-advocate-2 lines 106 and 115). Change 1 softens the headline; Change 2 records the Medium fallback condition. No grade above the narrow Blocking (Decision). |
| C-003, S-004 | "Committed red" at Medium (V1 prose) or MAJOR (V1 block) | Settled as Note by both advocates (round-2-advocate-1 section 1.3; round-2-advocate-2 line 108). Change 3 grades it Note in both places. |
| U-002, C-007 | V1's "only FULL is affected" and any report of an observed STANDARD failure | V1's advocate withdrew "FULL only" (round-2-advocate-1 section 1.1); V2's advocate holds that the STANDARD bold label is a conditional risk only (round-2-advocate-2 line 107). Change 2 names STANDARD as a conditional risk. |
| A-009, A-010 | Claim that the missing coverage row for `source.md:52` caused the lost "level-2" | Disputed and not established: the matrix row already quoted "level-2" (round-2-advocate-2 line 110; debate convergence, residual disagreement 1). Change 13 keeps only the evidence-reliability Note. |
| Merged finding 2 | The checker-selection risk (plan line 34) as a separate Medium finding | Subsumed by the same root defect (round-2-advocate-2 lines 107 and 115); folded into Change 2. |
| INV-019 | The probe's MEDIUM grade for delivery outside the plan | Graded Note (Change 9): the steps are outside the plan by design and no plan check changes; raising it would grade the plan for work it is not asked to own. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Verdict wording overstates or understates; verdict value unchanged | Revert to base verdict line |
| 2 | Medium | Wrong grade if the gate reads Blocking strictly; plan repair wording incomplete | Revert to base item 1 and F1; keep the Medium fallback sentence |
| 3 | Low | Citation or grade slip remains | Revert to base item 2 and F2 |
| 4 | Low | Plan line 61 left without a level; red run shows 6 failures | Remove inserted Medium item |
| 5 | Medium | Count sites (plan 66-67, source 66, 97) left inconsistent, stop rule trips | Remove inserted Medium item |
| 6 | Low | Recorded diff total reads low | Remove inserted Medium item |
| 7 | Medium | A new Blocking item enters the verdict without advocate debate | Remove inserted Blocking item and F3; verdict still FAIL on Change 2 |
| 8 | Low | Additive, no conflicts | Remove appended Note |
| 9 | Low | Additive, no conflicts | Remove appended Note |
| 10 | Low | Row still lacks its heading | Revert to base note 3 |
| 11 | Low | Additive, no conflicts | Remove appended Notes |
| 12 | Low | Additive, no conflicts | Remove appended Note |
| 13 | Low | Additive, no conflicts | Remove appended Note |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T00:00:00Z (date from session context; time not recorded)

