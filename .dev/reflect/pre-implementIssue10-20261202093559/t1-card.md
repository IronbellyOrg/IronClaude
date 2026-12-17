# T1 reflection card (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/source.md`
Tasklist: `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-093316/TASK-WF-implementIssue10-20261202-093316.md` (5 tasks, 4 phases)

## Coverage

- Pass 1 (ID regex R-/REQ-/SPEC-/T-): 0 parsed ids in the spec (the spec uses RP-, G-, D2-b style labels that the regex does not match).
- Pass 2 (quote-pinned inference): 16 candidate rows, 14 valid (INF-007 and INF-012 dropped: quote not verbatim), see `artifacts/inferred-matrix.json`.
- Containment matching (script, threshold 0.6): 10 of 14 matched; unmatched INF-006 (re-read dependency implementations before final assertions), INF-013 (revert does not undo other steps), INF-014 (no same-helper-twice), INF-015 (RP-12 must not invent a replacement). By reading the plan, INF-006 is covered by Task 1, INF-013 by Task 4, INF-014 by Task 2, INF-015 by Task 3 leg D; the string matcher misses them because the wording differs.
- coverage_pct (parsed) = null; coverage_pct_union = 0.7143; S_dev_density = 0.2857; coverage_degraded = parsed-sparse (inferred 14 > parsed 0).

## Deviations / risks found (UC-1: plan vs spec)

- D-1 (Task 3, leg D): the acceptance text says each of the four boundary-rule cases feeds "the same input to both callers' parse path". Per `source.md:38` and `source.md:71` the four rules are RP-5's v1/v2 differences placed by RP-5's grading statement, so some rules apply only to findings-v2 (for example prior lines refused inside findings-v2). Feeding one input to both parsers would assert a false symmetry. Plan file lines: Task 3 body.
- D-2 (Task 2 and Task 1): leg A/B assert "whatever relation Task 1 recorded". `src/superclaude/cli/review/data/review-default.json` selects `wonsol` for spec-panel while reflect shadow passes `--template @reflect-pre` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md:340`). If the test asserts the recorded difference it can never fail on the issue's requirement ("resolve the same template", `source.md:16`); a difference should be reported as waiting or failing, not encoded as the expected result.
- D-3 (Task 4): Task 4 depends only on Task 1 but its "Cross-caller test" section must list which legs run and which wait, which Tasks 2 and 3 decide.
- D-4 (Task 1): a task that only records state and decides depth is close to the template's "no task that only reads context" rule; it does write an artifact that gates Tasks 2 to 4.

## Recommendations

- Rewrite Task 3 leg D so each rule case names which parser(s) it applies to according to RP-5's grading statement.
- Rewrite Task 2 acceptance: the test fails (or is marked waiting on issue 1007 or the RP-4 decision) when the two callers name different templates; it never asserts the difference as the expected result.
- Add `Depends on: Task 3` to Task 4.
