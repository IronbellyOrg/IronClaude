## T1 card excerpt

### Verdict (Tier 1, before calibration)

PASS with notes. Every requirement of the spec, labelled or inferred, is addressed by a task in content. One acceptance line of Task 3 cannot be observed by the executor in the order the plan sets (F1). Two inferred rows are unmatched by the deterministic rule but are covered in the plan's Constraints section and Task 5 acceptance (F2).

### Coverage

See `artifacts/coverage-matrix.md`: parsed 2 of 2 (both `REQ-` ids exact), union 9 of 11, inferred rows 9.

### Rubric inputs

`S_scope` 2 files, `S_domains` 2 (code, tests), `S_dev_density` 0.1818 (union: 2 unmatched of 11), `coverage_degraded` parsed-sparse (9 inferred rows, 2 parsed), so the Tier 1 stop is forbidden and the run goes to Tier 2.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-20T22:39:22Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1363 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1363

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/source.md:1-46

```markdown
# Remediation: Troubleshoot Report, sweep labels refused /sc:implement briefs as frozen plans

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/REPORT.md

## Summary

The sweep over-freezes because one shared filter drops only `E-RESUME-NEEDED`, and a second, separate rule freezes any blocked `/sc:implement` record. Both were observed by running the production functions on the pre-fix code: all four codes print `frozen` today. The fix is three small edits in `src/superclaude/cli/sweep/classify.py` plus new tests, and it keeps `E-NO-RULING`, `E-HALT-QA` and every other code frozen.

The four codes are `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`. The worker contract (`src/superclaude/core/WORKER-CONTRACT.md`, line 355) exempts them from the freeze whether the record is `failed` or, for a panel FAIL, `blocked`. It keeps `E-NO-RULING` and `E-NO-TASKS` frozen, and an exempt record never replaces an earlier freezing record.

Edit 1: after line 105 of `src/superclaude/cli/sweep/classify.py` add a tuple constant `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")` with a one-line comment citing WORKER-CONTRACT.md line 355.

Edit 2: at line 190 (the `_freeze_codes` filter) change the condition to `c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects rule 4 (the waiting explanation at lines 304 to 311), the failed branch of `policy_of`, the frozen-worktree set (lines 1105 to 1113) and the `policy` field of each classified row (line 1140).

Edit 3: in the blocked branch of `policy_of` (lines 536 to 539) skip the implement-command fallback when the record names one of the four codes. Compute `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and test `other_codes or (implement and not refused)`.

Result by case. A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record with no code stays frozen (the existing control at tests/sweep/test_classify.py line 455). `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen. `E-RESUME-NEEDED` behaves as before. The `policy` field keeps its value set (`frozen` or none), so the change watcher and the report need no change, and a non-frozen row prints `unknown`, never "not frozen" (report.py line 652).

## Files

- `src/superclaude/cli/sweep/classify.py` for the three edits above
- `tests/sweep/test_classify.py` for the new cases below

## Acceptance

- A failed implement record with each of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` gets no `frozen` policy and is not classified as a frozen plan by rule 4; `E-NO-RULING` and `E-HALT-QA` still are, with new cases in `tests/sweep/test_classify.py` and the case at line 453 kept as the control for a code that must stay frozen (issue 1363, REQ-1363001).
- `uv run pytest tests/sweep -q` passes (issue 1363, REQ-1363002).
- New policy cases in `test_policy_of_is_independent_of_the_class` or a sibling test: policy is none for a failed record with each of the four codes; none for a blocked record with command `/sc:implement x` and each of `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`; frozen for a failed record with each of `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; frozen for a blocked record with `E-NO-RULING` and command `/sc:implement x`; frozen for a failed record and for a blocked record that names an exempt code beside `E-QA-FAIL`. The cases at lines 453 to 455 stay as controls.
- A rule-4 test beside `test_resume_needed_alone_is_not_a_frozen_plan` (line 444): a failed row with each exempt code classifies as could not determine (not waiting b), and the mirror row with `E-NO-RULING` is still waiting b.
- A worktree test beside `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207): a worktree with one exempt row and one frozen row stays frozen, and a worktree with only an exempt row is not frozen.
- The change is limited to the files listed under Files. No edit to `src/superclaude/core/WORKER-CONTRACT.md`, no pipeline or dispatch wiring.
- No new lint or type errors introduced.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/impact/impact.md
- Probe before the fix: .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_before.txt (re-run artifacts/probe_policy.py after the fix and compare)

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure, spec 5.4.)
```

### tests/sweep/test_classify.py:444-462

```python
def test_resume_needed_alone_is_not_a_frozen_plan(now):
    failed = row(contract=contract("failed", reason="E-RESUME-NEEDED"))
    assert classify(failed, make_ctx(now)).class_name == UNKNOWN
    assert policy_of(failed) is None


