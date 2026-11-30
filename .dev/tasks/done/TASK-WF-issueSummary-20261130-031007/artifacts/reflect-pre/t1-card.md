# T1 card: reflect pre-execution coverage (Wave 1B/1C), issue 926 model swap

Scope: source.md versus the plan, bounded. Reads: source.md, the plan, `coverage-mapping.md`, `report-template.md`, plus Grep/Glob checks on the two packaged data files and `.dev/issues/926/`. No shell, tests, external calls or subagents. Plan and source were not edited.

## Stub (read this first)

```yaml
mode: pre
tier_reached: 1
verdict: PASS            # binary; FAIL only if a blocking finding exists. Blocking findings: 0
findings: {blocking: 0, medium: 2, note: 4}
confidence_calibrated: null   # not assigned here; calibrator-owned
coverage_degraded: parsed-sparse   # mechanical guard fired (see Routing signal)
parsed_total: 0
inferred_total: 47
union_total: 47
matched_union: 20
coverage_pct: null
coverage_pct_union: 0.4255
S_dev_density: 0.5745
coverage_json: artifacts/coverage.json
codegraph: {index_state: fresh, checked_at: "2026-11-30T03:14:57Z", used_as: lead_only, queried: false}
```

PASS means: no source requirement is contradicted by the plan, and every requirement the matcher left unmapped is either carried by a plan Constraint or acceptance criterion (20 rows) or is a real but non-blocking omission (7 rows, findings F1 to F4 below). The PASS is a content judgment. It does not override the mechanical routing signal below.

## Routing signal (not a plan defect)

- Neither file carries `R-`, `REQ-`, `SPEC-` or `T-` labels. A Grep with the exact `ID_REGEX` returned 0 matches in both files. Pass 1 therefore parsed 0 rows, all 47 rows are inferred, and the Step 1B.2b parse-density guard (`inferred_count > parsed_count`) fires by construction: `coverage_degraded: parsed-sparse`.
- `coverage_pct_union` is 0.4255 (20 of 47) and `S_dev_density` is 0.5745. The reference's escalation threshold is `> 0.20`, so the mechanical result points to Tier 2.
- Why the number is low: the plan compresses the source. Plan wording such as "named-ID-not-pin" or "tier slots/access" does not share 60% of its content words with the source's longer sentences. Of the 27 unmapped rows, 20 are carried by a named plan line (table below), 4 are orchestrator or PR-phase work outside the plan executor, and 3 are genuine omissions. Only the mechanical numbers are in `coverage.json`; the plan-support column is my reading, not matcher output.
- The orchestrator decides routing. I am not lowering the mechanical result to match the PASS.

## Source-to-task coverage

Task items used by the matcher: Task 1 (plan lines 27 to 39) and Task 2 (lines 43 to 57). Plan Constraints are lines 18 to 23: C1 line 18, C2 line 19, C3 line 20, C4 line 21, C5 line 22, C6 line 23. Source line numbers are `source.md:N`.

### Matched by containment (20)

| ID | src | Task | ratio | Note |
|---|---|---|---|---|
| INF-001 | 11 | Task 1 | 0.7143 | swap pair, positions kept |
| INF-002 | 11 | Task 1 | 0.6875 | update live targets, not frozen |
| INF-004 | 11 | Task 2 | 0.8750 | #915/#922 distinctions |
| INF-005 | 17 | Task 1 | 0.6923 | version advance over equal-version cache |
| INF-008 | 19 | Task 2 | 0.9167 | current membership vs dated history |
| INF-010 | 19 | Task 1 | 0.6000 | weak: generic words only; `GLM-5.3-Flash` is named in C2 (line 19), not in Task 1 |
| INF-011 | 20 | Task 2 | 0.6429 | README/live7 descriptions |
| INF-013 | 21 | Task 2 | 0.6000 | weak (threshold); retry mirror consistency is stated in Task 2 AC1 (line 54) |
| INF-015 | 23 | Task 1 | 0.7895 | alias policy tests |
| INF-016 | 25 | Task 1 | 0.6250 | golden refresh (weak-ish; Task 1 line 33 states it exactly) |
| INF-017 | 26 | Task 1 | 0.8333 | frozen unchanged |
| INF-021 | 30 | Task 2 | 0.8000 | no routing code (AC4 line 57) |
| INF-025 | 38 | Task 2 | 1.0000 | maximum context UNVERIFIED |
| INF-029 | 40 | Task 1 | 0.7692 | focused checks list |
| INF-030 | 40 | Task 1 | 0.6875 | old+new IDs in fake catalog |
| INF-031 | 40 | Task 1 | 0.7778 | refresh only live golden |
| INF-032 | 40 | Task 2 | 0.7333 | sync-dev, verify-sync, lint, full pytest |
| INF-034 | 40 | Task 1 | 0.8667 | the targeted pytest command |
| INF-040 | 50 | Task 2 | 0.7692 | preserve history, #935/#941 rules |
| INF-046 | 57 | Task 2 | 0.6875 | gateway-observations byte-for-byte, UNVERIFIED context |

