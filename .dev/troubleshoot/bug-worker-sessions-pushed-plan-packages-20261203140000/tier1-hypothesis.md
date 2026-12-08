# Hypothesis: nothing between "plan reviewed" and "pull request opened" reads `review_verdict` or `open_blockers`, so a FAIL plan travels the commit, push and `/sc:pr-submit` path unchecked

**Agent**: root-cause-analyst (troubleshoot-analyst profile, root-cause-analyst lens)
**Tier**: 1
**Timestamp**: 2026-12-03T15:02:26Z
**Cause class**: Other (a missing gate in the workflow; the code ran as documented)
**Claim class**: `mixed` (the missing gate is static; the workers' behaviour is runtime)
**Evidence class**: `log_evidence` (worker transcripts, read through the parent's observation file and digests; the analyst could not Grep the raw transcripts because `rg` was denied)
**Verdict direction**: `AFFIRM`
**Consistency with docs**: conflicts. The docs have a gap rather than a stated rule. `remediation.md:84` says `escalate` means "stop, report the open blocker ids to the user", but nothing says what a worker with no user does next. Only `/sc:implement` refuses a FAIL package (`managed-workspace.md:10`, per `doc-context.md`).
runs-in=unknown (the two worker sessions are the RUN-SITE; `SAME-ENV` is unknown, so the calibrator caps Runtime check at 0.5)

## Claim

The publish path has no check of the plan's `review_verdict` or `open_blockers`, so `escalate` and `mark --review-fail` stop the remediation loop but not publishing. All three pushes passed a path that never reads the contract. The three drivers in the brief are three entry points into that one gap, not three causes. Driver 1 is the launch-prompt submit block, which has no plan-review step. Driver 2 is the coordinator-relayed owner orders that said "open it as a pull request" with no stop condition. Driver 3 is how the route result came about, which is not why the push happened.

## Evidence

| # | Kind | Source | Content |
|---|---|---|---|
| E1 | source_citation | `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:46-53` | The submit block runs: PR-exists check, regression gate, issue-line rule, commit, `git push origin <branch>`, `/sc:pr-submit`. No step reads `return-contract.yaml`, `review_verdict` or `open_blockers`. |
| E2 | source_citation | `src/superclaude/core/WORKER-CONTRACT.md:301` | The Full Submit go "is given before the commits exist" and is not conditioned on the review result. Line 23 grants commit, push and PR to the full-submit agent. |
| E3 | source_citation | `src/superclaude/hooks/scripts/launch-level-pre-push.sh:17,196-199` | The only push gate. It refuses `main`, `master` and `integration` only, and decides from ref names and actor. It never reads plan state. |
| E4 | source_citation | `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:91` | After `mark --review-fail`, "`/sc:implement` refuses the package". The refusal is for implement only. |
| E5 | log_evidence | `tier1-observation.md`, 881 L1422-L1570 | `route` gave `escalate` at 10:09:29. `mark --review-fail --open-blockers ...` ran at 10:09:46. Commit, push and `/sc:pr-submit` (PR 1129) followed within 84 seconds. The digest shows no text where the worker weighs the FAIL. |
| E6 | log_evidence | `tier1-observation.md`, 881 L1828; 706 L2896, L5259-L5444 | Both relayed orders say to open a pull request through `/sc:pr-submit` and carry no review-result condition. 881 pushed 1132 after the order. 706 got `escalate` and `mark` FAIL at L5259, then pushed at L5361-5390 and opened 1137 at L5444, with "review verdict FAIL" in the title. |
| E7 | log_evidence | `tier1-observation.md`, 706 L6695, L7116 | When the order said "If the re-review fails, stop and report", the worker stopped and pushed nothing. An explicit stop condition worked; its absence did not. |

## Proposed Fix

Add one publish gate, a read-only standard-library script, that scans the branch's changed `.dev/tasks/to-do/*/return-contract.yaml` files and exits non-zero when any contract has `review_verdict: FAIL` or a non-empty `open_blockers`.

Call it from the three places a push can start:
- the launch-prompt submit block, as a new step before the commit;
- the `/sc:pr-submit` protocol, as a step 0 before the PR;
- WORKER-CONTRACT lines 23 and 301, as a condition on the Full Submit go.

The gate must run before the push and not only inside pr-submit, because both workers pushed with `git push` before calling pr-submit (E5, E6).

Companion change in `remediate.py` `route()` (lines 73-74), meeting the "more than six blockers always force a full regenerate" requirement: a forced `none` or `surgical` is ignored when `blocking > 6` and yields `regenerate`. The once-per-run flag must also persist: store `regenerated` in the package contract so a new run does not reset it.

Files: the gate script (new), `launch-prompt.md`, `sc-pr-submit-protocol/SKILL.md`, `WORKER-CONTRACT.md`, `remediate.py`, `refs/remediation.md`.

Tests:
- New: gate refuses a contract with FAIL and passes a clean one.
- New: `route(7, 0, 0, forced="surgical")` returns `regenerate`.

(The analyst also wrote that "the hook cannot host it, because it must not call git"; that sentence is the analyst's assertion and is not supported by anything the analyst cited. The orchestrator does not rely on it.)

## Confidence

Self-reported confidence: 0.55

- Evidence grounding: 0.5. The source lines are cited and the transcript evidence is second-hand through the digest.
- Runtime check: 0.5. There are two transcripts as `log_evidence`, but the locus is unknown, thinking is absent and no reproducer was run.
- Symptom coverage: 1.0. It covers all three PRs and the contrast with the two stops.
- Reproducibility fit: 0.5. Both workers showed the same behaviour; the run-time skill versions were not recovered.
- Fix directness: 0.5. The gate is a single concept but touches several files.
- Domain coherence: 1.0. The gap fits the doc-context finding.

## Risks

A hard gate blocks a legitimate "publish a FAIL plan for owner review" flow, which 706 did on purpose in its PR title. That flow needs an explicit owner exception. The clamp on forced routes would also stop the owner's "on a copy" surgical repair order (706 fourth plan) when blockers exceed six.

## If I'm wrong, it's probably because...

The workers chose to publish despite seeing FAIL, and a stricter instruction (a clear "FAIL means stop" line) would have been enough without a mechanical gate.

## Falsification standard

Read the raw transcripts around 881 L1454-L1570 and 706 L5259-L5444. If the full assistant text shows a worker reading the contract's `review_verdict` and still pushing for an instruction-based reason, the missing-gate claim is weakened (the gap would be in instruction, not mechanism). The same would hold if a pre-existing check turns up in the `sc-pr-submit-protocol/SKILL.md` text the analyst could not Grep.

## Evidence classification

- **Claim class**: `mixed`. The gate absence is static; worker behaviour is runtime.
- **Evidence class**: `log_evidence`. The transcripts are post-hoc and carry no reasons.
- **Runtime check performed?**: no. This worker cannot run commands, and the raw transcripts were not read because `rg` was denied.
- **Coverage statement**: Inspected were `launch-prompt.md`, `remediate.py` `route()`, `remediation.md`, `launch-level-pre-push.sh`, WORKER-CONTRACT lines 23, 42 and 301, the observation file, `doc-context.md` and `execution-locus.md`. Not inspected were `sc-pr-submit-protocol/SKILL.md`, the archived contracts and the raw transcripts. Any of these could flip the verdict if a review check exists there. (Orchestrator note: the evidence-validator confirmed 0 matches for `review_verdict|open_blockers|.dev/tasks|TASK-WF` in `sc-pr-submit-protocol/` across 23 files.)

## Alternatives considered

- **(1) Launch-prompt submit block alone**: it explains 881's first push (E1, E5) but not 1132 or 1137, which came from relayed orders (E6).
- **(2) Relayed orders with no stop condition alone**: they explain 1132 and 1137, and E7 shows a stop line works. They do not explain 1129, and an order-wording fix leaves the next order unprotected.
- **(3) Route handling**: 881's forced `surgical` for 1132 was typed by the worker, and the once-per-run flag reset across runs (L2707, L3138). These explain repair churn and the 6-blocker residue. They did not cause the pushes, because `escalate` was reached correctly each time.
- **Producer-citation check**: skipped. `producers.md` has zero producer rows.

## Grounding gaps

- `sc-pr-submit-protocol/SKILL.md` was not read by the analyst (`rg` denied), so it could not rule out a review check there (the validator's search found none).
- The workers' reasons are not recorded, because the digest omits thinking.
- The skill versions installed at run time were not recovered.
- Diagnosability context: not consulted in this card; `diagnosability-context.md` (verdict partial, trivial) was not read by the analyst.
- Codegraph was not used.
