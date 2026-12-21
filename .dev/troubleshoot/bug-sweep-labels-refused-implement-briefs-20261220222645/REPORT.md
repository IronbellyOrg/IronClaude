# Troubleshoot Report

**Target**: Sweep labels refused /sc:implement briefs as frozen plans although the worker contract exempts those input and review refusals from a freeze (scope src/superclaude/cli/sweep/classify.py)
**Type**: bug
**Tier reached**: 1
**Confidence**: 0.92
**Status**: success
**Escalation reason**: none
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/doc-context.md
**Duration**: 734
**Date**: 2026-12-20T22:38:59Z

---

## In plain words

Background: The sweep (a read-only report of worker activity) marks a worker's rejected `/sc:implement` request as a "frozen plan" (work that must wait for a person) even when the rejection was only a missing input or a missing plan review. The worker rules say those four rejections freeze nothing. The sweep's code knows only one such exception, so it over-freezes.
What each answer does: No answer needed. The plan that follows applies a small fix and tests.
Risks: Exempting a code too broadly could hide a plan that really is frozen; the fix names only the four codes and keeps every other code, including the ones that need the owner's permission, frozen. A worktree with a real frozen row must stay frozen when another, exempt row sits beside it.

## Summary

The sweep over-freezes because one shared filter drops only `E-RESUME-NEEDED`, and a second, separate rule freezes any blocked `/sc:implement` record. Both were observed by running the production functions on the pre-fix code: all four codes print `frozen` today. The fix is three small edits in `src/superclaude/cli/sweep/classify.py` plus new tests, and it keeps `E-NO-RULING`, `E-HALT-QA` and every other code frozen.

## Documentation Context

- **Relevant refs**: src/superclaude/core/WORKER-CONTRACT.md, docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md, docs/designs/orchestrator-mode.md, docs/developer-guide/sweep-engine.md
- **Documented behavior**: the four codes are exempt from the freeze whether the record is `failed` or, for a panel FAIL, `blocked`; `E-NO-RULING` and `E-NO-TASKS` stay frozen; the contract admits the sweep label still reads the exempt rows as frozen.
- **Restrictions honored**: the exemption stays narrow (four codes only); a record that names an exempt code and a freezing code stays frozen; a non-frozen row prints `unknown`, never "not frozen" (report.py:652).
- **Restrictions overridden**: None.
- **Card path**: .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/doc-context.md

## Diagnosability Context

**Verdict**: insufficient
**Complexity classification**: trivial
**Captured-bytes (failing run)**: n/a

The sweep package has no logging, and nothing records which STOP code made a row frozen. This does not limit the diagnosis, because the label is a pure return value that an executed probe captured for every code in question. Verdict `insufficient` with `trivial` complexity is a soft warning only; no instrumentation patch is needed.

(Full card: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/diagnosability-context.md)
(Tasklist (informational): /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/diagnosability-tasklist.md)

## Diagnosis

**Root cause**: two code points in `src/superclaude/cli/sweep/classify.py`. (1) `_freeze_codes` at classify.py:189-190 removes only `E-RESUME-NEEDED`, so `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` and `E-PLAN-NOT-REVIEWED` count as freezing codes; rule 4 (classify.py:304-311) and the failed branch of `policy_of` (classify.py:534-535) both read that filter. (2) The blocked branch of `policy_of` (classify.py:536-539) also freezes any record whose command contains `sc:implement`, so a blocked panel-FAIL record stays frozen even after (1) is fixed.

**Cause class**: Logic regression (code lags a documented contract)

