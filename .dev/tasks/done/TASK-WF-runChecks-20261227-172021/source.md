# Issue 1672, part 06 only: freeze and run checks 3 and 4

Taken from `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` (FR-8, FR-9, FR-22, FR-31 to FR-39, FR-53, FR-56 to FR-59, FR-63, FR-67, NFR-3 to NFR-6) and `.dev/issues/1672/parts/06-run-checks-3-4.md`. Builds on parts 01 to 05 as merged. Parts 07 to 12 are out of scope.

## Goal

Write the missing steps (`run`, the real reader caller, `read`), then freeze check 3 (`weaker_tests`) and check 4 (`hook_replay`), run their scored cases, ask the readers, and report one verdict each.

## Narrowed readings of the issue this part depends on

The coordinator accepts or refuses each before the first freeze. The plan lists them in plain words, unchanged in substance:

1. A past change means one pull request that landed.
2. The weakened-test check draws its 100 cases only from changes it can flag (an existing file one of its rules reads), not from any 100 merged changes.
3. The weakened-test check reads Python tests only, plus time limits and list entries in named other files. A deleted test is not flagged.
4. The hook check covers the five command hooks only, not every blocking hook, and compares before and after for only three of them. It takes changes since 2026-10-28.
5. The hook check looks only for commands the newer version newly refuses. A newly allowed command is never flagged.
6. "Under 1 minute" means every case. The launch guard cases alone may take 300 seconds (the coordinator's earlier ruling).
7. "Not caught at the time" means not named in the pull request text, its commit messages or its review comments before the merge. Later fix issues, which the issue also names as part of the baseline, are not read.
8. "At least 3 real problems" counts one per change; "at most 10% false alarms" counts every flagged place.
9. A flag the readers cannot settle counts as a false alarm. A check still incomplete after one rerun ends FAIL, labelled "not shown".

## Scope and limits

- Everything lives in `.dev/eval-workspaces/exp-proof-checks/`. No installed command, skill, agent or hook changes. Sister experiment files are imported, never edited.
- At most 750 changed lines of hand-written code, tests and control items, for part 06 only.
- Run only this folder's tests locally. Each new test is seen failing before its code.
- Paid reader calls: authorized after the freeze, at most 40 calls or 10 US dollars for the whole part, both checks and any rerun together. No GLM model; at most one large model among the seats.
- Every run uses a temporary home folder. Hooks are only replayed with made-up input; no command they judge is executed.
- Text sent to a model or saved passes `superclaude.cli.evidence.secrets.redact`.
- Saved pull request text is not stored in git. Generated files over 1,000 lines stay out of git and are listed with their sha256.
- All shared files (`proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, the new caller, `prompts/reader.md`, `rules/shared.json`) are final before the first freeze. A later change to one of them, or to a check folder or rule file, needs the coordinator's word and a new round.

## Requirements

1. `proof.py run --check <c> --round <n>` verifies the freeze, runs the once-per-freeze controls, then every scored case of `<c>/cases.json`, and appends rows to `results/<c>.jsonl` with role `scored` or `control` and freeze `<c>-<n>`. The existing checks mark rows `pilot`: the step sets the role and freeze. A case already `ok` for that freeze is skipped, so an interrupted run goes on. A case over its time limit is timed once more and the smaller value counts.
2. Before the freeze the history of each scored case's pull request (title, body, commit messages, review comments, only those dated before the merge) is saved, redacted, to `<c>/private/history.json`, so the freeze hashes it. A case whose pull request cannot be found has no history (its locations are "unknown").
3. One location (file and kind in a change for check 3; hook and refusal message in a change for check 4) becomes one reader item with a unique id, the diff or the refused command with its refusal message, the change's own description, the check's written meaning of a real problem, and the history.
4. Each check has a control file in its folder with at least 5 items whose answer is "real" and 5 whose answer is "harmless", written before the freeze from the plants, look-alikes and pilot.
5. The real caller asks one model with no tools in an empty folder through the existing gateway proxy (the pattern of `exp-autonomy-suite/probe_grader.py` `live_caller`), and returns text, served model, tokens in and out, and USD. A missing token or cost figure is an error, never zero. Sister files it imports are listed under `frozen_extra`.
6. `proof.py read --check <c> --round <n> --live` verifies the freeze, builds the items from the scored rows, and calls `readers.read`. Without `--live` it refuses and makes no call. Calls and dollars already spent in any reply file of this part count against the 40 and the 10. Before the first call it prints the number of locations and the smallest number of calls needed, and stops with no call when that would pass the ceiling.
7. An odd reply (for example a huge item number) is a rejected reply, logged like any other, never a crash.
8. `score` and `report` stay as they are. The report of each check is saved in git as `results-3-4.md` in the experiment folder, with the sha256 of each raw result file, the freeze ids, the verdicts and, for check 4, the sentence that it compares only three hooks.
9. Order: code and tests; histories and controls; `make lint`; freeze both checks; commit the freeze on its own; scored runs (no model); count locations; reader calls; score; report.

## Done when

- Every scored case of both checks has a result row.
- The fingerprints still match at the end (`report` verifies them again).
- Checks 3 and 4 each end in PASS or FAIL (after at most one rerun the coordinator allows), and the result states that the hook check compares only three hooks.

## Tests written first

- Scoring the saved reader replies again gives the same verdicts without any model call.
- `run` writes scored and control rows with the freeze id, skips a case already done, and keeps the smaller of two times.
- `read` without `--live` makes no call; with a fake caller it counts earlier spending against the ceiling; too many locations stop before the first call.
- An item carries no check name and ids are unique.
- A reply with a huge item number is rejected and logged.

## Known risks

- No paid call is made before the freeze, so a wrong served-model name or a gateway problem shows only at the first call. Fixing it changes a shared file and needs a new round.
- The number of locations is unknown until the scored runs; the pilot had 5 flags in 20 cases (check 3) and 14 in 5 creation cases (check 4). If they need more than 40 calls, the run stops and reports.
- Review comments on single lines can only be read with `gh api`. The runner makes read-only reads from inside its own program. This session's guard refuses some `gh api` forms typed as commands.

## Revision 1

- Replaces package: TASK-WF-runChecks-20261227-170400 (archived under .dev/tasks/archive/TASK-WF-runChecks-20261227-170400/)
- Review report: .dev/reflect/pre-runChecks-r1/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-runChecks-20261227-170834 (archived under .dev/tasks/archive/TASK-WF-runChecks-20261227-170834/)
- Review report: .dev/reflect/pre-runChecks-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 3

- Replaces package: TASK-WF-runChecks-20261227-171222 (archived under .dev/tasks/archive/TASK-WF-runChecks-20261227-171222/)
- Review report: .dev/reflect/pre-runChecks-r4/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
