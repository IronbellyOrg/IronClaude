```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: null            # not computed: blind calibration was not run (see Degraded components)
citations_total: 11
citations_revalidated: 6               # orchestrator re-Read of the findings that drive the repair
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: null
coverage_undefined: true               # the spec has no labeled IDs (zero parsed requirements); routed straight to Tier 2
finding_counts: {blocking: 11, label_high: 0, medium: 6, note: 1}
```

# Plan review (UC-1): increment C-1 of the iteration ClickUp skill

Plan: `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-140843/TASK-WF-buildIncrementC1-20261214-140843.md` (30 tasks, 6 phases). Spec: `.dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-140843/source.md`. Run folder: `.dev/reflect/pre-buildIncrementC1-20261214142856/`.

Verdict: FAIL. 11 distinct blocking findings, 6 Medium, 1 Note. The routing rule gives `regenerate` (4 or more blocking).

## Degraded components (said plainly)

- No blind calibration (`confidence-calibrator` not run); `confidence_calibrated` is null. Tier 2 was forced by `coverage_undefined`, not by a score.
- No adversarial debate: `merge_method: single-reviewer-fallback`, `fallback_path: F2` by the orchestrator's choice for cost (the review is advisory); the two cards were merged as a deduplicated union, findings kept exactly as graded by their reviewers.
- Evidence validator not run (`evidence_validator_ran: false`); the orchestrator re-Read the evidence for seven findings (two environment claims by running them) and found no unfounded citation.
- Executor class not resolved; codegraph index stale (Grep and Read only); the panel engine was not used (the gateway model ids fall under rule D4), the legacy rotation ran with two reviewers (sonnet class, haiku class). `t2_model_class_diversity: degraded`.
- Brief grounding hunks were file ranges for the reviewer to Read, not pasted excerpts.

## Findings (merged, graded as the reviewers graded them)

| Id | Grade | Source | Claim | Orchestrator check |
|---|---|---|---|---|
| B1 | Blocking (Decision) | R1.F1 | New fixtures in `TD/fixtures/recorded/` are scanned by the C-0 test `scan_fixtures` (must be indexed, strict id rule; the shape file text "2026-12" is refused) | Read `test_api_facts.py:191-227`: confirmed |
| B2 | Blocking (Decision) | R1.F2 | The two skills' `lib` packages collide when both test folders run in one process; no task fixes it | Reproduced: collecting both folders fails at `test_api_facts.py:513` with `No module named 'lib.clickup_api'` |
| B3 | Blocking (Decision) | R1.F3, R2.F5 | Task 1 pins "three waits and four findings"; the design says two waits and mixed kinds for two codes | Read `design-spec.md:797-798`: confirmed |
| B4 | Blocking (Decision) | R1.F4 | Task 19 omits the rule for imported items (unchanged unless issue set or person differs); Task 22 rests on it | Read `design-spec.md:563`: confirmed |
| B5 | Blocking (Decision) | R1.F5 | Task 28's no-literal scan fails on existing C-0 files (`api-surface.json` names "IronFlow"; the I-1 deny list holds it) | Read both: confirmed |
| B6 | Blocking (Decision) | R2.F1 | The worker interface is built against a fake because I-1's `worker` verb lacks the design's step interface; the design says C-1 starts after that change merges | Read `iterplan.py:787-896`: the mismatch is real; the request orders the build now (see Orchestrator note) |
| B7 | Blocking (Decision) | R2.F2 | Task 23 replaces a failing facts guard with an exception table | The table is the plan's own departure; the request orders a fixtures-only build (see Orchestrator note) |
| B8 | Blocking (Missing) | R2.F3 | No acceptance runs the full preview flow on a real I-1 planning run | Task 6 only conditionally checks it: confirmed |
| B9 | Blocking (Decision) | R2.F4 | Task 22 lets the real-files comparison be skipped | Confirmed in the plan text |
| B10 | Blocking (Decision) | R2.F6 | Task 19 says a changed ruling changes "the digest of the changed file only"; `preview.md` is bound into every kind | Read `design-spec.md:698-700,723`: confirmed |
| B11 | Blocking (Missing) | R2.F7 | No task builds the read-only drift tests (`test_drift.py`) | Confirmed: the file appears in no task |
| M1 | Medium | R1.F6 | `E-CLK-NO-DUE-DATE` unreachable: condition 3 of the intake test already requires the end date | not re-checked |
| M2 | Medium | R1.F7 | "project `.claude`" lookups have no stated root; Task 30's sync breaks the "absent" cases | not re-checked |
| M3 | Medium | R1.F8 | Task 6 needs `clean_title`, first built in Task 10 | not re-checked |
| M4 | Medium | R1.F9 | Task 18 does not say which input files the worker gets (I-1 writes no `handoff/features`) | not re-checked |
| M5 | Medium | R1.F10 | Task 15 omits two S0 refusals (approver mismatch, person with no `people` entry) | not re-checked |
| M6 | Medium | R1.F11 | Task 28's command uses `-x` with a known failing test | not re-checked |
| N1 | Note | R1.F12 | `--refresh` named in Task 16; "only calls" wording; dash escapes in `jargon.json`; the `BUILT_VERBS <= verb_table` assertion; `writer.lock` and reconcile built though listed out of scope | not re-checked |

Orchestrator note on B6 and B7 (stated so no reader treats them as settled): the request that started this build says I-1 is "merged into this branch; C-1 calls its worker verb" and that C-1 "runs on fixtures", and orders the build now. The design's two start conditions (the planning change merged; C-0's reads recorded) are not met by the built code. Whether to build anyway is the owner's call and the request already made it; the plan must say so openly and keep the integration marked UNVERIFIED. The grades above are the reviewers', unchanged.

## Inferred requirements (Pass 2)

18 rows, listed in `t1-card.md`; 17 map to tasks; INF-018 ("Do NOT open a pull request") is a run instruction by design. No row was dropped.

## Rounds 2 and 3 (after the first review)

- Route for 11 blocking findings: `regenerate` (once). The new package `TASK-WF-buildIncrementC1-20261214-144748` (31 tasks; a new Task 1 isolates the two skills' `lib` packages) was reviewed again (review 2 of 3, `rereview-1/rereview-card.yaml`): B1 to B7 and B9 to B11 resolved, B8 open, one new blocking finding (N1), 4 Medium, 2 Note.
- Route for 2 blocking findings: `surgical`. The restricted reviser repaired B8 and N1 on a copy; the checkout digest, the review report and the original plan hash were unchanged before and after; the repair was placed as `TASK-WF-buildIncrementC1-20261214-150147` and the previous package archived.
- Review 3 of 3 (`rereview-2/rereview-card.yaml`): B8 resolved, N1 resolved, one new Medium finding (M1), no blocking finding. Final counts: blocking 0, medium 1, note 0. Verdict: scoped PASS (changed lines plus prior blockers). Medium findings N2 to N5 (round 2) and M1 (round 3) are follow-up candidates and were not repaired, as the protocol says.
- Still degraded: no blind calibration, no adversarial debate, no evidence-validator agent in any round; the rounds 2 and 3 reviewer was one sonnet-class reviewer.
