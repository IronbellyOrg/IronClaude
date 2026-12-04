# Refactoring Plan

## Overview
- Base: variant 1 (`variant-1-original.md`, card 1). Incorporated: variant 3 (Changes 4 to 8), variant 2 (Change 9), fault-finder probe (Changes 10 to 12).
- Output: `merged-verdict.md` in the reflect run directory, the merged finding list with one grade per finding, the coverage verdict per source row, and the counts.
- Risk: Low (a review document, no code).
- Grades are assigned by the review grading rule (what changes if the text is corrected), not by reviewer labels or by advocate majority. Where this differs from the advocates' majority the reason is stated.

## Planned Changes
| # | Change | Source | Target | Rationale (debate evidence) | Risk |
|---|---|---|---|---|---|
| 1 | Keep F1 as finding M-1 Blocking (Decision): gate (plan:20, plan:92) already satisfied by the NOT RUN lines at live-test.md:112-114; reword so a NOT RUN line alone does not open it, or the owner's chat go | base F1, V2 QA-1 | merged findings | R1 and R2 consensus (V1 68, V2 60, V3 62); fix wording agreed by V3 (75) | Low |
| 2 | Drop QA-1's second claim (gate must cover Tasks 2 to 5) as a finding | V2 QA-1, X-001 | merged "rejected" list | all three advocates final positions: Tasks 2 to 5 read no U-step result | Low |
| 3 | Keep F2 as M-3 Blocking (Decision) | base F2, INV-006 | merged findings | The stated reason in plan:106 is false (verified: architecture reference lines 62, 88-95 make it a living document with a MUST-update contract; lines 1077 and 1743 cite runbook `:5,202,282`, line 1991 cites `:384`). Two advocates graded Medium on "nothing fails at run time", which is not part of the grading rule; the third applied the rule and graded Blocking. Fix must re-point line numbers, since moving section 17 shifts them | Medium (grade differs from the advocate majority) |
| 4 | Add V3 F1 as M-2 Blocking (Decision): Task 2's whole-file check (plan:46) cannot pass before Task 5 edits runbook line 760 | V3 F1, C-004 | merged findings | 3 of 3 advocates (85, 78, 82) | Low |
| 5 | Add V3 F7 (runbook section 1.4 says five commands; cli.py has six with `run-all`) as Medium | V3 F7, C-010 | merged findings | verified by V3 advocate and V1 concession | Low |
| 6 | Add V3 F3 (Task 5 omits Task 3 from Depends on) and V3 F4 (Task 1 stop rule for issue 774) as Medium | V3 F3, F4 | merged findings | not contested | Low |
| 7 | Merge V1 F4, V3 F5 and V3 F6 into one Medium (option (b) rule, location of the record, Scope list) | V1 F4, V3 F5, F6 | merged findings | overlap of three cards; V3 advocate conceded F5 over-graded | Low |
| 8 | Keep V1 F5 (SPEC:569 gate, `consumer-unknown`) and V1 F3 (Task 6 unsourced bullet) as Medium | base | merged findings | V1 advocate: binding force of F5 unverified | Low |
| 9 | Add M-4 Blocking (Decision): Task 8's acceptance (plan:120) can pass on a pull request that carries no runbook change; add "the PR's changed files include `docs/designs/issue-watcher-setup.md`"; reword plan:15 "merged" to "carries" and leave the merge check to closeout | V2 QA-2, V3 F2 (partly), INV-001 | merged findings | V2 withdrew "Blocking (Missing)" for the in-plan merge check (impossible, launch-prompt.md:7) but kept the PR-content check; V3 and the fault-finder support it. Graded Blocking because the acceptance check can pass on the wrong number (INV-001 HIGH, UNADDRESSED); the advocates' Medium rested on the merge-check part only | Medium |
| 10 | Add V3 F2's order point (Task 8 before Task 9, fallback with no task) as Medium | V3 F2 | merged findings | 3 of 3 advocates: Medium (Task 9 has no dependency on Task 8) | Low |
| 11 | Add INV-002 (runbook lines 797 and 825 not in Task 5's edit list), INV-003, INV-004, INV-005, INV-007 as Medium; INV-008 as Note | probe | merged findings | fault-finder; INV-002 labelled HIGH by the probe but covered in substance by plan:83 (V1 F7 Note), so graded Medium | Low |
| 12 | Carry INV-001 and INV-002 as `unaddressed_invariants` (HIGH, UNADDRESSED, no Round 3 at standard depth) | probe | return contract | convergence gate BLOCKED_BY_INVARIANTS | Low |

## Changes NOT Being Made
| Diff point | Non-base approach | Rationale |
|---|---|---|
| C-002 | Gate must also cover Tasks 2 to 5 (V2 QA-1, part 2) | Rejected by all three advocates: those tasks read no U-step result |
| QA-2 in-plan merge check | "confirm the recorded pull request merged" as a Task 8 acceptance | Impossible for an executor that must never merge; belongs to closeout |
| V3 F2 grade Blocking (order) | order defect graded Blocking | Medium: Task 9 does not depend on Task 8; plan:117 has a fallback |
| V3 F5, F3 grades | Medium kept; V3 conceded both over-graded | grade follows the conceded view |
| V2 QA-3, V3 F8 to F11, V1 F6 to F8 | wording and count notes | kept as Notes; no repair |

## Risk Summary
All changes edit one review document. Rollback: the three original cards stay in `reviewer-cards/`.

## Review Status
Auto-approved (no `--interactive`).
