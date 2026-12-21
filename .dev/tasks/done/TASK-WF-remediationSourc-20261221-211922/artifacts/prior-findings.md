```yaml
contract_version: 1.9.0
status: partial          # one citation dropped by the evidence validator
mode: pre
tier_reached: 2
confidence_calibrated: 0.82
citations_total: 38
citations_revalidated: 38
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): remediation plan for issue 1451 items 1 and 2

Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205107/TASK-WF-remediationSourc-20261221-205107.md`
Spec: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205107/source.md`
Run folder: `.dev/reflect/pre-remediationSourc-20261221205613/`

## In plain words

Background: this reviews a written plan (5 tasks) that makes the same-path ask matching in `src/superclaude/cli/sweep/asks.py` linear and adds tests, against the spec that the plan came from. Two reviewers on different models read it, a blind grader scored each finding, and a debate merged them.
What each answer does: No answer needed from a person. The plan has 3 blocking findings, which the plan-repair step fixes on a copy; the Medium and Note findings are recorded only (Medium once, in the single Medium pass).
Risks: if the shared-uuid test case is left as written, the 300-seed differential test can fail on a legitimate input, and the team may then "fix" the correct new algorithm; if no type check or run on the unmodified code is added, the spec's "no new type errors" and "tests pass on the unmodified code" claims are never shown.

## Coverage

Parsed requirement ids 0; inferred rows 21 (`INF-001` to `INF-021`); matched 18; `coverage_pct_union` 0.8571; `coverage_pct` null. `INF-012`, `INF-020` and `INF-021` were left unmatched by the matcher; `INF-012` and `INF-021` are covered in substance by the plan (Task 3 and the `ruff check` bullets) and `INF-020` by the plan's Constraints. See `artifacts/coverage-matrix.yaml`.

## Inferred requirements (Pass 2)

21 rows, listed with verbatim quotes in `artifacts/coverage-matrix.yaml`. None was dropped.

## Findings (merged verdict: FAIL, 3 blocking, 1 Medium, 3 Note)

Merge source: `adversarial/merged-verdict.yaml` (`merge_method: adversarial`, convergence 0.9375, base `reviewer-1-card.yaml`).

### Deviation D-1 (M1): Blocking (Decision): the shared-uuid scene and the pinned row allow a person's reply as the later holder

- Plan: `TASK-WF-remediationSourc-20261221-205107.md:20`, `:30-34`, `:71`, `:96-98`; spec `source.md:13`, `:25-26`.
- Code: `src/superclaude/cli/sweep/asks.py:594` (strict skip test), `:630-633` (`_any_between` excludes both ends), `:722` (index keeps the last position of a uuid).
- Evidence: records 0 assistant (file ask), 1 assistant (equal announcement, uuid s), 2 person's reply (uuid s). `index[s]` is 2. The old strict test keeps the pair matched; the planned exchange numbers (0 and 1) differ, so the announcement is kept and the file ask is unannounced. The differential test then fails on a legitimate input.
- Calibrated 0.865 (reviewer-1 F1, reviewer-2 F3).
- Repair: let two records share a uuid only when both are assistant records or the later holder is not a person's reply; name the excluded case in the pinned row and guard it with the record-type test; narrow plan line 20 to inputs where every ask sits on an assistant record. Do not change the algorithm.

### Deviation D-2 (M2): Blocking (Decision): no task runs a type check although the spec requires none new

- Plan: `:41`, `:61`, `:77`, `:90`, `:108` (ruff only); spec `source.md:29`; `pyproject.toml:210` (mypy configured).
- Calibrated 0.85 (reviewer-1 F4, reviewer-2 F1).
- Repair: add to the acceptance a mypy run on the two files and compare the error count with the same run at the base commit.

### Deviation D-3 (M3): Blocking (Missing): the new tests are never run against the unmodified function

- Plan: `:51`, `:55-59`, `:73-75`, `:85-88`, `:104-106`; spec `source.md:27`; code `src/superclaude/cli/sweep/asks.py:575-607`.
- Calibrated 0.60 (reviewer-2 F2 only).
- Repair: add to Task 5 acceptance a run of T1 to T3, the pinned table and both differentials with the old function body temporarily restored (expected: pass), and of the bound and drop-once tests (expected: fail), then re-apply Task 1.

### Deviation D-4 (M4): Medium: the drop-once test cannot see per-file-ask re-adding of the stored id list

- Plan: `:32`, `:83-85`; spec `source.md:24`. Calibrated 0.85 (reviewer-1 F2).
- Suggested repair: count adds through a seam, or store `AskEvidence` objects in the slot lists so each add reads `ask_id`.

### Deviation D-5 (M5): Note: the heavy scene does not guarantee a file ask whose equal open candidate is older than the latest 20

- Plan: `:96`, `:106`. Calibrated 0.70 (reviewer-1 F3).

### Deviation D-6 (M6): Note: the `detect_asks` differential reaches reply-separated pairs only for dispatch and file asks

- Plan: `:100`; code `src/superclaude/cli/sweep/asks.py:108`, `:496-498` (marker and file asks are dropped when a person's reply follows); `:349-405` (`_dispatch_all` has no such filter). Calibrated 0.85 (reviewer-1 F5).
- Evidence validator: the original citation `asks.py:369` as a reply filter was dropped (it is an assistant-record check); the claim stands on the whole function.

### Deviation D-7 (M7): Note: the coverage matrix omits five spec obligations

- Plan: `:19`, `:32`, `:39`, `:40`; spec `source.md:7`, `:9`, `:13`, `:14`, `:27`. Calibrated 0.85 (reviewer-2 F4). No plan change.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 38` = 0.00

## Recommendations

### Recommendation R-001: Restrict shared-uuid records in the Task 3 pinned row and the Task 5 scene

- **File:** `.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-205107/TASK-WF-remediationSourc-20261221-205107.md`
- **Change:** share a uuid only between assistant records (or an assistant record and a record that is not a person's reply); give the person's-reply case its own pinned row with the expected result; narrow line 20.
- **Verifier:** re-read the plan lines 20, 71 and 96; `uv run pytest tests/sweep -q` passes after Task 5 on seeds with shared uuids.
- **Linked deviation(s):** D-1
- **Priority:** P0

### Recommendation R-002: Add a mypy comparison and an unmodified-code run to the acceptance

- **File:** same plan file
- **Change:** mypy on the two files with the base-commit error count compared; a temporary restore of the old function body to prove the new tests (see D-3).
- **Verifier:** the acceptance bullets name both runs and their expected outcome.
- **Linked deviation(s):** D-2, D-3
- **Priority:** P0

### Recommendation R-003: Make the drop-once test see re-adds (Medium pass only)

- **File:** same plan file (Task 4, or the Task 1 slot lists)
- **Change:** count adds through a seam, or store `AskEvidence` objects in the slot lists.
- **Verifier:** the test fails for an implementation that re-adds the stored list per file ask.
- **Linked deviation(s):** D-4
- **Priority:** P1
