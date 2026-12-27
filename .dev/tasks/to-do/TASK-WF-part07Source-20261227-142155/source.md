# Build part 07 of the experiment of issue 1670: pilot and freeze

## In plain words

Background: issue 1670 is an experiment that compares two versions of the third attempt of a past `/sc:implement` task. Parts 01 to 06 (merged; part 06 is pull request 2011) built the case set, the counters, the scorer, the runner, the two sides, the in-run review and repair, and the hidden checks and judge. This part adds the freeze (lock every input by hash) and, later, a small paid trial on two pilot cases.
What each answer does: Approve: the plan is carried out with `/sc:implement`. Not approved: nothing is built.
Risks: the pilot needs a sandbox that this workspace cannot give, so only the parts that start no model can be built now.

## Source of the requirement

The part file `.dev/issues/1670/sub-issues/07-pilot-and-freeze.md` (read it in full: "What it delivers", the rules, "Acceptance checks" and "Tests that must fail first"). Specification: `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` sections 9 and 10. Design: `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` sections 5 and 6. Owner answers on the pass rule and the model seats: `.dev/issues/1670/worker-spec/decision-pass-rule.md` and `decision-model-seats.md`.

## What can be built now, and what waits

Build now, with tests and no model call:
- One Makefile target that runs the experiment tests (`uv run pytest .dev/eval-workspaces/exp-subtract-first/`), placed before the freeze step (coordinator order, 2026-12-26).
- `run.py freeze` and `run.py verify`, writing and checking `frozen/manifest.json` with one overall hash, and the refusal of a scored call while `verify` fails.
- The cost estimate for the scored run, computed from pilot lines (tested on made-up lines).
- `PLAN.md`: the answered values of D-PASS and D-MODELS and every change against the issue's numbers.

Waits, and is written in the plan as not done:
- The pilot, the real cost estimate and writing the real manifest. They need the executor and fixer seats, containers that run, and the owner's ruling on security comment 5064062947.

## Rules that bind the plan

1. Constraint, word for word (coordinator, 2026-12-27): "no real run of the executor or fixer seat before a sandbox exists or the owner says so in their own words". `run.py run` stays refused; `UNCONFINED_SEATS_ALLOWED` is not changed.
2. No scored run before the owner's ruling on security comment 5064062947.
3. No paid call of any seat in this piece; the paid pilot waits for the coordinator's word.
4. Test code from a snapshot and files written by a model are untrusted: the rules of `score.py` for links and the container stay as they are.
5. Code lines: the `.py` files directly in the experiment folder (tests not counted, `wc -l`) total 2,678 today. Part 06 had a limit of 2,700; part 07 needs its own ruling. The plan carries a line budget and reports the count at its end.
6. Experiment only: changes stay in `.dev/eval-workspaces/exp-subtract-first/`, `.dev/tasks/` and the one Makefile target; no installed command, skill, agent or hook changes; tests only in throwaway repositories; no GLM 5.4; no large model in two seats.
7. Regression gate before the one change record: the experiment tests, `make lint`, `make verify-sync`, `uv run pytest tests/cli/test_verify_sync_hooks.py -q`. No local full `make test`: the hosted checks are the full gate.
8. No follow-up issues. What is left over goes on a list of known notes.

## Findings of the first plan review that the new plan must fix

Blocking:
1. Task 6 changes the adviser b line that `tests/test_score.py` (lines 736-749) requires; the test must be updated.
2. `freeze` must stop on a non-zero `prepare`; a failed `prepare` leaves the copied lists unchanged.
3. The files `cases.inputs` reads for planned cases are not in the manifest.
4. `verify` must run before each side and each judging, not only at start and end.
5. A missing `results.freeze` with live lines must refuse; write it only when no live line exists.
6. Both hashes go into `results.md` above its last line; screen output unchanged; needs a criterion.
7. The regression commands, the evidence check and the line count have no step.

Medium: judge tokens and superseded lines in the estimate; use `sides.seats` for ids; require `frozen/judge-delivered.json`; `tests/test_checks.py` and the made-up hash in `test_sides.py`; pass `root=cases.ROOT` to `prepare`; line counting uses `sides.EXCLUDE`; stop rules in `PLAN.md`; control of `superseded`; second check after the closing judging.

Notes: import `run` inside functions; find the reused sources from the imported modules; tests in `tests/test_freeze.py`; say how the median pair is taken; the pilot runs two repeats (8 side runs, spec says 4).
