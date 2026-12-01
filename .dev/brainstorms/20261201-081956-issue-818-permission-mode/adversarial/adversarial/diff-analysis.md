# Diff Analysis: spec Comparison (issue 818)

## Metadata

- Generated: 2026-12-01T08:30:00Z
- Variants compared: 3 (V1 = opus architect, V2 = sonnet refactorer, V3 = haiku qa)
- Variant files: `variant-1-opus-architect.md`, `variant-2-sonnet-refactorer.md`, `variant-3-haiku-qa.md` (same folder)
- Total differences found: 17
- Categories: structural (2), content (8), contradictions (3), unique (4), shared assumptions (5, listed under A-NNN; 4 promoted)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Document layout | 13 numbered sections: verified facts table F1-F13, seed corrections, decision, requirements R-1..R-12, ACs, scaffolding seams | 13 sections: seed-claim check table, decision table, requirements R-1..R-8, ACs | Evidence list E1-E9, requirements R-1..R-6, 15-row test matrix, verification limits | Low |
| S-002 | Where the second-approver reasoning sits | Dedicated option table (block/flag/drop) against #753 and #722 | Same table plus a "debt cost" column | Two paragraphs in the recommendation; no option table | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Second-approver rule | DROP (count is the wrong axis; flag would be permanent noise) | DROP (rule already false in practice: two built-in logins) | FLAG: `warning: multiple_approvers_before_fu6` in `check-config` when more than one distinct listed id | High |
| C-002 | Code change | None; T10 pin and all tests untouched (R-12) | None (R-3) | Edit `cli.py` and `tests/issue_watch/test_cli.py` (golden output of the two-id test changes) | High |
| C-003 | How the mode is read | Five fields M1-M5: Orca Claude-command setting, process argv (`ps`), two env vars from `/proc/<pid>/environ`, `permissions.defaultMode` in three settings files, one in-session observation; a computed verdict | Human reads process args, the two env vars, launcher (ccsession or bare claude); `/status` is only a cross-check | Human reads the in-session mode indicator only; env, wrapper defaults and absent flags never count; `unobserved` is a valid result | High |
| C-004 | Record shape | Fixed field names M1-M5 + verdict (`default`, bypass, `unknown`) | Table: session, launcher, mode, how read, date | Row with 11 fields incl. session id, operation id, timezone, acceptance reference, verdict `pass`/`no-go`/`unobserved` | Medium |
| C-005 | Runbook edits | Replace the "default, interactive mode" sentence; delete the second-approver sentence; new residual-risk row R19; rewrite R13 and R18 mitigations; re-key FU-6 to "after #722"; move the Orca-defaults trace into FU-1 | Rewrite line 623 to "not yet read"; keep 628 per session; delete 629; re-key FU-6 trigger to #722 | Rewrite 623; replace 629 with the warning policy; split FU-6 into mode observation (before deployment) and actor checks (open) | Medium |
| C-006 | Enable gate | R-11: `enabled: true` only when, for both session kinds, verdict is `default` or the owner's written acceptance covers that kind | No new gate; re-read acceptance before the first governed launch (I-4) | Mode check passes only with session-bound evidence plus acceptance; unknown mode or missing acceptance cannot produce an overall go | Medium |
| C-007 | Delivery route | Now under #818, or fold into #823 (open decision D-3) | Fold into #823 (recommended, #813 precedent) | Either route; the pending live observation stays pending (R-6) | Low |
| C-008 | Extra seed-brief corrections | Third route to the mode: `permissions.defaultMode` in settings; Orca's Claude command setting; warning duplicated in `first_run.py:242-245`; FU-9 exists | `CC_CLAUDE_FLAGS`; `first_run.py` twin; the record "never existed" (not "removed"); acceptance home is `issue-pipeline-fu1.md` | `CC_CLAUDE_FLAGS`; retry argv is not 12 elements; hook `freshness-user-prompt.sh` substitutes `default` when the mode is missing; maintain-only collaborators do not prove admins | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | Is configuration evidence (argv, env, settings) acceptable proof of the mode? | Yes, combined into a verdict by R-2; in-session `mode=` is one corroborating field | Yes, process args and env are the primary source; `/status` is a cross-check | No. Env, wrapper defaults and absent flags "shall not count as observed mode"; only the in-session indicator counts | High |
| X-002 | Does the 2026-11-14 acceptance ("first test session runs with permission checks off") cover the claim session? | Says it names the first test session only and asks whether it extends to production claims and workers | Treats "claim session and worker" both as not covered by default | Says the first session IS the claim (runbook line 627: since 2026-11-17 the first session is the claim), so the acceptance covers the first test claim only, not later claims or the worker | Medium |
| X-003 | Is a count-based warning useful? | No: fires on nearly every generated file; no exit condition while #722 holds | No: carries no signal and costs two duplicate sites | Yes: keeps the unresolved risk visible; informational only | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V1 | Enable gate R-11 tied to the verdict per session kind; residual-risk row R19; R13/R18 rewrite; secrets rule (read two named env vars only) | High |
| U-002 | V2 | Records the acceptance in the existing `docs/designs/issue-pipeline-fu1.md`; says delivery is blocked on nothing except the line 623 rewrite | Medium |
| U-003 | V3 | 15-row test matrix; per-session time-bound rows; never describe a hand launch as a poll launch (T-15); the hook fallback cannot prove `default` | High |
| U-004 | V1 | Seam S-2: factor the duplicated `approver_is_launch_account` predicate before adding any second warning | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The owner-run live test still happens and will produce the observation | All three | A doc-only result depends on it | UNSTATED in the seed brief (open question) |
| A-002 | The mode of a launched session is readable from outside by a human with the tools named | V1, V2 | If it is not, the record is `unobserved` forever | UNSTATED |
| A-003 | Issues 753 and 722 are open and read as summarized (not re-read by the variants) | All three | Drives the drop/flag decision | STATED (seed brief; confirmed open on 2026-12-01 by the orchestrator) |
| A-004 | A doc-only change breaks no test (no test pins the runbook sentences) | V1 (grep empty), V2 (AC-6 check) | Hidden test failure | STATED |
| A-005 | The "second approver" count (distinct listed ids) is the right unit for the risk | V3 only; V1 and V2 reject it | Decides flag vs drop | UNSTATED (V3) / CONTRADICTED (V1, V2) |

## Summary

- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 3
- Total unique contributions: 4
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 1 in effect)
- Highest-severity items: C-001, C-002, C-003, X-001, X-003
- Taxonomy: L3 (state, guard, boundary, invariant) = C-003, X-001, A-002, A-005; L2 (architecture, component, interface) = C-001, C-002, C-005, C-006, X-002, X-003, C-004, C-008; L1 = S-001, S-002, C-007
- total_diff_points (for convergence) = 2 + 8 + 3 + 5 = 18
