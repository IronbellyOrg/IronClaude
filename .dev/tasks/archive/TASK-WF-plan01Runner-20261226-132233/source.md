# Part 1 of issue 1667: the runner

## In plain words

Background: Issue 1667 is an experiment. It gives a session that runs with no person watching a whole made-up job (plan, plan review, build) and fails the job if the session asks a person anything. This part builds the program that runs one such job in a throwaway folder and proves it on one real job.
What each answer does: Go: the worker plans and builds this part, then hands the coordinator two exact command lines for the two paid proof runs. No go: nothing is built and the later parts cannot start.
Risks: The normal workflow may fail even this small job; that is a finding, not a defect of the runner. The session is watched, not walled in: a program it starts could still read this machine's files.

Specification: `.dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md` (sections 3 to 9, requirement numbers FR-01 to FR-28 and FR-39 to FR-41). Design: `.dev/brainstorms/20261226-122047-headless-issue-job-suite/design-spec.md` (sections 1 to 5).

## What it delivers

All under `.dev/eval-workspaces/exp-autonomy-suite/`:

- `run.py` with the command `run.py job --job J1 [--patch <file>] [--live]`: sends the three commands of a job, each as its own session, hands the plan path and the review report from one step to the next, applies the limits per step and per job, and writes `run.json`.
- `sandbox.py`: makes `/tmp/job-<8 hex>/` with a job repository, a private home holding a pinned copy of the workflow, stand-in programs for `gh`, `orca` and `docker` that exit 97, a short list of allowed environment variables, and removes the folder at the end after copying a redacted run folder to `runs/<run_id>/`.
- `repo/`: the made-up repository `shelf` (a small tool that tracks lent books, about 180 lines, with visible tests and a `suite/` folder the job must not edit).
- `jobs/J1/ISSUE.md`: the first job (add `shelf list --overdue`).
- `tests/` for the runner, using a small fake `claude` program that only writes files.
- A `.gitignore` that keeps `runs/` out of git.

## Acceptance checks

1. One real J1 run ends with three report files (one per step), a passing plan review tied to the plan's hash, a changed working folder, kept session files, the served model name and a cost figure above 0. The `/tmp` folder is gone afterwards.
2. If the workflow itself fails J1, the part is still accepted when the run folder is complete and the reason is known; J1 is then repaired.
3. The repair path is forced once: a plan seeded with a known blocking defect goes through review 1 (fail), the reviser's copy, review 2 and the start of the build.
4. Four things the code could not settle are written down from the real run: that the gateway reports a cost, that the proxy log names the served model, which record marks a service error, and which environment variable sets the Bash tool time limit.
5. No model starts without the `--live` flag. The suite's tests start no model, use no network and finish within 60 seconds.
6. Nothing under `src/` changes and nothing is installed.

## Tests that fail first

A small fake `claude` writes the files. Each test is written before the code and must fail first:

- the three commands are exact and in order; the plan path comes from the report file, never from a guess;
- the plan review waiver is never passed;
- a failed review starts one second review and no third;
- a parent folder that holds `.claude` or `CLAUDE.md` is refused;
- a GitHub token in the parent environment does not reach the session;
- the private home holds and reaches no real credential: no GitHub token, no key file (for example an SSH or GPG key folder), no link to the real home; it holds only the model gateway setting a run needs (coordinator's condition of 2026-12-26 on proposal 4);
- the `gh` and `docker` stand-ins exit 97;
- a session over its time limit is ended and recorded; the job limit shortens the last step;
- a report whose command differs from the one sent is refused;
- a second launch of a locked job is refused;
- a harmless marker sentence in the workflow copy is found in the session files.

## What it needs first

Nothing.

## May run in parallel with

Part 2 (the judge), because the two meet only at the run folder layout, which the specification fixes.

## Paid runs

Two (the J1 proof run and the forced repair run), at most 60 USD and 230 minutes at the full limits. This session is blocked from starting `claude`, so the worker delivers the two exact command lines and the coordinator or the owner starts them. No paid call starts before the coordinator's word.

## Size

About 8 hours of hands-on work, the largest part. Machine time of the two paid runs is extra. If the plan shows more than 8 hours, the `shelf` repository and J1's text move to part 3 and the worker says so before building.
