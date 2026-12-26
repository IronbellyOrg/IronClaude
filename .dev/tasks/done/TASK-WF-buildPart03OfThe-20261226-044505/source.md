Build part 03 of the issue 1670 experiment (pass rule and scorer: turn result lines into PASS or FAIL) exactly as .dev/issues/1670/sub-issues/03-pass-rule-and-scorer.md says. Deliver in .dev/eval-workspaces/exp-subtract-first/: score.py with pass_rule, reachable, simulate and report; the commands score and report in run.py; tests in tests/test_score.py with every 'Tests that must fail first' line of the part file; the two chance figures printed by simulate. Rules: .dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md section 8, section 10 Broken runs, FR-15, FR-16, FR-21, FR-22; design-spec.md section 4 Pass rule arithmetic (integer form, exact fractions). The acceptance allowance (0 or 1) and the other rule values are read from the plan values given to the functions, never a default in code; owner answer of 2026-12-25 21:16 UTC in .dev/issues/1670/worker-spec/decision-pass-rule.md: one-pair allowance, size over both-accepted pairs. Why: the scorer is frozen by hash before the first scored call (part 07), so it must be final. Limits: no model call, no paid call, no new dependency; only .dev/eval-workspaces/exp-subtract-first/ and .dev/tasks/ change; code files of the folder stay under 1,300 lines (603 used; owner 2026-12-26 00:50 UTC: code files only); hidden_checks, judge and accepted of the design belong to part 06 and are not built here; tests use made-up result lines only.

## Findings of the first plan review that this plan must fix

The first plan for this request (package TASK-WF-buildPart03OfThe-20261226-025757) failed its review with five blocking findings. The review report is .dev/reflect/pre-buildPart03OfThe-20261226030627/REPORT.md and the full merged card is .dev/reflect/pre-buildPart03OfThe-20261226030627/adversarial/merged-output.md. This plan is written new and must fix each point below.

Blocking findings:

- M1. A PASS could be given before every planned pair has run. The function that groups result lines into pairs did not refuse a repeat other than 1 or 2, and the verdict functions got no list of planned cases, so 23 planned pairs plus one pair of repeat 3 or of another case made 24. Fix: the check sits inside the deciding functions; one function builds the planned case list from the case file; it follows a chain of replacements to its end and refuses a repeated name, a replacement taken from outside the reserve list and a list whose doubled length is not the planned number of pairs; a repeat must be the whole number 1 or 2 (true and 1.0 are refused); the results file holds scored lines only and superseded lines are dropped before case names are checked; one test per refusal.
- M2. A side that broke twice came back when a third run was valid, although the specification leaves such a pair out of both sides. Worked example: 23 complete both-accepted pairs with 16 wins plus a pair whose side B has two broken lines and then a valid accepted win must give n 23 and w 16, not n 24 and w 17. Fix: two or more broken lines leave the pair out for good; a stated rule for a broken line after a valid line and for a pair with both sides broken twice; a stated answer of the stop test when more than 3 pairs are left out, and how "incomplete" ends; tests.
- M3. The "at least 10 both-accepted pairs still possible" half of the stop test was never tested. Fix: 14 pairs with neither side accepted keep PASS reachable and 15 do not; with 1 left-out pair the stop is not reached after 6 lost pairs and is reached after 7.
- M4. The report left out required content that no later part can add, because the scorer is frozen in part 07: the reason of each not-accepted run; the line on how many scored and pilot cases changed no file under src/, scripts/ or plugins/ (the plan must name the data source and say which files count); the differences from today's live step (read from PLAN.md through a checked key, because the adviser substitution is known only later); and the sentence that later attempts and easy tasks were "not tested".
- M5. The report could fail to be written after a FAIL stop: with no both-accepted pair or exactly one, with no complete pair, with an empty results file, with a side A token sum of 0, with a valid line that lacks added.code or added.tests, or with a broken line that carries only some token figures. Fix: defined text for each case, the two fields required, missing token kinds on a broken line counted as 0, tests.

Weaknesses found by the same review, which this plan must not repeat:

- M6. The even-count median test passed a wrong median. Add a set whose two middle cuts are 1/10 and 29/100 (mean 39/200, the line is not met) and one even-count token case.
- M7. A half-run pair whose finished side was rejected still counted as a possible both-accepted win in the stop test (7 lost pairs plus a pair with A rejected and B broken once was called reachable).
- M8. Part 08 asks the report for tokens by kind, the model served, whether a repair ran, side B's ruling counts and the numbers of the valid side of a left-out pair. Fix the field names for part 04, say what the report prints when a field is absent, and state that a result line is appended once, only when it carries its accepted value.
- M9. accepted must be exactly true or false; a line is dropped as superseded only when the field is exactly true, with the limit stated that part 07 must tie lines to one freeze; a line with no case and negative seconds are refused.
- M10. State a new aim for added code lines (603 used; the first plan aimed at 260 before these fixes).

Notes, nothing to fix in substance: the four rule numbers 10, 17 of 24, one fifth and 3 stay named constants (M11); simulate returns the chance figures and a command prints them (M12).

## Revision 1

- Replaces package: TASK-WF-buildPart03OfThe-20261226-034050 (archived under .dev/tasks/archive/TASK-WF-buildPart03OfThe-20261226-034050/)
- Review report: .dev/reflect/pre-buildPart03OfThe-20261226035600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-buildPart03OfThe-20261226-043628 (archived under .dev/tasks/archive/TASK-WF-buildPart03OfThe-20261226-043628/)
- Review report: .dev/reflect/rereview-buildPart03OfThe-20261226044500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
