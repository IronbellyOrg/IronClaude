# Refactoring Plan: merged verdict for the plan review of sub-issue 1799

## Overview

- Base variant: reviewer-1-card (persona analyzer), file `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), file `variant-2-original.md`
- Planned changes: 5. Rejected alternatives: 2. Overall risk: Low (the merge adds dispositions and three findings to the base; it rewrites no claim).
- Merged output: `merged-verdict.yaml` in this folder, YAML, in the shape given under "Output shape".
- Verdict of the merged output: FAIL (three distinct blocking findings).
- Paths: `PLAN` = `.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md`, `SRC` = `.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md`, card paths `CARD1` = `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/artifacts/reflect-1/reviewer-cards/reviewer-1-card.yaml`, `CARD2` = the same with `reviewer-2-card.yaml`.

## Planned Changes

### Change 1: carry the six base findings with a disposition each

- Source: base, findings block F1 to F6. Target: `merged_findings`, first six entries. Approach: append. Risk: Low.
- Every entry copies `id`, `severity`, `blocking`, `claim` and `citations` from the card's findings block word for word and adds `source_card` and a `disposition`.
- Dispositions:
  - **F1**: status `kept`, `blocking_flag_correct: true`. Reason: "Confirmed against install_skill.py:40-60 and pytest's 30-character temporary folder name by both advocates: all four dangling-link cases pass before the fix, so plan line 53 cannot be met (Decision). Only the dangling-link test passes early; the linked-skill test fails on unfixed code because the delete at install_skill.py:48 raises, but its 'link' assertion is equally weak after the fix (INV-008)." `recommended_fix`: "In both link tests (plan lines 43 and 44) assert that the message contains 'is a link or a file, not a folder' instead of 'link'."
  - **F2**: status `kept`, `blocking_flag_correct: true`. Reason: "Real, Medium: a layout with the target outside the compared home lets the '..' command-line case pass early; the saved failing log would expose it. Related gap from the invariant probe (INV-005): the copy and swap tests at plan lines 40-42 never state force=True, so they can end at 'already installed' without reaching the copy or the swap." `recommended_fix`: "State that the target is <temporary home>/.claude/skills, that the home is seeded with files outside that folder before the snapshot, and that the copy, swap and put-back tests call with force=True on an installed skill."
  - **F3**: status `kept`, `blocking_flag_correct: false`, `blocking_after_debate: true`. Reason: "Upgraded in Round 2 by both advocates (Safety): plan lines 88-90 tie 'keep the temporary folder' to the event 'the put-back failed', not to the state 'the folder holds the only old copy'. An interrupt during or just after the first rename orders no put-back, and 'delete the temporary folder at the end' may then delete the only copy; no test raises an interrupt. The gap comes from source lines 54-56, so the fix is a tightening. The raise-or-report conflict of the card on its own is Medium. INV-001 (HIGH): a test fake that only raises moves nothing, so the first-rename fake must do the real rename and then raise. INV-002: decide the put-back by disk state, not by a flag. INV-004: the new test changes the count of twelve at plan lines 32, 52 and 96." `recommended_fix`: "Rewrite plan lines 88-90: any exception (an ordinary error or KeyboardInterrupt) after the temporary folder exists is handled by disk state: if <temp>/old exists and the target does not, rename <temp>/old back. Delete the temporary folder only when <temp>/old does not exist; otherwise keep it and give 'The previous copy is at <temp>/old' (in the failure result for an ordinary error; printed to standard error before an interrupt is raised again). Add one test, parametrized over the first rename (the fake does the real rename, then raises KeyboardInterrupt) and the second rename (raises KeyboardInterrupt), with force=True and pytest.raises(KeyboardInterrupt), asserting the old skill is at its place with its old bytes; update the test count at plan lines 32 and 52 and the Task 3 list at line 96."
  - **F4**: status `kept`, `blocking_flag_correct: true`. Reason: "Real, Medium: the new copy is already in place, so no data is at risk; the worst case is a traceback from 'update' (main.py:413) and a leftover .install-* folder. The pattern the plan cites removes its folder with ignore_errors=True (install_codegraph.py:357) but the plan cites only lines 310 and 350. Related (INV-003): an ordinary error at the first rename has no stated result and would leave install_skill_command as an exception." `recommended_fix`: "State that the final delete of the temporary folder ignores errors and never changes the result, and that an ordinary error at either rename is a failure result, not an exception."
  - **F5**: status `kept`, `blocking_flag_correct: false`, `blocking_after_debate: true`, `merged_with: "reviewer-2-card F1"`. Reason: "Same gap as reviewer-2-card F1. Source line 123 orders the merge and the plan has no merge line although it sets other commit-time rules (plan lines 25-26); the reviewer-1-card advocate conceded the blocking flag in both rounds (Missing). Narrowed in Round 2: Task 5 being last covers the writing order only. INV-006: with uncommitted changes git may refuse the merge, and the entry must still sit correctly after the merge; INV-007: the executor must not merge while a task is open." `recommended_fix`: "Add a constraint addressed to whoever commits: fetch and merge origin/integration before each commit, between tasks and never while a task is open; if git refuses the merge because of uncommitted changes, commit first and merge at once, never with git stash; the full test run of the regression gate is made on the merged tree; the changelog entry is committed as the last commit, and after the merge it is checked to be still one entry under '## [Unreleased]' with no conflict marker."
  - **F6**: status `kept`, `blocking_flag_correct: true`, `severity_after_debate: "MINOR"`. Reason: "Real, a Note: install-skill reads no CLAUDE_CONFIG_DIR and its default target follows HOME (main.py:487-511); only the wording of plan line 20 disagrees with the plan's own commands, which copy source lines 94-95."

### Change 2: add reviewer-2-card F1 as the blocking twin of base F5

- Source: reviewer-2-card F1. Target: `merged_findings`, seventh entry. Approach: append. Risk: Low.
- Disposition: status `kept`, `blocking_flag_correct: true`, `merged_with: "reviewer-1-card F5"`. Reason: "Blocking upheld (Missing): source lines 123-124 order the merge and the plan has nothing in its place. One defect with reviewer-1-card F5; counted once."

### Change 3: add reviewer-2-card F2, downgraded

- Source: reviewer-2-card F2. Target: eighth entry. Approach: append. Risk: Low.
- Disposition: status `downgraded`, `blocking_flag_correct: false`, `blocking_after_debate: false`. Reason: "The evidence the source asks for is produced by named files with acceptance checks (plan lines 53, 69, 98, 117); only where to post it is unnamed, and posting happens after the plan ends. The reviewer-2-card advocate withdrew the blocking flag in Round 1. Real, Medium." `recommended_fix`: "Add one handoff line: whoever opens the pull request pastes the failing lines of ./artifacts/t1-failing.log into it, and the closing note of the issue gives the failing lines, the passing run (./artifacts/t4-passing.log) and the by-hand results (./artifacts/t2-by-hand.log, ./artifacts/t3-by-hand.log)."

### Change 4: add reviewer-2-card F3, as a Note

- Source: reviewer-2-card F3. Target: ninth entry. Approach: append. Risk: Low.
- Disposition: status `kept`, `blocking_flag_correct: true`, `severity_after_debate: "MINOR"`. Reason: "Real, a Note: the coverage table has no row for source line 129, but plan line 23 already carries the outcome of the check (lines 91-95 stay) and source line 152 says this work is correct before or after issue 1787."

### Change 5: header fields

- `merge_method: "adversarial"`, `verdict: "FAIL"`, `convergence_score: 1.0`, `base_variant: "reviewer-1-card"`, `source_cards: [CARD1, CARD2]`, written before `merged_findings`. Provenance comment lines at the top, as YAML comments: produced by /sc:adversarial, base reviewer-1-card (persona analyzer), merge date 2026-12-25.

## Output shape

```yaml
# Provenance: This document was produced by /sc:adversarial
# Base: reviewer-1-card (persona analyzer)
# Merge date: 2026-12-25
merge_method: "adversarial"
verdict: "FAIL"
convergence_score: 1.0
base_variant: "reviewer-1-card"
source_cards:
  - "<CARD1>"
  - "<CARD2>"
