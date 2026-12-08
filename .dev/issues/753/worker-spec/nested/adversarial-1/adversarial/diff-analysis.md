# Diff Analysis: spec Comparison (issue 753)

Blind mode: variants are labelled A (variant-1 file), B (variant-2 file), C (variant-3 file). No model names are used below.

## Metadata
- Generated: 2026-12-03
- Variants compared: 3 (A: architect persona, B: analyzer persona, C: backend persona)
- Total differences found: 23
- Categories: structural (3), content (8), contradictions (4), unique (5), shared assumptions (4)

## Structural Differences

| # | Area | A | B | C | Severity |
|---|------|---|---|---|----------|
| S-001 | Document organisation | 9 sections, 18 FR plus 6 NFR, component table (4.2), per-FR acceptance ids (AC-nnn.n), 418 lines | 9 sections, 12 FR plus 8 NFR, evidence table with file:line and verified flag, 206 lines | 10 sections, 7 FR (dense, multi-clause), API contract and data-integrity sections, 270 lines | Medium |
| S-002 | Acceptance criteria shape | Numbered AC per FR, each a concrete fixture | One "Acceptance:" sentence per FR | Bulleted criteria per FR, behaviour-level | Low |
| S-003 | Open-question presentation | Per question: recommended default, cost, consequence of the other choice | Per question: for, against, recommended default | One table, one row per question | Low |

## Content Differences

| # | Topic | A | B | C | Severity |
|---|-------|---|---|---|----------|
| C-001 | Role evidence read (Q4) | Collaborators list read twice (`permission=maintain`, `permission=admin`), explicit paging, per-row booleans `permissions.admin` or `permissions.maintain`; 2 calls per refresh | Per-actor permission endpoint, cached per run; accept only when returned id equals actor id and role is maintain or admin | Per-actor permission endpoint; use `role_name` because the legacy `permission` field maps maintain to write; reject null or mismatched user id | High |
| C-002 | Freshness and cost (Q3) | One snapshot per cycle and per verb call, 2 calls, outside the per-issue budget; staleness one cron period plus 240 s | Lazy per actor, cached for the run, cap K = 8 distinct actors, past K denied | Lazy per actor, memoized per cycle, cap 20 requests, 20 s per attempt | High |
| C-003 | Fixed logins and the file (Q5) | Keep as additional static allow-list (union with role set, exclusions win); generator stops copying maintainers | File and fixed logins stop granting authority; kept only for validation and the issue 900 seam | Replace; legacy material only for migration and audit, never unioned into live results | High |
| C-004 | Launch account (Q1) | Never approves through the role path; may approve only by explicit hand-listing in the static file (keeps today's opt-in and warning) | Denied by default; optional config key `approval_launch_account_allowed` (default false) to opt in | Accepted when it holds maintain or admin unless excluded; shared-login risk disclosed | High |
| C-005 | Plan-approval widening (Q6) | Same set through same function; widening stated in the PR and runbook; approval source reported | Same function; `check-config` transition report listing ids that lose and gain authority | Same set; acknowledged activation; installing code must not silently activate broader plan authority | Medium |
| C-006 | Audit and closed reasons | New closed verdict words (`roles_unreadable`, `launch_account`, ...), new audit skip reason `approver_roles_unreadable`, channel reason `actor-roles-unreadable` | Audit line carries source (role, excluded, launch_account, read failure reason); reuse existing failure vocabulary | Nonmembership and unreadable evidence distinguishable in diagnostics | Medium |
| C-007 | Generator behaviour | Generator stops reading maintainers, writes fixed logins minus launch account, empty list allowed | Generator stops treating maintainers as authority; file validation kept | Generator never overwrites or deletes hand files; fresh setup works with no maintainer list | Medium |
| C-008 | Residual demotion window | Bounded by one cron period plus 240 s | One cycle plus 240 s; in-cycle demotion after the read accepted as residual risk | May take effect next cycle; no atomic snapshot claim | Low |

## Contradictions

| # | Point of Conflict | A | B | C | Impact |
|---|-------------------|---|---|---|--------|
| X-001 | Does the launch account approve by role? | No (static opt-in only) | No by default (config opt-in) | Yes unless excluded | High: the owner decision, and security-sensitive because the owner and AI helpers share one login |
| X-002 | Is a person in the static file still approved after demotion? | Yes, if hand-listed (union) | No, role rule is the only authority | No, legacy grants never unioned | High: conflicts with the requirement that demoted people are dropped within one cycle unless the person is hand-listed on purpose |
| X-003 | Which GitHub read is authoritative | List filtered by permission with boolean checks | Per-actor endpoint, id compared | Per-actor endpoint using `role_name` | High: the per-actor `permission` field maps maintain to write, so B's "role is maintain or admin" is not decidable from `permission` alone; list filter semantics are unverified |
| X-004 | Cost model | Fixed 2 calls per refresh, any number of actors | Up to K = 8 calls, scales with actors | Up to 20 calls, scales with actors | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | Source-scan test that forbids any `in approvers` or `- config.approval_excluded_ids` outside the membership module; parity table T-PAR across the watcher, mover check, both plan channels and `claim-status` | High |
| U-002 | A | Finds that the Implement re-arm mover check has no exclusion today, and that the plan route flags but never denies the host login | High |
| U-003 | B | Evidence table of code claims with file:line and verified flag; `check-config` transition report of ids that gain or lose authority | Medium |
| U-004 | C | Binds a permission response to configured repository, API host and numeric actor id; denies a reused login; pagination by terminal metadata for approval history, not page length | High |
| U-005 | C | Migration rule: installing code must not activate broader plan authority until acknowledged; failed comparison reads mean the migration is not activated | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | The token the watcher runs with can read repository collaborators or a user's permission (needs repo-level read, possibly `read:org`) | All variants read a GitHub permission with the existing runner | High | UNSTATED (A mentions FU-9 only as a verify item) |
| A-002 | A user-owned repository (no organization) has a meaningful maintain or admin role set (an owner has admin, no maintain role exists) | All variants accept maintain or admin as the rule | Medium | UNSTATED |
| A-003 | One cycle of staleness is an acceptable meaning of "within one watcher cycle" for demotion | All variants cache per cycle | Medium | STATED (A, B, C each give a bound) |
| A-004 | `approval_excluded_ids` is a trustworthy, current, read-validated list and the process reads it each cycle | All variants make exclusions override | Medium | STATED in C (re-read each boundary), UNSTATED in A and B |

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 5
- Total shared assumptions surfaced: 4 (UNSTATED: 2 promoted, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-004, X-001, X-002, X-003, U-001, U-002, U-004

Taxonomy tags (AD-5): L3 (state mechanics): C-001, C-002, C-003, C-008, X-002, X-003, A-001, A-004. L2 (structural): S-001, C-004, C-005, C-006, C-007, X-001, X-004, A-002, A-003. L1 (surface): S-002, S-003.
