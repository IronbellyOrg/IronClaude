# Diff Analysis: reviewer-card Comparison

## Metadata
- Generated: 2026-12-17T14:40:00Z
- Variants compared: 2
- Total differences found: 18
- Categories: structural (3), content (5), contradictions (3), unique (4), shared assumptions (3 promoted of 5)

## Structural Differences

Variant 1 = `reviewer-1-card` (reviewer-1-card.yaml; header: persona analyzer, model_class sonnet). Variant 2 = `reviewer-2-card` (reviewer-2-card.yaml; header: persona qa, model_class haiku). Both inputs are YAML-headed markdown, not pure `.md`; loaded as `variant-1-original.md` and `variant-2-original.md` (warning logged: non-markdown input type).

Finding map used throughout: V1 = {F1 statusline note, F2 runtime checks, F3 Task 5 vs Task 4 scope, F4 full suite/lint/sync, F5 Task 2 vs Task 3}; V2 = {F1 full suite/lint/sync, F2 runtime checks, F3 coverage matrix omits backed-up migration}. Overlaps: V1.F4 ~ V2.F1; V1.F2 ~ V2.F2.

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card layout | `## Audit` prose (verified facts, 5.3.3 hook lead) then `## Findings block` only | Title, persona, explicit `**Verdict**: FAIL`, `## Audit`, `## Deviations` table, `## Notes`, then `## Findings block` | Low | L1 |
| S-002 | Overall verdict field | No explicit verdict line; verdict only derivable from findings (0 blocking) | Explicit line 8: "FAIL, two blocking findings" | Medium | L2 |
| S-003 | Dual representation of findings | Single representation (findings-v2 only) | Two representations that disagree in scale and location: table uses MEDIUM/LOW and Drift with `Plan:45-48`/`Plan:71-76`/`Brief:16-36`; block uses MAJOR/MINOR and `missing-requirement`/`other` | Medium | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|-------------------|-------------------|----------|-------|
| C-001 | Remedy framing for the runtime-check gap (REQ-1252004/005) | V1.F2: the gap is that nothing makes the final report mark the two requirements "unverified at runtime"; coverage slice wrongly marks them covered; accepts source reading as the plan's method | V2.F2: the plan replaces a required live-session validation with source reading and permits `not checked`, so it can finish without verifying the behavior; the remedy is actual verification | High | L3 |
| C-002 | Grounding depth | Read live files: confirms plan line numbers (defaults line 15, test lines 138/205, guide 451/452/609, CHANGELOG 5/7), reads `apply_settings_defaults` 346-364, and reads cached 5.3.3 hooks with line numbers | Read plan and source (and its brief) only; "No commands, tests or plugin hooks were run" | Medium | L2 |
| C-003 | Coverage-matrix audit scope | Audits the plan against requirements; mentions the coverage slice only inside F2/F4 | Per qa persona, audits the coverage matrix against the spec body and reports a missing inferred requirement (F3) | Low | L2 |
| C-004 | Deviation classification | Uses findings-v2 categories only (missing-requirement, unpassable-check, contradiction); no post-execution taxonomy labels | Deviation table labels all three items "Drift" (a post-execution category of the 4-way taxonomy) for a pre-execution plan audit, while the findings block calls the same items `missing-requirement` / `other` | Medium | L2 |
| C-005 | Card identity metadata | Header `model: claude-sonnet-5-5`; self-report `claude-gw-tier1b[1m] (Claude, ...)` | Header `model_class: haiku`, `model: claude-haiku-5-5`; self-report "OpenAI GPT; exact model identifier is not available" | Medium | L1 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Level |
|---|-------------------|-------------------|-------------------|--------|-------|
| X-001 | Overall plan verdict | Zero findings with `"blocking":true`, so the card implies PASS | Line 8 "**Verdict**: FAIL, two blocking findings" | High | L2 |
| X-002 | Blocking status of the full suite / lint / sync omission (source.md:16) | V1.F4: `"severity":"MINOR","blocking":false`, `"category":"missing-requirement"` | V2.F1: `"severity":"MAJOR","blocking":true`, `"category":"missing-requirement"`, refs `INF-005` | High | L3 |
| X-003 | Blocking status of the runtime-check gap (REQ-1252004, REQ-1252005) | V1.F2: `"severity":"MAJOR","blocking":false`, "consumer-unknown" | V2.F2: `"severity":"MAJOR","blocking":true` | High | L3 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 (F1) | Guide lines 517-524 (statusline one-time note) are not covered by Task 4's three sections or Task 5's change list; in the 5.3.3 lead `activate()` exits on `off` before the statusline nudge, so the paragraph likely goes stale | High |
| U-002 | Variant 1 (F3) | Task 5 (plan line 91) asserts bare `/ponytail` switching on at `full` under `off`, and `/ponytail full`/`ultra`, but Task 4 (line 74) records evidence for only three behaviors, so Task 5's own "no sentence stronger than the evidence" check cannot be applied cleanly | Medium |
| U-003 | Variant 1 (F5) | Task 2 acceptance (line 46) "no other assertion in the file changes" conflicts with Task 3 (lines 50-61) adding a new test with assertions to the same file | Low |
| U-004 | Variant 2 (F3) | The coverage matrix's inferred list (brief lines 16-36) omits source.md:14's "optional backed-up migration"; the plan already covers it (line 92), so it is a coverage-record defect only | Low |

