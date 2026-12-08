# Pre-push hook feasibility spike (issue 1147, Task 14)

**Verdict: not feasible** as an equivalent of the plan gate. A hook check can read the plan digest and a head-bound record, but it cannot tell which packages a push touches, so it refuses pushes the gate allows. No hook file was changed in this task.

## What was built

Throwaway prototype `./artifacts/prepush-plan-check.sh` (bash -p, cleared environment, no git call, `/usr/bin/sha256sum` only) and runner `./artifacts/prepush-spike-run.py`. The runner builds 11 fixture repositories and compares the prototype with `remediate.py gate` (which reads git). Output: `./artifacts/pre-push-spike-run.txt`.

## Result: 9 of 11 fixtures agree, 2 do not

- Agree: FAIL package added (refuse), clean reviewed package, never-reviewed package, plan edited after review (digest differs), verdict with no digest, open_blockers block list, nested reflect contract only, FAIL predecessor in `archive/` with a passing replacement, valid record for the pushed commit (honoured by the pushed sha from the hook's stdin record).
- **Real mismatch (A16):** a FAIL package already on the base and untouched by the branch. The gate passes it (it only checks packages the branch touches, from `git merge-base` and diff). The prototype refuses it, because without git it can only scan every live package in the working tree. One merged FAIL package (the three from PRs 1129, 1132 and 1137 are the live example) would then block every later push from every branch.
- Fixture artifact, not a limit: "same record, different head". The gate has no pushed-sha input and reads HEAD, so the fixture only varies the prototype side. Whether the hook rejects a record bound to another commit is shown by the prototype refusing; the gate side of that row means nothing.

## Why the hook cannot close the gap

- The hook never calls git (`launch-level-pre-push.sh:10`, "git is never called"), runs as `#!/bin/bash -p` (line 1) with `set -f` (line 15). No git means no merge-base, no diff, so no touched set.
- The hook exits 0 at once for an `ordinary` actor (line 188, `[[ $L2_ACTOR != ordinary ]] || exit 0`) and checks only a governed or unknown actor, and only for pushes to main, master or integration. Design section 19.3 rows: LIM-1 (a Monitor-started push reads `ordinary`, so it is allowed; open) and LIM-2 (a `setsid` child reads `ordinary`, so it is allowed; open). A push of a feature branch with a FAIL package is not seen by the hook today.
- Cost of any byte change to the hook template: LIM-17 (design section 19.2 and the LIM table): every claimed repository's hook reads `conflict` with reason `stale`, `W-L2-ABSENT` is raised on every claim, and the remedy is a printed `rm` plus a re-claim, no automatic migration. While `IR7_REFUSE = False` (shipped value, design IR-7 text) that is a warning only; if IR-7 is switched on every launch would be refused.

## What the digest and the record would need

Possible in the hook: sha256 of each `<id>.md` against `reviewed_plan_sha256`, and the head-bound record read by the pushed sha from the stdin record (field 2) plus the issue number from the ref name. Not possible: the touched set, and anything for a push by an `ordinary` actor (Monitor or `setsid` children included) or to a ref other than main, master or integration, which the hook never checks.

## Consequence for the plan

Task 15 changes no hook file and writes `./artifacts/pre-push-check-skipped.md`. Remaining layers: the Wave 0 plan gate in `/sc:pr-submit` (prose), the launch-prompt gate step (prose), the contract text (WORKER-CONTRACT conditions), and the publish-ok record (script). All prose layers are convergence points, not deterministic enforcement; the plan already says so. F5 (spike should ask whether the hook can honour the record) is answered: it can honour a head-bound record, but only by accepting the over-refusal above.
