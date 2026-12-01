# Reflect report (UC-1, pre-execution): issue 916 part 2 plan (move the 12 sonnet agents to tier 1b)

Plan: .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/TASK-WF-tiersScope-20261201-064958.md
Spec: .dev/tasks/to-do/TASK-WF-tiersScope-20261201-064958/source.md
Tier reached: 2 (3 reviewers: sonnet, haiku, opus; blind-calibrated; adversarial merge). coverage_degraded: parsed-sparse (0 parsed ids, 19 inferred rows: 17 at the first pass, 2 added at the merge; 18 in scope, union coverage 0.944).
Status: partial (one Blocking finding survives; the evidence validator dropped 1 citation; the merge's invariant gate is blocked by probe note INV-014).
Merged card: adversarial/merged-card.md. Citations re-read by the evidence validator: 77 checked, 76 hold, 1 dropped.

## Findings that survive (graded by consequence)

- M1 Blocking (Decision): Task 8's acceptance grep (plan line 107) cannot match docs/reference/model-aliases.md:50 ("waiting for issue #932"); with that sentence unrewritten the check still passes. Fix: pattern `wait(s|ing)? for \[?issue #?932`. Probe note INV-014 (HIGH, found by no card): even the corrected pattern passes a half-rewritten line 3 or 194, or deletion of all four sentences, and nothing checks that the page says the 12 agents name `claude-gw-tier1b` or cites pull request 983 (plan:104 requires both).
- M2 Medium: plan:21 narrows the spec's edit scope (source.md:25 allows `src/superclaude/`). Stale after Tasks 2 to 5: src/superclaude/skills/sc-issue-protocol/refs/tiers.md:68, and eight "Sonnet" lines in the cleanup-audit docs (SKILL.md:68, 95, 114; templates/final-report.md:77-79; commands/cleanup-audit.md:46, 56). The guard test (test:323-330) checks only "Haiku". Validator correction: the test file is on plan:21's list; what blocks fixing the guard is Task 3's "only test line changed" criterion (plan:52).
- M3 Medium: docs:39 ("guards remain unchanged") becomes false after Task 3 and Task 8 does not point at it.
- M4 Medium: Task 7's parity test drops the spec's "(README excluded)" (source.md:16).
- M5 Medium: the parity test has no guard against finding zero files.
- M6 Medium: the spec's "behaviour does not change" (source.md:7) holds only where the owner's role includes tier 1b inside a tier workspace; Task 8 says nothing about it. Outcome for the 12 outside that case is UNVERIFIED.
- M7 Medium (raised in the debate, no card): Task 1 does not name reflect section 11.3 (SKILL.md:1219-1233), which computes a model class for `confidence-calibrator`.
- M8 Note: Task 1 leaves no record of the spec's re-check of refs/retry.md lines 187 and 189 (they concern `implement-retry-adviser`, already `inherit`).
- M9 Note: developer guide line 414 is stale and outside both edit lists.
- M10 Note: Task 1 can adapt the part-1 sweep script's regex instead of writing a new one (the script itself lists other agents and cannot be rerun).

## Dropped by the evidence validator

- Probe note INV-004's statement that plan:32 "checks only the section 7.1 citation": plan line 32 also requires the "may be incomplete" and `CLAUDE_CODE_SUBAGENT_MODEL` statements. The note's conclusion (no Task 1 criterion checks a section 11.3 read) still holds.

## Rejected in the debate

Reviewer 1 F4 (Task 7 "line 186"), F5 (spec's stale line 150 not flagged) and F6 (Task 6 `tools:` warning) were rejected as untrue. Reviewer 2's two Blocking grades were withdrawn by its own advocate (now M4 Medium and M8 Note). Not audited by any card: spec item 5 (Task 9, blocker.md).

## Open probe notes (not findings)

INV-014 HIGH. MEDIUM: INV-004, INV-005, INV-009, INV-010, INV-011 (a fix for M2 must avoid picker-id text in the cleanup-audit files and must widen Task 10's staging list). 8 LOW. Full table: adversarial/adversarial/invariant-probe.md.

## Recommendation

Repair M1 only (Wave 4R, surgical route): fix the Task 8 grep and add positive checks that the page names `claude-gw-tier1b` for the 12 agents and cites pull request 983 (this also covers INV-014). Medium and Note findings are follow-up candidates: when implementing, carry out the spec-required README skip and the zero-files guard in the new test (spec text and an existing sibling test back both) and report M2, M3, M6 and M9 in the pull request.
