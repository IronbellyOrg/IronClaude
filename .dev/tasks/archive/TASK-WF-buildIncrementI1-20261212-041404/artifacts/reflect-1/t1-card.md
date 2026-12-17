# T1 reflection card (UC-1, pre-execution)

Spec: ./source.md (one-paragraph build request; no requirement IDs). Plan: ./TASK-WF-buildIncrementI1-20261212-041404.md (30 tasks, 8 phases). Driving design: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (sections 5 to 15) and `merged-requirements.md`.

## Coverage (Step 1B)

- Pass 1 (regex IDs): 0 parsed requirements (the source has no R-, REQ-, SPEC- or T- tokens).
- Pass 2 (inference): 20 quote-pinned rows INF-001 to INF-020, each a verbatim span of `source.md:1`. Matrix and containment results: `artifacts/coverage-matrix.json`.
- Deterministic containment (single best task, threshold 0.6): 14 of 20 matched, `coverage_pct_union` 0.70, `S_dev_density` 0.30. The 6 unmatched rows are INF-002, INF-007, INF-011, INF-015, INF-018 and INF-020. Reading them against the plan: INF-002 (the I-1 builds list) is delivered across Tasks 10, 11 and 12 (plan lines 128-160); INF-007 (run folder, rulings, state, resume, lock) across Tasks 4, 6 and 7 (plan lines 60-103); INF-011 (the review loop) across Tasks 16 and 17 (plan lines 197-216); INF-015 (not building I-2, I-3, ClickUp) and INF-018 (no branch name typed) and INF-020 (the scope pointer) are Constraints (plan lines 19-27) with enforcement in Task 28's `check_no_literals` (plan lines 23 and 332). So the six misses are multi-task or constraint rows, which a single-task containment rule cannot match; they are not dropped requirements.
- `coverage_degraded: parsed-sparse` (inferred 20 > parsed 0), so no Tier-1 stop may fire.

## Deviations and gaps found against the design

- G1 (sequencing): Task 16 builds the `plan` review candidate as `PLAN.md` followed by `apply-plan.tsv` (plan line 201), and the design's plan hash covers `apply-plan.tsv` (design-spec.md:621). But Task 23 creates `apply-plan.tsv` only at wave 10, after wave 9 (plan lines 272-281; design-spec.md:453), and Task 25 requires the review to be current when `brief` runs. Nothing in Tasks 16, 17, 23 or 25 says when `plan-writes` first runs relative to the wave 9 review, so a review of the plan target would either have no `apply-plan.tsv` to quote or go stale at wave 10 (`E-ITER-REVIEW-STALE`).
- G2 (tool list): Task 28 lists `Skill` in `allowed-tools` (plan line 332) although I-1 builds neither Skill call (publish is wave 12, ClickUp call is I-3). This follows design section 13 R11 but gives I-1 a tool it never uses.
- G3 (agent body): Task 11 says the agent serves five prompt kinds including re-check (plan line 143), but no task builds `prompt-recheck.md` (wave R is not built). The agent body will name a prompt template that does not exist in I-1.
- G4 (size): Tasks 23 and 25 each carry many rules in one task; a reviewer of one task sees a large body. Not a defect against the source; a risk for per-task review.
- G5 (judgment left open): Task 11 leaves the `model:` value to the implementer (the design calls it UNVERIFIED and settled at build); acceptance names the test that decides it.

## Self-scores (before blind calibration)

- Citation grounding 0.85, coverage completeness 0.70, deviation-classification clarity 0.80, risk surface coverage 0.80, recommendation actionability 0.85.

## Recommendations

- R1: Add to Task 16 and Task 23 an explicit order for `plan-writes` relative to `prepare qa --target plan` (name which verb runs first and what the review candidate holds), citing design-spec.md:607 and merged-requirements.md:773 and 779.
- R2: Add to Task 11 an acceptance line that the agent body names only prompt kinds whose templates exist in I-1.
