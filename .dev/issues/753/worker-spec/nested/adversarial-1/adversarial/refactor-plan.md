# Refactoring Plan (issue 753)

## Overview
- Base variant: A (`blind/variant-A.md`, file `variant-1-opus-architect.md`), combined score 0.9167 (B 0.8662, C 0.8663).
- Incorporated variants: B (6 changes), C (8 changes); invariant-probe findings (INV-xxx) resolved as new requirements.
- Planned changes: 21 (G = fix a known defect in A, N = incorporate from another variant, I = resolve an invariant finding).
- Overall risk: Medium (modifies FR-001, FR-003, FR-008, FR-013, FR-014, FR-015, FR-017, FR-018, Q1, Q5 and sections 4.3, 6.1, 7; adds FR-020 to FR-024).
- Merge rule: keep A's numbering, FR-003 precedence table, component table (4.2), AC ids, "consequence of the other choice" format. New requirements get the next free FR and AC numbers. Every changed block carries a provenance comment.

## Planned Changes

### Group G: defects in the base
| # | Change | Target in A | Rationale (debate evidence) | Risk |
|---|--------|-------------|-----------------------------|------|
| G1 | Decide on the required `role_name` (exact `maintain` or `admin`); `permissions.admin`/`permissions.maintain` are a consistency check only where present; an absent optional key means no information, not disagreement | FR-001, AC-001.2, 4.3 | Round 2 A concession; X-003; INV-006 | Medium |
| G2 | Static ids: the file stays a static allow-list (union) but `check-config` reports every static id with no current role; the owner decision Q5 records the stricter alternative and the INV-003 finding that a "confirmed" state has no home without a schema change | FR-003 row 3, Q5, FR-017 | C-003, X-002; INV-003 | Medium |
| G3 | Resolve FR-018 versus NFR-004: a rate-limited or failed roster read makes the snapshot unreadable for role-only actors, the cycle continues, static ids keep working; the cycle never stops for a role read | FR-018, NFR-004 | Round 2 A; INV-005 | Medium |
| G4 | Rename "the G1 read" to "the account read (cycle.py:826)" so it does not collide with goal G1 | FR-005 | Selected-base defect list | Low |
| G5 | Replace the `scope_missing` fallback trigger with a dedicated classification inside the role-read function (plain 401, 403, 404 on the list call, not `classify`), and route role-read failures around the per-issue `_val` handler | 4.3, FR-002 | INV-005 | Medium |

### Group N: incorporated from other variants
| # | Change | Source | Target in A | Rationale | Risk |
|---|--------|--------|-------------|-----------|------|
| N1 | Bind evidence to configured repository, API host, numeric actor id; deny null `user`, a different id, a reused login | C FR-004, 4.1 | FR-001, FR-002 | C-001, X-003 | Low |
| N2 | Generator never overwrites or deletes hand files; an empty static list must not stop role-based operation | C FR-006 | FR-014 | C-007 | Low |
| N3 | Acknowledged activation: installing code changes nothing for an enabled config until the owner turns the rule on | C FR-006, section 6; B OQ-6 | FR-008, FR-019, new FR-020 | C-005; INV-019 | Medium |
| N4 | Demotion invalidates an old approval at re-evaluation; failure before authorization consumes no approval event | C FR-005 | FR-013 | INV-002, INV-023 | Medium |
| N5 | Warnings describe effective authority; "unknown" is never an all-clear | C section 6 | FR-017 | INV-011 | Low |
| N6 | HTTP error interpretation table: 401, plain 403, 404, 304, redirect, rate-limit headers | C 4.3 | FR-002, FR-018 | C-006 | Low |
| N7 | `check-config` transition report: ids that lose and ids that gain authority | B OQ-5, OQ-6 | FR-017, Q5 | C-003, C-005 | Low |
| N8 | Evidence table (claim, file:line, verified yes or no) | B section 4 | Appendix A to section 1 | U-003 | Low |
| N9 | Reuse the existing failure vocabulary; record the decision source on each audit line; new verdict words are detail fields only | B NFR-007, FR-012 | FR-015 | C-006 | Medium |
| N10 | Launch-account opt-in offered in two forms for the owner: hand-listing in the static file (today) or an optional `approval_launch_account_allowed` key (default false) | B OQ-1 | Q1, FR-005 | C-004, X-001 | Low |
| N11 | Renamed or reused login denial; the standalone verb's own short deadline | B F8, F12 | FR-002, FR-011 | Round 2 B | Low |
| N12 | Compact fail-closed matrix of failure modes | B section 6 | 6.1 | Round 1 B | Low |
| N13 | Test rows for same id in two repositories or hosts, credential change, crash between read and commit, duplicate event replay | C section 8 | section 7 (T-ISO, T-REPLAY) | Round 1 C | Low |
| N14 | Per-actor permission read as a documented fallback, cap set from measurement not 8 or 20, fallback trigger per G5 | C 4.3, FR-007 | 4.3, NFR-001 | C-001, C-002 | Medium |

