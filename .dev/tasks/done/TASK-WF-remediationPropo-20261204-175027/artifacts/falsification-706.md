# Falsification run on the issue-706 checkout (issue 1147, Task 16)

## What was run

`remediate.py gate --root <checkout> --base origin/integration` against two states of the issue-706 worker checkout, `/home/coder/workspaces/worktrees/IronClaude/issue-706`.

## 1. The checkout as it is now: no refusal, because the package has moved

- Checkout HEAD: `7ee826785d18fcf5203d7baf4d2226163600ef10` (branch `ironbelly/issue-706-join`). It sits past the point where the live package existed.
- `TASK-WF-regenerateSource-20261203-121217` is now under `.dev/tasks/archive/`, not `to-do/`. The gate scans `to-do/` and `done/` only, and the branch touches no package, so the result is `status: ok`, no refusals: `./falsification-706-current-checkout.json`.
- So the exact original state cannot be re-run on the current checkout. This is stated as a limit, not hidden.

## 2. Historical reconstruction (named as such): exactly one refused package

- The checkout still holds the history, so the original state was rebuilt, not invented: a throwaway shared clone at commit `433e470170ac3b76e99c1d41f44884c8404c27a0` (the parent of `eec3c0f4a`, the commit that removed the live package), with `origin/integration` pointed at `37d470350c999b97a150c8b50de76ebb981bbfe0` (the parent of `cec9e5763`, the commit that added it). Script: `./falsification-706-rebuild.sh`; full output: `./falsification-706-run.txt`; JSON: `./falsification-706.json`.
- Result: `status: refused`, exactly one refused package, the live `TASK-WF-regenerateSource-20261203-121217` (contract shows `review_verdict: FAIL`, six open blockers F1, F2, F3, N2, R3-QA-01, R3-QA-02).
- That package gets three refusal rows: `E-PLAN-REVIEW-FAIL` on `review_verdict`, `E-PLAN-REVIEW-FAIL` on `open_blockers`, and `E-PLAN-CONTRACT` on `reviewed_plan_sha256` (verdict present, digest absent; this contract predates the digest key).
- No refusal from any nested `artifacts/reflect-pre*` contract. The tree holds such contracts (for example under `archive/TASK-WF-planTheFixForIss-20261123-180531/artifacts/reflect-pre-20261123181244/`); none appears in `packages` or `refusals`.
- Thirteen other packages are touched by that range; all have no verdict and are listed as `unreviewed`, not refused.

## Limit worth knowing

The old 121217 contract has no `reviewed_plan_sha256`, so its `E-PLAN-CONTRACT` refusal is not one a publish-ok record can lift. A package like it needs a regenerated or re-marked contract, not just the owner's record.
