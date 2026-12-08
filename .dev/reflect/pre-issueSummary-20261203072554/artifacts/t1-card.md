# T1 reflection card (UC-1, orchestrator inline; requirements-analyst work done inline)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-072255/TASK-WF-issueSummary-20261203-072255.md

## Coverage

- Pass 1 (labelled IDs R-/REQ-/SPEC-/T-): 0 rows. The spec is prose with no ID tokens.
- Pass 2 (inferred, quote-pinned, all 10 quotes verified verbatim at their source.md line): 10 rows INF-001..INF-010 (artifacts/coverage-matrix.json).
- Deterministic containment match (threshold 0.6): 9 of 10 matched, coverage_pct_union = 0.9000, coverage_pct = null (no parsed rows).
- Matcher is crude: INF-002 (loose and one-time C5 sleep check) scores 0.5 and reads as unmapped, but Task 2 (exact sleep match) and Task 3 (busy at relay time) cover it. INF-003 (automation timing window) matched Task 3 but is really Task 4; INF-004 matched Task 4 but is really Task 5; INF-008 matched Task 2 but is Task 1 (source.md:18). The reported union numbers are the matcher's, the real mapping is below.
- Real mapping: finding 1 -> Task 1; finding 2 -> Task 2; finding 3 -> Task 3; finding 4 -> Task 4; relay line -> Tasks 5, 6; paid run C1-C6 -> Task 8; unlimited budget -> Task 7; start from integration -> Constraints.

## Structural signals

- S_scope = 8 tasks; S_domains = 2 (code under src/, tests); S_dev_density = 0.10 (1 unmapped of 10 by the matcher).
- Step 1B.2b: inferred_count (10) > parsed_count (0) -> coverage_degraded: parsed-sparse; Tier-1 stop is forbidden, run routes to Tier 2.

## Findings (grounded)

- F1 (Task 3, blocking candidate). The acceptance criterion asserts the ask's mailbox arrival lies inside the coordinator's sleep window. `timing.mailbox_arrival` (tests/paid/timing.py:185-202) returns the time of the coordinator's first tool result that holds the relay message, so it is the time the coordinator READ it. A coordinator in a `sleep 240` Bash call cannot read it until that call's own tool result, so an arrival inside the window cannot occur when the coordinator really is busy. The criterion as written fails a correct run and could pass only a run where it was not busy. The window should be compared with the ask time (the worker's marker time returned by `marker_worker`, test_terminal_asks_real.py:134-140), and the arrival should be required at or after the window end.
- F2 (Constraints). The plan fixes option (a) plus (c) as the default for the open `[ASK-RELAY]` decision that the source says must be decided before any paid rerun; it names option (b) as needing the owner. This is flagged in the plan, not hidden.
- F3 (Task 8). The cleanup check `orca automations list` is not a command the harness uses (harness.py:448 shows `automations create`, test_terminal_asks_real.py:387 shows `automations runs`); the list verb is [INFERRED].
- F4 (Task 8). "rerun only what the suite's own rules allow" names no concrete rule; the suite's rules are in tests/paid/budget.py (MAX_FAILED_CASES = 2, MAX_RETRIES = 2).

## Risks

- Task 8 spends real money and runs live sessions; the owner approved this (next-steps.md line 14), the caps are lifted by Task 7.
- Task 1 changes product code (src/superclaude/cli/sweep/asks.py) used by one production caller (probes.py:898).

## Recommendations

- Task 3: compare the ask time with the sleep window and require arrival at or after the window end; update the unit tests to match.
- Task 8: replace the `orca automations list` check with the `automations runs` / removal result the case already records (notes["automation_removed"]), and name the retry rules (budget.py MAX_RETRIES, MAX_FAILED_CASES).
