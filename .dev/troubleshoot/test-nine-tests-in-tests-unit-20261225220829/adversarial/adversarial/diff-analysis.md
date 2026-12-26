# Diff Analysis: fix proposal Comparison

## Metadata
- Generated: 2026-12-25T22:41:07Z
- Variants compared: 2 (Variant 1 = variant-1-original.md, "fixture only"; Variant 2 = variant-2-original.md, "fixture plus guard test")
- Total differences found: 8
- Categories: structural (1), content (3), contradictions (1), unique (1), shared assumptions (2 promoted)
- Similarity check: 8 differences over about 30 comparable items (6 shared sections, about 24 claims) is above the 10% threshold, so the debate runs.
- Focus areas: correctness, risk, test-coverage

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Layout of "Proposed change" | One code block, one place in the file | Numbered list of two places (fixture, then a new test) with two code blocks | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Regression guard for the restore | None. The nine session tool tests are the only thing that fails if the restore is lost, and only in a one-process full run | Adds `test_no_runner_test_leaves_a_copy_of_models_behind` at the end of the planting file: the `models` entry must be absent or the repository file | Medium |
| C-002 | Named residual risk | States that nothing in the suite fails if the restore is later removed or a new runner test file forgets the fixture, except the nine tests in a one-process run | States that the guard passes trivially when it runs apart from the planting tests, and that it cannot fail falsely | Medium |
| C-003 | Test plan | Three checks: the 2.25 s reproduction passes, the three-file command passes, one full `make test` exits 0 | Five checks: the same three, plus the new guard test passes, plus a one-time check that the guard fails when the restore lines are removed | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Whether a new test is added | "No new test is added." | "One new test at the end of the same file" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 2 | A guard test in the planting file, with a one-time check that it fails without the restore | Medium |

## Shared Assumptions

Agreement points: both variants use the same fixture code, the same file, the same fixture name, restore only the name `models`, leave `run.py`, the proxy and the two victim files untouched, and carry the same documented constraints.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| - | Same fixture name | The second research test file gets the fixture because it imports it by name | STATED (both: "imports it by name, so both files are covered") | No |
| - | Restore only `models` | The other names the runner registers do not matter because nothing imports them by bare name | STATED (both Risks sections) | No |
| A-001 | Restore in the always-on fixture's teardown | The fixture's teardown runs after every planting has happened: the planting happens in the test body or in fixtures set up after the always-on fixture (`ready`, `ctx`, `measured`), and no fixture with a wider scope than one test plants `models` | UNSTATED | Yes |
| A-002 | `before = sys.modules.get("models")` | The value saved before each test is the right one to put back: in a full run it is the module object the two victim files imported at collection (state carried across test files), and no earlier test file has already replaced it; when the entry was absent, removing it afterwards is right | UNSTATED | Yes |

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | Teardown order and fixture scope: the restore runs after every planting | Same fixture code in both variants | High: if false, the fix leaves a planted copy behind | UNSTATED, promoted |
| A-002 | The saved value is the correct state to restore | Same fixture code in both variants | Medium: if false, the restore puts back a foreign object | UNSTATED, promoted |

## Taxonomy levels (auto-tagged)

| Diff point | Level | Signal |
|---|---|---|
| S-001 | L1 | presentation |
| C-001 | L3 | guard |
| C-002 | L2 | default (no signal) |
| C-003 | L2 | default (no signal) |
| X-001 | L2 | default (no signal) |
| A-001 | L3 | state, boundary (teardown order, scope) |
| A-002 | L3 | state |

## Summary
- Total structural differences: 1
- Total content differences: 3
- Total contradictions: 1
- Total unique contributions: 1
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Convergence denominator (S + C + X + A): 7
- Highest-severity items: none High among S, C, X; A-001 has High impact if false
