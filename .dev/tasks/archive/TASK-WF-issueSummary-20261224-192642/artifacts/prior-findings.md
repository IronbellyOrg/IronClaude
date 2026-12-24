```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.87
citations_total: 25
citations_revalidated: 25
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the replacement plan for issue 1701 was checked before any code was written.
What each answer does: No answer needed. The plan is repaired before the approval question is sent.
Risks: as written, the new repair step could overwrite test or diff evidence that another record already cites.

## Inferred requirements (Pass 2)

The source holds no labelled ids, so all 16 requirements are inferred; quotes, citations and matched tasks are in `reflection-card.yaml`. All 16 have a matching task.

## Earlier blockers

F1, F2, F3 and Q1 are resolved, by all three reviewers.

## Findings

Full claims, evidence and fixes: `adversarial/merged-verdict.yaml`.

| Id | Grade | Claim |
|---|---|---|
| N2 | Blocking (Safety) | The header repair re-runs onto the same file with no cited check and no proof the file is new, so it can replace cited evidence (`src/superclaude/cli/evidence/cli.py:290`). |
| N1 | Medium: | The plan does not put the header check before the size limit. |
| N3 | Medium: | A test that pins the edited repair wording is not run by that task. |
| QA1 | Medium: | No check fails if the repair keeps the two repeat-run options. |
| QA2 | Medium: | "New tests fail on today's code" is weak evidence. |
| QA3 | Medium: | The overlap between two secret patterns is untested. |
| QA4 | Note: | The git skill's description of the refusal would be out of date. |

## Grounding and limits

- Evidence check: 25 citations re-read, 2 dropped (one off-by-one line under N2, one plan line under QA4); both findings stand.

- The shared review panel could not resolve a first reviewer after excluding the author's model class, so the older two-reviewer rotation ran (haiku, opus).
- The overwrite behind N2 was confirmed by reading code, not reproduced. No test was run.

## Recommendations

Repair N2, then the five medium findings, then run the workflow's final review.

## Findings block

```findings-v1
{"id": "N2", "severity": "CRITICAL", "blocking": true, "category": "data-loss", "anchor": "run the original command through `capture` again, without `--task-start` and `--attempt`, to the same `--out`", "refs": [], "claim": "The header repair can overwrite cited evidence with output from a later state of the tree."}
{"id": "N1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "make `decide` call the existing `parse_summary_header` and refuse with a new rule `H1`", "refs": [], "claim": "The order of the header check and the size limit is unstated."}
{"id": "N3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`tests/skills/test_implement_evidence.py` and `tests/skills/test_task_workspace_lifecycle.py` pass, and each changed skill file", "refs": [], "claim": "The test that pins the edited repair wording is not run."}
{"id": "QA1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "`refs/evidence.md`, `SKILL.md` and `refs/commit-step.md` each name `EVIDENCE-H1` with its no-move rule.", "refs": [], "claim": "No check fails if the repair keeps the two repeat-run options."}
{"id": "QA2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "The new token tests fail on the unchanged `secrets.py`.", "refs": [], "claim": "A test can fail on old code only because a constant is missing, and one case already passes."}
{"id": "QA3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "Only a `jwt` match counts as covering it", "refs": [], "claim": "No test covers another pattern's match running into a token candidate."}
{"id": "QA4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "call `decide` and `refusal_line`, so they need no code change", "refs": [], "claim": "The git skill's description of the refusal is out of date."}
```
