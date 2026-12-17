# Diff Analysis: spec comparison (issue 698)

## Metadata
- Generated: 2026-11-28T13:30:00Z
- Variants compared: 3 (V1 = architect, `variant-1-opus-architect.md`; V2 = refactorer, `variant-2-sonnet-refactorer.md`; V3 = QA, `variant-3-haiku-qa.md`). Model note: V1 ran on the session model (not Opus, owner rule); see the return contract.
- Total differences found: 1 structural, 13 content, 3 contradictions, 3 unique contribution groups, 7 shared assumptions
- Orchestrator verification done before the debate (live source, branch ironbelly/issue-698):
  - `EVENTS_JQ` (`src/superclaude/cli/issue_watch/github.py:57-60`) projects only `id, event, label, actor_id, actor_login, actor_type, created_at`; `assignee` is not kept, so assigned/unassigned events cannot name a person without widening it.
  - `approval_record.record_show` (`approval_record.py:374`) is a lock-free read; mutations use `_Guard`/`_locked` (`:101-123`, private) over `FileStore.lock()`.
  - `cli.py:274` calls `cycle.validate_approvers(config.approvers_file)`; the file is required to exist.
  - `release-worker` appears only in `cli.py`, both guard copies, `tests/issue_pipeline/test_release.py`, `tests/hooks/test_launch_level_guard_worker.py`, `docs/user-guide/cli-groups.md`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/designs/issue-pipeline-guard-g2-no-to.md`.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Document shape | Numbered sections: decisions, FR-1..9, files, tests, stops/does-not-stop, risks, seams, confidence | Decisions, evidence, FR-1..9 (+4a), files, tests, docs, risks, unprotected | Prose decisions, FR-1..6, one test list, docs/risks/rollback in prose; no separate files list | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Release option | (b)+(d), reject (a), (c) owner-only | same | same | Low (agreed) |
| C-002 | Where the approval check lives | New `release_with_approval(...)`; `release()` stays the unchecked primitive | Change `release()` itself: new required args | Change the release helper itself (covers direct imports) | Medium |
| C-003 | Approver rule | Approvers file only; delete the assignee clause | Assignee as of the event time from assigned/unassigned history; fail closed if unreadable; legacy fallback to current membership | Approvers file only | High |
| C-004 | Concurrency of check and create | None | None | Hold `FileStore.lock()` across row check and `.ok` creation; lock-held exit 75 | Medium |
| C-005 | Guard script edit | None (FR-7: no guard change) | Comment-only edit in both copies; independent review | None (no hook change required) | Medium |
| C-006 | Existing `.ok` and a revoked row | Check runs before `.ok` creation only | `already-released` kept for a repeat call with a valid row | Approval checked even when `.ok` exists; revoked row refuses and file is not deleted; revocation after release documented as not retracting | Medium |
| C-007 | CLI option shape | `--approvals-dir --issue --stage --plan-hash` required | `--issue --plan-hash --approvals-dir` required, stage fixed, no default dir | Positional `approvals_dir` plus `--issue --plan-hash`, stage fixed | Low |
| C-008 | Refusal words | `no-approval`, `approval-revoked` | adds `approval-invalid`, `bad-approval-key` | closed reasons unnamed; adds `lock-held, retry` exit 75 | Low |
| C-009 | Empty-evidence row | Refuse as `no-approval` (to be confirmed in implementation) | not mentioned | not mentioned | Low |
| C-010 | Test additions | Release x6, predicate x2 (+fixture audit), docs-marker test | Release x6, predicate x7 (history cases), status test | Release (parameterised, lock, symlink), CLI contract, predicate matrix, status JSON, guard end-to-end chain | Medium |
| C-011 | Docs scope | fu1, guard-g2, cli-groups, issue-watcher, hook doc; marker lines pinned by a test | fu1, guard-g2, cli-groups; decision record under `.dev/issues/698/` | fu1, guard-g2, cli-groups | Low |
| C-012 | Deployment migration | Pre-deploy `stage-status` check on open plan-only issues; add numeric ids to approvers file first | Escape hatch: add id to approvers file; no migration needed for approvers | Populate approvers file; inspect and revoke inappropriate old rows before resuming dispatch | Medium |
| C-013 | Limits section | 6-point does-not-stop list; (c) shape for the owner | Unprotected list; owner decision: open separate issue for (c) | Still-unprotected paragraph; separate-account design deferred | Low |

## Contradictions

| # | Point of Conflict | Position A | Position B | Impact |
|---|-------------------|-----------|-----------|--------|
| X-001 | Is the approvers file a usable authority today? | V1: required config input (`cli.py:274`, `issue-watcher.md:142`), immutable numeric ids; deletion is the whole change | V2: "nobody has populated" it for existing flows, so approvers-file-only is a large behaviour change | Medium. Orchestrator check: the file must exist (`cli.py:274`); whether it holds the owner's id on the live host is UNVERIFIED |
| X-002 | Can assignment history be read? | V2: UNVERIFIED, starts by confirming the events feed | V1: UNVERIFIED, would need a new parser, extra pages, a new closed reason | High. Orchestrator check: the projection `EVENTS_JQ` drops the assignee, so V2's FR-5 must widen the issue_watch events projection (a second module and its tests) |
| X-003 | Is approving by "assignee at event time" safe for legacy issues? | V2: fall back to current assignee membership when a login has no events | V1/V3: any assignee clause leaves a mutable GitHub-side value anyone with triage rights can change | High. Under the same-login limit the host login is usually an assignee, so the fallback can re-admit the shortcut |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | V1 | Extension seams (`release_with_approval` and `_is_allowed_actor` as the single places for later binding or a timeline rule); docs-marker test (`RELEASE-SEATBELT`, `APPROVER-RULE`) that pins decision (d) and the approver result | High |
| U-002 | V2 | Event-time method with same-second fail-closed ties; decision record in `.dev/issues/698/`; FR-4a "session not bound to issue"; owner question whether to track (c) as a separate issue | Medium |
| U-003 | V3 | Lock across check and create; revoke-after-release limitation; no-follow and mode checks kept; guard end-to-end chain test (no row blocks, row releases); pre-rollout revocation of old rows | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted |
|-------|-----------|------------------|----------------|----------|
| A-001 | One GitHub login and one OS user run coordinator and worker (fu1 section 4) | All three limits sections | STATED | No |
| A-002 | A row in the approvals store means a person approved the plan | (b) in all three | UNSTATED. `record_create` is written by the coordinator after its own check; the store does not re-verify GitHub | Yes |
| A-003 | The coordinator, not the worker, runs `release-worker` and owns the store (`release._real_dir` needs owner == caller) | (b) in all three | UNSTATED in V2 and V3; V1 states it for (c) only | Yes |
| A-004 | The issue number and plan hash passed at release are the current ones for that session | (b) in all three | UNSTATED (V1 limit 6, V2 FR-4a, V3 unprotected paragraph state the session-to-issue gap, not stale hashes) | Yes |
| A-005 | The owner's numeric account id is in the approvers file on the live host | V1, V3 | UNSTATED in V3; V1 says UNVERIFIED | Yes |
| A-006 | No caller of `release-worker` other than docs and tests exists | V1, V2 | STATED (grep); orchestrator confirmed for this worktree. Callers outside this repo (the user's installed coordinator runbooks, other worktrees) are not covered | No |
| A-007 | Revoking a row after release is not required to retract the release | V1, V2 silent; V3 states | STATED (V3) | No |

## Summary
- Total structural differences: 1
- Total content differences: 13
- Total contradictions: 3
- Total unique contributions: 3
- Total shared assumptions surfaced: 7 (UNSTATED: 4 promoted, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: C-003, X-002, X-003
- Debate diff-point denominator: S 1 + C 13 + X 3 + A 4 promoted = 21
- Taxonomy tags: L3 (state/guard/boundary): C-004, C-006, X-003, A-002, A-004, A-005; L2 (structural): C-002, C-003, C-005, C-007, X-001, X-002, C-010, C-012, A-003; L1 (surface): S-001, C-008, C-009, C-011, C-013; C-001 L2
