# Qualitative scoring, pass 2 (reverse order: V3, V2, V1)

Judge order: V3 first, then V2, then V1. Columns stay V1, V2, V3. Rubric: 30 binary criteria, Claim-Evidence-Verdict.

## Completeness

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 All seven brief items | MET | Sections 2 to 8 cover promotion, issues, catalogue, scorecard, fix loop, Coder item, record (D2.1 to D8.6) | MET | Sections 2 to 8 map to brief items 1 to 7; section 7 lists the Coder-repo change | MET | Sections 2 to 8 cover all seven; section 7 lists the Coder-repo change as its own item |
| 2 Edge cases and failures | MET | D2.5 step 4 skip rule; step 10 post-merge parent checks; D3.2 read-back and orphan repair | MET | Section 3 orphan read-back; R03 FLAKE rule; three-round cap; `E-CANDIDATE-OPEN` stop | MET | Section 2 table gives a refusal token per failed write; orphan repair; stale-row rule in section 6 |
| 3 Dependencies and prerequisites | MET | D2.8 table P1 to P6, each with evidence it is missing today | MET | Section 2 P1 to P5: staging ruleset, `test.yml` triggers, identity file, Coder template, scratch `--parent` run | MET | Section 2 P1 to P4 (staging branch, ruleset, `test.yml:5,7`, approvals); `no_staging` until they exist |
| 4 Success or completion criteria | MET | D5.3 three-part decision rule; D8.2 `computed` GO plus `owner_decision` | MET | Section 5 rules 1 to 6: GO needs rules 1 to 4 clean and score at least 90 | MET | Section 5: PASS is a conjunction of five conditions; section 8 `RECORD ok` exit 0 |
| 5 Out of scope | MET | Section 11 "Deliberately left out" with a reason per bullet | MET | Section 11 "Deliberately left out" with a reason per bullet | MET | Section 11 "Deliberately left out" with a reason per bullet |
| Subtotal | 5/5 | | 5/5 | | 5/5 | |

## Correctness

Spot-checks against the repo: closeout folder has 13 files, SKILL.md 127 lines, `scripts/` holds 3 files; `post-release` SKILL.md 354 lines; `real.yaml` has 17 evals; `_BANNED_MERGE_OPTIONS` is at `tests/docs/test_release_procedure.py:52`, while lines 139 to 152 hold tag tests; `test_routing_refresh.py:37` and `WORKER-CONTRACT.md:24` match.

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 No factual errors (3 repo spot-checks) | MET | Closeout 13 files and 127 lines; post-release 354; ban list at `test_release_procedure.py:52`: all match repo | MET | `real.yaml` 17 evals vs "15" text; `test.yml:5,7`; `install_keep.py:20`: all match repo | NOT MET | Cites `test_release_procedure.py:141-151` for the ban (it is line 52) and `release-procedure.md:24` for merge commit (not a merge line) |
| 2 Feasible approach | MET | Plain `gh issue create --parent` with read-back and repair; scripts 250/250/300 lines | MET | Fourth script adapted from existing `c-e2e-run.sh`; plain `gh` with read-back and fallback | MET | `--match-head-commit`, pinned promotion branch, REST sub-issue read-back, all existing gh features |
| 3 Consistent terminology | MET | `hard/yes/no`, `every/paths`, `agent-here/agent-worker` defined once in D4.1 and reused the same way | MET | `NW/B/S` and `L/X` defined in section 4, reused in sections 5 and 6 | MET | `B3/B2/A1` and `E/P/F` defined in section 4, reused in sections 5 and 6 |
| 4 No internal contradictions | MET | Intra leads checked: D2.2 premise is a guard gap (scored under invariants); no two statements conflict; 93.3 recomputed correct | NOT MET | Rule 1 makes a missing row a NO_GO hit, rule 4 says missing S rows never block; section 6 says four rows, lists five | NOT MET | Section 3 and 8 close the parent at go, yet Decision 4 uses an open parent as the one-candidate lock |
| 5 Claims supported | MET | Each D-decision has a Reason line; 90, 50 and three rounds labelled judgment UNVERIFIED (D5.2, D4.3, D6.3) | MET | Catalogue column "Why it earns its place" per row; weights labelled judgment in section 0 | MET | Decisions 1 to 4 give reasons; 50-merge threshold and `--parent` marked UNVERIFIED |
| Subtotal | 5/5 | | 4/5 | | 3/5 | |

