```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.86
citations_total: 37
citations_revalidated: 37
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: the plan for issue 1701 (three gaps in the evidence commands) was checked before any code was written.
What each answer does: No answer needed. The plan is repaired before the approval question is sent.
Risks: as written, the plan could leave part of a login token in saved output, break one existing test, and let the existing repair steps hide a damaged summary.

## Inferred requirements (Pass 2)

The source holds no labelled requirement ids, so all 11 requirements (INF-001 to INF-011) are inferred. Each quote, citation and matched task is in `reflection-card.yaml`; all 11 have a matching task.

## Findings

Verdict: FAIL (two-reviewer tier, agreement 0.81). Full claims, evidence and fixes: `adversarial/merged-verdict.yaml`.

| Id | Grade | Claim |
|---|---|---|
| F1 | Blocking (Decision) | A planner test sample holds a block line and no header, so the new rule refuses it (`tests/vcs/test_stage_plan_bulky_evidence.py:97`). |
| F2 | Blocking (Safety) | Login token payloads also start with `eyJ`; cutting before the wrong one saves payload and signature. |
| F3 | Blocking (Decision) | A repeated named capture is reused and never rewrites a damaged summary (`src/superclaude/cli/evidence/cli.py:288-290`). |
| Q1 | Blocking (Decision) | The unchanged repair steps wrap a damaged summary in a valid header (`src/superclaude/skills/sc-implement-protocol/refs/evidence.md:39`). |
| F5 | Medium: | No position for the new options; the test that pins the command is not run. |
| F6 | Medium: | After the retry without the options, reuse is lost and the next named run first writes an "interrupted" summary. |
| Q2 | Medium: | Tests do not cover each header sign or each always-checked file name on its own. |
| F4 | Note: | The over-redaction warning is true as worded. |
| F7 | Note: | Wrong caller named for one internal function. |
| F8 | Note: | The stated limit leaves out files named like planning documents. |

## Grounding and limits

- Evidence check: 37 citations re-read, 1 dropped (Q2's `tests/vcs/test_evidence_policy.py:155-166`; the finding stands on the plan lines).
- The shared review panel could not resolve a first reviewer after excluding the author's model class, so the older two-reviewer rotation ran (haiku, opus).
- The merge's two base-scoring passes were not independent; the winning base was settled by a tie-break.
- No test was run; findings come from reading code.

## Recommendations

Repair F1, F2, F3 and Q1 in the plan, then the three medium findings, then review the repaired plan once more.