merged_findings:
  # Source: reviewer-1-card F1 (base), merged per Change 1
  - id: "F1"
    source_card: "<CARD1>"
    severity: "CRITICAL"
    blocking: true
    claim: "<the card's claim, word for word>"
    citations:
      - {role: "plan", path: "<path as in the card>", line_start: 43, line_end: 44}
    disposition:
      status: "kept"
      reason: "<as given above>"
      blocking_flag_correct: true
      recommended_fix: "<as given above, when one is given>"
```

Optional disposition keys (`blocking_after_debate`, `severity_after_debate`, `merged_with`) appear only where this plan names them.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| U-006 as blocking | reviewer-2-card F2 flagged blocking | Both advocates graded it Medium: the evidence is produced, only its posting is unassigned (Round 1, Variant 2 Concessions item 3). |
| S-001 verdict wording | reviewer-2-card's "two required delivery steps are missing" as the reason for FAIL | The verdict FAIL is kept, but its grounds are the three blocking findings above; reviewer-2-card's reasons missed two of them. |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 1 | Low | A disposition misstates a debate result | Correct the entry from debate-transcript.md |
| 2-4 | Low | A duplicate is counted twice | `merged_with` marks the twin |
| 5 | Low | Wrong header value | Copy again from this plan |

## Review Status

Approval: auto-approved (non-interactive), 2026-12-25T06:50:00Z.