## Structure

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Logical ordering | MET | Shape, promotion, issues, catalogue, scorecard, fix loop, Coder, record, boundary, registration, left out, questions | MET | Same order after section 0 evidence base | MET | Same order; decisions paragraph first, then sections 1 to 12 |
| 2 Consistent hierarchy depth | MET | `##` sections with bold D-numbered decisions and tables; no third level | MET | `##` sections with bold decision lines and tables; two levels throughout | MET | `##` sections with bold decision lines and tables; two levels throughout |
| 3 Separation of concerns | MET | One concern per section; post-release boundary in 9, registration in 10 | MET | Evidence base in 0, boundary in 9, registration in 10, ownership of other work in 10 item 10 | MET | Coder item in 7, record in 8, boundary in 9, registration in 10 |
| 4 Navigation aids | MET | D-ids cross-referenced (D2.6, D6.4, D8.4); closing "UNVERIFIED in this variant" roll-up | MET | Section 0 key to source tags; "section 6" cross-references; Table 2 reused for staleness | MET | "Decisions in one paragraph" summary; cite key SM, TC, GC; section cross-references |
| 5 Artifact-type conventions | MET | Files table with line budgets, SKILL.md at most 127, command at most 100; sections 10 and 11 | MET | 14-file table with written reason for fourth script; command 95; sections 10 and 11 | MET | 13-file table, SKILL.md at most 120, command about 90; sections 10 and 11 |
| Subtotal | 5/5 | | 5/5 | | 5/5 | |

## Clarity

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Unambiguous language | MET | Searched for should consider, might, as appropriate, perhaps: none; steps "stop", "refuse", "print KEY status" (D2.5) | MET | Same search, none; rules "any hit gives NO_GO"; unknowns marked UNVERIFIED | MET | Same search, none; refusal tokens named per step (section 2 table, section 8 table) |
| 2 Concrete | MET | Exact `gh` lines in D3.2 and merge line in D2.1 | MET | Exact `gh` lines in section 3; seven named promote steps with git checks | MET | Section 2 table names read, write and refusal token per step; exact `gh` lines in section 3 |
| 3 Each section has a clear purpose | MET | Each section opens with a numbered decision and reason (D1.1 to D8.6) | MET | Each section opens with a Decision line and reason | MET | Each section opens with a Decision or Offer line and reason |
| 4 Terms defined on first use | NOT MET | `R6:123`, `I354:1373`, `RB1`, `G5` used in D4.1 and D4.4 undefined; only FSM, FTC, FGC defined | MET | Section 0 defines FSM, FTC, FGC, BRM, I354, R5, R6, I571; NW, L, X, CTT defined in section 4 | NOT MET | `BRM:80`, `RB3`, `G3` used in sections 2 and 4 undefined; only SM, TC, GC defined in header |
| 5 Actionable next steps and decisions | MET | Section 12: nine questions, each with a recommendation and what each answer does | MET | Section 12: nine questions, each with a recommendation and what each answer does | MET | Section 12: nine questions, each with a recommendation and what each answer does |
| Subtotal | 4/5 | | 5/5 | | 4/5 | |

