# Merge Log

- Base: Variant 2 (Fix 2), variant-2-original.md
- Incorporated: Variant 1 (Fix 1), variant-1-original.md
- Plan: refactor-plan.md (auto-approved 2026-12-10T20:07Z)
- Output: merged-output.md
- Merge date: 2026-12-10T20:07Z

## Changes

### Change 1 — Shared RELAY_SEND constant inside the exact match
- Status: applied
- Target: Proposed change item 1
- Before: `is_relay_job(parsed)` compared the trimmed command with the literal string `superclaude asks relay --send`; `net.py` had its own copy of the text.
- After: `RELAY_SEND` is defined once in `src/superclaude/cli/sweep/asks.py`; `is_relay_job` uses exact trimmed equality against it; `src/superclaude/cli/asks/net.py` imports it to build `PROMPT` with unchanged text (installed automation does not need recreating, from Variant 1 item 2). Item numbering kept so items 5 and 6 still match the plan's targets.
- Consequential edits: title now names the shared constant; Risks "More files touched" adds net.py.
- Provenance: Variant 1, Proposed change items 1-2 (U-001); debate C-001 (85%).

### Change 2 — Replace the `keep` guard with a non-reply resolution
- Status: applied
- Target: Proposed change item 5
- Before: `observe(..., keep: set[str])` skipped closing rows in `keep`, so they stayed pending.
- After: `observe(..., excluded: set[str])` closes an unseen pending in-scope row in `excluded` with `resolution: "coverage_excluded"`, so it leaves `pending_relays` (store.py:77) without claiming a reply; rows not excluded keep the `reply_observed` rule (tests/asks/test_asks.py:173-187 unchanged); `relay.py:190-196` passes `excluded_rows`; the plan must check consumers that enumerate resolutions.
- Consequential edits: title ("a guard so excluded rows never close a pending ask" replaced, since it now contradicts item 5); Evidence N11 bullet reworded to the new rule; Risks bullet "An undelivered ask on an excluded row keeps the precheck at 0 until delivered" replaced by the new-resolution risk and the plan's rollback note; Test plan base item `observe(..., keep=...)` leaves S9 pending replaced (see Change 4).
- Provenance: debate C-002/X-001 concessions (V1: reply_observed misstates the event, WORKER-CONTRACT.md:150; V2: keep holds the gate at 0, relay.py:238-241); refactor-plan Risk Summary row 2.

### Change 3 — Stale exclusion only for unjoined rows without a tab-map entry
- Status: applied
- Target: Proposed change item 3
- Before: `classify.py:1090`: `and not stale` for unjoined rows.
- After: `tail.ask_coverage_unknown and not (stale and not entries)` (`entries` from classify.py:1071); Orca-joined rows (:1057) stay strict; plan must verify `inp.tab_map` lists open tabs. Exclusion record wording updated to "stale without a tab-map entry".
- Consequential edits: Risks gains the `inp.tab_map` assumption bullet (WORKER-CONTRACT.md:145).
- Provenance: debate A-001 QUALIFY (Variant 1 refinement, uncontested); base-selection "A-001 refinement".

### Change 4 — Merge Variant 1's tests
- Status: applied
- Target: Test plan
- Before: base tests only (no classify tests, no same-call close test, no net.PROMPT test; a `keep` test).
- After: appended Variant 1 tests: tests/sweep/test_asks.py cut relay-job tail → known / cut worker tail → unknown; tests/sweep/test_classify.py stale/fresh/Orca-joined plus the tab-map-entry case; same-call check() → 1 for an absent no-Run row; net.PROMPT contains RELAY_SEND; Variant 1's existing test `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` added to the Existing line. New plan tests: excluded unseen row → `coverage_excluded`; non-excluded unseen row → `reply_observed`. The base `keep` test was replaced by the `excluded` test.
- Note: the relay-job/worker cut-tail pair and the existing-test name come from Variant 1's Test plan (lines 33, 36), which Change 4 names as its source; the plan's approach list does not spell them out.
- Provenance: Variant 1 Test plan (C-004) + refactor-plan Change 4 new items.

### Change 5 — Contract sentence covers the new resolution
- Status: applied
- Target: Proposed change item 6
- Before: "one sentence on the exclusions (owner's go)".
- After: the sentence names the excluded sessions (ask-net job's own sessions matched by exact `RELAY_SEND`; unjoined transcripts idle past the sweep window with no tab-map entry) and states that an excluded row's unseen ask is closed as `coverage_excluded`, never as a reply; owner's go required.
- Provenance: both variants item 6 + Change 2.

## Post-merge validation

- Heading structure: PASS. One H1 (title), then H2 in base order: Problem statement, Proposed change, Evidence, Risks, Test plan, Documented constraints to honor. No level skips. Provenance header and one `<!-- Source: ... -->` comment per section present.
- Documented constraints to honor: PASS, byte-identical to the base (checked with diff from the heading to end of file).
- References: PASS. Every file:line citation in merged-output.md appears in variant-1-original.md, variant-2-original.md, refactor-plan.md or debate-transcript.md (store.py:77 and classify.py:1057 from the plan; classify.py:1071 from the debate and base-selection; all others from the variants). N-numbers (N4-N6, N9-N12) and E1 carried from the base unchanged.
- New contradictions: none. Checked: title vs item 5 (title updated); Risks no longer claims the precheck stays at 0 for excluded rows; Evidence N11 consistent with the unchanged `reply_observed` rule for non-excluded rows; Test plan no longer has a `keep` test; item 6 matches items 1, 3 and 5. Problem statement kept unchanged; its "would record an answer that never happened" concern is now answered by item 5.

## Summary

- Planned: 5
- Applied: 5
- Failed: 0
- Skipped: 0
