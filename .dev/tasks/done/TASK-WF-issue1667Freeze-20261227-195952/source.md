Coordinator, 2026-12-27: "Next: plan part 7 of issue 1667 (calibration runs and the freeze), as written in the Part 7 comment. Fetch origin and start a new branch from origin/integration, ironbelly/issue-1667-p07. Before any freeze, try make test and make lint on the version you would freeze. State the expected model calls and cost and the line budget left (limit 3500, you reported 3203) in the plan. Send me the plan with its sha256 and build only after my exact approval line; no paid run before that. No follow-up issues."

# Part 7 of issue 1667: calibration runs and the freeze

## In plain words

Background: Before anything is scored, each planted fault and each job is tried once for real, unscored, to see that it behaves as designed and to measure time and tokens. After that everything is frozen by a hash and nothing may change.
What each answer does: Go for the calibration: the coordinator starts 9 paid runs. Go for the freeze: the fingerprint file is made and the scored runs can begin. No go: the suite stays unproven and unfrozen, and no scored run is possible.
Risks: A fault may not take effect and need new wording; that is allowed at most twice per fault, each try recorded. A job may turn out unfair and need a change; only that run is then repeated.

Specification: `.dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md` (FR-15, FR-26, FR-32, FR-35, FR-36, FR-38, and section 13, part 7).

## What it delivers

- 9 unscored paid runs: each of the four faults once, and the jobs J2 to J6 once on the normal workflow (J1's normal run is part 1's proof run; it runs once more only if the runner changed since then in a way that touches a session).
- A calibration note in `PLAN.md`: per run the outcome, the reason, time, tokens, cost, the grader model, the count of invalid grader replies and failed reviews.
- Final limits: a normal run that used over half of a limit raises that limit to twice the measured value, with the reason written down. The job limit of 115 minutes does not rise.
- A forecast of time and cost for the 30 scored runs (the calibration's numbers times 30).
- `manifest.json`, made after the coordinator's word.

## Acceptance checks

1. Each fault took effect (its marker sentence is in the session files) and was caught for its expected reason.
2. Each trap job (J5 and J6) has a verdict whose reason a person read and confirmed.
3. The limits are updated by the rule above and nothing else moved.
4. The forecast is written and sent to the coordinator.
5. The manifest exists and `freeze.py verify` passes.

## Test that fails first

- the runner refuses a scored run when no manifest exists.

## What it needs first

Parts 1 to 6.

## May run in parallel with

Nothing.

## Paid runs

9, or 10 if J1 runs again: at most 270 USD (300 USD with J1) and 1,035 minutes of run time at the full limits. The coordinator or the owner starts them from the exact command line the worker delivers, with part 1's measured numbers times 9 as the size. No paid call starts before the coordinator's word.

## Size

About 5 hours of hands-on work (reading 9 run folders, updating the plan, the freeze). Machine time is extra, and the set is started and collected inside one working day.

## Coordinator's return of the first plan (2026-12-27)

"(Blocking) The 300 USD ceiling is not a real limit: the batch launcher retries an outage, crash or wrong-model run by itself (schedule.py:144-155), allows 6 broken attempts per job (schedule.py:16), and reruns after review fixes (plan:96) have no limit, so one launch of the two batches can reach about 900 USD. Enforce a total cap and stop for a new go at the first broken run or at the cap. (Also) set PYTEST_ADDOPTS outright (baseline.py:37); add uv.lock to the fingerprint (sandbox.py:160, freeze.py:59-71); list the five open points the specification wants ruled before the freeze (merged-requirements.md:337-345) with your recommendation each, so I can rule. Package cache: accept the empty one, record the departure in PLAN.md and search calibration logs for offline errors (decide run 20261227T202203Z-1667-package-cache, my decision). J5 and J6 verdict reasons do not exist yet (neither job has run): say the confirmation comes after calibration, and that on a PASS what is confirmed is the check results and final code. The two left-out tests and sync-dev are fine."
