| Status | Result |
|---|---|
| DONE | Re-read qa.md:104-130, :240-253 and :338-352, classify.py:109, :182-190, :528-540 and :715-742, test_classify.py:149-175 and :2207-2230, probe_before.txt, source.md:26-32, and the pyproject mypy section. Nothing was edited or run, and `uv` was not used. |
| NEXT | The lead merges the final positions in section 4. |

## 1. Response to criticisms of Variant 3

- **"All nine" is wrong. Conceded.** probe_before.txt lines 1-6 are the six None cases. Lines 7-12 are controls, and line 11 (`E-RESUME-NEEDED`) is None before and after.
- **R3-1 option 1 (reword to rely on probe_before.txt) is wrong. Conceded.** It overclaims coverage, and under E2 a citation into `.dev/troubleshoot/` gives `cannot-verify` (qa.md:350).
- **R3-1 option 2 (move Tasks 3 and 4 first) is also wrong. Conceded.** Task 3's own bullet says the cases pass, and they would fail at that point. The Depends-on lines and the acceptance check would all need rewriting, so it is not a small fix.
- **"Missing fits better than Decision" (calibrator 3). Countered.** The plan's own bullet (plan:68) names the check. The fix changes or deletes that check, and nothing required is absent. That is Decision.
- **R3-3 is "low value". Partly conceded.** The plan prescribes tuple equality. I keep Medium because plan:20 and plan:35 state a hard constraint, and a substring or string-constant version passes all 17 planned cases.
- **I missed qa-2 and R1-F2. Conceded.** Both are correct.

## 2. Variants 1 and 2, and the C-001 and C-002 disputes

**C-001.** The reason is Decision, because the check is a named acceptance check in the plan. V2's deletion is the smallest correct fix. V1's pre-edit probe adds a deliverable the spec never asked for, and it covers only six of nine cases. Deleting the clause satisfies E2. The remaining clause is a plain test run that QA can observe.

The corrected Task 3 bullet I would accept:

> - Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes.

V1's pre-run can stay as an optional extra. The AC must not cite it.

**C-002.** V2's fix (before log in Task 1, after log in Task 5, no waiver) is mostly right, with two defects.

- **Line numbers shift.** Task 1 edits classify.py and Task 3 adds about 100 lines to the test file. "No error line in the after log is absent from the before log" would flag an old error as new. The AC must compare the mypy "Found N errors" count (after is at most before), or strip `:line:` before comparing.
- **The tool is not installed.** `.venv/bin` holds `pytest` but neither `mypy` nor `ruff`; I checked. The baseline step must name an install through `uv`. pyproject.toml has `[tool.mypy]` at :210, but I did not re-read the extra name V2 cited, so check it before use. If the install fails, the plan halts normally, because a plan author cannot waive a spec acceptance item (source.md:32).

## 3. New evidence

- **qa.md:121 and :245-252.** A `cannot-verify` verdict goes to one fix pass, then the Repair round, then HALT `E-HALT-QA`. This raises the cost of C-001 but does not change its grade, which depends on what changes in the text.
- **C-004 trace.**
  - A D2 `contract()` left at its default gets the path `/sweep-root/.dev/reports/run/return-contract.yaml` (test_classify.py:154-159).
  - For D2, `folders` is `{/w1/.dev/reports/run2}`. The default path's parent is `/sweep-root/.dev/reports/run`, so `named` is empty (classify.py:728-736).
  - `/w1` holds two rows, so the fallback returns None (classify.py:739).
  - D2's contract is None, so `policy_of` returns None (classify.py:530-532).
  - The result: the D2 "frozen" assertion fails, and `/w1` is not frozen because D1 is exempt. The failure is loud, on the first run.
  - One-line fix: write D2's contract as `contract("failed", path="/w1/.dev/reports/run2/return-contract.yaml", reason="E-QA-FAIL")`, because the default path joins to no row and `_contract_for` returns None when `/w1` holds two rows.
- **C-005 near-miss.** Add `failed` with reason `E-NO-SOURCES`, expecting `"frozen"`.
  - The regex `\bE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b` (classify.py:109) takes `SOURCES` greedily, so the token is one `E-NO-SOURCES`.
  - It is not in the tuple, so the row stays frozen. A substring check would wrongly exempt it, which is why the case discriminates.
  - Plan:67 then changes from "eight" to "nine" frozen cases.

## 4. Final positions

- **C-001: Blocking, Decision.** Correcting the text changes a named acceptance check (plan:68) that cannot run in task order (plan:62, :69). The fix is the deletion above.
- **C-002: Blocking, Missing.** The type half of source.md:32 has no step in Task 5 (plan:97), and no Makefile target runs mypy. The fix needs before and after logs under `./artifacts/` with a count comparison.
- **C-003: Medium.** WORKER-CONTRACT.md:362 becomes false after the fix. The plan correctly does not edit it, and nothing the plan names rests on it.
- **C-004: Medium.** Plan:92 omits D2's contract path. The first run fails loudly, so nothing named rests on it.
- **C-005: Medium.** The whole-token constraint at plan:20 and :35 has no test, and a substring bug would pass all 17 planned cases.
- **C-006: Note.** The gap is in the review's own coverage matrix, and correcting it changes no plan text.
- **C-007: Note.** The blocked, exempt-only, no-command case runs through the same `_freeze_codes` filter as the failed cases, so no stated constraint is left unpinned.

## 5. Changes to my Round 1 stance table

- **C-001:** grade and reason stay. Both of my fix options are dropped in favour of deleting the clause.
- **C-002:** grade stays. I add a count-based comparison, logs under `./artifacts/`, the Task 1 baseline and no waiver.
- **A-005:** still QUALIFY. mypy is also absent from `.venv/bin`, so the baseline needs an install.
- **C-005:** now has the exact `E-NO-SOURCES` case and the count update.
- **X-004:** I now accept V1's reading, six of nine.
- **X-003:** the label stays Decision. The calibrator's Missing is not adopted.
- **Unchanged:** C-003, C-004, C-006, C-007, X-001, X-002, A-001, A-002, A-003.

Not checked: I did not run mypy, ruff or pytest. The extra name for mypy and `report_folders` (my grep found no definition in classify.py) were not re-read.
