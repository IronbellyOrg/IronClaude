# Reflect report (UC-1, pre-execution): remediation proposal vs its workflow plan

Run folder: `.dev/reflect/pre-remediationPropo-20261204173357/`. Spec: the proposal snapshot `source.md`. Final plan: `.dev/tasks/to-do/TASK-WF-remediationPropo-20261204-174622/TASK-WF-remediationPropo-20261204-174622.md` (6 phases, 16 tasks). Tier 1 reviews only (reflect-reviewer agent, read-only); no Tier 2 fan-out was run.

## Review history

| Review | Plan package | Blocking | Medium | Note | Route |
|---|---|---|---|---|---|
| 1 (`tier1-card.md`) | TASK-WF-remediationPropo-20261204-172720 | 4 | 6 | 6 | regenerate (B at least 4) |
| 2 (`review-2.md`) | TASK-WF-remediationPropo-20261204-174212 | 2 | 4 | 1 | surgical (regenerate already ran) |
| 3 (re-review of the repair, changed lines plus prior blockers) | TASK-WF-remediationPropo-20261204-174622 | 0 | 0 | 2 | none |

Review 1: coverage 43 of 45 source requirements (0.956); calibrated confidence 0.80 (confidence-calibrator agent, five dimensions); evidence-validator agent re-read the citations: 3 dropped (two pin locations and one design-doc basis), findings B1 to B4 and M-1 to M-5 verified, M-6 partly. Reviews 2 and 3 were not passed through the calibrator or the validator: their findings were checked by the coordinator against the cited lines only for the repairs.

## What the repairs changed

- Review 1 blockers: B1 launcher version constants and their pins added to the guard and pre-push version-bump tasks; B2 launch-prompt gate moved after the commit and before the push so the gate, the owner's record and Wave 0 see one head; B3 new Task 16 (falsification run and positive witness); B4 route usage line and Wave 4R text must carry the regeneration counter and the owner-order flag.
- Review 2 blockers: F1 Task 4 names the pinned push-step registry line in `tests/skills/test_worker_contract.py`; F2 Task 16 fixture carries a matching plan digest.

## Open follow-up candidates (Medium, never repaired, no issue opened)

F3 Task 5 stop text omits the head sha its pin asserts; F4 the resume path after `publish-ok` is unwritten (re-enter at the gate step, no new commit; a digest mismatch needs re-mark and a new commit); F5 the pre-push spike should ask whether the hook can honour the record, and Task 15 should require it for a `feasible` verdict; F6 the default base ref `origin/integration` fails closed in other repositories, so the launch-prompt step and Wave 0 should pass the resolved base. Plus the Medium and Note items of review 1 that the regeneration addressed in text.

## Review 4 (coordinator order: fix F6, then re-review)

Final plan: `.dev/tasks/to-do/TASK-WF-remediationPropo-20261204-175027/TASK-WF-remediationPropo-20261204-175027.md` (the plan of review 3 is archived as superseded). Change: the gate's default base is the repository's own default branch from `origin/HEAD`, never a hard-coded name; unset `origin/HEAD` with no `--base` refuses with `E-PLAN-CONTRACT`; Task 3 gains cases B1 to B4 (plan-local ids); Tasks 4 and 6 pass the recorded or resolved base. Re-review (changed lines plus B1 to B4, F1, F2): all six resolved, none regressed; new findings blocking 0, medium 2, note 1. Fix cycles recorded: 2 (this repair was made on the coordinator's order; the route rule did not require it).

New Medium findings, recorded and not repaired: (G1) the launch-prompt template has no base placeholder, so Task 4's "when the prompt carries the claim's recorded base" is always false and the worker's gate runs with the default; in this repository `origin/HEAD` is probably `master` while pull requests target `integration`, so a branch cut from `integration` could be diffed against `master` and see live FAIL packages already on `integration` as touched (a false stop, closed failure); fix by adding the base to the rendered prompt in Task 4 or accepting the default. (G2) The Task 3 fixtures A1 to A23 and D1 to D4, and the Task 16 witnesses, run with no `--base`, so they must set `refs/remotes/origin/HEAD` (or pass `--base`) or they hit the base refusal instead of the refusal they assert.

## Limits of this review

Reviewer-side only: no test was run and no code was changed. The checkout digest taken before the reviser omitted submodules (the guard blocks `git submodule foreach`); the plan files and the review report hashes were compared and did not change. Reviews 2 and 3 have no calibrator score.
