# Diff Analysis: reviewer-card (findings list) Comparison

## Metadata
- Generated: 2026-12-04T17:21:21Z
- Variants compared: 2
- Variant 1: reviewer-1-card.md (analyzer, opus class; calibrated 0.85)
- Variant 2: reviewer-2-card.md (qa, haiku class declared, self-report "OpenAI ChatGPT"; calibrated 0.82)
- Nature of the variants: two independent reviews of the same plan (`.dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md`, "PLAN") against its spec (`source.md`, "SPEC"). Each variant is a findings list, not a competing design. "Superior approach" for a diff point means: the card whose claim and grade survive re-reading the files under the grading rule of the caller.
- Grading rule (caller's, binding): Blocking only for Decision (correcting it changes a named decision, recommendation, required behaviour or acceptance check the plan rests on), Missing (required deliverable or step absent in substance) or Safety (data loss, safety boundary, out of scope). A real defect nothing named rests on is Medium. Wording, formatting, wrong label or citation on a true statement is a Note. The label a reviewer used is information, not the grade.
- Total differences found: 17 (convergence denominator: S + C + X + A)
- Categories: structural (3), content (10), contradictions (2), unique (11), shared assumptions (2 promoted)

## Orchestrator citation check (done before the debate, read-only)

| Claim | File:line read | Result |
|---|---|---|
| `STANDING_ORDERS` has 8 rows; `_check_standing_orders` asserts bullet count == tuple length and zips `strict=True` | tests/skills/test_worker_contract.py:4485-4568, 4581-4594, 4601-4618 | confirmed |
| Only `test_worker_contract.py` names O8 among tests and src | Grep `O8\b` over tests/ and src/ | confirmed (WORKER-CONTRACT.md:316, test_worker_contract.py:4559 only) |
| Owner standing orders O1-O8 at contract lines 309-316, closing sentence at 318 | src/superclaude/core/WORKER-CONTRACT.md:305-318 | confirmed |
| Line 446 has two consent clauses | WORKER-CONTRACT.md:446 ("never removes anything without the person's own yes in chat: every step below that writes to GitHub or removes something waits for that yes") | confirmed |
| Closure clause command is `orca terminal close --terminal <handle> --tab --json` | WORKER-CONTRACT.md:439 | confirmed |
| Never bullet at 457 with the three pinned phrases | WORKER-CONTRACT.md:457 | confirmed |
| No contract sentence says closeout never releases a worker; only "releases or reuses the worker" | Grep WORKER-CONTRACT.md: only line 116 | confirmed |
| `_post_merge_block()` starts at "- **Post-merge finish.**" and stops at next `- **` at column 0 | test_worker_contract.py:5225-5236 | confirmed |
| `_PM_ORDER` is six cleanup phrases at 5239-5246 | test_worker_contract.py:5239-5246 | confirmed |
| F12 pin test at 4666-4679 | test_worker_contract.py:4666-4679 | confirmed |
| Design doc line 3 says "Nothing here is implemented" | docs/designs/issue-closeout-coordinator-route.md:3 | confirmed |
| PLAN:35 requires backticked `waiting-on-person`; PLAN:96 vocabulary test allows only marks, codes, `by-dispatch` | PLAN:35, PLAN:96 | confirmed |
| SPEC lists six standalone tests incl. `test_closeout_design_records_terminal_settlement` | SPEC:319-328 | confirmed |
| SPEC section 0 keeps the paper acceptance run | SPEC:17, SPEC:330-342 | confirmed |
| SPEC requires the 15-file regression group before committing | SPEC:352, SPEC:366 | confirmed |
| SPEC draft also contains backticked `waiting-on-person` and SPEC:353 reports "the vocabulary is closed" passed | SPEC:195, SPEC:353 | confirmed (so the spec's real check used a token rule narrower than its prose, e.g. two-part hyphenated tokens) |

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding ID and grade scheme | Tiered IDs B1-B3 / M1-M3 / N1-N4; grade encoded in ID | Flat IDs QA-1..QA-5 with grade in text; orchestrator header notes its table said MEDIUM while text said Blocking | Low |
| S-002 | Positive-check section | "Checks that held" paragraph (line numbers verified, no closeout edit, task order) | "Ten QA units audited: six adherent, four drift" | Low |
| S-003 | Coverage section organisation | By section 0 rules plus slice INF-001..INF-007 | By section 0 rules plus slice INF-008..INF-013 (briefs assigned different slices) | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Vocabulary test rejects required `waiting-on-person` (B2 = QA-4) | Blocking (Decision); fix: add the token to the allowed set or state the token pattern | Blocking (Decision); fix: distinguish states from marks/codes or include the token; notes it is inherited from SPEC | Low (same defect, same grade) |
| C-002 | Spec's `test_closeout_design_records_terminal_settlement` dropped silently (B3 = QA-2) | Blocking (Missing); fix: list six tests or state why dropped | Blocking (Missing); fix: add the automated section 9 check | Low (same defect, same grade) |
| C-003 | Paper acceptance run (SPEC:17, :330-342) | Not raised; states every section 0 rule is covered | QA-1 Blocking (Missing): no step performs and records the revised paper run | High |
| C-004 | 15-file regression group (SPEC:352, :366) | Not raised (calibrator lists it as missed) | QA-3 Blocking (Missing): plan runs only 4 test files | Medium |
| C-005 | O9 bullet breaks the `STANDING_ORDERS` pin (B1) | Blocking (Decision): Task 3's own pytest acceptance cannot pass; no task adds an O9 row | Not raised (read TESTS 4655-4689 only) | High |
| C-006 | Second consent clause of line 446 (M2) | Medium: exception must cover both clauses | Not raised; coverage says line 446 exception covered | Medium |
| C-007 | Wording precision of required text (M1 "eight codes", M3 close-command string, N2 "the dated order" outside the block) | Medium, Medium, Note | Not raised | Medium |
| C-008 | Accuracy of the plan's references (N3 non-existent closeout-side sentence, N4 line 3 vs update paragraph; calibrator: PLAN:96 "sixth test" label, SPEC numbers it fifth) | Notes | Not raised | Low |
| C-009 | Review of the reflect coverage matrix (QA-5) | Not raised | Medium: matrix cites only SPEC lines 15-40 | Low (about a pipeline artifact, not the plan) |
| C-010 | Evidence depth and method | Read wide test ranges (4470-4684, 5140-5164, 5220-5530), grep for pins; no tests run | Read narrower ranges, no commands; self-reported model does not match declared class | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Is section 0 of the spec fully covered by the plan? | "Every section 0 rule is covered" (variant 1, Coverage assessment) | "Incomplete because section 0 preserves the paper acceptance run, which the plan does not schedule" (variant 2, Coverage assessment) | High |
| X-002 | Variant 2's own grade labels (intra-variant) | n/a | Table labelled QA-1..QA-4 MEDIUM, text grades them Blocking (orchestrator header note) | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | B1: O9 bullet fails the standing-orders pin; Task 3 acceptance cannot pass | High |
| U-002 | 1 | M1: "eight codes" wording lets a retained mark carry a waiting reason | Medium |
| U-003 | 1 | M2: line 446 second clause still requires a yes for removal | Medium |
| U-004 | 1 | M3: close-command string unnamed for `test_closure_clause_text_is_unchanged` | Medium |
| U-005 | 1 | N1: no other pin on line 446 end or Never bullet (answers the T1 card's F4) | Low |
| U-006 | 1 | N2: `settlement_standing_order` phrase must be in-block wording | Low |
| U-007 | 1 | N3: plan refers to a closeout-side contract sentence that does not exist | Low |
| U-008 | 1 | N4: Task 7 update paragraph vs pinned line 3 "Nothing here is implemented" | Low |
| U-009 | 2 | QA-1: paper acceptance run not scheduled | Medium |
| U-010 | 2 | QA-3: 15-file regression group not required | Medium |
| U-011 | 2 | QA-5: coverage matrix cites only SPEC lines 15-40 | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|-----------------|------------|----------------|----------|
| A-001 | C-001 (both grade the vocabulary defect Blocking) | "Backticked hyphenated tokens" in PLAN:96 will be implemented literally to include three-part tokens such as `waiting-on-person`; SPEC:353 shows the designer's own check passed against a draft that contains it, so a narrower token rule existed | UNSTATED | Yes |
| A-002 | C-002 (both grade the dropped test Blocking/Missing) | A standalone test listed in the spec is a required deliverable whose substance Task 7's hand check (section 9 exists, line 3 and F12 unchanged) does not supply | UNSTATED | Yes |
| A-003 | Both verdicts | The plan's reading of the owner's "closes" as Orca's release operation is correct (PLAN:20) | STATED | No |
| A-004 | Both coverage sections | The plan never edits closeout.md or the closeout skill (Task 8 reads only) | STATED | No |
| A-005 | Variant 1 N1, variant 2 silent | No other test file pins the number of standing orders | STATED (variant 1 N1; orchestrator grep confirms) | No |

Promoted [SHARED-ASSUMPTION] points:

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | Literal token rule of the vocabulary test | C-001 | High: decides whether B2/QA-4 is Blocking or Medium | Open for debate |
| A-002 | Spec-listed test is a required deliverable not supplied by Task 7's hand check | C-002 | High: decides whether B3/QA-2 is Blocking or Medium | Open for debate |

## Summary
- Total structural differences: 3
- Total content differences: 10
- Total contradictions: 2
- Total unique contributions: 11
- Total shared assumptions surfaced: 5 (UNSTATED: 2, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-003, C-005, X-001, A-001, A-002
- Similarity check: differences are well above 10% of comparable items; debate proceeds.
- Taxonomy tags: L1 = S-001, S-002, S-003, X-002; L2 = C-002, C-003, C-004, C-008, C-009, C-010, X-001, A-002; L3 = C-001, C-005, C-006, C-007, A-001
