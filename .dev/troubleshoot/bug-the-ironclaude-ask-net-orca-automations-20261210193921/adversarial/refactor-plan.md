# Refactoring Plan

## Overview
- Base: Variant 2 (Fix 2)
- Incorporated: Variant 1 (Fix 1)
- Planned changes: 5
- Overall risk: Medium (changes base's ledger-closing behaviour)

## Planned Changes

### Change 1 — Shared RELAY_SEND constant inside the exact match
- Source: Variant 1, Proposed change items 1-2 (U-001)
- Target: base Proposed change item 1
- Approach: replace — exact trimmed-command equality against `RELAY_SEND` (defined once in `src/superclaude/cli/sweep/asks.py`, imported by `src/superclaude/cli/asks/net.py` to build `PROMPT` with unchanged text)
- Rationale: C-001 (85%, both advocates); V2 advocate concession "Variant 2 should adopt U-001"
- Risk: Low

### Change 2 — Replace the `keep` guard with a non-reply resolution
- Source: debate C-002/X-001 concessions from both advocates
- Target: base Proposed change item 5
- Approach: replace — `store.observe(..., excluded: set[str])`: on a complete scan, an unseen pending in-scope row whose `row_id` is in `excluded` gets `resolution: "coverage_excluded"` (not `reply_observed`), so it leaves `pending_relays` (store.py:77) without claiming a reply; rows not excluded keep today's `reply_observed` rule (tests/asks/test_asks.py:173-187 unchanged)
- Rationale: V2's concession (keep holds the gate at 0 for undeliverable no-Run asks, relay.py:238-241) and V1's concession (reply_observed misstates the event, WORKER-CONTRACT.md:150)
- Risk: Medium (new resolution value; any consumer that enumerates resolutions must accept it — to be checked by the plan)

### Change 3 — Stale exclusion only for unjoined rows without a tab-map entry
- Source: A-001 QUALIFY (V1 refinement, uncontested)
- Target: base Proposed change item 3
- Approach: modify — `classify.py:1090`: `tail.ask_coverage_unknown and not (stale and not entries)`; Orca-joined rows (:1057) stay strict
- Rationale: keeps WORKER-CONTRACT.md:145 "every open worker terminal" strict; verify in the plan that `inp.tab_map` lists open tabs
- Risk: Medium

### Change 4 — Merge Variant 1's tests
- Source: Variant 1 Test plan (C-004)
- Target: base Test plan
- Approach: append — classify stale/fresh/Orca-joined/tab-entry cases; check() returns 1 in the same call when a no-Run row is absent from a complete scan; net.PROMPT contains RELAY_SEND; plus new: excluded unseen row → `coverage_excluded`, non-excluded unseen row → `reply_observed`
- Risk: Low

### Change 5 — Contract sentence covers the new resolution
- Source: both variants item 6 + Change 2
- Target: base Proposed change item 6
- Approach: modify — WORKER-CONTRACT.md:157 sentence states which sessions coverage excludes and that an excluded row's unseen ask is closed as `coverage_excluded` (never as a reply); owner's go required
- Risk: Low

## Changes NOT Being Made
- C-001 substring match (Variant 1): rejected — N12 false positive; V1 conceded.
- Keep-pending guard (Variant 2 original): rejected — re-creates the stuck gate (V2 conceded).
- Accepting the paid-suite `uv run --project … --run R` form as a relay job (V1 weakness #4 of V2): not adopted — those are developer/test sessions; exact match keeps them under normal coverage (fails open).

## Risk Summary
| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 | Low | matcher/prompt drift removed | revert commit |
| 2 | Medium | new ledger resolution | revert commit; rows stay `coverage_excluded` (inert) |
| 3 | Medium | stale scope narrower | revert commit |
| 4 | Low | tests only | — |
| 5 | Low | contract text (owner's go) | revert |

## Review Status
Auto-approved (non-interactive), 2026-12-10T20:07Z.
