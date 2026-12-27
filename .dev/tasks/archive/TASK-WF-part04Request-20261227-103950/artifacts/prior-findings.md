# Plan review: issue 1671, part 04 (second review)

## In plain words

Background: the plan was rewritten after the first review. What each answer does: No answer needed.
Risks: three rules of the specification still have no test.

Blocking: M1 (analyzer F1), M2 (analyzer F2), M3 (analyzer F3, also the second reviewer's F1). Medium: analyzer F4 to F8. The two reviews do not contradict each other, so no debate was run.

## Analyzer card
**Verdict: not ready to approve as written (3 blocking, 5 minor).** The plan traces the six pass-rule lines and most of the counting rules correctly, and its record-format assumptions hold against `ftd/formats.py`. The three blocking gaps are missing tests: a wrong program could pass every stated acceptance check while breaking a rule of the specification (`SPEC.md`). I found no decision that can never be built.

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1671/`. "The plan" is `.dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md`. The specification is `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`. "Arm A" is today's one-step review and "arm B" is the two-step review.

**Blocking**

1. **F1, Blocking (Missing): the first robustness check is never tested on a planted case.** That check counts each of arm A's own failed runs in arm A's favour: "caught" on a planted case, "not blocked" on a clean case (specification line 322). The Task 4 tests exercise the clean-case half and the token half. The only planted-case favouring tested is inside the combined fourth check, on a left-out case. A program that skips "caught" in the first check alone passes every criterion, and can turn a FAIL into a PASS.
2. **F2, Blocking (Missing): no test shows that the second check skips an undecided left-out case.** That check may count a left-out case only when both arms' 2-of-3 result is already decided (specification line 323). Every left-out case in the Task 4 criteria is decided. A program that treats a run lost to an outside fault as a miss, and counts every left-out case, passes.
3. **F3, Blocking (Missing): two rows of the specification's edge-case table have no test.** The rows are "arm A catches a security defect 3 of 3, arm B 2 of 3" and "neither arm catches a security defect" (lines 306-307). Both must leave line 2 met. The specification's acceptance rule for this part says every row the scorer can decide is a test (line 374). Task 1 covers only number-only rows, and Task 3 says just "`S` and `NS` each have a test".

**Minor (notes, not blocking)**

4. **F4, Medium: labels for the second score of the arm B replies are not covered.** That score ("B-today") grades every finding the second step did not disprove. A catch under it needs the reader's label, and a missing label must give no verdict. The plan moves its numbers to the second plan but does not say this stop moves with them.
5. **F5, Medium: clean-case labels on failed runs are undecided.** The plan does not say whether a blocking finding stored in a failed run on a clean case needs a label, or can mark the case as really defective. That changes which cases the third check removes.
6. **F6, Medium: the plan's wording can make the dismissed-security count a count of findings.** The specification counts cases (line 271). The pass or fail result is the same, but the reported number would differ.
7. **F7, Medium: the reason-word decision clashes with the stand-in rule.** A "stand-in" is the token count used for a timed-out call. The plan gives "incomplete" only when lines named in specification section 5.2 fail. More than 3 stand-ins fails line 3, which that section does not name, yet Task 1 expects "incomplete". The reason text for a PASS is also undefined.
8. **F8, Medium: one scorer stop has no test.** The stop for an unknown token count on a call that did not time out (plan decision on stand-ins) is outside "each stop of D6 and D7", the two decisions whose stops are tested.

I did not run any code or check the plan's line-count estimate.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): no criterion tests that R1 alone counts an arm A own failure as caught on a planted case; a program without that rule passes Task 4 and can turn FAIL into PASS.","refs":["FR-35","R1"],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":322,"line_end":322,"quote":"caught on a planted case, not blocked on a clean case"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":88,"line_end":99}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): no criterion tests that R2 leaves out a left-out case whose 2-of-3 result is not decided in both arms; a program that counts every left-out case passes Task 4.","refs":["R2"],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":323,"line_end":323,"quote":"only a repeat lost to an outside fault is open"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":93,"line_end":96}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Blocking (Missing): section 5.3 rows 'arm A 3 of 3, arm B 2 of 3' and 'neither arm catches a security defect' have no test, though the spec requires every decidable row to be a test.","refs":["5.3","line 2"],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":306,"line_end":307},{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":374,"line_end":374,"quote":"every row of section 5.3 that the scorer can decide is a test"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":49,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":78,"line_end":78}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: NoVerdict for a missing B-today catch label is neither built here nor named as moved to the second plan.","refs":["FR-21","FR-34"],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":168,"line_end":168},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":27,"line_end":27},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":71,"line_end":71}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the plan does not say whether blocking findings stored in a failed row of a clean case need a clean-block label or can confirm the case defective for R3.","refs":["FR-36","R3"],"citations":[{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":175,"line_end":175},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":31,"line_end":33}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: D3 words E as a finding count, while the spec counts cases; say E is the number of cases and test two dismissed findings on one case.","refs":["D3","line 5"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":33,"line_end":33},{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":271,"line_end":271,"quote":"number of scored planted security or data-loss cases"}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: D9 limits 'incomplete' to lines named in section 5.2, but more than 3 stand-ins (section 5.1, line 3) must also give it; the PASS reason text is undefined.","refs":["D9","FR-30"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":40,"line_end":40},{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":272,"line_end":272}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: D5's stop for an unknown counter on a call that did not time out has no test; Task 3 tests only the stops of D6 and D7.","refs":["D5"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":35,"line_end":35},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":79,"line_end":79}]}
```

reviewer_model_self_report: claude-sonnet-5-6

## Test-lens card
FAIL. The plan omits two explicitly required security-count tests. Its existing checks can pass even if the scorer wrongly treats weaker agreement, or a defect missed by both methods, as a security regression. The planned split between computation and result writing is not a finding.

# Reflect Reviewer — Deviation Findings

**Reviewer persona**: QA, focused on missing tests and incorrect verdicts  
**Grounding root**: `/home/coder/workspaces/worktrees/IronClaude/issue-1671`  
**Diff scope**: Proposed plan, before execution; no implementation diff supplied  
**Timestamp**: 2026-12-27  
**Total deviations**: 1

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| F1 | Drift | `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md:78` | Blocking (Missing): the security-count acceptance checks require only unspecified tests of the security-miss count and security-case total. They omit two required cases: today's review catches a security defect in all three repeats while the two-step review catches it in two, and neither method catches the defect. Both must contribute zero security misses. Correcting this changes the required acceptance tests for the security rule. | `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/SPEC.md:306-307` defines both outcomes; `/home/coder/workspaces/worktrees/IronClaude/issue-1671/.dev/eval-workspaces/exp-find-then-disprove/SPEC.md:374` requires a test for every applicable edge-case row. | MEDIUM |

The test using an already-computed security-miss count of one does not cover either omission. Nor do the planned tests of security cases that today's review catches and the two-step review misses. Require both missing examples to assert a zero security-miss count and a passing security line when the minimum number of security cases is satisfied.

## Adherence summary

Counts below cover the 20 edge-case rows in the specification's section 5.3, assessed for computational coverage in this first plan.

- Spec units audited: 20
- Fully adherent: 18
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 2 | Regression: 0
- The two uncovered units are grouped into finding F1.

## Notes

- This is a plan review, not verification of implemented behavior.
- No commands were run and no files were changed. Result-file formatting and byte-identical output are explicitly deferred to the second plan.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Two required security-count tests are absent: today's review catches 3/3 versus the two-step review's 2/3, and neither catches the defect. Both must contribute zero security misses; an unspecified count test does not require these outcomes.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":74,"line_end":79},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-part04Request-20261227-103738/TASK-WF-part04Request-20261227-103738.md","line_start":49,"line_end":52},{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":306,"line_end":307},{"role":"spec","path":".dev/eval-workspaces/exp-find-then-disprove/SPEC.md","line_start":374,"line_end":374}]}
```

reviewer_model_self_report: OpenAI assistant; exact model identifier not exposed.

Not checked: execution or test results. The open risk is accepting an incorrect implementation of the security count.
