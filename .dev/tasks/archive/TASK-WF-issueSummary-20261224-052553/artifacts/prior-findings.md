```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.74
citations_total: 10
citations_revalidated: 10
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the plan for issue 1736 (require the Evidence guard check before a merge into integration) was reviewed before any code change.
What each answer does: No answer needed. The blocking findings are repaired in the plan next.
Risks: without the repair a planned test run fails, the rule could go live with no observed success, and the guide would misstate the staging comparison script.

## Verdict

Changes required: 3 blocking, 2 medium, 2 notes. Debate agreement 0.71 (5 of 7 points), so the review is partial.

## Findings

| ID | Grade | Finding | Evidence |
|---|---|---|---|
| M1 | Blocking (Missing) | Task 1 misses a test that requires each branch rule file to equal the generated body; the new rule breaks it. | tests/identity/test_github_files_and_floors.py:47-55 |
| M2 | Blocking (Missing) | The apply step looks only for missing results; it must require one observed success from app 15368 and record merge-back and fork reporting as not yet observed. | plan line 77; source.md:65 |
| M3 | Blocking (Decision) | The guide text says the parity items fail only while integration alone requires the check; `required-checks` fails whenever any branch requires one. | plan line 79; scripts/staging_parity.py:307-308 |
| M4 | Medium: | No command or action for open pull requests with no result. | plan line 77 |
| M5 | Medium: | The historical-copy comparison is skipped in this checkout. | tests/docs/test_branch_protection_rulesets.py:110-125 |
| M6 | Note: | The full test run and lint are not plan steps; the launch prompt's gate runs tests and lint (it does not name the sync check). | source.md:23 |
| M7 | Note: | docs/developer-guide/release-pipeline.md:53 describes tag v6.4.0 and stays true for it. | release-pipeline.md:5,53 |

## Coverage

All 3 parsed requirements are on a task's Covers line. The inferred sentences and their match results are in artifacts/coverage-matrix.md.

## Limits

No tests ran and no live rule was written. Reviewer identity is the requested model, not an observed one; the executor's model class is unknown. One findings block was invalid at first and was re-asked once. The merge passes scoring the two cards agreed on every criterion and were made by one evaluator.
