---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261220-233226
version: "1"
priority: Medium
created_date: "2026-12-20"
---

# Stop the sweep from labelling refused /sc:implement briefs as frozen plans

Source: ./source.md
Goal: The sweep stops giving the `frozen` policy label, and the waiting "frozen plan" explanation, to a worker contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED`, whether the record is `failed` or `blocked`, while `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS`, every other code, a record that names an exempt code beside a freezing code, and a worktree that also holds a truly frozen row all stay frozen.

## Constraints

- Edit only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/report.py`, `contract.py`, `models.py`, anything under `src/superclaude/cli/coord_watch/` or `src/superclaude/cli/observe/`, any documentation file, or any pipeline or dispatch wiring. The `policy` value set stays `frozen` or none, so those consumers need no change.
- The exemption is narrow and compares whole tokens by equality against the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` (`src/superclaude/core/WORKER-CONTRACT.md`, line 355). Never match by substring. `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen, and the `E-RESUME-NEEDED` behaviour does not change.
- A record that names an exempt code and a freezing code, for example `E-NO-SOURCE E-QA-FAIL`, stays frozen. A blocked `/sc:implement` record that names no code at all stays frozen (the control at `tests/sweep/test_classify.py`, line 455).
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The read-only probe `.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py` and its pre-fix output `probe_before.txt` and `probe_before_ref.txt` in the same folder already exist; do not edit them.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include both files listed above.

## Phase 1: The shared freeze filter

## Task 1: Exempt the four refusal codes in `_freeze_codes` in src/superclaude/cli/sweep/classify.py

Covers: REQ-1363001

First step (F-2), before any edit: run `uv run --extra dev mypy src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` from the repository root and save its output to `./artifacts/t1-mypy-before.txt`.

In `src/superclaude/cli/sweep/classify.py`, add a module constant directly after `_RULING_HALT_CODES` (line 105): `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")`, with a one-line comment above it that cites `WORKER-CONTRACT.md` line 355 (input and review refusals that the contract exempts from a freeze). Change the filter in `_freeze_codes` (lines 189 to 190) so that it drops a code when it equals `_RESUME_CODE` or is in `_REFUSAL_CODES`, for example `if c != _RESUME_CODE and c not in _REFUSAL_CODES`. This one change corrects rule 4 in `_rule_waiting_signal` (lines 304 to 311, the "frozen plan" waiting explanation) and the failed branch of `policy_of` (lines 534 to 535); `classify_all` (lines 1111 and 1140) reads `policy_of`, so the frozen-worktree set and each row's `policy` follow without a further edit. Do not touch `policy_of` in this task.

Acceptance criteria:
- `_REFUSAL_CODES` holds exactly the four codes `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, sits after line 105 of `src/superclaude/cli/sweep/classify.py` and carries the one-line comment citing the contract line.
- `_freeze_codes` still drops `E-RESUME-NEEDED`, now also drops the four refusal codes, and keeps every other code including `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; it compares by equality, never by substring.
- The callers named in the grounding artifact keep working: `_rule_waiting_signal` (line 305) and `policy_of` (line 533) call `_freeze_codes` unchanged, and `classify_all` (lines 1111 and 1140) is not edited.
- `uv run pytest tests/sweep/test_classify.py -q` still passes, including the cases at lines 444 to 462 and line 2207.

## Phase 2: The blocked implement fallback

## Task 2: Skip the implement-command fallback for a refusal in `policy_of` in src/superclaude/cli/sweep/classify.py

Covers: REQ-1363001

Depends on: Task 1

