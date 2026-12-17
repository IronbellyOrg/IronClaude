# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis (agent output, normalized to INV-NNN rows)

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | collection_boundaries | Adding #984 and #985 fixes the end-section hole; Task 5's scan skips the whole `end` section | UNADDRESSED | HIGH | Re-run of the plan's token rule on the document: 306 distinct numbers outside register and end (matches the bullet) and 13 numbers that appear only in `end` with no register row: 824, 898, 960, 964, 969, 972, 979, 983, 984, 985, 986, 1032, 1036. #1032 and #1036 are the pull requests behind the #921 and #590 closures (gap-coverage-761.md:2662). |
| INV-002 | collection_boundaries | The rule "`#<n>` not preceded by a letter" finds every unregistered number | UNADDRESSED | MEDIUM | Cross-repo tokens such as `Coder#525` and `IronFlow#4` are cited outside the register without a row for that repo; the letter-prefix rule excludes them. |
| INV-003 | collection_boundaries | "After the last row" (plan:104) points to the S-row table | UNADDRESSED | MEDIUM | Last S-row S-281 at gap-coverage-761.md:310; after it a `### Corrections re-checked` heading and a 4-column C-a to C-e table (312-322), then the section close at 323. A literal executor appends S-282 into the wrong table. |
| INV-004 | state_variables | Line numbers in feed, change log and review records are document line numbers | UNADDRESSED | MEDIUM | Log line L1300 says draft line 1588 (document line 1600); L1319 says 1951 (document 1963); `retries/T11/review-2.md:9` L433 at draft line 2778 (document 2819). Tasks 2 and 3 must match by content. |
| INV-005 | count_divergence | The 15 rebuilt lines of Task 11 can be listed from the three files the plan names | UNADDRESSED | MEDIUM | `open-findings-t11.md:6` says only "15 rebuilt lines"; the 15 are named in `retries/T11/review-2.md:9` (L343, L353, L381, L388, L409, L436, L446, L593, L665, L675, L693, L695, L696, L845, L1193), which the plan does not cite. |
| INV-006 | interaction_effects | "Number column contains it exactly once" is satisfiable once each read number has a row | UNADDRESSED | LOW | S-149 already carries `#544` for Coder; two read numbers with the same digits in different repositories break the exactly-once check. |
| INV-007 | guard_conditions | `bash -n` and `ast.parse` are the only gates the comment edits meet | UNADDRESSED | LOW | `.pre-commit-config.yaml:119-124` runs shellcheck v0.9.0.6 at `--severity=warning`, no `.dev` exclude; shellcheck not installed here, not checked. |
| INV-008 | sufficiency_challenge | Fixing C-001 to C-005, C-007 and A-002 alone makes the plan executable and passable | UNADDRESSED | HIGH | Falsified by INV-001, INV-003 and INV-005 (see rows). Checked and holding: all four pins exist; the Task 3 cycle.py check works (19 `@@` headers, last `@@ -1199,0 +1359,3 @@`); Task 1 line numbers right; feed lines 773, 776, 1231 to 1233 are `unowned` records; REQ ids match source.md:47-49. |

## Summary

- Total findings: 8
- ADDRESSED: 0
- UNADDRESSED: 8
  - HIGH: 2 (INV-001, INV-008)
  - MEDIUM: 4 (INV-002 to INV-005)
  - LOW: 2 (INV-006, INV-007)

## Convergence gate

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariants (INV-001, INV-008). The diff-point agreement score is 0.94, but the gate blocks convergence. Round 3 runs only at depth deep, so per the error matrix the run force-selects by score, documents non-convergence and flags it for review: `unresolved_conflicts: 2`, status partial. INV-001 and INV-008 are recorded as merged findings (INV-001 is a blocking Missing finding that adds to C-002); they are carried into the remediation route, not accepted as risk.
