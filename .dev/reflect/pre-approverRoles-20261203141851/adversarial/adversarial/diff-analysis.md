# Diff Analysis: reviewer-card comparison (issue 753 plan, second review)

## Metadata

- Mode: A (compare), depth standard, focus correctness, coverage, deviation-classification
- Variants: variant-1-original.md (reviewer-1, analyzer, sonnet class, C 0.78, verdict PASS); variant-2-original.md (reviewer-2, qa, haiku class, C 0.81, verdict FAIL); variant-3-original.md (reviewer-3, refactorer, opus class, C 0.83, verdict FAIL)
- Subject: `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/TASK-WF-approverRoles-20261203-141304.md` ("plan") against `source.md` ("source"); part 3 of source is lines 433-460.
- Citation scheme: plan:N, source:N, bare code names under `src/superclaude/cli/issue_watch/`, P/ = `src/superclaude/cli/issue_pipeline/`.
- Card weights (blind calibration C): 0.78, 0.81, 0.83.

## Structural Differences

| ID | Difference | Severity |
|---|---|---|
| S-001 | Card 1 is prose with numbered N-01..N-07; card 2 is a deviation table with taxonomy columns (Drift/Regression); card 3 is B/M/N graded bullets. | Low |
| S-002 | Card 2 classifies QA-01 under the deviation taxonomy (Drift) and gives two inconsistent grades (table: MEDIUM; text: "Blocking (Decision)"). Cards 1 and 3 do not use the taxonomy. | Medium |
| S-003 | Card 3 adds a "What I checked" scope with executor (sc-implement) rules; card 1 lists files not read (merged-requirements.md); card 2 lists no code reads. | Low |

## Content Differences

| ID | Topic | Card 1 | Card 2 | Card 3 | Severity |
|---|---|---|---|---|---|
| D-001 | Overall verdict | PASS | FAIL (QA-01) | FAIL (B1) | High |
| D-002 | Constraint plan:23 ("No role data is ever written to disk") vs Task 12 report lines (plan:242, plan:246) | silent | silent | B1 BLOCKING (Decision) | High |
| D-003 | Task 11 grep (plan:234) needs Task 12's first_run.py edit | silent | QA-01 Blocking/MEDIUM | silent (N5 touches Task 12 wording only) | High |
| D-004 | Verb `launch_ids` from `owner_account_id` only (plan:146, plan:166) vs watcher using `self.account_id` (plan:180) | N-01 Medium, "escalate if FR-005 requires denial" | silent | silent | High |
| D-005 | `now` name clash in `_stage_status` (plan:146 vs P/cli.py:587-592) | N-04 Medium | silent | silent | Medium |
| D-006 | `bounded_timeout_for` lacks the 5 s `GH_FLOOR_S` floor; duplicates `Deadline` | silent | silent | M1 Medium | Medium |
| D-007 | `_Transient` raised by `_revalidate` on the first-launch path becomes `record.fail` (plan:181) | checked, "no defect" | silent | M2 Medium | High (contradiction) |
| D-008 | `status` warning cleared by pre-snapshot stop cycles (plan:202) | silent | silent | M3 Medium (advisory, spec rule) | Medium |
| D-009 | Task 5 Depends-on omits Task 3 (plan:99 vs plan:115) | silent | silent | M4 Medium | Low |
| D-010 | Task 12 `<timeout>` unnamed; `roster_report` clock "injectable" with no parameter (plan:221-223, plan:242) | N-02 Medium | silent | N4 Note | Medium (grade conflict) |
| D-011 | Task 9 retry re-check check (plan:187) lacks the `AUTO_RETRY_ALLOWED` monkeypatch | N-03 Medium | silent | silent | Low |
| D-012 | Ordering inside `bounded_timeout_for` (counted shared call) | N-05 Note | silent | silent | Low |
| D-013 | jq projection must wrap output in an array (plan:88) | N-06 Note | silent | silent | Low |
| D-014 | `excluded_ids=` grep (plan:136) has hits | N-07 Note | silent | N3 Note | Low (agreement) |
| D-015 | Task 6 file list omits test_cycle.py (plan:126 vs plan:135) | silent | silent | N1 Note | Low |
| D-016 | `approver_evidence_read_at` null also for `rate_limited` (plan:147) | silent | silent | N2 Note | Low |
| D-017 | first_run.py has no count line today (plan:242, plan:245) | silent | silent | N5 Note | Low |
| D-018 | `_rearm` rewritten three times (plan:129, :182, :199) | silent | silent | N6 Note | Low |
| D-019 | `wait_s` ignores `x-ratelimit-reset` (plan:106) | silent | silent | N7 Note | Low |
| D-020 | T1 card cites `Deadline` at wrong lines | silent | silent | N8 Note | Low (not about the plan) |
| D-021 | Coverage matrix lacks four requirement spans (matrix:1610-1668) | silent | QA-02 Note | silent | Low (not about the plan) |
| D-022 | First-review blockers F-01, F-02, FR-024 keys, invalid-id rows, status warning | all fixed | all fixed | all fixed (F-02 with U-10 open) | none (agreement) |