@pytest.mark.parametrize(
    "case_row, expected",
    [
        (row(contract=contract("failed", reason="E-QA-FAIL")), "frozen"),
        (row(contract=contract("blocked", reason="E-QA-FAIL")), "frozen"),
        (row(contract=contract("blocked", command="/sc:implement x")), "frozen"),
        (row(contract=contract("blocked", reason="a question")), None),
        (row(contract=contract("succeeded")), None),
        (row(), None),
    ],
)
def test_policy_of_is_independent_of_the_class(case_row, expected):
    assert policy_of(case_row) == expected
```

### tests/sweep/test_classify.py:2207-2230

```python
def test_fr013_frozen_row_makes_its_worktree_a_frozen_plan(now):
    host = orca(
        "D1",
        worktree_path="/w1",
        task_spec_text="--report-dir /w1/.dev/reports/run",
    )
    frozen = contract(
        "failed", path="/w1/.dev/reports/run/return-contract.yaml", reason="E-QA-FAIL"
    )
    result = run(
        sweep_input(
            now,
            orca_rows=(host,),
            contracts=(frozen,),
            worktrees=(wtree("/w1"), wtree("/w2")),
        ),
        make_ctx(now),
    )
    first, second = result.worktrees
    assert first.frozen is True
    assert (first.removable, first.removable_reason) == ("no", "frozen plan")
    assert second.frozen is None
    assert by_id(result)["orca:D1"].policy == "frozen"
    assert by_id(result)["orca:D1"].safe.worktree == "no"
```

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/TASK-WF-remediationSourc-20261220-224049.md:56-98

```markdown
## Phase 3: Regression cases for the policy label and rule 4

## Task 3: Add the policy label cases to tests/sweep/test_classify.py

Covers: REQ-1363001

Depends on: Task 2

In `tests/sweep/test_classify.py`, directly after `test_policy_of_is_independent_of_the_class` (line 461), add a new parametrized test, `test_policy_of_follows_the_contract_freeze_exemption`, that builds each row with the existing `row()` and `contract()` helpers and asserts `policy_of(case_row)`. Spell out every case as its own parameter with a readable id; do not loop over a list inside the test. Cases that expect None: `failed` with reason `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED`, `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`; `blocked` with command `/sc:implement x` and a `blocked_question` that names `E-PLAN-NOT-REVIEWED` with no reason. Cases that expect `"frozen"`: `failed` with reason `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; `blocked` with command `/sc:implement x` and reason `E-NO-RULING` and `E-HALT-QA`; `failed` with reason `E-NO-SOURCE E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-RESUME-NEEDED` (the existing behaviour, pinned as unchanged). Leave the existing parameters at lines 453 to 455 untouched as the controls.

Acceptance criteria:
- The new test holds the cases listed above as separate parameters: nine cases that expect None and eight that expect `"frozen"` (seven that must stay frozen plus the pinned `E-RESUME-NEEDED` case), and the existing parameters at lines 453 to 455 are unchanged.
- Run against the code before Tasks 1 and 2, the None cases fail; run against the current code, all of them pass: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes.
- No production file is edited in this task.

## Task 4: Add the rule 4 waiting explanation cases to tests/sweep/test_classify.py

Covers: REQ-1363001

Depends on: Task 1

In `tests/sweep/test_classify.py`, directly after `test_resume_needed_alone_is_not_a_frozen_plan` (line 444), add two tests built the same way as that test (a `row()` with a `failed` `contract()` and no Orca row, classified with `make_ctx(now)`). The first, parametrized over `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, asserts that `classify(...)` returns class `UNKNOWN` and not rule `waiting_signal` kind `b`, so the "frozen plan: contract worker_status failed with STOP code" explanation is gone. The second, parametrized over `E-NO-RULING`, `E-HALT-QA` and `E-NO-SOURCE E-QA-FAIL`, asserts the row is still `WAITING` with rule `waiting_signal` and waiting kind `b` and that its evidence starts with "frozen plan". The existing `test_rule_4_waiting_b` case at line 425 stays as it is.

