# Refactoring Plan (base: Variant 1, architect)

## Overview
- Base variant: `variant-1-opus-architect.md`
- Incorporated from: V2 (refactorer), V3 (qa), invariant probe findings
- Change count: 14 planned, 6 rejected
- Overall risk: Medium (CLI signature change; approver rule change needs a pre-deploy check)

## Planned Changes

| # | Change | Source | Target in base | Rationale (debate evidence) | Risk |
|---|--------|--------|----------------|-----------------------------|------|
| R-1 | Replace `release_with_approval` by a check inside `release()` itself: required keyword-only `approvals_dir`, `issue`, `plan_hash`; stage fixed to `plan`; no unchecked sibling | V2, V3 | base FR-1, FR-4, section 7 seams | V1 conceded in `debate-r2-v1.md` section 1; callers are only the CLI and tests (INV-009) | Low |
| R-2 | The row check runs before `.ok` handling, so a revoked row refuses even when `.ok` exists; the file is kept | V3 | base FR-3 | V1 and V2 conceded (C-006) | Low |
| R-3 | Drop the empty-evidence refusal; refuse only on no row, invalid row, revoked | V2 critique | base FR-2 | V1 conceded | Low |
| R-4 | Named refusal words: `no-approval`, `approval-invalid`, `approval-revoked`, `bad-approval-key` | V2 | base FR-2 | V3 adopted them (C-008) | Low |
| R-5 | No lock; state the sampling contract in code docstring and docs: authorization is sampled when the row is read, a revoke overlapping the release can lose, revoke after release does not retract | V3 wording, V1/V2 decision | new limits text | Unanimous after `debate-r2-v3.md` section 2; `approval_guard` alias noted as the owner-requested route | Low |
| R-6 | Map every `ApprovalError` from the row check to a closed refusal word; validate `--plan-hash` as 64 lowercase hex and `--issue` as a positive integer at the click layer | INV-003 | base FR-2, FR-4 | Missing required options still exit 2 (usage); refusals exit 1; tests tell them apart | Low |
| R-7 | In `release()`, refuse an approvals directory that is a symlink or not a directory, as `_locked` does for writes (`approval_record.py:101-105`) | INV-004 | base FR-2 | Read path never checks it | Low |
| R-8 | Test plan reduced to four groups: (1) `release()` matrix: no row, recorded, instructed, acked, revoked, revoked with `.ok` present, bad directory, with "no new release file and no row mutation" asserted on every refusal; (2) approver predicate on both channels: unlisted assignee refused, listed approver passes, later-assigned commenter refused; (3) guard end-to-end chain (no row blocks, row releases); (4) docs-marker test. Fixture audit of `test_stage_predicates.py` lines 108-109, 203-204, 298, 353-354, 461-473, 517-518 is an implementation step | V1, V3, INV-007 | base section 4 | V2 and V3 agreed in Round 2 | Low |
| R-9 | Pipeline parity with the watcher: `_load_stage_inputs` subtracts `config.approval_excluded_ids` from the approvers set (`cli.py:266-276`), as the watcher does (`cycle.py:950`, `:1083`); test: an excluded id that is in the approvers file does not approve on either channel | INV-001 (HIGH) | new FR | Verified by the orchestrator; without it the shared account stays an approver once the assignee clause goes | Medium (owner may rely on the old behaviour; named in the owner decision) |
| R-10 | Migration: before deploy run `stage-status` on each open plan-only issue, confirm the owner's numeric id is in the approvers file and not in `approval_excluded_ids`; inspect and revoke rows written under the old rule for unreleased workers before dispatch resumes | V1 FR-9, V3, INV-002 | base FR-9 | A-005 stays UNVERIFIED until run on the live host | Medium |
| R-11 | Limits text: row is the coordinator's record, not proof of approval (A-002); supplied issue and hash are not bound to the session or recomputed (INV-005, A-004); the store owner must equal the caller (A-003) | INV-002, INV-005, V2 FR-4a | base section 5 | Accepted limits, no code gate | Low |
| R-12 | Reword the success claim: the change closes the assignee shortcut and makes the `release-worker` command require a live approval row; direct creation of the `.ok` file by a same-user worker stays a seatbelt-level limit. Docs-marker lines: `RELEASE-SEATBELT`, `APPROVER-RULE: approvers file only` | INV-010 (HIGH), V1 U-001 | base FR-8 | Claim 4 was nearly vacuous for the deployed single-account setup | Low |
| R-13 | Owner-facing follow-up: the "assigned at the time of approval" rule is recorded as a possible later change (needs `EVENTS_JQ` widened, `github.py:57-60`, and tests); owner choice text from `debate-r2-v2.md` section 4(d). Decision record under `.dev/issues/698/` | V2 | new section | V2 conceded the rule; keeps the option visible | Low |
| R-14 | Docs list: `issue-pipeline-fu1.md`, `issue-pipeline-guard-g2.md`, `cli-groups.md`, `issue-watcher.md` (one sentence), and the full new command form in the hook doc if it shows the old one | V1 | base FR-8 | `docs/designs/sc-issue-launch-level-hook.md:174` and `issue-pipeline-guard-g2-no-to.md` also name the verb: reread, edit only if the old form is shown | Low |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|---|---|---|
| C-003 | V2: assignee at event time, legacy fallback | Needs a widened events projection in `issue_watch`; fallback re-admits the shortcut under one login (X-002, X-003); V2 conceded |
| C-004 | V3: lock across check and create, exit 75 | Needs a new error path; revoke after release does not retract; unanimous in Round 2 |
| C-005 | V2: comment-only edit in both guard copies | Forces byte-identical copies and an independent review for no behaviour change; V2 conceded |
| C-009 | V1: empty-evidence refusal | Unverified guess; V1 conceded |
| C-010 | V2 history tests, V3 lock-contention, exit-75 and extra symlink tests | Out of the chosen design |
| (c) | OS-level store split | Owner-run work outside the repo; recorded in the limits text, not built |

## Risk Summary
- R-1, R-6: the old one-argument `release-worker` form stops working (usage error, nothing released). Rollback: revert.
- R-9, R-10: approvals that relied on assignment or on an excluded id stall at `awaiting-approval`. Rollback: revert the predicate commit; no rows or files are rewritten.

## Review Status
Auto-approved (non-interactive run).