### Unmapped by the matcher (27), with plan support read by hand

| ID | src | best ratio | Plan support (line) | Disposition |
|---|---|---|---|---|
| INF-003 | 11 | 0.5556 | C3 (20), C4 (21), Task 2 AC2 (55) | carried |
| INF-006 | 17 | 0.4545 | Task 1 AC1 "stable env slots" (36), C1 (18) | carried |
| INF-007 | 18 | 0.5000 | Task 1 AC1 (36), C1 (18) | carried |
| INF-009 | 19 | 0.4000 | C2 (19), Task 2 line 47 and AC1 (54) | carried |
| INF-012 | 21 | 0.4118 | Task 2 line 47, AC1 (54) | carried |
| INF-014 | 22 | 0.4545 | Task 1 line 31 (update fake catalogs; do not rewrite historical cases) | carried |
| INF-018 | 27 | 0.5556 | C1 (18), Task 1 line 31, Task 2 AC4 (57) | carried |
| INF-019 | 28 | 0.4667 | C2 (19), Task 2 AC1 (54), line 49 "no quality-score claim" | carried |
| INF-020 | 29 | 0.5000 | C2 (19), Task 1 AC1 (36); the capability-matrix file is not in any edit list | carried |
| INF-022 | 32 | 0.5556 | C6 (23), Task 2 line 51, AC4 (57) | carried |
| INF-023 | 38 | 0.5217 | C3 (20), C4 (21) | carried |
| INF-024 | 38 | 0.3077 | Task 2 line 49, AC2 (55) | carried |
| INF-026 | 39 | 0.3889 | C1 (18), Task 2 AC2 (55) | carried |
| INF-033 | 40 | 0.3333 | Task 2 line 51, AC4 (57); the plan is stricter (no "justified narrowing" allowance) | carried |
| INF-035 | 41 | 0.3125 | C3 (20), C1 "routing code" (18) | carried |
| INF-039 | 50 | 0.4444 | C1 (18), Task 1 AC1 (36) with literal `qwen4-max` | carried |
| INF-041 | 51 | 0.5455 | Task 1 AC2 (37), Task 2 AC2 (55), C3 (20) | carried |
| INF-042 | 51 | 0.3636 | C3 (20); "record in the pull request" is C5 (22) | carried |
| INF-044 | 53 | 0.1667 | C4 (21) | carried |
| INF-047 | 59 | 0.5238 | C2 (19), Task 2 AC4 (57) | carried |
| INF-027 | 39 | 0.5333 | none | F1 |
| INF-036 | 47 | 0.2941 | partial: C4 (21), Task 2 line 49 | F2 |
| INF-045 | 53 | 0.4545 | partial: same lines | F2 |
| INF-028 | 39 | 0.5000 | ownership differs from Task 2 line 49 | F3 |
| INF-037 | 47 | 0.4074 | PR step; C5 (22), Task 2 line 49 | F3 (PR phase) |
| INF-043 | 52 | 0.5263 | package part in Task 2 line 49; PR link is C5 (22) | F3 (PR phase) |
| INF-038 | 49 | 0.4444 | none | F4 |

## Grounded findings

Each finding names its consumer and the consequence of leaving it.

