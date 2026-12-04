```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 144
citations_revalidated: 144
citations_dropped: 0
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report: pre-execution review of plan TASK-WF-issueSummary-20261204-061559

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/source.md. Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md (10 tasks, 5 phases). This is the review of the one regeneration of the plan reviewed in .dev/reflect/pre-issueSummary-20261204054307/REPORT.md.

**Verdict: FAIL.** The plan has 3 Blocking findings, 5 Medium and 17 Note. All six Blocking findings of the earlier review are fixed in the plan text. `status` is `partial` because the debate's invariant gate stayed BLOCKED_BY_INVARIANTS (one HIGH item from the fault-finder, graded Blocking by the review rule; depth standard has no Round 3).

## How the run went

- Tier 1 card calibrated at 0.84 (below 0.85); the spec has no labelled requirement ids, so the parse-density guard forced Tier 2 (rule 4 also matched: four domains).
- Tier 2: three reviewers on three model classes (analyzer on the sonnet alias, qa on haiku, refactorer on opus), each card blind-calibrated (0.79, 0.72, 0.82; calibrator class opus, `calibrator_diversity: degraded` because only one vendor is available).
- Adversarial merge (depth standard): 10 diff points plus one new point raised in Round 1; two rounds; 9 of 10 points ended on one grade across all three advocates (convergence 0.90); base variant the refactorer card (combined score 0.790 against 0.627 and 0.542). The invariant probe added one Blocking item (INV-001), which the orchestrator verified in the code.
- Evidence gate: 144 citations re-read, none dropped; two line numbers were corrected (source.md:52 to :51; test_worker_contract.py:488-497 to :1254) without changing any grade.

## Inferred requirements (Pass 2)

39 rows, each with a verbatim quote and spec line; the full table is at the end of .dev/reflect/pre-issueSummary-20261204061920/adversarial/merged-output.md. `coverage_pct` (parsed-only) is null; `coverage_pct_union` is 0.8462 (33 of 39). The six unmapped rows (INF-012, INF-021, INF-022, INF-034, INF-036, INF-038) are covered in the plan text by reading (PLAN:23, 138, 21, 20, 65, 23); the word-overlap matcher missed them. No inferred row was dropped by the evidence gate.

## Findings

Full text, citations and provenance: .dev/reflect/pre-issueSummary-20261204061920/adversarial/merged-output.md. PLAN line numbers are lines of the plan file.

| id | grade | headline | plan location |
|----|-------|----------|---------------|
| B1 | Blocking (Decision) | Task 6's skipped-window label contradicts Task 5's exact `read (kept copy)` acceptance, and Task 5's tests build rows with no dispatch times | PLAN:98, 101, 112, 119 |
| B2 | Blocking (Missing owner step, Decision) | Task 10 needs "a Run created after Tasks 1 to 9"; a second Run is the owner's decision (WORKER-CONTRACT.md:95-99) and PLAN:27 does not list it | PLAN:27, 171, 175 |
| B3 | Blocking (Decision) | Task 7's guard-refused test cannot pass: rule 1 runs before rule 7 for a blocked contract, and a guard-refused body has no contract | PLAN:127, 129, 132 |
| M1 | Medium | The fallback runs only for the worktree-gone reason; a folder under the sweep root, or a missing Orca path, never reaches it | PLAN:94, 101 |
| M2 | Medium | "Named in the brief" is tested against paths from the result body too | PLAN:96, 98 |
| M3 | Medium | "Its own distinct reason" cannot hold against the shared reason table | PLAN:96, 98, 102 |
| M4 | Medium | Task 9's `--from` wording ("exactly as the brief names it") cannot be followed by Task 2's rules | PLAN:52, 155 |
| M5 | Medium | No check of the folders above the kept-copy folder, so a link at `.dev/run-contracts` passes keep and `--check` but not the sweep | PLAN:52, 65, 96 |

Notes N1 to N17 are in merged-output.md. Medium and Note findings are follow-up candidates and are not repaired by the remediation route.

## Open points

- DP-3 (M1) grade: reviewer 2 and its advocate hold Blocking; the other two reviewers and advocates hold Medium. Settled as Medium (the layout that triggers it is not how Orca places worktrees, and Task 10 stops blocked on a miss).
- Not verified: whether Orca keeps the worktree path and a settled outcome after the worktree is removed.

## What this run did not do

- The merge was done inline, not by the `merge-executor` agent. The reverse-order scoring pass was not run. The judge is the same model class as one debater (`judge_class_not_distinct`). `.dev/reflect/runs.jsonl` was not appended.
