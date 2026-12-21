# Coverage matrix (UC-1)

| id | source | spec line | match | tasks | ratio |
|---|---|---|---|---|---|
| REQ-1363001 | parsed | 26 | exact | Task 1, Task 2, Task 3, Task 4 | - |
| REQ-1363002 | parsed | 27 | exact | Task 5 | - |
| INF-001 | inferred | 11 | containment | Task 1 | 0.958 |
| INF-002 | inferred | 13 | containment | Task 1 | 0.828 |
| INF-003 | inferred | 15 | containment | Task 2 | 0.792 |
| INF-004 | inferred | 17 | containment | Task 2 | 0.833 |
| INF-005 | inferred | 28 | containment | Task 3 | 0.806 |
| INF-006 | inferred | 29 | containment | Task 4 | 0.647 |
| INF-007 | inferred | 30 | containment | Task 5 | 0.833 |
| INF-008 | inferred | 31 | none | - | 0.462 |
| INF-009 | inferred | 32 | none | - | 0.4 |

## Inferred requirements (Pass 2)

| id | quote | citation | match |
|---|---|---|---|
| INF-001 | Edit 1: after line 105 of `src/superclaude/cli/sweep/classify.py` add a tuple constant `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")` with a one-line comment citing WORKER-CONTRACT.md line 355. | source.md:11 | containment Task 1 |
| INF-002 | Edit 2: at line 190 (the `_freeze_codes` filter) change the condition to `c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects rule 4 (the waiting explanation at lines 304 to 311), the failed branch of `policy_of`, the frozen-worktree set (lines 1105 to 1113) and the `policy` field of each classified row (line 1140). | source.md:13 | containment Task 1 |
| INF-003 | Edit 3: in the blocked branch of `policy_of` (lines 536 to 539) skip the implement-command fallback when the record names one of the four codes. Compute `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and test `other_codes or (implement and not refused)`. | source.md:15 | containment Task 2 |
| INF-004 | Result by case. A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. | source.md:17 | containment Task 2 |
| INF-005 | New policy cases in `test_policy_of_is_independent_of_the_class` or a sibling test: policy is none for a failed record with each of the four codes; none for a blocked record with command `/sc:implement x` and each of `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`; frozen for a failed record with each of `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; frozen for a blocked record with `E-NO-RULING` and command `/sc:implement x`; frozen for a failed record and for a blocked record that names an exempt code beside `E-QA-FAIL`. The cases at lines 453 to 455 stay as controls. | source.md:28 | containment Task 3 |
| INF-006 | A rule-4 test beside `test_resume_needed_alone_is_not_a_frozen_plan` (line 444): a failed row with each exempt code classifies as could not determine (not waiting b), and the mirror row with `E-NO-RULING` is still waiting b. | source.md:29 | containment Task 4 |
| INF-007 | A worktree test beside `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207): a worktree with one exempt row and one frozen row stays frozen, and a worktree with only an exempt row is not frozen. | source.md:30 | containment Task 5 |
| INF-008 | The change is limited to the files listed under Files. No edit to `src/superclaude/core/WORKER-CONTRACT.md`, no pipeline or dispatch wiring. | source.md:31 | none  |
| INF-009 | No new lint or type errors introduced. | source.md:32 | none  |

```json
{
 "tree_sha": "0f5383f771e59af77da53cd92a2c9ed7087ff12d50057e4126b9b2b984f16541",
 "file_count": 6,
 "parsed": 2,
 "inferred": 9,
 "coverage_pct": 1.0,
 "coverage_pct_union": 0.8182,
 "unmapped": [],
 "unmapped_union": [
  "INF-008",
  "INF-009"
 ],
 "s_dev_density": 0.18181818181818182,
 "coverage_degraded": "parsed-sparse",
 "tasks": 5
}
```