**Detailed explanation**: Both causes were observed. The probe ran `classify` and `policy_of` on real `ContractRecord` objects at pre-fix HEAD acddaf156: failed rows with each of the four codes print `policy=frozen` with rule `waiting_signal` kind `b`, and blocked rows with `E-PLAN-NOT-REVIEWED` or `E-NO-SOURCE` plus an `/sc:implement` command print `policy=frozen`. The direct call of `_freeze_codes` returns the exempt code in each of those cases. The control row, `E-RESUME-NEEDED`, prints `policy=None`. The contract text (WORKER-CONTRACT.md:355) exempts the four codes and keeps `E-NO-RULING` frozen, so the code, not the contract, is wrong; the contract admits the gap at line 362. The row-level worry that an exempt record could hide an earlier freezing record does not apply: each sweep row binds its own contract (classify.py:709-742) and the frozen worktree set is the union of all frozen rows (classify.py:1105-1113), so a frozen row in the same worktree keeps it frozen.

## Evidence

1. `src/superclaude/cli/sweep/classify.py:190` — `return tuple(c for c in _stop_codes(contract) if c != _RESUME_CODE)` (only `E-RESUME-NEEDED` is dropped)
2. `src/superclaude/cli/sweep/classify.py:538` — `if other_codes or implement:` (a blocked `/sc:implement` record freezes even with no freezing code)
3. `src/superclaude/cli/sweep/classify.py:305` — `codes = _freeze_codes(contract)` (rule 4 reads the same filter)
4. `src/superclaude/cli/sweep/classify.py:1111` — `and policy_of(b[0]) == POLICY_FROZEN` (the frozen-worktree set is built from `policy_of`)
5. `src/superclaude/core/WORKER-CONTRACT.md:355` — "A contract whose STOP code is `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY` or `E-PLAN-NOT-REVIEWED` is exempt from the freeze"
6. `src/superclaude/core/WORKER-CONTRACT.md:362` — "The sweep's `frozen` policy label is a report only, and it still reads the exempt rows above as frozen"
7. Command: `uv run pytest .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_policy.py -q -s -p no:cacheprovider` → `PROBE status=failed reason=E-NO-SOURCE -> policy=frozen class=waiting on a person rule=waiting_signal kind=b` and `PROBE status=blocked reason=E-PLAN-NOT-REVIEWED -> policy=frozen class=could not determine rule=fallback kind=None` and `PROBE status=failed reason=E-RESUME-NEEDED -> policy=None class=could not determine rule=fallback kind=None` (full output in artifacts/probe_before.txt and artifacts/probe_before_ref.txt)
8. `tests/sweep/test_classify.py:455` — `(row(contract=contract("blocked", command="/sc:implement x")), "frozen"),` (the code-less blocked control that must stay frozen)

## Proposed Fix

All edits are in `src/superclaude/cli/sweep/classify.py`:

1. After line 105 add `_REFUSAL_CODES = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-PLAN-NOT-REVIEWED")` with a one-line comment citing WORKER-CONTRACT.md:355.
2. At line 190 change the filter to `if c != _RESUME_CODE and c not in _REFUSAL_CODES`. This corrects rule 4, the failed branch of `policy_of`, the frozen-worktree set and `ClassifiedRow.policy` at once.
3. In the blocked branch of `policy_of` (lines 536-539) skip the implement-command fallback when the record names one of the four codes: compute `refused = any(c in _REFUSAL_CODES for c in _stop_codes(contract))` and use `if other_codes or (implement and not refused):`.

Result: an exempt code with a freezing code (for example `E-NO-SOURCE E-QA-FAIL`) stays frozen; a blocked `/sc:implement` record with no code stays frozen; `E-NO-RULING`, `E-HALT-QA`, `E-NO-TASKS` and every other code stay frozen; `E-RESUME-NEEDED` is unchanged; the field keeps its value set (`frozen` or none), so the change watcher and the report need no change.

**Files to change**:
- `src/superclaude/cli/sweep/classify.py` — the three edits above
- `tests/sweep/test_classify.py` — new cases below