## Contradictions

| ID | Claim A | Claim B | Resolution route |
|---|---|---|---|
| C-001 | Card 1: plan is PASS, no blocking defect. | Cards 2 and 3: plan is FAIL. | Decided by D-002 and D-003 adjudication. |
| C-002 | Card 1: "First-launch `_revalidate`: ... The unreachable-branch argument holds, because `_approve` uses the same snapshot." | Card 3 M2: a newer role-only approval event between `_approve` and the re-read reaches `_revalidate` with an unreadable roster; `_launch` turns `_Transient` into `record.fail` (cycle.py:1402-1405). | Read cycle.py `_revalidate` and `_launch`. |
| C-003 | Card 2 table: QA-01 MEDIUM. | Card 2 text: QA-01 "Blocking (Decision)". | Internal to card 2; grade by the merge rule ("an acceptance check that cannot pass as written is Decision-blocking"). |
| C-004 | Card 1: N-02 Medium. | Card 3: N4 (same gap) Note. | Grade by the merge rule. |

## Unique Contributions

| ID | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 3 | B1 constraint/acceptance collision, grounded in sc-implement `quoted-constraint-breach` | High |
| U-002 | 2 | QA-01 task-order collision between Task 11's grep and Task 12 | High |
| U-003 | 1 | N-01 verb/watcher launch-set asymmetry | Medium (needs FR-005 check) |
| U-004 | 1 | N-04 `now` clash | Medium |
| U-005 | 3 | M1 floor, M2 race, M3 clearing, M4 dependency | Medium |
| U-006 | 1 | N-03, N-05, N-06 | Low |
| U-007 | 2 | QA-02 coverage-matrix spans | Low |

## Shared Assumptions

| ID | Assumption | Class | Notes |
|---|---|---|---|
| A-001 | The subject is the plan text; nothing is implemented yet. | STATED (card 2, card 3) | |
| A-002 | `/sc:implement` runs tasks in order and checks each task's acceptance criteria when that task completes. | STATED (card 3: SKILL.md:97, :115); UNSTATED in cards 1 and 2 | Promoted: [SHARED-ASSUMPTION] A-002 decides whether QA-01 bites at Task 11 time. L3 (guard/transition). |
| A-003 | Gate U-10 is open and a wrong layout fails closed (`non_json`). | STATED (all) | |
| A-004 | The meaning of "role data" in plan:23 and NFR-006. | UNSTATED in cards 1 and 2 (they implicitly treat the first-run report lines as harmless); CONTRADICTED by card 3 | Promoted: [SHARED-ASSUMPTION] A-004. L3 (boundary). |
| A-005 | FR-005's verb launch set is defined by the merged requirements, which card 1 did not read. | UNSTATED in card 1 | Promoted: [SHARED-ASSUMPTION] A-005 (decides D-004). L3 (guard). |

## Summary

- 22 content diff points, 4 contradictions, 7 unique-contribution groups, 5 shared assumptions (3 promoted as synthetic L3 points).
- Debate-critical points (L3): D-002/A-004, D-003/A-002, D-004/A-005, D-007/C-002, D-006.
- Agreement points: D-014, D-022 (all five first-review blockers fixed).
