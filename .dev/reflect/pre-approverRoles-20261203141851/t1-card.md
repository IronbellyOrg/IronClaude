# T1 card: does the revised issue 753 tasklist deliver the spec (UC-1, pre-execution, Wave 1)

- Spec: `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/source.md` (460 lines; parts 1 and 2 are the first plan's source byte for byte, part 3 at lines 433-460 is the revision). Cited as `spec:N`.
- Tasklist: `.dev/tasks/to-do/TASK-WF-approverRoles-20261203-141304/TASK-WF-approverRoles-20261203-141304.md` (15 tasks, 5 phases). Cited as `plan:N`.
- Matrix: `.dev/reflect/pre-approverRoles-20261203141851/coverage-matrix.yaml` from `artifacts/coverage_match.py` (no LLM in the matching loop). Pass 2 candidates are the first review's rows (their spec lines did not move) plus 13 rows from part 3.
- This is the second review. The first plan (archived, package TASK-WF-planSource-20261203-131231) failed on five blocking findings; this card checks first whether each is fixed in the text, then looks for anything new. A claim I could not ground is tagged [INFERRED].

## Summary

The plan keeps the sound structure of the first one (expand, migrate, contract; every task inside the import-graph rule; `release.py` untouched) and folds the old Task 11 into Task 6, so there is no transitional keyword. Each of the five earlier blockers now has a named task and a check:

- Kind words outside the closed set: a `_ROLE_KINDS` table in Task 5 (`plan:105`) maps `timeout` and `transient` to `gh_timeout`, `scope_missing` and `failed` to `failed`, and `_NO_CALL` (`budget_exhausted`) to itself, with a test over every Reply kind (`plan:115`). The code facts hold: `classify` returns `timeout`, `transient`, `scope_missing` (`src/superclaude/cli/issue_watch/github.py:489-507`) and `_NO_CALL` has kind `budget_exhausted` (`github.py:725`).
- No header path: Task 4 adds `--include` before `--jq` and an `include_headers` parameter to `_rest_read` (`plan:88-89`); `Retry-After` reaches `Read.retry_after_s` through `_failed` (`github.py:717-718`) once `--include` is in argv (`github.py:517-535`). Gate U-10 (does `--include` combine with `--jq`) is open and fails closed.
- FR-024 keys: Tasks 7 and 8 now use `approver_role_state`, `approver_evidence_read_at`, `role_read_kind`, `launch_account` and `approver_evidence: verb_snapshot` (`plan:147`, `plan:165`), the keys of `merged-requirements.md:405-412`.
- Invalid-id rows: the mover judges the actor through `verdict` (Task 6) and Task 14 feeds `True`, 0, -5 and `None` as typed inputs, with `claim_status` asserted to refuse them at parse (`plan:274`; `github.py:657-660`, `github.py:852-855`).
- Roster warning on `status`: Task 10 adds `approver_roles_warning` to `status_report` with a pending-then-last-cycle rule (`plan:202`; `cycle.py:1864-1967`).

Counts for this card: BLOCKING 0, MEDIUM 3, NOTE 3. I found no defect I would grade blocking, but the reviewers should test the three Medium points below, because two of them touch new interfaces that no code has yet.

## Coverage (from the matrix)

| Field | Value |
|---|---|
| parsed_count | 8 (R-1 to R-8; R-2 dropped by owner decision 5) |
| inferred_count | 131 (121 live) |
| coverage_pct (parsed only) | 0.1429 |
| coverage_pct_union | 0.8828 (below the 0.90 floor, so the card reviews the unmapped rows by hand) |
| unmapped_requirements_union | R-1, R-3, R-4, R-6, R-7, R-8 and INF-002, 003, 004, 013, 029, 034, 074, 078, 108 |
| S_scope / S_domains | 15 tasks / 3 (code, tests, docs) |
| S_dev_density | 0.1172 |
| coverage_degraded | parsed-sparse (131 inferred is more than 8 parsed) |

The unmapped parsed rows R-1, R-3, R-4, R-6 to R-8 are design-versus-requirements deviation rows (`spec:412-419`) whose content is carried by the tasks that build the design (Tasks 1, 3, 11, 5, 9); I checked R-1, R-3 and R-4 by hand against Tasks 1, 3 and 11. INF-002 and INF-003 quote the stale part-2 sentence that forbids the collaborator check, which part 3 supersedes (`spec:437`), so they are intentionally unmapped. INF-013, INF-029, INF-034 and INF-078 are Part 2 sentences about phase 0 fixture collection and the "five" rollout steps that the plan covers only in prose (`plan:21`, `plan:288`) [INFERRED].

## Findings

### MEDIUM

- M1. Task 11 builds `bounded_timeout_for(timeout_for, clock.now, ...)` from `cycle.SystemClock()` (`plan:223`), but `first_run` (Task 12, `plan:236-247`) names only `<timeout>` for its call, so the first run has no stated clock or timeout source for the roster read. Task 12 says "using the `runner` the function already holds" and nothing about time. Consumer: `roster_report(..., read=True)` from `first_run`. [INFERRED: I did not read `first_run.py` for an existing timeout parameter this run.]
- M2. Task 9 raises `_Transient` from `_revalidate` when the verdict detail is `roles_unreadable` (`plan:181`). `_revalidate` is also called by `_launch` for a first launch; the plan argues `_approve` has already denied such a candidate with the same snapshot, so the branch is unreachable there. That argument holds only while the snapshot is built once per cycle (`plan:180`); a test for the first-launch path with an unreadable roster is not listed in Task 9's checks (`plan:185-191`). Consumer: the first-launch path in `cycle.py` `_launch`. [INFERRED]
- M3. Task 4 says `_failed` "keeps recovering `Retry-After` from the reply" once the header block is split (`plan:89`), but `classify(..., include_headers=True)` is applied for every reply kind (`github.py:482-508`), including a failing reply whose stdout holds headers but whose JSON body is an error object; Task 5's check for the 429 and the 403 in the `--include` layout (`plan:115`) covers it, but Task 4's own acceptance (`plan:95`) tests only a "failing reply of that layout" without naming the status line. The behaviour for an error reply that carries no header block (stdout empty) is not stated: `_g1_header` returns None, so `wait_s` falls to 3600, which Task 5 does state (`plan:115`).

### NOTE

- N1. Task 5 says a failed read "makes at most `PAGE_CAP` calls" (`plan:103`); with two reads of five pages the complete-read maximum is 10 and a failure in the first read stops at 5, which is what it says, but the maintain-then-admin order is not stated as "second read does not start after the first fails".
- N2. Task 14 depends on Task 12 for the scan (`plan:269`) but the scan's own text says it covers "every module"; Task 15 (docs) is not in its scope, which is right.
- N3. Task 15's acceptance names six doc lines (`plan:292`) that the first review found; line numbers can drift. The plan says "read and none still describes the old rule", which is the right wording.

## Reuse (neighbour search)

No new component duplicates an existing one: `bounded_timeout_for` has no neighbour in `github.py` (the module has `CallBudget` and `_tf_shared`, which count calls, not elapsed time) [INFERRED: one Grep for `elapsed` and `deadline` in `github.py` and `cycle.py` returned only the cycle's own `Deadline`, `cycle.py:37-43` and `:454-456`; I did not compare `Deadline` with the new helper line by line].