Acceptance criteria:
- The first new test covers the four exempt codes and the second covers the three codes that must stay frozen, each as a separate parameter.
- Name the two new tests `test_rule_4_does_not_explain_a_refusal_as_a_frozen_plan` and `test_rule_4_still_explains_a_freezing_code_as_a_frozen_plan`; `uv run pytest tests/sweep/test_classify.py -q -k "rule_4 or resume_needed"` passes.
- No production file is edited in this task.

## Phase 4: The worktree level result

## Task 5: Add the frozen worktree cases and run the sweep suite in tests/sweep/test_classify.py

Covers: REQ-1363002

Depends on: Task 3, Task 4

In `tests/sweep/test_classify.py`, directly after `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207), add two tests that use the same builders (`orca`, `contract`, `run`, `sweep_input`, `wtree`, `by_id`, `make_ctx`). The first has one Orca row `D1` with `worktree_path="/w1"` and `task_spec_text` naming `--report-dir /w1/.dev/reports/run`, plus an exempt `failed` contract (reason `E-NO-SOURCE`) at `/w1/.dev/reports/run/return-contract.yaml`; assert `by_id(result)["orca:D1"].policy is None`, that the worktree `/w1` has `frozen is None` and that its `removable_reason` is not "frozen plan". The second adds a second Orca row `D2` in the same worktree `/w1` whose `task_spec_text` names `--report-dir /w1/.dev/reports/run2` and whose contract is `failed` with reason `E-QA-FAIL`; assert `D1` has policy None, `D2` has policy `"frozen"`, the worktree `/w1` has `frozen is True` and `(removable, removable_reason) == ("no", "frozen plan")`, so an exempt refusal never lifts a freeze that another row proves. Then run the whole sweep suite and the linters.

Acceptance criteria:
- Both new tests exist as separate tests and pass: one exempt row alone leaves its worktree not frozen, and an exempt row beside a frozen row in the same worktree leaves it frozen with the "frozen plan" removal reason.
- `uv run pytest tests/sweep -q` passes.
- `make lint` passes and `uv run ruff format --check src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` reports no change.
- The diff touches only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py` (plus this package's `./artifacts/`).
```

## Coverage slice

| Requirement / Task | Match | Tasks | Grounding |
|---|---|---|---|
| REQ-1363002 | parsed | 27 | exact | Task 5 | - |
| INF-005 | inferred | 28 | containment | Task 3 | 0.806 |
| INF-006 | inferred | 29 | containment | Task 4 | 0.647 |
| INF-007 | inferred | 30 | containment | Task 5 | 0.833 |
| INF-008 | inferred | 31 | none | - | 0.462 |
| INF-009 | inferred | 32 | none | - | 0.4 |
| INF-005 | New policy cases in `test_policy_of_is_independent_of_the_class` or a sibling test: policy is none for a failed record with each of the four codes; 
| INF-006 | A rule-4 test beside `test_resume_needed_alone_is_not_a_frozen_plan` (line 444): a failed row with each exempt code classifies as could not determin
| INF-007 | A worktree test beside `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207): a worktree with one exempt row and one frozen row stays
| INF-008 | The change is limited to the files listed under Files. No edit to `src/superclaude/core/WORKER-CONTRACT.md`, no pipeline or dispatch wiring. | sourc
| INF-009 | No new lint or type errors introduced. | source.md:32 | none  |
