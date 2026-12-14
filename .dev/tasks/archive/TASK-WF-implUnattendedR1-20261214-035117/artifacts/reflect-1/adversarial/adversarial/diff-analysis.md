# Diff Analysis: reviewer-card Comparison (plan review of TASK-WF-implUnattendedR1-20261214-035117)

## Metadata
- Generated: 2026-12-14
- Variants compared: 2 (Variant A = variant-1-original.md = reviewer 1 card, haiku class, calibrated C=0.78; Variant B = variant-2-original.md = reviewer 2 card, opus class, calibrated C=0.85)
- Focus areas: correctness, coverage, deviation-classification
- Total differences found: 11 diff points (structural 3, content 4, contradictions 3, shared assumptions promoted 1); 9 unique contributions listed separately
- Categories: structural (3), content (4), contradictions (3), unique (9), shared assumptions (2 surfaced, 1 promoted)

Taxonomy tags (AD-5): L1 surface, L2 structural, L3 state-mechanics (guard / boundary / state / transition signals; L3 wins over L2 over L1).

## Structural Differences

| # | Area | Variant A (reviewer 1) | Variant B (reviewer 2) | Severity | Level |
|---|------|------------------------|------------------------|----------|-------|
| S-001 | Grade spread | 2 findings, both Blocking | 10 findings: 1 Blocking, 6 Medium, 3 Note | Medium | L1 |
| S-002 | Consequence wording | `consequence` is a repair instruction plus a named fixture | `consequence` names the affected action and the grade basis ("Blocking (Decision). Affected actions: ...") | Low | L1 |
| S-003 | Evidence trail | Scope lists areas checked; cites ledger.md rows 153-164 and plan lines; no per-claim re-read list | Scope traces M-1 to M-14 to tasks, lists files re-read, and lists five unverified items | Medium | L2 |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Task 5 preflight rule for "a blocked line" (plan line 106) vs resume row B (ledger.md:164) | R1-2, Blocking (Decision): a blocked line after a retry record is row B and must run the retry ladder, so preflight must not return operator-review-not-run | R2-F5, Medium: same defect, harm "limited for row B" because the freeze rule already treats a last blocked record as frozen | High | L3 |
| C-002 | Writer input and output when no readable source or plan exists (Task 3 line 72 vs Task 7 line 138) | R1-1, Blocking (Missing): `write` requires `--plan` and `--tasks-total`; Task 7 requires a contract for every early refusal, including E-NO-SOURCE and E-SOURCE-MISSING | Not raised. Scope says M-3 is delivered in Tasks 3, 4 and 7 | High | L3 |
| C-003 | Attended-path refusal for `--report-dir`, `--plan-review`, `--plan-only` (UI-02, source.md:31) | Not raised | R2-F1, Blocking (Decision): the refusal text lives only in `parse`, which runs only from refs/unattended.md, loaded only when `--unattended` is present | High | L3 |
| C-004 | E-PLAN-CHANGED boundary in the preflight (Task 5 line 110 vs managed-workspace.md:44, SKILL.md:48) | Not raised | Part of R2-F5: a differing hash before the first start line is re-pinned, not stopped; the `source_sha256` pin is also omitted | Medium | L3 |

## Contradictions

| # | Point of conflict | Variant A position | Variant B position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the contract-on-every-outcome requirement (UI-06, with M-2 plan input) delivered by the plan? (Erratum from debate: the card cites M-3, which is the blocked-explanation text; the real conflict is M-2 `--plan`/`--tasks-total` vs UI-06/UI-07) | R1-1: Task 3 `write` cannot take a refusal with no readable source | Scope: "M-3: Tasks 3, 4 and 7 ... delivered in substance" (accurate for M-3; silent on the M-2 conflict) | High |
| X-002 | Grade of the row-B preflight defect | Blocking (Decision) | Medium (limited harm) | Medium |
| X-003 | Completeness of the card's defect list | Scope: "Two remaining defects affect required refusal reporting and preflight results" | Finds a further Blocking defect in refusal reporting (R2-F1) and five Medium defects | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | B | R2-F2: no instruction for `parse` returning `unattended: false` (quoted switch) | Low |
| U-002 | B | R2-F3: check-dir "parent of" misses deeper ancestors | Medium |
| U-003 | B | R2-F4: check-dir has no stated checkout-root source (no git command allowed) | Medium |
| U-004 | B | R2-F6: three staging sentences not named as replaced in refs/unattended.md | Medium |
| U-005 | B | R2-F7: the SKILL.md:NN ban covers only one file name; test_task_workspace_lifecycle.py bans five | Medium |
| U-006 | B | R2-F8 (Note): key sets disagree across Tasks 3, 4 and 5 | Low |
| U-007 | B | R2-F9 (Note): Task 2 re-run criterion cannot fail with a stub verifier | Low |
| U-008 | B | R2-F10 (Note): thin spec spans (safety-scan values, M-2 hash statement, implement.md Boundaries line) | Low |
| U-009 | A | R1-1 (also C-002): writer contract for refusals before source resolution | High |

## Shared Assumptions

Agreement points scanned: both cards (a) cite plan line 106 and ledger.md rows P, B as the standard for the preflight, (b) accept that Tasks 1 to 4 deliver the helper in substance, (c) treat spec UI-06 as requiring a contract on every outcome.

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|-------|------------|------------------|----------------|----------|
| A-001 | Spec UI-12 (rows P and H only) outranks the looser spec acceptance line 177 ("ends in `halt` or `blocked`") as the standard for the preflight | Both cards grade the plan line against ledger.md rows and UI-12, not against line 177 | STATED (both cite source.md:91) | No |
| A-002 | The plan text must itself carry every required behaviour; a gap an implementer could plausibly fill from the spec still counts as a plan defect | Both cards grade plan-text omissions (R1-1, R2-F1, R2-F2 to R2-F7) as defects | UNSTATED | Yes |

### Promoted [SHARED-ASSUMPTION] points

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-002 | Plan-text self-sufficiency is the test for a Blocking "Missing" grade | Decides whether R1-1 and R2-F1 stand as Blocking or drop to Medium | Open for debate |

## Summary
- Total structural differences: 3
- Total content differences: 4
- Total contradictions: 3
- Total unique contributions: 9
- Total shared assumptions surfaced: 2 (UNSTATED: 1, STATED: 1, CONTRADICTED: 0)
- Total diff points for convergence (S + C + X + promoted A): 11
- Highest-severity items: C-001, C-002, C-003, X-001
