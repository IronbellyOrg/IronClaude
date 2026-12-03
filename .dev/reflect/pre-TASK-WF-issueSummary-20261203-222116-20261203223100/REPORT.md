```yaml
contract_version: 1.9.0
status: partial          # citations_dropped 1; convergence blocked by two HIGH unaddressed invariants
mode: pre
tier_reached: 2
confidence_calibrated: 0.43   # calibrated T1 card (reviewer cards calibrated 0.83, 0.88, 0.86)
citations_total: 83
citations_revalidated: 83
citations_dropped: 1          # runbook line 825 in M-12
citations_inferred: 0
citation_budget_policy: full_reread   # every citation was re-read although the count exceeds 20
coverage_degraded: parsed-sparse
```

# Reflection report: pre-execution review of the issue 823 plan

Note added after the run: the route computed below was `regenerate`; the package this report reviewed was archived, superseded, at `.dev/tasks/archive/TASK-WF-issueSummary-20261203-222116/`, so the `plan:N` line numbers and the paths below refer to the archived copy of the same files. The second review of the regenerated plan is `.dev/reflect/pre-TASK-WF-issueSummary-20261203-231929-20261203232217/REPORT.md`; the final package is `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/`.

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md`
Source: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/source.md`
Run directory: `.dev/reflect/pre-TASK-WF-issueSummary-20261203-222116-20261203223100/`
Full finding text, evidence and provenance: `adversarial/merged-verdict.md` (the one governing source for the findings; this report summarizes it).

## Result

The plan covers all four source requirements in substance, but it has 4 blocking defects and 12 medium ones. The route computed by `remediate.py route --blocking 4 --label-high 6 --medium 12` is `regenerate`. Tier 2 ran because the source has no labelled requirement ids (parsed 0, inferred 4), the plan touches 3 domains and the T1 card calibrated at 0.43. Heterogeneous caveats: reviewer 2 asked for class haiku but reported running as GPT-5.5; the calibrator class (opus) is also a requested reviewer class, so `calibrator_diversity` is degraded; `t2_vendor_diversity` is not recorded as multi because the reviewers' aliases were not confirmed.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote (source.md:11) | Match result (containment, threshold 0.6) |
|---|---|---|
| INF-001 | "Rewrite the owner runbook `docs/designs/issue-watcher-setup.md` so it describes the unified design as it actually runs, with the real captured steps, after the live test is finished." | none (0.53 to Task 2); covered in substance per the merged verdict |
| INF-002 | "The rewrite must settle the contradiction between the manual gate in sections 14.1 and 14.2 and the automatic path in section 17" | containment (0.83, Task 5) |
| INF-003 | "a merged PR must be named in the live-test record." | none (0.40 to Task 6); covered in substance (Task 8) |
| INF-004 | "U5, U9 and U11 still wait for the Orca restart, and three owner decisions are open." | none (0.40 to Task 1); covered in substance (Constraints, Tasks 1 and 6) |

No inferred row was dropped. `coverage_pct` null (no parsed ids), `coverage_pct_union` 0.25 (lexical), `unmapped_requirements_union` INF-001, INF-003, INF-004 (lexical matcher only; the reviewers' reading is "covered in substance"), `S_dev_density` 0.75.

## Findings (summary; full text in `adversarial/merged-verdict.md`)

| id | grade | one line |
|---|---|---|
| M-1 | Blocking (Decision) | The live-test gate (plan:20, plan:92) is already met by the `NOT RUN` lines at live-test record lines 112-114 |
| M-2 | Blocking (Decision) | Task 2's whole-file check (plan:46) cannot pass before Task 5 edits runbook line 760 |
| M-3 | Blocking (Decision) | Task 7 says three architecture-reference lines "name the runbook only by path"; they cite runbook line numbers and the file is a living document |
| M-4 | Blocking (Decision) | Task 8's check can pass on a pull request that carries no runbook change (the plan-stage pull request) |
| M-5 to M-16 | Medium | Task 8 order and fallback; option (b) rule and scope; SPEC:569 gate; Task 6 unsourced bullet; runbook section 1.4 command count; Task 5 dependencies; Task 1 stop rule for issue 774; runbook line 797; Task 2 versus Task 4 order; two result lines; unrecorded owner go; half-rewrite push (weakest) |
| N-1, N-2 | Note | wording and count notes |

finding_counts: blocking 4, label_high 6, medium 12, note 2.

## Grounding gaps

None written (`grounding_gaps_path: null`). The evidence-validator dropped one citation (runbook line 825, M-12) and marked six WEAK; each was rewritten in `merged-verdict.md` before this report.

## Unaddressed invariants

INV-001 (the three repairs alone do not make Task 8 correct) and INV-002 (runbook line 797 is in no edit list) are HIGH and UNADDRESSED. Convergence was BLOCKED_BY_INVARIANTS (score 0.9524, 20 of 21 diff points agreed); standard depth has no third round.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 83 = 0.00

## Recommendations

### Recommendation R-001: Regenerate the plan with the four blocking defects fixed
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222116/TASK-WF-issueSummary-20261203-222116.md`
- **Change:** build one replacement package whose source adds the findings M-1 to M-4 as required fixes and lists M-5 to M-16 as text the new plan must not repeat (the route of `refs/remediation.md` section 5).
- **Verifier:** the Wave 3 gate passes on the new package; a second review counts blocking findings again.
- **Linked deviation(s):** M-1, M-2, M-3, M-4
- **Priority:** P0

### Recommendation R-002: Keep the plan gated on the live test and the owner decisions
- **File:** the same plan, Constraints and Tasks 6 to 9
- **Change:** word the live-test gate so a `NOT RUN` line alone does not open it, and record the owner's go in a file the implementing session reads (M-1, M-15).
- **Verifier:** re-read of the gate text; a `NOT RUN` line does not satisfy it.
- **Linked deviation(s):** M-1, M-15
- **Priority:** P0
