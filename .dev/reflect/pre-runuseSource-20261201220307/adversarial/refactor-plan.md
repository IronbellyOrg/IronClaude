# Refactoring Plan

## Overview
- Base: variant-1-original.md (reviewer 1, analyzer, opus class). Incorporated: variant-2-original.md (reviewer 2, qa, haiku class), plus fault-finder entries from invariant-probe.md.
- Output: `merged-output.md` = one merged review verdict with graded findings, provenance tags, and the refined T1-card claim verdicts.
- Grade rule used for every row: Blocking only by Decision, Missing or Safety (name the affected action); Medium = real defect nothing named rests on; Note = wording, labels, format.
- Judge resolutions where advocates differed (listed in "Judge decisions").
- Approval: auto-approved (non-interactive).

## Planned Changes

### R-1. Merge variant 1 F4 into variant 2 F1 as one Blocking finding M-B1
- Source: variant 2 F1 (guard commands untested), variant 1 F4 (live ids "must not appear" tested by presence only), invariant-probe INV-003, INV-004, INV-005.
- Target: findings table, first row, grade `Blocking (Missing: ...)`.
- Rationale: both advocates, after Round 2, graded both findings Blocking (Missing) and described one defect: Task 3's `_check_procedure` (plan:60) and Task 1's acceptance list (plan:40) test heading and string presence, not the two checks source.md:60 names ("the procedure contains the guard step" and the four live Run ids "as 'must not appear'"). Judge verified plan:34, :40, :60 and :82 on 2026-12-01 (plan:60 lists the seven headings, the Task 1 strings, `O1` to `O5`, the `env -i` line rule and the reset rule; neither `orca status --json` nor `orca orchestration run-list --json` appears in the checker, and the mutation list at plan:82 removes headings only).
- Repair conditions to carry: (a) require both guard commands inside the `## Guard` section; (b) require each live Run id on a line that also carries the must-not-appear wording, one line per id; (c) require the guard commands to appear in document order before the first `run-create` or `run-use` command line (INV-003); (d) add a matching Task 5 mutation for each (INV-004).
- Risk: Low (additive to Tasks 3 and 5).

### R-2. Keep variant 1 F1 as Medium (downgraded) and add INV-002
- Source: variant 1 F1; both advocates agreed after Round 2 that the check can be passed by rewording (plan:42 lets the help citation carry `env -i`; "Observation" does not contain "serve", only "observe" does). Residual defect: the rule scans prose lines such as "`orca serve` exits 3" and breaks `send` and `serve` in English sentences.
- Added from INV-002 (HIGH, resolved here): a fenced-only rule passes vacuously with zero fences, so the repair must assert at least one fenced block and at least one command line first.
- Grade: Medium. Risk: Low.

### R-3. Keep variant 1 F2 (guard before `serve`) as Medium with INV-001
- Judge decision on a split grade (advocate 1: Medium, advocate 2: Blocking (Decision)): Medium. Reason: the source states the order itself (source.md:27 starts `orca serve`, source.md:29 puts the guard "before it creates or switches anything", source.md:71 defines the forbidden mutations as create, switch, close or reset), Task 1 adopts those facts (plan:29), and the repair is one clarifying sentence naming `serve` as the exempt startup step; no named decision or number changes.
- Repair condition: state that `serve` is exempt and the guard runs immediately after startup and before the first Run create or switch.

### R-4. Keep variant 1 F3 as Medium
- Mutating-verb list at plan:60 omits `check --ack`, plain `check`, close, `terminal create`, `task-create` (source.md:19, source.md:71). Repair: derive the list from source.md:71 plus source.md:19.

### R-5. New Medium finding from INV-006 and INV-008 (result-file checker)
- `_check_result` (plan:71) needs a table-row parser for `O1` to `O5` (substring match lets prose stand in; a NOT RUN file with zero data rows passes), and it must reject a disposable runtime id equal to `LIVE_RUNTIME_ID` (declared at plan:60, unused at plan:71).

### R-6. Variant 2 F2 becomes a review-quality warning
- The 31-row coverage matrix is a Wave 1 tool output, not part of the plan. Its omissions do not change plan text, so the finding is carried as a Medium warning in the follow-up list and does not affect the plan verdict.

### R-7. Notes (no repair needed for the verdict)
- N1 variant 1 F5 (second `Verdict:` mention): withdrawn as a contradiction by both advocates; Note on wording.
- N2 variant 1 F6 (pid wording at plan:37): covered by source adoption (plan:29, source.md:31); Note.
- N3 variant 1 F7 and INV-007: "eight steps" should be seven (plan:35); Note.
- N4 variant 1 F8: `deliveryId` null at queue end is unverified (plan:35); Note, [INFERRED].
- N5 variant 1 F9: sentence-splitting risk in the reset-rule mutation (plan:60, :82); Note, [INFERRED].
- N6 variant 1 F10: index placement label; Note.
- N7 C-04 refinement: stale literal runtime id; Note.
- N8 plan-level gap: source.md:67 exclusions (commit, push, merge, upstream) are not restated in plan Constraints (plan:23); judge decision Note (advocate 1: Medium, advocate 2: Note): plan:14 names the source, no plan step directs a publish action, and no named decision changes.
- N9 variant 2 observation: Task 6 (plan:93-102) runs tests from Tasks 3 to 5 without listing them as dependencies; sequential order makes it work; Note.

## Changes NOT Being Made
- Variant 1 F1 Blocking grade: rejected (advocate 1 conceded; the line rule is passable by rewording).
- Variant 1 claim that "Observation" contains "serve": rejected (false; "observe" does).
- Variant 1 F5 as a Medium contradiction and F6 as a Medium risk: rejected (Notes).
- Variant 2's argument that F2 is a plan finding: rejected (review-quality warning).
- Advocate 2's Blocking (Decision) for variant 1 F2: rejected (Medium, see R-3).
- Advocate 1's Medium for the exclusions gap: rejected (Note).

## Risk Summary
All planned changes edit text of the merged verdict only; no plan file is edited by this review.

## Review Status
auto-approved
