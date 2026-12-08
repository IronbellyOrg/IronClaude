# Round 2, Variant 1 advocate (condensed by the orchestrator; nothing added)

1. Criticisms of Variant 1.
   - F1 (gate vacuous): keeps Blocking, confidence 68. A separate "owner says proceed with those steps still NOT RUN" branch (plan:20) would be redundant if a NOT RUN line already opened the gate; record lines 112-114 already hold the NOT RUN lines and Task 6 (plan:92) lists NOT RUN as a result to copy. A literal executor passes this gate on day one; the fix is one phrase.
   - F2 (Task 7 "path only"): changed mind on the reason. Round 1 called the file a dated snapshot. After reading it, SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 62 and 88-95 declare it a living document that MUST be updated when a subsystem's behavior changes, so the citations at lines 1077, 1743, 1991 cannot be waved off, and plan:106's "leave unchanged" is wrong. Still graded Medium "because nothing breaks at run time"; Task 7 must name those lines for update. Confidence 72.
2. Open points.
   - C-001 Blocking, 68.
   - C-002: the gate need not cover Tasks 2 to 5. next-steps.md:13 says the plan "must list those as gates" and plan:20 does; Tasks 2 to 5 settle the contradiction and section order and read no U-step result; only Task 6 does. At most a Note. Confidence 65.
   - A-002: moved from ACCEPT to QUALIFY. launch-prompt.md:13-18 opens a plan-stage PR on this branch, and Task 8 runs later at implement time, so a number usually exists. The real risk is that `--state all` returns that plan-stage PR when it does not carry the runbook change.
   - C-005 Medium, 68 (Task 9 does not depend on Task 8; the "follow-up commit" fallback at plan:117 has no task).
   - C-006 not blocking, Medium, 72; reword plan:15 and leave the merge check to closeout.
   - X-001: V3's outcome, not its reason ("nothing merges before Tasks 8 and 9" fails for option (b)). Confidence 62.
   - X-002: order defect real, Medium; in-plan merge check impossible. Confidence 70.

# Orchestrator evidence note (verified this turn, for the next advocates)

- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md line 62: "Living document, updated with every significant change". Lines 88-95, "Living Document Contract": "This document MUST be updated when: a component is added, removed, or significantly refactored; a subsystem's behavior, data flow, or interface changes; new conventions or patterns are introduced to the feature".
- Line 82 is a "Last Verified Against Code" stamp (2026-11-12), not a snapshot disclaimer.
- Line 1077 cites `issue-watcher-setup.md:5` and `:202`; line 1743 cites `:5,202,282`; line 1991 (a TD2 row titled "Stale documentation (supersede, do not trust)") cites runbook `:384` as "not stale". Task 2 changes the sentence at runbook line 5 and Task 5 changes line 384.
- Plan:106 says files that "name the runbook only by path" are "checked and left unchanged"; plan:109's check covers section numbers and anchors only.
