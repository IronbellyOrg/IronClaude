# T1 reflection card (UC-1, pre-execution), regenerated plan

Spec: ./source.md (the first request plus a "Revision 1" section that lists blocking findings B-1 to B-10, nine Medium repairs and Notes). Plan: ./TASK-WF-buildIncrementI1-20261212-050455.md (30 tasks, 8 phases). Driving design: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (sections 5 to 15 give the rules; section 15 is the I-1 row).

## Coverage (Step 1B)

- Pass 1 (regex IDs): 0 parsed requirements (the source has no R-, REQ-, SPEC- or T- tokens; `B-1` to `B-10` and `I-1` to `I-3` do not match the pattern).
- Pass 2 (inference): 50 quote-pinned rows INF-001 to INF-050, each a verbatim span of `source.md` (INF-001 to INF-020 are spans of line 1 as in the first run; INF-021 to INF-050 are spans of lines 5 to 30). Matrix and containment results: `artifacts/coverage-matrix.json`.
- Deterministic containment (single best task, threshold 0.6): 42 of 50 matched, `coverage_pct_union` 0.84, `S_dev_density` 0.16. The 8 unmatched rows are INF-002, INF-007, INF-015, INF-018, INF-021, INF-030, INF-033 and INF-049. Read against the plan: INF-002 and INF-007 span several tasks (10, 11, 28, 29 and 4, 6, 7), INF-015 and INF-018 are Constraints (plan lines 19 and 23), INF-021 is the meta request, INF-033 is in Task 28 (plan line 335, paraphrased), INF-049 is in Task 26 (plan line 313). INF-030 (the result file records the `move` reading) has no task that owns the result file: see G1.
- `coverage_degraded: parsed-sparse` (inferred 50 > parsed 0), so no Tier-1 stop may fire.

## Repairs of the first review, checked against the plan text

- B-1 order: Tasks 20 and 21 (`live`, `plan-writes`) now precede Tasks 23 and 24 (review); Task 4 lists `apply-plan.tsv` as a wave 9 input; Task 23 refuses with `E-ITER-LIVE-STALE` (plan lines 67, 280, 283). Repaired.
- B-2 ledger: Task 23 computes, records and prints the ledger path and never creates it (line 280). Repaired. Engine facts hold: `merge_cmd.py` creates the ledger at round 1 (`led.new_ledger`) and the ledger group has `revise`, `defer`, `verdict`, `capture`.
- B-3 `--base`: Task 28 states the protocol test holds no `--base` case (line 335). Repaired.
- B-4 `move`: Constraints line 27, Task 6, Task 16, Task 21 give one reading (kind recorded, `moved` reason kept, no Iteration row). Repaired as an interpretation; its recording place is G1.
- B-5 unbuilt-wave lines: Task 1 data list, Task 8 writes them, Task 4 end checks, Task 26 escalations, test on a real run in Tasks 8 and 26. Repaired.
- B-6 key, count and name rule: Task 28 (line 335) with a paired negative; Task 23 points at Task 28 (line 284). Repaired.
- B-7 planned backlog: Task 21 causes and acceptance, Task 25 brief. Repaired.
- B-8 already approved: Task 21 line 257 and acceptance line 260. Repaired.
- B-9 brief refusals: Task 25 names `E-ITER-LIVE-STALE`, `E-ITER-REVIEW-STALE`, and the exit 5 `E-ITER-REVIEW-CAP` wait, one test each (lines 302 and 305). Repaired.
- B-10 replay prerequisites: Task 27 (line 324). Repaired.

## Gaps found

- G1 (result file): the plan says the result file records the `move` reading (line 27), the status-verb choice (line 313) and the first-build line counts (line 339), but no task creates or owns a result file, names its path, or tells the implementer which file it is; the only similarly named file in the plan is `templates/build/result.md` (Task 26), a different thing.
- G2 (forward reference): Task 15 (line 192) says `ends_4()` also requires "the links review ledger of Task 24" and names an interim check "until Task 24 exists", so an implementer of Task 15 builds a check that Task 24 must then change; neither task says which file or function holds the interim form.
- G3 (kinds): Task 21 says `apply-plan.tsv` carries one row per write intent "of the ten kinds" and in the same paragraph that `blocked-by` kinds are never planned in I-1; the I-1 row of design section 15 says `plan-writes` "for all ten kinds". The reading is plausible (the config refuses the two blocked-by switches until I-3) but is not stated as a decision.
- G4 (size): Tasks 21, 23, 25 and 28 each carry many rules in one task; a task of that size is hard to review alone. Not a defect against the source.

## Self-scores (before blind calibration)

- Citation grounding 0.85, coverage completeness 0.80, deviation-classification clarity 0.80, risk surface coverage 0.80, recommendation actionability 0.85.

## Recommendations

- R1: Add to the Constraints a sentence that names the result file (`.dev/brainstorms/20261209-iteration-planning-skill/result-build-i1.md`, written by the implementing session, not a shipped file) and the three facts it must record.
- R2: State in Task 15 and Task 24 where the interim `ends_4()` lives and that Task 24 replaces it.