In `policy_of` in `src/superclaude/cli/sweep/classify.py` (lines 528 to 540), change only the blocked branch (lines 536 to 539). After `implement` is computed, add `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and change the test to `if other_codes or (implement and not refused):`, so a blocked panel FAIL that names only an exempt code (for example `E-PLAN-NOT-REVIEWED`) is no longer frozen by the `sc:implement` command text alone. Keep the failed branch (lines 534 to 535) and the docstring meaning as they are. A blocked `/sc:implement` record that names no code stays frozen because `refused` is false, and a record that also names a freezing code stays frozen through `other_codes`.

After the edit, re-run the read-only probe from the repository root and save its `PROBE` and `REF` lines to `./artifacts/t2-probe-after.txt`: `uv run pytest .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py -q -s -p no:cacheprovider`.

Acceptance criteria:
- The blocked branch of `policy_of` reads `if other_codes or (implement and not refused):` with `refused` computed from `_stop_codes(contract)` against `_REFUSAL_CODES`; no other line of `policy_of` changes.
- `./artifacts/t2-probe-after.txt` shows `policy=None` for the failed rows with `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`, `policy=None` for the blocked rows with `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`, and `policy=frozen` for the rows with `E-NO-RULING`, `E-HALT-QA`, `E-NO-SOURCE E-QA-FAIL` and for the blocked row with no code; the control row `E-RESUME-NEEDED` still shows `policy=None`.
- `uv run pytest tests/sweep/test_classify.py -q` still passes, including the controls at lines 453 to 455.

## Phase 3: Regression cases for the policy label and rule 4

## Task 3: Add the policy label cases to tests/sweep/test_classify.py

Covers: REQ-1363001

Depends on: Task 2

In `tests/sweep/test_classify.py`, directly after `test_policy_of_is_independent_of_the_class` (line 461), add a new parametrized test, `test_policy_of_follows_the_contract_freeze_exemption`, that builds each row with the existing `row()` and `contract()` helpers and asserts `policy_of(case_row)`. Spell out every case as its own parameter with a readable id; do not loop over a list inside the test. Cases that expect None: `failed` with reason `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED`, `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`; `blocked` with command `/sc:implement x` and a `blocked_question` that names `E-PLAN-NOT-REVIEWED` with no reason. Cases that expect `"frozen"`: `failed` with reason `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; `blocked` with command `/sc:implement x` and reason `E-NO-RULING` and `E-HALT-QA`; `failed` with reason `E-NO-SOURCE E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-PLAN-NOT-REVIEWED E-QA-FAIL`; `blocked` with command `/sc:implement x` and reason `E-RESUME-NEEDED` (the existing behaviour, pinned as unchanged). Leave the existing parameters at lines 453 to 455 untouched as the controls.

Acceptance criteria:
- The new test holds the cases listed above as separate parameters: nine cases that expect None and eight that expect `"frozen"` (seven that must stay frozen plus the pinned `E-RESUME-NEEDED` case), and the existing parameters at lines 453 to 455 are unchanged.
- Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes.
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

In `tests/sweep/test_classify.py`, directly after `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207), add two tests that use the same builders (`orca`, `contract`, `run`, `sweep_input`, `wtree`, `by_id`, `make_ctx`). The first has one Orca row `D1` with `worktree_path="/w1"` and `task_spec_text` naming `--report-dir /w1/.dev/reports/run`, plus an exempt `failed` contract (reason `E-NO-SOURCE`) at `/w1/.dev/reports/run/return-contract.yaml`; assert `by_id(result)["orca:D1"].policy is None`, that the worktree `/w1` has `frozen is None` and that its `removable_reason` is not "frozen plan". The second adds a second Orca row `D2` in the same worktree `/w1` whose `task_spec_text` names `--report-dir /w1/.dev/reports/run2` and whose contract is `failed` with reason `E-QA-FAIL`; assert `D1` has policy None, `D2` has policy `"frozen"`, the worktree `/w1` has `frozen is True` and `(removable, removable_reason) == ("no", "frozen plan")`, so an exempt refusal never lifts a freeze that another row proves. Then run the whole sweep suite and the linters. After all edits (F-2), run `uv run --extra dev mypy src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` and save its output to `./artifacts/t5-mypy-after.txt`.

Acceptance criteria:
- Both new tests exist as separate tests and pass: one exempt row alone leaves its worktree not frozen, and an exempt row beside a frozen row in the same worktree leaves it frozen with the "frozen plan" removal reason.
- `uv run pytest tests/sweep -q` passes.
- `make lint` passes and `uv run ruff format --check src/superclaude/cli/sweep/classify.py tests/sweep/test_classify.py` reports no change.
- `./artifacts/t5-mypy-after.txt` records the baseline error count, the after error count, the mypy version and the exit status, and no error line present after (compared without line numbers) is absent from `./artifacts/t1-mypy-before.txt` (F-2).
- The diff touches only `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py` (plus this package's `./artifacts/`).