### Group I: resolutions of HIGH and MEDIUM invariant findings (new requirements; not debated)
| # | Change | Finding | New text | Risk |
|---|--------|---------|----------|------|
| I1 | Stored plan approval rows are re-judged at release by the same function; a row whose actor no longer qualifies is not released (the row stays on disk) | INV-002 (HIGH) | FR-021, `release.py` consumer, FR-013 | High |
| I2 | A static-id confirmation home does not exist; this plan chooses union plus report, and states the Q5 alternative that needs a schema change | INV-003 (HIGH) | Q5 DECISION-NEEDED, FR-017 | Medium |
| I3 | An approvers file with no ids is valid when it holds only comments, because the role source can still approve; `validate_approvers` change, generator may write such a file; `check-config` warns when static and role evidence are both empty; an unreadable role source with an empty static list approves nobody | INV-010 (HIGH) | FR-014, FR-022 | High (loosens a validator) |
| I4 | Optional top-level key `approver_roles` (`off` default, `on`); `off` keeps today's behaviour exactly; the key needs a `_TOP_KEYS` update and a deploy-code-first order | INV-019 (HIGH) | FR-020 | Medium |
| I5 | `check-config` performs one roster read and reports readable, unreadable or "token cannot list"; setting `approver_roles` to `on` is gated on a readable report | INV-022 (HIGH), A-001 | FR-023 | Low |
| I6 | An unreadable roster is a cycle-level condition: one warning line per cycle with the read failure kind, not only per-candidate `not_approved` | INV-020 | FR-015 | Low |
| I7 | Standalone verbs state which account is the launch account: the configured `owner_account_id` plus the account of the token that runs them; a maintainer running a verb with their own token is not treated as the launch account unless it equals `owner_account_id` or the watcher's account | INV-007 | FR-005 | Medium |
| I8 | Role reads count as shared calls with an explicit cap (2 reads times PAGE_CAP) and the cycle deadline; they never take calls from the per-issue pool | INV-012 | NFR-001 | Low |
| I9 | `stage-status` and `claim-status` report the evidence read time and role state; they may disagree with the next cycle and say so | INV-018 | FR-024 | Low |
| I10 | Retroactive effect: a promotion makes older approvals by that person count; documented as accepted, bounded by `approval_before_init` | INV-001 | 6.4 | Low |
| I11 | Operator count and warning lines (`approvers_file entries`, `approver_is_launch_account`) are reworded to state what they measure | INV-011 | FR-017 | Low |

## Changes NOT Being Made
| Diff point | Non-base approach | Why the base stays |
|------------|-------------------|--------------------|
| C-002 / X-004 | Lazy per-actor reads capped at 8 or 20 | Cost independent of actor count won the debate, conditional on a readable roster; kept as fallback only (N14) |
| C-003 | Replace the file outright (C, B Round 1) | Needs a config schema change and drops non-role approvers on user-owned repositories; recorded as the Q5 alternative |
| C-004 | Accept the launch account by role (C Round 1) | C conceded in Round 2 |
| U-004 (part) | Pagination by terminal metadata for approval history (C) | Out of scope for this issue; C withdrew it |

## Risk Summary
- I1 and I3 are the highest-risk changes: I1 touches the release path of plan approval, I3 loosens a security validator. Both are new requirements and not debated; they are flagged DECISION-NEEDED where they change authority.
- Rollback: the `approver_roles: off` default restores today's behaviour without code removal.

## Review Status
Auto-approved (non-interactive). Timestamp 2026-12-03.
