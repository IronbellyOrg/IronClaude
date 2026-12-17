# Adversarial Debate Transcript

## Metadata
- Depth: standard (rounds 1, 2 and the round 2.5 invariant probe)
- Mode: A (compare three reviewer cards); advocates are `general-purpose` agents on model class sonnet, one per variant
- Convergence threshold: 0.80
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 3
- Note by the orchestrator: the Round 1 statements below are condensed to their position, evidence and per-point verdicts. The advocates' full replies were returned as text and are not stored elsewhere. Nothing was added that an advocate did not say.

## Round 1: Advocate Statements

### Variant 1 advocate (card 1, analyzer)
- Position: card 1 is the most accurate on facts. Verified F1 (gate vacuous: live-test record lines 112-114 are `NOT RUN`; plan:20 offers "owner says proceed with those steps still NOT RUN" as a separate branch, which would be redundant if a NOT RUN line already opened the gate) and F2 (SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 1077, 1743, 1991 cite runbook lines `:5`, `:202`, `:282`, `:384`; plan:106 says "path only"), F3 (record holds retry steps only), F5 (SPEC.md:569 "no builder starts PR B or PR E before it merges").
- Steelman of V2: the gate enforces nothing if NOT RUN lines satisfy it; plan:15 says "merged pull request" yet no bullet checks a merge. Steelman of V3: the only check that tested the plan against the real runbook, found that line 760 is Task 5's text while Task 2's whole-file check (plan:46) covers it; found "five commands" (runbook line 59).
- Concessions: missed C-004 (verified), missed C-010 (runbook line 59 seen; cli.py not read); F2 should be Medium (citations sit in a dated, "supersede, do not trust" tracker); F5's binding force is unverified; called the Task 8 PR reference "reasonable" and missed that Task 8 is always blocked in a single pass.
- Weaknesses found in others: V3's "nothing merges before Tasks 8 and 9" does not hold for Task 4 option (b) (writes code reading the record before it is complete); V3 F2 overstated (plan:117 has a fallback, Task 9 does not depend on Task 8); V2 QA-2 asks for an impossible in-plan check (the line is inside the PR being merged; a merge check is a closeout job); V2 marks INF-001 "not covered" though plan:43, :55, :79, :92 plan the rewrite.
- Shared assumptions: A-001 ACCEPT, A-002 ACCEPT, A-003 ACCEPT.

### Variant 2 advocate (card 2, qa)
- Position: both blocking findings point at one fact, the plan's gates and end state do not guarantee its goal (plan:15). Concedes breadth: missed C-003, C-004, C-007, C-008, C-010.
- Strengths claimed: the gate is empty (QA-1); Tasks 2 to 5 not gated although next-steps.md:13 says "The rewrite itself waits on live-test steps U5, U9 and U11"; Task 8 can name the wrong pull request (launch-prompt.md:13-18 opens a PR from this branch after the plan stage, which carries only the plan; `gh pr list --head <branch> --state all` can return that PR; plan:120 accepts any number "for the branch").
- Concessions: "applies only to Tasks 6 to 9" is arguable (Tasks 2 to 5 do not need captured results); QA-2's Blocking (Missing) is probably over-graded, a post-merge check belongs to the coordinator's closeout (Medium with a named owner is fairer); QA-3 is a nit about the brief's matrix.
- Weaknesses found in others: V3 called the gate adequate after citing the NOT RUN lines; V3's "nothing merges before Tasks 8 and 9" does not cover Task 8; V1 F2 should be Medium (dated snapshot).
- Shared assumptions: A-001 QUALIFY (Task 9 has no dependency on Task 8), A-002 QUALIFY ("the PR" is ambiguous: a plan-stage PR is not the runbook-changing one), A-003 ACCEPT.

### Variant 3 advocate (card 3, refactorer)
- Position: the only card that tested the plan against the real runbook text and run flow. Verified F1 (plan:46 whole-file check versus runbook line 760 owned by Task 5, plan:79), F7 (runbook line 59 "five commands"; cli.py:468 defines `run-all`), F4 (plan:33-35 stop only for decisions 1 and 2), F6 (runbook line 838 is the rule option (b) must enforce).
- Steelman of V1: the gate reads as already met; Task 7's premise is false. Steelman of V2: source.md:11 says "after the live test is finished"; plan:15 says "merged pull request" but Task 8 only checks that a PR exists.
- Concessions: V3 missed C-001, C-003, C-006, C-008, C-009 (its scope note admits it did not read runbook lines 100-329 and 400-739); "nothing merges before Tasks 8 and 9" is weak; F5 and F3 are over-graded; F2 is probably Medium (a plan-stage PR likely exists when Task 8 runs; Task 9 has no dependency on Task 8; the "follow-up commit" fallback has no task).
- Weaknesses found in others: V1 F1 is a wording fix (the OR branch shows intent), Medium; V1 F2 Medium; V2 QA-2 impossible for an executor that must never merge (launch-prompt.md:7, plan:122); V2 QA-1's "Tasks 2 to 5" does not follow (they do not use U-step results); V1 and V2 both missed C-004.
- Shared assumptions: A-001 ACCEPT, A-002 QUALIFY, A-003 ACCEPT.

### Round 1 per-point positions (winner by advocate; confidence)
| Point | V1 advocate | V2 advocate | V3 advocate | Round 1 position |
|---|---|---|---|---|
| C-001 gate vacuous | V1/V2, 80 | V1/V2, 90 | defect real, grade Medium, 62 | defect real (3 of 3); grade Blocking 2 of 3 |
| C-002 gate must cover Tasks 2-5 | V3, 58 | V2, 62 | V3, 58 | Tasks 2-5 may run early, 2 of 3 |
| C-003 Task 7 false "path only" | fact V1, grade Medium, 90 | fact V1, grade Medium, 65 | defect real, Medium, 65 | defect real; grade Medium, 3 of 3 |
| C-004 Task 2 check cannot pass | V3, 85 | V3, 78 | V3 | Blocking-class defect, 3 of 3 |
| C-005 Task 8 before Task 9 | V3 on defect, 65 | V3 partly, 58 | V3, Medium, 60 | defect real, Medium, 3 of 3 |
| C-006 merge state | V1 (closeout job), 70 | V2, 62 | V1/V3 not blocking, 72 | gap real, not blocking, 2 of 3 |
| X-001 | V3, 58 | V2, 62 | V3, 58 | V3 (Tasks 2-5 early), 2 of 3 |
| X-002 | split, 65 | split, 60 | V3 on order, 65 | order defect yes, in-plan merge check no |
| X-003 | Medium, 65 | Medium, 65 | Medium, 65 | Medium, 3 of 3 |
| A-001 | ACCEPT | QUALIFY | ACCEPT | accepted with qualification |
| A-002 | ACCEPT | QUALIFY | QUALIFY | qualified: a plan-stage PR may already exist |
| A-003 | ACCEPT | ACCEPT | ACCEPT | accepted |
