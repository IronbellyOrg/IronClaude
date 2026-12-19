---
card: t1-reflection-card
mode: pre
spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md
tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md
claim_class: static_defect
evidence_class: source_static
verdict_direction: AFFIRM
self_reported_confidence: 0.88
---

# Tier 1 reflection card (UC-1, advisory)

## Coverage and acceptance section

Requirement extraction: Pass 1 found 0 labeled IDs (the spec has no R-/REQ-/SPEC- tokens). Pass 2 found 4 quote-pinned requirement-shaped rows (INF-001 to INF-004). Parsed 0, inferred 4, so the parse-density guard fires: `coverage_degraded: parsed-sparse`.

| Row | Source | Quote (verbatim, spec line) | Match (containment >= 0.6) |
|---|---|---|---|
| INF-001 | inferred | "The test drives the handoff and adoption helpers through a lost `worker-start` reply (the adoption row is marked `uncertain`) and then a second coordinator wake." (source.md:11) | Task 1, plan lines 30-35 (ratio about 0.8) |
| INF-002 | inferred | "It must show that no second start happens for the issue and that recovery finds the Dispatch through the adoption row and the `by-dispatch/<dispatch_id>` pointer." (source.md:11) | Task 2, plan lines 49-54 (ratio about 0.7) |
| INF-003 | inferred | "No new code is added unless the test finds a gap, and no second per-issue store may be added (the adoption row is the one record)." (source.md:11) | none by the rule (best: Task 1, about 0.58, just under 0.6). The plan's Constraints carry it (plan lines 19-20), but Constraints is not a task item |
| INF-004 | inferred | "simple, with a stated acceptance criterion (the test shows no second start and recovery through the adoption row and the by-dispatch pointer)" (source.md:7) | Task 2, plan lines 56-60 (ratio about 0.8) |

- coverage_pct (parsed-only): null (no parsed rows).
- coverage_pct_union: 0.7500 (3 of 4). unmapped_requirements_union: [INF-003] (a matcher-threshold miss; the plan's Constraints section states the same requirement).
- S_scope: 2 tasks. S_domains: 1 (tests). S_dev_density: 0.25 (1 of 4 unmapped; no missing implementations, no abstract symbols).
- Spec items the plan covers beyond the matrix: the file named by the cheatsheet (tests/issue_pipeline/) and the H6 to H9 duties (src/superclaude/core/WORKER-CONTRACT.md:431-434, re-Read) are used in plan lines 21 and 30 and 49.

## Root-cause and deviation section

- No deviation exists in UC-1 (no code diff). Plan-versus-source checks that held on re-Read: `adopt_create` refuses an existing reserved or uncertain row with `uncertain-launch` and a started row with `already-started` (src/superclaude/cli/issue_pipeline/approval_record.py:235-265); `adopt_mark` allows reserved to uncertain, uncertain to started, and refuses started to started with `bad-move` (approval_record.py:268-298); a second `start-reserved` mark carrying execution keys is refused as `execution-key-misplaced` (src/superclaude/cli/issue_pipeline/handoff.py:475-481, 581-612); the pointer is written by the `coordinator-agent-started` mark (handoff.py:642-643) and holds only the handoff id (handoff.py:548-578).
- Possible scope note: the source says "one fault test" (source.md:11); the plan adds two test functions that share one helper (plan lines 30 and 49). One scenario in two functions, same file; no new behaviour.
- Possible plan gap: the second-wake path in the real coordinator skips H5 to H8 and goes to H9 (src/superclaude/core/WORKER-CONTRACT.md:429); the plan's Task 1 additionally calls `adopt_create` and a second mark, which are stricter than the coordinator's own path but still true refusals.

## Structural and tech-debt section

- The plan adds one new test file and no source file (plan line 19). Self-contained helpers copy the pattern of test_handoff_crash.py:19-74, which is the repo's own convention (no shared conftest helper is imported).
- Task 2 depends on Task 1 through a shared in-file helper (plan lines 47-49); the dependency ordering is valid (lower K only).
- Known limit: the approvals directory check counts `adoption-*.json` files and relies on the file naming in `_adoption_path` (approval_record.py, name seen in tests/issue_pipeline/test_approval_record.py:219).

## Recommendations

- Keep the plan as written. Optional (Note): add one line to Task 1 or Task 2 saying the Constraints section carries the no-new-code and no-second-store requirement, so a coverage matcher can map INF-003.
