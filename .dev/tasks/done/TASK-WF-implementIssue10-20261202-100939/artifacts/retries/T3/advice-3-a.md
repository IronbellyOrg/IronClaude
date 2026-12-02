model: opus family: claude rung: top launch: opus
outcome: dispute

Disputed: T3.AC2 (second sentence) and blocking finding F2.1 (family leg-d-stubs). No test written today can meet both. The fix F2.1 asks for depends on text that does not exist.

Citations: source.md:39 (RP-5 "Final interface: Not known yet."); artifacts/dependency-checkpoint.md:7 (GRADING_STATEMENT has 0 hits on origin/integration, issue 1002 open); dependency-checkpoint.md:20 (form "prose or structured data" not known); plan Task 3 line 58 (outcome taken "from RP-5's shipped interface recorded in Task 1"; neither form recorded, so neither branch can be written); plan line 62 (T3.AC2: pass when 1002 merged, and each reads or quotes the outcome from RP-5's interface; the only source of expected outcomes today is the test author, which the same sentence forbids); review-1.md:6 (F1.1 asked for real bodies that pass once 1002 merges) against review-2.md:8 (F2.1 rejects those bodies because the outcomes are author-written): both cannot be satisfied before RP-5 ships; source.md:22 and source.md:65 (the source puts leg D's final assertions after 1002 merges, the coordinator reruns the step); extras-2.log:14-18 (C-joint and all four leg D cases skip naming issue 1002), extras-2.log:19 (7 passed, 6 skipped).

Suggested resolution: (1) treat the "reads or quotes the outcome" clause of T3.AC2 as deferred to the coordinator's rerun after issue 1002 merges (source.md:65); (2) accept the skip-marked leg D skeleton as it stands; (3) close F2.1 as infeasible before RP-5 ships, without another fix attempt.

Note from the adviser: Grep/Glob were denied, so it did not check RP-5's plan on branch ironbelly/issue-1002 for the planned GRADING_STATEMENT shape; a plan is not the "shipped interface".
