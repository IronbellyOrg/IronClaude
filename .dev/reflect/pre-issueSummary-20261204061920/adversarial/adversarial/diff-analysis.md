# Diff analysis (Step 1), run 2

Variants: V1 = reviewer 1 card (analyzer, sonnet), V2 = reviewer 2 card (qa, haiku), V3 = reviewer 3 card (refactorer, opus). Source of truth for citations: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261204-061559/TASK-WF-issueSummary-20261204-061559.md` (PLAN) and `./source.md`.

## Diff points (taxonomy level in brackets: L1 surface, L2 structural, L3 state mechanics)

| id | point | V1 | V2 | V3 | level |
|---|---|---|---|---|---|
| DP-1 | Task 6's skipped-window label breaks Task 5's exact-text acceptance (PLAN:101, 112, 119; test helper without dispatch times at tests/sweep/test_probes_allowlist.py:2540-2548) | Blocking | not raised (calls Task 6 intentional) | Blocking | L3 |
| DP-2 | Task 10 requires "a Run created after Tasks 1 to 9" against the one-Run rule (PLAN:171; WORKER-CONTRACT.md:95-99) | not raised | not raised | Blocking | L2 |
| DP-3 | Fallback fires only for `WORKTREE_GONE_REASON`, which needs a known `obs.worktree_path` (PLAN:94; probes.py:2004-2012, 2030-2041) | Medium (INFERRED) | Blocking | Medium (INFERRED) | L3 |
| DP-4 | "Source path named in the brief" is checked against `_contract_candidates(obs)`, which also reads `obs.body_text` (PLAN:96; probes.py:1251-1266) | not raised | Blocking | not raised | L3 |
| DP-5 | Acceptance "every refusal has its own distinct reason" against shared reasons (PLAN:96, 98, 102) | not raised | Blocking (label MEDIUM) | Medium | L1 |
| DP-6 | Task 9 `--from` "exactly as the brief names it" against Task 2's absolute-only, file-name-only rule (PLAN:52, 155) | Medium | not raised | Medium | L2 |
| DP-7 | Kept-copy conflict force against the guard-refused finish, no stated order (PLAN:127, 129; classify.py:359-366, 457-479) | Medium | not raised | not raised | L3 |
| DP-8 | Real-clock `kept_at` against fixed-clock tests that pass the window check (PLAN:52, 98, 142; conftest.py:170-172) | not raised | not raised | Medium | L3 |
| DP-9 | Slack can only come from the owner, because the only admit time is recorded in Task 10, which depends on Task 6 (PLAN:110, 138, 169) | not raised (calls it a gate) | not raised (intentional) | Medium | L2 |
| DP-10 | Notes: `contract_status` wording (PLAN:35), artifacts folder missing from the edit constraint (PLAN:26), Task 9's dependent-test list (PLAN:159) | Note | none | Note | L1 |

## Contradictions
- DP-3 grade: V2 Blocking against V1 and V3 Medium. DP-5 grade: V2 Blocking (its own label Medium) against V3 Medium. DP-1: V2 says Task 6 is intentional and does not see the test conflict.

## Unique contributions
- V1: DP-7 and the `contract_status` wording note. V2: DP-4. V3: DP-2, DP-8, DP-9, and the dependent-test note.

## Shared assumptions (none contradicted)
- A-001 (UNSTATED): all three treat the plan's description of the existing `_read` helper style as binding on the Task 5 tests.
- A-002 (STATED): B1 to B6 are fixed in the plan text (all three agree, each with plan lines).
- A-003 (UNSTATED): all three treat Orca's behaviour after `orca worktree rm` as unknown [INFERRED]; none could read it.
