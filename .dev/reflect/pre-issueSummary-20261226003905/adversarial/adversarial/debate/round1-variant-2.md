## Advocate: Variant 2 (current model:qa)

Paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1418`. "Plan" is `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123/TASK-WF-issueSummary-20261226-003123.md`. I used Read and Grep only; I ran nothing and measured no byte or word count.

### Position Summary
Variant 2 is the more exact card on the two defects both cards share, and it adds one gap Variant 1 lacks. It is not the more complete card: it missed three real blockers that Variant 1 found. The merged verdict should take Variant 1's finding set and Variant 2's evidence and corrections for the two shared findings, plus Variant 2's F3 at a lower grade.

### Steelman: Variant 1
Variant 1's strongest claim is that the plan fails on tests it never names. That is true on disk.
- F1: `tests/skills/test_issue_protocol.py:2816-2841` pins `templates/launch-prompt.md` whole by checksum, checked at lines 2886-2893. Plan line 155 edits that file and plan line 161 requires that test to pass with "no existing assertion changed". The check cannot pass.
- F2: `tests/core/test_project_claude_md_absolute_rules.py:31-44,70-74` pins the section that starts at `CLAUDE.md:139` and ends before `CLAUDE.md:184`. Line 155 is inside it. Plan line 83 edits line 155; the test demands the issue 769 owner's yes.
- F4 is also wider than my F1: Grep finds "Worktrees and branches" under `src/superclaude` only in `core/HOW-WE-WORK.md`, so both `WORKER-CONTRACT.md` and `start-worker.md` lack the pointer, as Variant 1 says.

### Key Strengths Claimed
- F1 (shared defect, C-001): the correction "Tasks 3 to 9" at plan line 71 is complete; it also covers `WORKER-CONTRACT.md`, because Task 9 changes both files (plan lines 195-198). The block cites the file that proves the pointer is absent.
- F2 (shared defect, C-002): the block cites both the plan (67-70) and the rule itself, `src/superclaude/core/HOW-WE-WORK.md:415`. Variant 1's block cites only the plan. On disk, "PR closed unmerged" and "no PR" are covered by the kept check "is merged and none is open"; "several worktrees" and "missing from `orca worktree list`" are covered by none. A rule is lost, and plan line 70 ("still states every rule it stated before") then fails. Blocking is the right grade. The blind score of 0.45 for this finding against 0.65 for Variant 1's identical F5 looks inconsistent to me (speculation: the scorer weighed wording, not substance).
- F3 (U-007): the only finding in either card about work the source names and no task carries.
- Every finding carries a correction (U-009).

### Weaknesses in Variant 1
- F3 rests on an estimate ("at least 18773 and under 18786 bytes", "about 115 bytes"), not a measurement, and counts only added text. Plan line 83 also removes text at `CLAUDE.md:128` and `CLAUDE.md:132`. The direction is probably right, the number is unverified.
- F2 and F3 share one remedy (drop the line 155 edit). Listing them as two blockers inflates the count from 4 causes to 5.
- F2 says the failure "would show up only in the final full test run". That is correct, and it means no acceptance check written in Task 3 fails. The blocking ground is the lost owner gate and plan line 22, not an unpassable check; the block's category `unpassable-check` is wrong for F2.
- F5's block omits the guide citation.

### Concessions
- Variant 2 says it reviewed "relevant existing instructions and tests" and found exactly two blockers. That statement is false in effect: it missed the launch-prompt checksum and both `CLAUDE.md` pins (X-001). This is the card's main failure.
- F1 names only the coordinator reference; Variant 1's F4 names both files.
- F3 is over-labelled (MAJOR). `source.md:34` sits in the "Effort breakdown (worker estimate, not measured)" block, not in the acceptance criteria (`source.md:77-84`). `make sync-dev` and the agreement run are in Task 9; only lint, formatting and the diff review are uncarried, and CI lint would catch the first two. Medium at most. The block also cites a reviewer brief under the role "plan".
- Variant 2 missed F6 and F7. F7 is a real edge case: plan line 41 rejects both `<login>/<words>` for a digit-run login and the login-less form.
- The header names three different models (haiku, gpt-6.1-sol, fable self-report). Provenance is unclear.

### Shared assumptions
A-001: QUALIFY - Neither card checked the 500-word cap (`tests/core/test_how_we_work_worktree_policy.py:212-213`). By my hand count the plan's trims (10 + 17 + 7 = 34 words) exactly offset the 34 added words, so the section stays at 499. Keeping the two stop cases puts back about 8 words, giving about 507. The correction therefore needs about 7 more words trimmed. Plan line 67 already allows "trim further wording of the same kind" and orders a stop if it cannot fit, so the correction is workable but not free. The merged finding should say so. My count is by hand, not by the test.

### Per-point positions

| Point | Superior | One-line reason |
|---|---|---|
| S-001 | equal | Layout only; no effect on truth. |
| S-002 | variant-2 | A correction per finding helps the reviser. |
| S-003 | variant-1 | The test-pin findings are real; F2 and F3 could be one. |
| C-001 | variant-1 | Same defect; Variant 1 names both files. Use Variant 2's "Tasks 3 to 9". Blocking. |
| C-002 | variant-2 | Same defect; Variant 2 cites the guide line. Blocking: a rule is lost. |
| C-003 | variant-1 | The plan has four or five blockers, not two. |
| X-001 | variant-1 | Both pins confirmed on disk. |
| A-001 | equal | Neither checked the cap; see QUALIFY. |
| U-001 | keep, blocking | Whole-file checksum and "no assertion changed" cannot both hold. |
| U-002 | keep, blocking | Pinned section needs the owner's yes; fix the category label. |
| U-003 | keep, blocking if measured | Byte count is an estimate; merge with U-002's remedy. |
| U-004 | keep, minor | Plan lines 118 and 137 use a login-less name. |
| U-005 | keep, minor | True edge case; no decision covers it. |
| U-006 | keep, note | `docs/user-guide/commands.md:1665` confirmed; outside the file list. |
| U-007 | keep, medium | Real gap, but from an estimate line, not a requirement. |
| U-008 | keep, note | Useful coverage statement; no grade. |
| U-009 | keep, note | Carry the corrections into the merged findings. |