## Shared Assumptions

Agreement points scanned: both cards agree Tasks 1-3 and 5-6 cover REQ-1252001/002/003/006; both agree the plan's line citations into source.md are accurate; both agree the full suite/lint/sync are not run by any task; both agree no task starts a fresh Claude session.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | V1.F4, V2.F1, V2.F3 all cite source.md:14 or :16 as a requirement | Lines inside the source's "Effort breakdown (worker estimate, not measured)" block carry requirement force comparable to the quoted acceptance criteria REQ-1252001..006 | UNSTATED | Yes |
| A-002 | V1.F4, V2.F1 treat the omission as a plan gap | The executor that runs this plan (`/sc:implement`) does not itself run a full suite, lint and sync gate at completion, so naming them in a task is the only way they happen | UNSTATED | Yes |
| A-003 | X-002/X-003 disagree on `blocking` with no shared rule | A shared meaning of `blocking` in a pre-execution review (for example: the plan as written cannot satisfy a source acceptance criterion); the brief only says "a MINOR finding is never blocking" | UNSTATED | Yes |
| A-004 | V1 audit line 11, V2 audit line 14 | `apply_settings_defaults` adds only absent keys, so REQ-1252006 needs no code change | STATED (V1 line 11) | No |
| A-005 | V1 lines 15-20, source.md:16 | The pinned v5.4.0 hooks behave like the cached 5.3.3 lead for `off` mode | STATED (V1 calls 5.3.3 "a lead only"; source.md:16 "Assume the pinned plugin already supports off mode") | No |

Promoted [SHARED-ASSUMPTION] points:

| A-NNN | Assumption | Source Agreement | Impact | Status | Level |
|-------|------------|------------------|--------|--------|-------|
| A-001 | Estimate-block lines (source.md:12-16) are requirements | V1.F4, V2.F1, V2.F3 | Decides whether X-002 and U-004 are requirement gaps at all | Open for debate | L2 |
| A-002 | Executor runs no final full-suite/lint/sync gate unless a task names it | V1.F4, V2.F1 | Decides whether X-002 can be blocking (a validation guard may already exist outside the plan) | Open for debate | L3 |
| A-003 | Shared definition of `blocking` for a pre-execution review | X-002, X-003 | Decides the merged verdict | Open for debate | L3 |

## Summary
- Total structural differences: 3
- Total content differences: 5
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Convergence denominator (S + C + X + A): 3 + 5 + 3 + 3 = 14
- Highest-severity items: C-001, X-001, X-002, X-003
- Taxonomy coverage: L1 = S-001, S-003, C-005; L2 = S-002, C-002, C-003, C-004, X-001, A-001; L3 = C-001, X-002, X-003, A-002, A-003
- Similarity check: 18 differences across 8 findings in total; well above the 10% threshold, so the debate runs.