**F1 (medium). The #915 negative evidence is not a required content item of the combined record.**
- Source: INF-027 at `source.md:39` ("The inspected #915 pilot sent no GLM/Qwen smoke and checked no gateway availability; preserve that historical fact") and `source.md:52` (reuse that evidence, #926 owns the one combined observation). Plan: the required contents of `model-tier-check.json` in Task 2 AC3 (line 56) name issues, IDs, static checks, outcomes, windows and the Coder proposal, but not this fact. `#915` appears in the plan only inside "one combined #915/#922/#926 check record" (line 49).
- Consumer: readers of #915 and #922 who are told to rely on the one record. Consequence: without the fact, the record can be read as saying #915 observed the new models, or #915's pull request has no stated pilot status. Not blocking: the plan names `source.md` as its Source and AC3 does not forbid the addition.
- Smallest fix: add one required item to Task 2 AC3, "records that the #915 pilot sent no GLM-5.4 or Qwen4 smoke".

**F2 (medium). The Coder follow-up proposal has no required content.**
- Source: INF-036 at `source.md:47` and INF-045 at `source.md:53` (replace existing slots, short aliases and model order together; preserve unrelated order and windows; order per #924 decision 10). Plan: line 49 says only "Include the Coder follow-up proposal", and AC3 (line 56) says "the owner-filed Coder follow-up proposal". C4 (line 21) forbids claiming a deployed change.
- Consumer: whoever files the Coder issue, and the #924/#10554 workflows that read the record. Consequence: a proposal without the order rule can be filed or sequenced so the deployed slots and the package disagree, which is the exact risk the story is trying to avoid. Not blocking: nothing in the plan contradicts the source, and the detail is recoverable from `source.md`.
- Smallest fix: add the three source phrases to Task 2 AC3.

**F3 (note). Ownership of the combined check and the Decided block is stated two ways.**
- `source.md:39` says the orchestrator writes the combined check and appends the Decided block; `source.md:45` makes the append step 4 of the claim. The plan assigns `model-tier-check.json` to Task 2 (line 49) and says only to keep `926.md` decisions aligned. PR text (INF-037, INF-043) is after the executor by C5 (line 22).
- Consumer: the orchestrator. Consequence: risk of both or neither writing the record or the append. Non-blocking: the file location is unambiguous.

**F4 (note). Sequencing with the sibling stories is not in the plan.**
- `source.md:49` (INF-038): #915, #922 and #926 all edit `MODEL-TIERS.md` and `review-tiers.default.json`; one pull request or run in sequence. The plan's Task 1 and Task 2 edit both files and do not mention sequencing.
- Consumer: the owner at pull-request time. Consequence: merge conflicts or a lost edit between sibling pull requests. Handled outside the executor.

**F5 (note). New display labels are a plan decision, not in the source.**
- Plan AC1 (line 36) fixes "GLM 5.4 / Qwen 4 Max". The source says only "current labels" (`source.md:19`). The existing labels follow the same pattern: `ccsession-models.json:169` `"Qwen 3.8 Max"`, `:177` `"GLM 5.3"`; `review-tiers.default.json:20`. Consumer: picker display and label assertions in Task 1's tests. Consistent, so no action.

**F6 (note). Weak matches should not be read as strong evidence.**
- INF-010 and INF-013 sit exactly at 0.60, and INF-016 and INF-011 within 0.65. Their plan support is real (table above) but not demonstrated by the ratio. [INFERRED] If a stricter threshold is ever applied, these four would flip to unmapped without any change in the plan.

## Grounded checks that came out clean

- Evidence the plan copies exists: `.dev/issues/926/` contains `gateway-observations.json`, `accuracy-check.md`, `scout.md` and `analysis/analyze-ccsession-tag.md` (Glob). `.dev/issues/926/` is untracked and never staged, and Task 2 line 49 copies the evidence into the tracked package, which is the right direction.
- Version claim: `ccsession-models.json:3` is `"2026-11-11.1"`, matching the plan's "above `2026-11-11.1`" (line 29). `review-tiers.default.json:3` is `"1.2.0"`; the plan asks only to advance it.
- Old IDs are where the plan expects them: `ccsession-models.json:55,63` (profiles), `:141,142,149,153` (picker lists), `:169,177` (labels); `review-tiers.default.json:7,8,9` (tiers 2, 2b, 3), `:20` (labels), `:27` (classes). Current positions, which "same position" must preserve: `glm-5.3` is 2nd in tiers 2 and 2b and 1st in tier 3; `Qwen3.8-max` is 4th in tier 2, 3rd in tier 2b and 2nd in tier 3. (Locations and positions are from Grep output, not a full Read.)
- The Constraints separate configured windows from verified limits (C3, line 20), and keep Coder as coordination only (C4, line 21). Neither makes a quality or backend-identity claim.

## Explicit risk coverage

| Risk | Where the source raises it | Plan carrier | Covered |
|---|---|---|---|
| Equal-version cache masks the new bundle | `source.md:17` | Task 1 line 29, AC2 (37) | yes |
| Old metrics relabelled as new-model measurements | `source.md:19`, `:28` | C2 (19), Task 2 AC1 (54) | yes |
| Configured windows presented as verified limits | `source.md:11`, `:38`, `:51` | C3 (20), Task 1 AC2 (37), Task 2 AC2 (55) | yes |
| Absent context metadata confused with configuration | `source.md:38`, `:51` | Task 2 AC2 (55), AC3 (56) | yes |
| Deployed Coder change claimed | `source.md:11`, `:31`, `:53` | C4 (21), Task 2 line 47 | yes; proposal content thin (F2) |
| Named ID treated as a pin; evaluation validity | `source.md:39` | C1 (18), Task 2 AC2 (55) | yes |
| Response-reported identity read as backend or Agent proof | `source.md:38` | Task 2 line 49, AC2 (55) | yes |
| Frozen fixtures or golden altered | `source.md:26` | C2 (19), Task 1 line 33, AC4 (39) | yes |
| Retry mirror drift | `source.md:21` | Task 2 line 47, AC1 (54) | yes |
| Generated `.claude/` or `.dev/issues/` staged | `source.md:32` | C6 (23), Task 2 AC4 (57) | yes |
| Unrelated models disturbed (`GLM-5.3-Flash`, other Qwen) | `source.md:19`, `:29` | C2 (19), Task 1 AC1 (36) | yes |
| #915 pilot misread as new-model evidence | `source.md:39`, `:52` | none | no (F1) |
| Sibling pull requests collide on shared files | `source.md:49` | none | no (F4) |

## Not done, by design

- No self-assessed calibrated confidence, no tier decision, no evidence-validator pass over these citations (that is a later gate).
- No product, plan or source edits; no new probe, no gateway call, no Coder change requested.
- Ratios were hand-computed; see `coverage.json` `method.computation_note`.