## Risk Coverage

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 At least 3 risks with probability and impact | NOT MET | No evidence found: searched D2.4, D3.5, D8.5, sections 11, 12; risks named but no probability and impact pairs | NOT MET | No evidence found: searched sections 0, 5, 8, 11, 12; risks named, weights called judgment, no probability and impact pairs | NOT MET | No evidence found: searched sections 3, 5, 11, 12; race called "rare" but no probability and impact pairs |
| 2 Mitigation for each | MET | D2.4 leftover race caught by step 10 first-parent check; D3.5 claim risk accepted with reason; D8.5 owner reads record | MET | Forged record: author test and `lastEditedAt`; orphan: read-back; flaky suite: rerun rule | MET | Each refusal token pairs a failure with a guard; race: `status` prints `DUPLICATE`; edited record: `digest_bad` |
| 3 Failure modes and recovery | MET | D1.2 rerun resumes; D2.7 supersede with flow-back first; D6.3 cap of three rounds | MET | Rerun creates only missing rows; Coder pin rollback by re-dispatch; read failure gives UNKNOWN, never GO | MET | Seven resume states NONE to STALE; failure table per write; `--abandon` with `backflow` |
| 4 External dependencies and failure | MET | D7.2 no Coder template makes S9 MISSING; D2.8 P3 `test.yml`; `--parent` UNVERIFIED with repair path | MET | Section 8 search-index lag and `lastEditedAt` UNVERIFIED; 65,536 comment limit; Coder token question 5 | MET | Section 3 search-index lag, journal first; stale Coder pin prints command; codegraph download retried then SKIP (T10) |
| 5 Monitoring or validation mechanism | MET | D3.2 read-back per issue; D5.6 catalogue parse test; P6 scratch rehearsal; `record.sh check` | MET | `issues.sh` prints `orphan`; `record.sh stale`; section 8 negative-case tests; Q7 rehearsal | MET | `candidate.sh status` prints `DUPLICATE` and `coder_pin`; catalogue pytest; `--dry-run`; record `digest` |
| Subtotal | 4/5 | | 4/5 | | 4/5 | |

## Invariant and Edge Case Coverage

| Criterion | V1 | V1 evidence | V2 | V2 evidence | V3 | V3 evidence |
|---|---|---|---|---|---|---|
| 1 Collection boundaries | MET | D3.2 limit 100 sub-issues vs about 26 rows; D2.5 step 4 stops when nothing new (empty) | MET | Limit 100 vs about 30 rows; 65,536 comment limit UNVERIFIED; criterion with no required rows drops out (worked case) | MET | REST list read with `--paginate`; skipped rows kept as `n/a` with reason; `version: none` when no bump; empty `--extra` |
| 2 State interaction across components | MET | D6.2 evidence commit must be ancestor of new head else rerun; record binds `commit` and `tree` | MET | Section 6 `record.sh stale` per row; old record stale by sha so `release` reads NO_GO | MET | Section 6: result on head X posted after head moved to Y is stale by the same rule |
| 3 Guard condition gaps | NOT MET | D2.2 tests staging against daily tip, but `--commit` may pick an older X; step 10 tree check then fails after the merge; step 8 has no exit without a `Tests` check | NOT MET | Step 1 tests staging against daily, not the chosen commit; step 4 repeats while "no checks reported" with no exit | MET | `check` runs before any write: staging ancestor of chosen sha, `Tests` run required (no run fails closed), `no_staging` token |
| 4 Count divergence | MET | Hand arithmetic 93.3 recomputed correct; 15 `every` rows and 27 rows match the table; "more than 50", "at least 90" stated | NOT MET | Section 6 says a docs-only fix reruns "four cheap rows"; head-bound R01 to R04 and R13 are five | NOT MET | Section 5 never says whether a waived B2 row stays in the applicable weight, so the 0.90 score is ambiguous |
| 5 Interaction effects when combined | MET | D5.3 blocking parts run before the score; flow-back PR blocks next promotion (D2.2) | MET | Worked case: R06 fails, score 94.4, still NO_GO; waiver removes row from denominator | MET | Condition 1 ignores score so 0.99 cannot hide a B3 failure; failed row blocked-by its bug stops a claim |
| Subtotal | 4/5 | | 3/5 | | 4/5 | |

## Pass 2 totals

| Variant | Completeness | Correctness | Structure | Clarity | Risk Coverage | Invariants | Total |
|---|---|---|---|---|---|---|---|
| V1 | 5 | 5 | 5 | 4 | 4 | 4 | 27/30 |
| V2 | 5 | 4 | 5 | 5 | 4 | 3 | 26/30 |
| V3 | 5 | 3 | 5 | 4 | 4 | 4 | 25/30 |
