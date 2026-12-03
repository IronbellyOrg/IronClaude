# Diff Analysis: reviewer-card comparison (issue 753 plan, reflect Wave 4)

## Metadata
- Generated: 2026-12-03T13:52:00Z
- Variants compared: 3 (variant-1 = reviewer-1 analyzer card, C=0.78; variant-2 = reviewer-2 qa card, C=0.87; variant-3 = reviewer-3 refactorer card, C=0.85)
- Subject: `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md` (plan) against `source.md` (spec) in the same folder
- Focus: correctness, coverage, deviation-classification
- Total differences found: 31
- Categories: structural (4), content (15), contradictions (5), unique (14), shared assumptions (4, of which 3 promoted)

Orchestrator verification note (read in this run, before the debate): `github.py:483-507` (classify kinds), `:517-535` (headers only with `--include`), `:555-568` (`rate_limit_wait`), `:604-632` (`Read`, `_SHARED_REASONS`), `:694-765` (`_call`, `_failed`, `_NO_CALL`, `_rest_read`), `:845-855` (`_event` requires `_pos_int` actor id on labelled events); `cycle.py:526-528` (`_DEFINITE_NO`), `:762-767` (`_locked_body` catches only `_Stop`), `:1240-1289`, `:1340-1358`, `:1403-1405`, `:1533-1603`, `:1957-1966`; `predicates.py:107`, `:125`, `:382-405`; `test_no_text.py:73-82`, `:113-120`, `:211`; `first_run.py:230-245`; watcher `cli.py:223-247`; `merged-requirements.md:288`, `:375-411`; `source.md:261-431`.

## Structural Differences

