# Refactoring Plan (Step 4): merged re-review card

## Overview
- Base: Variant 2 (`variant-2-original.md`, reviewer 2, qa lens, opus class, model claude-gw-tier1a). Incorporated: V1 (task-by-task walk), the debate (grades), the invariant probe (`invariant-probe.md`).
- Approval: auto-approved. Risk: Low (wording and grading changes on a review card; no finding is added without evidence in a file the executor can read).
- Paths: the executor reads and cites by these keys; the card's own path key line stays: `PLAN` = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md; `ORCA` = /home/coder/workspaces/worktrees/IronClaude/issue-790/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py; `SPEC` = /home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md.

## Planned changes

| # | Change | Source | Target in base | Rationale | Risk |
|---|---|---|---|---|---|
| 1 | Replace the first lines of the base: verdict line becomes "Verdict: PASS. No Blocking finding stands." plus a counts line `finding_counts: {blocking: 0, medium: 4, note: 8}` and a one-line list of what stands (4 Medium, 8 Note) | Debate C-012, X-001 (both advocates, V2 wins) | top of card | Merged counts differ from the base: M4 is regraded, M5 and three probe notes are added | Low |
| 2 | Keep M1, rewrite it: the T10 gap is "never assigned to a task" and add the probe's evidence: round 2 with no prior, round 1 with a prior and a repeated prior pass `issue_number` (ORCA:1973-1976), reach `render_prompt` and return `{"status": "failed"}` with exit 0 (ORCA:906-913, `emit` ORCA:209-212), so a test that asserts exit 2 for them goes green at Task 6 (unknown `--round` exits 2) and red at Task 9 while PLAN:29 forbids weakening it. Fix wording as in the base (list the three cases in Task 6 with expected `status: failed`, no `--out` file; Task 8 bullet "T10's direct-call assertions pass") | Round-2 advocate 2; INV-003; INV-019(a) | Findings table row M1 | Sharper, evidence added | Low |
| 3 | Keep M2 unchanged (T13 level) | Debate C-004 | row M2 | Both advocates agree V2 is right (confidence 70-80) | Low |
| 4 | Keep M3 but narrow: the gap is between the Goal ("every existing pinned test still passes") and Task 10 (six files); one outside file (`tests/skills/test_issue_worker_agents.py`:495-503) scans every template for an old path only and breaks on nothing; a vanished baseline id passes the check. Fix: add `uv run pytest tests/skills tests/commands tests/hooks -q` to Task 10 and require each baseline id present except the one Task 7 rename | Round-2 advocate 2 concession; INV-010 | row M3 | Matches evidence | Low |
| 5 | Add new Medium M5 from the probe: Task 6 does not say which route the round tests take; SPEC:241 says prompt tests drive the `prompt` subcommand, but the flags arrive only in Task 9 (PLAN:137), so a spec-faithful CLI-driven test fails at Task 8 and contradicts PLAN:128. Task 1 (PLAN:35) names direct `render_prompt` calls and source.md C-2 says "calls `render_prompt` directly, with `main` only for flag refusals", so the intended route is inferable. Fix: in Task 6 say T1, T8, T9, T11, T12, T13, T15, T16 call `render_prompt` directly and only T10's flag cases and T14 use the command line | INV-005, INV-019(b) | new row M5 | Neither card raised it; evidence read by the probe | Low |
| 6 | Regrade M4 to a Note (renumber it as N6 in the Note rows): "names each deferred item with its issue number" cannot hold for the closeout audit (PLAN:161, :165; SPEC:325), but the plan's own text says it is a new issue pending ruling R4; fix wording as in the base | Round-2 advocate 2 (M4 drops to Note); INV-011 | move row | Both advocates agree it is a wording problem | Low |
| 7 | Keep N1 (the "below 309" range, TIP:298-299; INV-017), N2 (naming rule checked too early; C-008 is the one unresolved debate point: advocate 1 BOTH, advocate 2 V2), N3 (rename condition; INV-015), N4 (T2 spec duty), N5 (loose cross-references) as Notes | Debate C-007 to C-011 | Note rows | Agreed | Low |
| 8 | Add two Notes from the probe: INV-006 (T16's template half and T8's no-argument half pass vacuously before Task 7 unless written with a round 2 or `round_no=1` call; PLAN:101, SPEC:260) and INV-009 (Task 10's grep "every new hit" has no baseline; save the grep output in Task 1 or use `git diff`; PLAN:150) | INV-006, INV-009 | Note rows | Neither card raised them | Low |
| 9 | Add a "Residual risks" section: R-1 (named risk, not counted): the sufficiency claim "the plan is executable as written" has two falsifiers if M1 or M5 are read literally (INV-019 a and b) and a third if the baseline is red (PLAN:43); the stop rule at PLAN:29 is the backstop, and the three are cleared by Task 6 wording | INV-019 | after the checked list | Named risk, not a finding | Low |
| 10 | Add a short "What would make it better" list in place of "What would make it PASS": there is no Blocking row, so say the plan can run as written; list the Task 6, Task 8 and Task 10 wording fixes in the order M1, M5, M2, M3 as recommended; do not apply any of them through a plan edit (Medium and Note findings never start a fix pass) | Debate | final section | Matches the grading rule | Low |
| 11 | Replace the "Earlier findings" lines that disagree with the debate: keep all as in the base (all resolved); add under N1 "resolved in wording; leftover gap is M1" | base | unchanged | | Low |
| 12 | Add the V1 task-by-task static result walk as one short paragraph in "What I checked and found no defect in" | V1 U-001 | checked list | Unique contribution accepted (Medium value) | Low |
| 13 | Calibration line: `confidence: to be set by the calibration step` (calibrated values are 0.80 for card 1 and 0.86 for card 2; the merged card takes the mean in the reflect contract); carry neither self-reported value | process | confidence line | Calibrated, not self-reported | Low |
| 14 | Grading scheme paragraph: one scale (Blocking, Medium, Note), no other severity word; M-numbers are the card's own ids; the probe ids appear only inside the evidence column | process | after the verdict | Consistency | Low |
| 15 | Evidence section listing: base card, other card, debate files, invariant probe, diff analysis, refactor plan (absolute paths) | process | end | Provenance | Low |

## Changes NOT being made
- V1's "No new or still-open findings established" and "Fully adherent: 48": rejected. The debate confirmed M1, M2, M3 against the plan text (round 1 and round 2 of both advocates; round-2 advocate 1 conceded M1 to M3), so a zero-finding verdict is not supported (X-001, V2 wins at 85-90).
- V1's adherence summary table (Authorized/Necessary/Drift/Regression counts): not carried; it is the UC-2 deviation taxonomy and does not apply to a pre-execution plan review.
- Any change to M2: no weaker wording was proposed by any advocate.
- Raising any item to Blocking: the probe found HIGH 0 and no advocate argued for Blocking; each reading that fails needs an executor to read the plan literally, and PLAN:29 (stop and report) covers it.

## Risk summary
Each change edits card text only; the base remains the source of every unchanged row. Rollback: re-run the merge from `variant-2-original.md`.

## Review status
auto-approved (non-interactive).
