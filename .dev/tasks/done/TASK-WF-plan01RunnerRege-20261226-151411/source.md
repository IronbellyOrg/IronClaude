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

## Findings of the first plan review (added for the rebuilt plan)

The first plan built from this text (package `TASK-WF-plan01Runner-20261226-132233`) failed its review on 2026-12-26. This section is part of the source of the rebuilt plan. Line numbers in the findings point into that first plan, not into this file.

### Blocking findings the rebuilt plan must fix

- M1: the source's 'J1 is then repaired' has no owner and no completion step; the proof note only says a workflow failure is a finding to report.
- M2: the 700-line mid-build stop replaces the source's decision before building on a plan over 8 hours; the figure is in no source, 'as the Source allows' is false, and moving shelf and J1 after Tasks 1 and 2 leaves no J1 to run.
- M3: JobBox.env gets no gateway credential when the parent shell already holds it, because gateway_credentials returns only names the parent lacks and nothing else is passed from the parent; the fix must say which credential is taken (the three names include a possible vendor key).
- M4: each step's output stream, which holds the cost result, is not kept in the run folder and run.json has no cost field, although the proof note requires a cost figure above 0.
- M5: the real review contract nests revised_copy under stoprule: and the baseline snapshot path is not named; fake and runner can agree on a top-level key and the real repair run never reaches review 2.
- M6: the whole-suite pytest command collects repo/tests and, once a run folder exists (the dry run leaves one), runs/*/final-tree/tests, giving duplicate test_shelf modules; the conftest.py must ignore repo and runs.
- M7: evidence capture replaces the file at --out, so one tN-test.md cannot hold both the failing and the passing run as every task's check requires; two file names per task are needed.
- M8: copied skills keep allowed-tools grants for Write and no write deny exists outside the job folder, and the settings name no allow rule for Bash, Skill or Agent; the plan must state the write limit and the allow rules together (stripping the grants alone removes the Bash grant the review step needs).
- M9: no task fills or copies the package cache FR-16 requires, and the exported tree has no pyproject.toml, so with UV_OFFLINE the superclaude starter has no shown way to get its packages.
- M10: run.json lacks permission_refusals, which FR-17 and the design require; the closed field list also has no step status or reason for the step-failed record the plan itself requires.

### Findings the rebuilt plan must not repeat

- M11: no written stop rule or test for a failed review or a blocked review with no revised copy; the named design table says stop stepping and the build step refuses a review that is not a PASS, so the effect is one refused build session.
- M12: the fault patch is applied after commands are moved to commands/sc; a patch written against src/superclaude (FR-32, outside the sections this part names) cannot apply to that layout.
- M13: STANDIN_SCENARIO and STANDIN_LOG cannot reach the fake through an environment that is exactly JobBox.env, and the dry run has no default scenario.
- M14: the one-contract check does not say 'directly in the report folder'; real runs also write nested contracts.
- M15: no acceptance check reads settings.json, so the deny rules, the edit scope and the update switch are untested; a plain deny on /tmp/job-* would also deny the job's own repository.
- M16: the 5 GB free-space refusal has no test and every sandbox test depends on the machine's free space.
- M17: the forced repair run deletes one task's acceptance criteria and assumes a review must block that; if review 1 passes, review 2 never happens and the source's forced-repair check is unmet.

Three of the blocking findings carried the reviewers' highest label: M3, M4 and M8.

## Revision 1

- Replaces package: TASK-WF-plan01RunnerRege-20261226-141143 (archived under .dev/tasks/archive/TASK-WF-plan01RunnerRege-20261226-141143/)
- Review report: .dev/reflect/pre-plan01RunnerRege-20261226141749/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan01RunnerRege-20261226-145928 (archived under .dev/tasks/archive/TASK-WF-plan01RunnerRege-20261226-145928/)
- Review report: .dev/reflect/rereview-plan01RunnerRege-20261226151500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-plan01RunnerRege-20261226-151043 (archived under .dev/tasks/archive/TASK-WF-plan01RunnerRege-20261226-151043/)
- Review report: .dev/reflect/finalreview-plan01RunnerRege-20261226152500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