| # | Area | Variant 1 (analyzer) | Variant 2 (qa) | Variant 3 (refactorer) | Severity |
|---|------|----------------------|----------------|------------------------|----------|
| S-001 | Presentation | Headed bullets per finding | Tables: T1 table, deviation table, per-task table, test-id map | Bullets, plus fix shapes and a simplification section | Low |
| S-002 | Breadth of T1 re-check | F-01..F-11 checked; F-12..F-20 taken unchecked | F-01..F-03 checked explicitly; F-04, F-06, F-10, F-16, F-17, F-19 folded into R2 rows | F-01..F-19 checked except F-17 | Medium |
| S-003 | Grading scheme | BLOCKING/Medium with basis tag (Safety) | Every row "Drift", a "Blocking (basis)" tag and a separate severity column that often disagrees (Blocking + MEDIUM) | BLOCKING/MEDIUM/NOTE with basis tag (Decision) | Medium |
| S-004 | Extra sections | "Checked and found sound" | Matrix omissions, test-id ownership, 16-task table | Simplification options, "Checked and found sound" | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | F-01 failure kinds | CONFIRMED; audit rejects the word | CONFIRMED; "can fail instead of continuing" | CONFIRMED with mechanism: `ValueError` inside `_steps`, `_locked_body` catches only `_Stop` (cycle crash); no-time half PARTLY | Medium |
| C-002 | F-02 header path | CONFIRMED; success path must split headers | CONFIRMED; do not weaken the 120 s check | CONFIRMED; two fix branches incl. owner accepting the clamp | Low |
| C-003 | F-05 transitional test | CONFIRMED | R2-05 Blocking(Decision)/MEDIUM | PARTLY, Note (green gate forces the fix) | Medium |
| C-004 | F-06 roster_report contract | CONFIRMED in substance | R2-06 Blocking(Decision)/MEDIUM | CONFIRMED; count printed twice | Low |
| C-005 | F-08 10-call bound | PARTLY, Medium | not checked | CONFIRMED (`PAGE_CAP = 5`) | Low |
| C-006 | Activation runbook (F-10 / R2-07) | F-10 CONFIRMED, "a runbook sentence only" | R2-07 Blocking(Safety)/HIGH, adds the owner chat-answer gate | F-10 CONFIRMED | High |
| C-007 | `status` roster warning (F-17 / R2-08) | not checked | R2-08 Blocking(Missing)/MEDIUM | not checked | Medium |
| C-008 | FR-024 verb output keys (R2-02 = R3-01) | silent | R2-02 Blocking(Missing)/MEDIUM | R3-01 BLOCKING(Decision), cites AC-024.1 | High |
| C-009 | Unreadable roster at revalidate/retry (R1-01) | BLOCKING(Safety) | silent | silent | High |
| C-010 | `check-config --roles` with key off (R2-01) | silent | Blocking(Decision)/MEDIUM | silent | Medium |
| C-011 | Invalid-id parity rows (R2-03) | silent | Blocking(Decision)/HIGH | F-19 only (one rule-off row) | High |
| C-012 | Test ownership (R2-04) | not checked | Blocking(Missing)/MEDIUM: T-FAIL cases, credential change, off rows, `role_reply` | F-16, F-19 CONFIRMED as Notes | Medium |
| C-013 | `roster_report` recomputes membership (R3-02) | silent | silent | MEDIUM | Medium |
| C-014 | F-04 Task 8 dependency | CONFIRMED | CONFIRMED (task table) | CONFIRMED | Low |
| C-015 | Task 6/11 transitional scaffolding | Order sound | Usable but must be retired | Recommends dropping it | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Grade of F-05/R2-05 | Confirmed (Medium by T1) | "Blocking (Decision)" | Note | Medium |
| X-002 | Grade of the activation-runbook omission | "a runbook sentence only" (F-10, Medium) | BLOCKING (Safety), HIGH | F-10 confirmed, not escalated | High |
| X-003 | V2 internal grading | n/a | Rows tagged "Blocking (...)" carry severity MEDIUM (R2-01, R2-02, R2-04, R2-05, R2-06, R2-08), so the card's own blocking set is ambiguous | n/a | Medium |
| X-004 | `_NO_CALL` location | `github.py:173` | `:725-747` | `:725` | Low (citation only; `:725` verified) |
| X-005 | Is R2-02/R3-01 Decision or Missing | n/a | Missing | Decision | Low (both blocking bases) |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | R1-01: unreadable roster at `_revalidate`/`_approval_still_binds` closes retry allowances through `_DEFINITE_NO`/`_close_unspent` | High |
| U-002 | 1 | R1-03: Task 5 `shared_calls` check needs a counting `timeout_for` | Medium |
| U-003 | 1 | R1-02: spec DD-9 vs spec:82 contradiction on a new module | Low |
| U-004 | 1 | R1-04: unreadable roster on re-arm/stage routes untested | Medium |
| U-005 | 2 | R2-01: `--roles` with key off builds a roles-off policy, so no read | Medium |
| U-006 | 2 | R2-03: invalid ids cannot reach the verdict through scripted label events or the mover precondition | High |
| U-007 | 2 | R2-04 plus a test-id ownership map | Medium |
| U-008 | 2 | R2-07: owner chat-answer gate missing from the runbook | High |
| U-009 | 2 | R2-08: FR-015 says `status` shows the latest roster warning; no task | Medium |
| U-010 | 2 | R2-09: coverage-matrix inventory omissions | Low |
| U-011 | 3 | R3-02: `roster_report` set arithmetic duplicates `verdict` and trips the T-ONE scan | Medium |
| U-012 | 3 | R3-03..R3-07 notes (double `_rearm` rewrite, test_audit counts, `TypeError` vs `AttributeError`, name clash, jq row filter) | Low |
| U-013 | 3 | F-01 crash mechanism (`_locked_body` catches only `_Stop`) | High |
| U-014 | 3 | Simplification: one-step snapshot migration removing Task 11 and F-05/F-15 | Medium |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | C-006, C-007, C-008 | Bullets of `merged-requirements.md` that the design (source.md) does not repeat or override (FR-015 `status`, FR-023 gate, FR-024 keys) bind the plan | UNSTATED | Yes |
| A-002 | F-02 in all cards | Whether `gh api --include` combines with `--jq` is unknown | STATED ([INFERRED] in V1, V3) | No |
| A-003 | All BLOCKING grades | The executor follows the plan literally and does not fill gaps, so an unexecutable check or a contradictory mechanism is a plan defect | UNSTATED | Yes |
| A-004 | F-01, R1-01, Task 9 checks | A failed role read must leave the store unchanged (FR-018), including retry allowances | UNSTATED (V1 states it for retry only) | Yes |

### Promoted [SHARED-ASSUMPTION] points

| # | Assumption | Impact | Status | Level |
|---|------------|--------|--------|-------|
| A-001 | Requirement bullets not restated in the design still bind the plan | Decides whether R2-02/R3-01, R2-08, R2-07 are in scope | Open | L2 |
| A-003 | Literal execution | Decides R2-01, R2-03, F-05 grades | Open | L2 |
| A-004 | Role-read failure writes nothing to the store | Decides R1-01 grade | Open | L3 (state) |

## Summary
- Total structural differences: 4
- Total content differences: 15
- Total contradictions: 5
- Total unique contributions: 14
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-006, C-008, C-009, C-011, X-002, U-001, U-006, U-008, U-013
- Similarity check: differences well above 10%; debate runs.