**Test to verify**:
- Add to the `test_policy_of_is_independent_of_the_class` parameters (or a sibling test): `None` for `failed` with each of the four codes; `None` for `blocked` with `command="/sc:implement x"` and each of `E-PLAN-NOT-REVIEWED` and `E-NO-SOURCE`; `frozen` for `failed` with `E-NO-RULING`, `E-HALT-QA` and `E-NO-TASKS`; `frozen` for `blocked` with `E-NO-RULING` and `/sc:implement x`; `frozen` for `failed` and for `blocked` with an exempt code beside `E-QA-FAIL`. Lines 453-455 stay as the controls.
- Add a rule-4 test beside `test_resume_needed_alone_is_not_a_frozen_plan` (line 444): a failed row with each exempt code classifies as `UNKNOWN` (not waiting b); the mirror row with `E-NO-RULING` is still waiting b.
- Add a worktree test beside `test_fr013_frozen_row_makes_its_worktree_a_frozen_plan` (line 2207): a worktree with one exempt row and one frozen row is frozen; a worktree with only an exempt row is not (`frozen is None`).
- Run `uv run pytest tests/sweep -q`, then re-run `artifacts/probe_policy.py` and compare with `artifacts/probe_before.txt`.

**Apply with**: the plan route below (`--fix`), or apply manually.

## Risk + Rollback

- **Likelihood of regression**: low, in the sweep's label and the removal advice derived from it. A worktree whose only rows are exempt refusals becomes removable-advisable, which is the contract's intent.
- **Test coverage of the changed code**: good for `policy_of` and rule 4 (existing cases at test_classify.py:444-462), none for the four codes today; the new cases close that gap.
- **Rollback**: revert the commit; no data or file format changes.

## Follow-up tasks

- `src/superclaude/core/WORKER-CONTRACT.md:362` becomes false after the fix (it says the sweep label still reads the exempt rows as frozen). Suggested type: docs. The issue excludes contract edits, so this is a separate change.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:929-931` still lists only `E-RESUME-NEEDED` as exempt (stale copy of the contract). Suggested type: docs.

## Grounding Gaps

- Post-fix behaviour of the blocked fallback is derived by reading; it is observed only after the plan's tests run.
- Every documentation source has currency `unknown` (no mtimes or header markers collected); the contract text at WORKER-CONTRACT.md:355 was read directly in this run and matches the issue.
- Codegraph reported unresolved references from an interrupted index run (`graph:unresolved`); callers were confirmed by Grep and Read instead.
- The Tier 1 card's own Timestamp line was dropped by calibration rule C5 (later than the card's file time); it is not load-bearing.
- The evidence validator skipped rule A5 (its input `candidate-fixes.md` is a Tier 2 artifact, absent by design in a Tier 1 run) and suggested `partial` for that alone; the report treats it as not applicable because the card's evidence class is `runtime_repro` (details in evidence-validation.md).
- `producers.md` lists the three producers of the label and its evidence text; classify.py:605 (`return "no", "frozen plan"`) is the removal-advice reason, a consumer of the label, and is not listed as a producer.

## Next Steps

- Tier 1, high confidence, with `--fix`: the remediation offer follows below; the plan is built by `sc:workflow` and run by the user's `/sc:implement`.
- No instrumentation tasks and no pending discriminator rows: all 7 core rows of the tasklist were executed.

## Audit

- **Hypothesis cards**: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/tier1-hypothesis.md
- **Calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/tier1-calibration.md
- **Adversarial artifacts** (Tier 2 only): Not invoked (Tier 1)
- **Self-review** (Tier 2 only): n/a
- **Task file** (Tier 3 only): see Wave 6 result
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/audit.log

## Pipeline Hardening Closure

Pipeline hardening not applicable: the label is report-only (WORKER-CONTRACT.md:362), there is one code evaluator, no persisted state and no shape change; the typed boundary scan is in /home/coder/workspaces/worktrees/IronClaude/issue-1363/.dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/hc0-boundary-scan.md.

**Applicable**: false
**Closure verdict**: not_applicable
**Waiver status**: none
**Backtest status**: not_run
**Off-path review**: not_required
**Known escapes caught**: None claimed
