# Reviewer 1 card

Persona: analyzer
Model class: haiku

Citation keys (the saved copy uses repository-relative paths; the reviewer wrote absolute ones): P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/source.md`.

## Findings

| # | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|
| 1 | Blocking (Decision) | P:159 | Blocking (Decision): Task 11's negative test contradicts its classifier. Adding an unmatched input path makes the classifier list it as unmapped, which satisfies the coverage rule rather than failing it. The required acceptance check cannot fail as described without rejecting permitted output. | P:155 "lists unmatched paths as `unmapped:<top folder>`"; P:158 tests that listing; P:159 nevertheless says "a planted unmapped path makes it fail". S:260 permits paths listed as unmapped. | Plant a path missing from all three accounting outputs, or remove its unmapped accounting entry after classification. Require that corrupted result to fail. |
| 2 | Blocking (Missing) | P:65 | Blocking (Missing): The required repository-explicit test still does not cover every module calling `gh`. Task 3 has no such test, and Task 4 checks write forms and GET but not repository naming. The mandated cross-module verification remains absent. | S:268 "the explicit repository grep must cover every module that calls `gh`"; P:52 limits its check to "the module"; P:65 lists only survey-response cases; P:75 checks write forms and GET. | Extend the check to visibility, survey and acquisition, allowing the two documented exceptions. Check repository naming, GET and absence of GraphQL mutations across them. |
| 3 | Medium | P:37 | Medium: The baseline records no initial tracked-file contents. A pre-existing tracked edit outside allowed prefixes is attributed to this work by the final scope check. This is a false-failure risk, not an observed blocker in the supplied starting state. | P:37 saves HEAD plus untracked and ignored lists; P:192 compares tracked changes against that HEAD. | Record initial tracked differences and content hashes; distinguish unchanged pre-existing differences from subsequent edits. |

## Coverage verdict

FAIL: two blocking findings.

Disagreements with the matrix:

- INF-009, stdlib and Python support: delivered at P:21.
- INF-035, dataset tools and live run: delivered across P:71, 84, 95, 109, 120.
- INF-053 and INF-054, added owner decisions: delivered by P:192, 195.
- INF-055, source-quality checks: delivered by P:60, 112, 114.
- INF-065, registry rebuild: delivered by P:155, 160, although its negative check needs finding 1's repair.
- INF-066, saved commit: delivered by P:37, 192.
- INF-070, population guard: delivered by P:64, 84, 87.

The other eight section 12.1 repairs are present. The phase deferral is sound at P:19.

## Confirmed T1 findings

- G1: confirmed as Medium; finding 3.
- G2: not confirmed. P:192's "this package" has a slug at P:6, and the required check precedes the executor's later archive move. No post-archive run is required.
- G3: not confirmed. P:155 forms one connected classifier-and-rebuild deliverable; neither the spec nor the brief imposes a task-size limit.
- G4: confirmed as Note. P:131 names the earlier snapshot and P:192 names the later one; explicit identifiers beside reused figures would prevent confusion.
- G5: confirmed as not a defect. P:71 explicitly acquires edit history for later phases; S:281 says reading it is not required.

## Notes

Read the complete plan and driving spec, and checked the earlier report and relevant merged requirements. This was a text review only: no tools were implemented or run, and no files were changed. The two blocking findings remain unverified by execution.

## Calibration (blind, confidence-calibrator, sonnet class)

calibrated_confidence: 0.86
dimensions: citation grounding 0.95, coverage completeness 0.85, deviation-classification clarity 0.85, risk surface coverage 0.75, recommendation actionability 0.90
citations_not_verified: none
calibrator_model_class: sonnet (reviewer classes: haiku, opus)
