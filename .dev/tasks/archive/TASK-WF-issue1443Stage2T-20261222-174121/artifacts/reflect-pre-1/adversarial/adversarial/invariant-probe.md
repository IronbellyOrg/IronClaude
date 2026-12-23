# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: fault-finder sub-agent (model sonnet, independent of both advocates), raw output kept at `fault-finder-findings.md` in this folder. Nothing was run by the fault-finder; Git behaviour claims are from reading code and Git documentation.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The C-001 fix is order-neutral; staging `zz-last.dat` after the filter config and `.gitattributes` would run the clean filter and pre-create the marker | UNADDRESSED | MEDIUM | test_git_config_hole.py:92-96, :168-173 (existing pattern stages before config), :180-183; plan 89-91 give no order |
| INV-002 | state_variables | One stat-dirtying is enough; existing tests dirty before and again after the control (:181/:183, :198/:200), else the closing negative can pass vacuously | UNADDRESSED | MEDIUM | test_git_config_hole.py:176-206, :79-80, :92-96; plan 91 |
| INV-003 | sufficiency_challenge | The C-001 fix alone makes the second Task 4 test pass (gate walk G1-G6) | UNADDRESSED | MEDIUM | Passes, but validity depends on INV-001/INV-002; test_git_config_hole.py:73-96; probes.py:1373-1399, :1418-1423 |
| INV-004 | guard_conditions | "Module-level import or None sentinel" are equal fixes for C-003; a None default stored unmapped breaks Task 3's "config call record has the default limit" | UNADDRESSED | MEDIUM | conftest.py:78-97; plan 34, 71 |
| INV-005 | sufficiency_challenge | The NameError fix alone makes Task 1's acceptance commands pass | ADDRESSED | LOW | conftest.py:78-79, :117 (only `_git` stand-in); commands.py has no `limit=`; plan 42 |
| INV-006 | guard_conditions | The Task 5 `_git` stand-in will accept `limit=` and return text for status; a TypeError or bytes reply escapes `read_worktree` (only GitCallFailed caught) | UNADDRESSED | MEDIUM | plan 106; probes.py:1418-1429, :1433-1436; conftest.py:106-108 |
| INV-007 | guard_conditions | Callable check-attr responders drop the empty split tail; otherwise the new exact-count rule refuses the reply | ADDRESSED | LOW | plan 52, 70; probes.py:1392-1398 |
| INV-008 | count_divergence | Task 2 batch rule and Task 3 edge bullet use the same byte unit (NUL included); a path of exactly ATTR_BATCH_BYTES is not covered by the own-batch sentence | ADDRESSED | LOW | plan 52, 71, 72 (wording only) |
| INV-009 | count_divergence | The "over 8 MiB" and "near 1.4 MiB" figures hold (9,090,000; 9,360,000; 10,080,000; 11,790,000 bytes; about 1.36 MiB worst reply) | ADDRESSED | LOW | plan 32, 55, 71, 76, 89-90, 106; probes.py:112, :118 |
| INV-010 | collection_boundaries | Empty list, empty entry, unmerged duplicate paths behave as the plan states | ADDRESSED | LOW | plan 52; probes.py:1389-1399; test_probes_allowlist.py:3263-3274 |
| INV-011 | collection_boundaries | Order of count check and driver check inside a batch is irrelevant (malformed reply with a driver value gives FILTER_REASON or not-readable) | UNADDRESSED | LOW | plan 52, 74 |
| INV-012 | interaction_effects | After the one-window attribute walk the status call still gets the full stale `timeout`; one worktree can overshoot the total budget by one window (same as old worst case) | UNADDRESSED | MEDIUM | probes.py:264-270, :1413-1428; plan 52, 75 |
| INV-013 | interaction_effects | Task 3 Time bullet compares with `Budget.budget_reason()` literally; the row text is `_unscanned(...)` without the `unscanned: ` prefix | UNADDRESSED | LOW | plan 75; probes.py:768-772; test_probes_allowlist.py:3684 |
| INV-014 | interaction_effects | GitFake callable responses and the `limit` record key leave existing tests intact | ADDRESSED | LOW | conftest.py:98-108; test_trim_tracked.py:89-92; test_pr_source.py:281-285 |
| INV-015 | sufficiency_challenge | Tasks 3 and 4 pin batching (degenerate implementations a-f each fail a named test; Task 3 alone catches one call with the large limit) | ADDRESSED | LOW | plan 36, 71-72, 89-91; probes.py:1389-1399 |
| INV-016 | collection_boundaries | The memory caveat covers only peak bytes while reading; parsed status state for up to about 700,000 entries is also retained per worktree for the sweep | UNADDRESSED | MEDIUM | probes.py:710-733, :1288-1305, :2114-2118; plan 23, 32 (multiplier estimated) |
| INV-017 | state_variables | Task 4 per-call time is only a note; a call over 10 s shows as `worktree not readable`, indistinguishable from the old failure | UNADDRESSED | LOW | plan 52, 94; probes.py:1425-1426; test_git_config_hole.py:99-100 |
| INV-018 | state_variables | Task 5 third case holds only without a read `orca worker-list` source in the payload | ADDRESSED | LOW | observation.py:254-275, :292-298, :342-377; test_observation.py:471-479, :599-604; plan 106 |
| INV-019 | state_variables | Batching does not lengthen the gap between path snapshot and status | ADDRESSED | LOW | probes.py:1384-1399, :1418-1423; plan 52 |

## Summary

- **Total findings**: 19
- **ADDRESSED**: 9
- **UNADDRESSED**: 10
  - HIGH: 0
  - MEDIUM: 7 (INV-001, INV-002, INV-003, INV-004, INV-006, INV-012, INV-016)
  - LOW: 3 (INV-011, INV-013, INV-017)

Invariant probe gate: no HIGH + UNADDRESSED item, so convergence is not blocked.
WARNING: 7 MEDIUM-severity UNADDRESSED invariant(s) detected. Items: INV-001, INV-002, INV-003, INV-004, INV-006, INV-012, INV-016. These items do not block convergence but should be reviewed.

Use in the merge: INV-001 to INV-004 and INV-016 refine the fix text or caveat of findings that both cards already hold (merged into prose, no new citation added to the findings block). INV-006, INV-011, INV-012, INV-013 and INV-017 are new observations that neither card raised; under the merge rule "never invent a finding" they are not added to the merged card and are reported to the caller instead.
