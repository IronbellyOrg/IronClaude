# Project setup: `superclaude project-setup`

## In plain words

Background: a new GitHub project needs labels, a planning board (a GitHub Project), a few files and several settings before the agent workflows and the issue watcher can serve it.
What each answer does: No answer needed. This page describes what the command does.
Risks: adding the trigger label and linking the board can switch the issue watcher on. The write calls were tested only against a stand-in for GitHub, never against GitHub itself.

## Verbs

| Verb | Writes | What it does |
|---|---|---|
| `superclaude project-setup check [--repo-dir PATH] [--project N] [--json]` | nothing | Reads the repository, organization, board and computer, prints one row per requirement, a runbook and the planned writes with a digest |
| `superclaude project-setup apply --confirm DIGEST [--repo-dir PATH] [--project N]` | GitHub | Performs exactly the planned writes, after a typed confirmation, and reads each one back |
| `superclaude project-setup apply --files --development B [--staging B] [--release B] [--repo-dir PATH]` | the checkout | Writes the starter files that are absent. No issue form is written when the form folder already holds any file, or when the owner supplies default forms or they cannot be read. It never overwrites, follows a link, stages or records a change in history |
| `superclaude project-setup finish [--repo-dir PATH] [--project N]` | a local sign-off file | Reads everything again, asks a person about what cannot be read, records the sign-off and reports the watcher state |

Exit codes: for `check`, 0 means every required GitHub row is present or confirmed. `apply --confirm` exits 0 when its writes succeed, even with rows still missing; with nothing to write it exits as `check` does. `apply --files` exits 0 also when a starter file could not be written, and names that file as "not written". 1 a row is missing or in conflict, or `apply` or `finish` refused before writing; 2 bad arguments; 3 a required GitHub row could not be read (`apply --files` still exits 0 when the owner's default forms cannot be read, and writes no issue form); 4 a GitHub write by `apply --confirm` failed or its result is uncertain.

Only repositories owned by `IronbellyOrg` or `IronbellyGroup` are accepted. Any other owner is refused before the first GitHub call.

A bound agent session cannot run `apply`: it is for a person or the coordinator.

## Rows

The rows are data in `src/superclaude/cli/project_setup/requirements.py`. The first letter is the level: `O` organization, `R` repository, `P` board, `C` computer, `T` another tool tied to IronClaude. `check` prints each row's title, whether it is required, its state and, when it is not done, what fails without it and how to fix it.

The GitHub sign-off needs O-1 to O-5, R-1 to R-6, P-1 to P-4 and P-6. A person always confirms P-6, because the repository and filter of the auto-add workflow cannot be read. Computer rows are reported apart and never block it.

## What a person still does

- Organization settings: the issue fields Approved, Complexity and Priority, and the issue types Bug, Feature and Test.
- The board's workflows ("Auto-add to project", "Item closed"), and adding existing issues with "Add item from repository".
- Missing Status options or field options on a board that already has items, is already linked or was not created by this command.
- Anything on a board that belongs to another owner: the command never writes to it.
- Branch protection rules, the repository's own test workflow, and roles for people.
- The computer side: Orca checkout, Coordinator worktree, timer entry and coordinator session.
- Opening the pull request for the files `apply --files` wrote. A file counts only once it is on the default branch.

## Recovery

`apply` stops at the first write that fails or cannot be read back, and keeps what it created. A creation is never repeated blindly. When the board's id was saved, run `check --project N` and then `apply --project N`: a board this command created that is still unlinked and empty is finished, including its Status options.

This rerun promise holds only for a run that saved a board id. When creating the board itself is uncertain, no id is saved and the command says so. If a board with the repository's name now exists, run `check --project N`; it then counts as a board that already existed, so a person adds its Status options.

## What is not built

- Creating repositories or organization settings, changing roles, or applying branch rules.
- Adding options to a field that already exists.
- Copying a template board.
- Changing the other tools tied to IronClaude (rows T-1 to T-5).
- A scheduled check for drift, and a `/sc:` command around these verbs.

## Scripts left unchanged, and what works right after setup

Right after setup these work for the new project: filing and claiming issues with `/sc:issue`, the issue watcher (once its computer side is in place), the pull request template and the description check.

| Left unchanged | Why | What does not work for the new project |
|---|---|---|
| Decide review tool (T-1) | Its repository check is a separate change, outside setup | Decide refuses the repository |
| Worker questions to Decide (T-2) | Part of the same tool | A worker's question is not answered by Decide |
| Decide's comment reader (T-3) | Part of the same tool | Comments cited from the new repository are not read |
| Status sweep (T-4) | An environment variable already covers it | Its pull requests are missed until `SUPERCLAUDE_SWEEP_REPOS` names it |
| Watcher and coordinator fallback for a config without a repository (T-5) | Generated configs always name the repository | Only a hand-written config without the name would act on IronClaude |

## The open choices and the answers built

| Choice | Built |
|---|---|
| Which general files a new project gets | Bug form, feature form, form settings, pull request template, a description check workflow and the branch roles file |
| May the command create organization settings | No, report only |
| How a new board is made | Field by field |
| May "In Progress" be renamed to "In progress" | Only on a board this command created that is still unlinked and empty |
| May options be added to a field that already exists | No |
| Does the command apply branch rules | No, report only |
| Where the requirement list lives | A Python table with tests that compare its names with their sources |
| What happens to the other tools tied to IronClaude | Reported as T rows |
| Is there a live trial | None yet. The first real `apply` needs the owner's own go |

## What the simulation cannot prove

The tests use a stand-in for `gh`, `git` and `orca`. They do not prove the shape of GitHub's real replies, the permissions a real login needs, that GitHub keeps option ids when options are updated, or how a new board's default Status field looks today. A person should watch the first real run.

## Watcher

The watcher needs a `superclaude` release that holds pull request 1733. `finish` reports it as `enabled`, `failed at <step>`, `not started` or `not checked on this computer`. It never starts a real watcher sweep.

## Files under `src/superclaude` that name `IronbellyOrg/IronClaude`

No hit was changed by this work. Each is either behind a T row or meant for this repository only. The status sweep's default (row T-4) is written in lower case and so is not in this list: `cli/sweep/models.py`.

| File | Class |
|---|---|
| `agents/audit-comparator.md` | IronClaude-only by design |
| `agents/audit-validator.md` | IronClaude-only by design |
| `agents/decide-collector.md` | T-1 and T-3 rows (the Decide review tool) |
| `agents/evidence-validator.md` | IronClaude-only by design |
| `cli/asks/decision_decide.py` | T-2 row |
| `cli/estimate/build_dataset.py` | IronClaude-only by design |
| `cli/estimate/survey.py` | IronClaude-only by design |
| `cli/issue_pipeline/cli.py` | T-5 row |
| `cli/issue_watch/github.py` | T-5 row |
| `cli/issue_watch/launch.py` | T-5 row |
| `cli/review/decide/contract.py` | T-1 row |
| `cli/review/decide/eval/harvest.py` | IronClaude-only by design |
| `cli/review/decide/pipeline/evidence.py` | T-3 row |
| `core/HOW-WE-WORK.md` | IronClaude-only by design |
| `core/WORKER-CONTRACT.md` | IronClaude-only by design |
| `hooks/scripts/block-bare-python.sh` | IronClaude-only by design |
| `hooks/scripts/block-detached-background.sh` | IronClaude-only by design |
| `hooks/scripts/launch-level-guard.sh` | IronClaude-only by design |
| `hooks/scripts/launch-level-pre-push.sh` | IronClaude-only by design |
| `rules/core/changelog_maintenance.md` | IronClaude-only by design |
| `skills/ccsession-tag/models.py` | IronClaude-only by design |
| `skills/sc-auggie-review-protocol/evals/evals.json` | IronClaude-only by design |
| `skills/sc-decide-protocol/SKILL.md` | T-1 and T-3 rows (the Decide review tool) |
| `skills/sc-issue-protocol/SKILL.md` | IronClaude-only by design |
| `skills/sc-issue-protocol/data/estimate-table.json` | IronClaude-only by design |
| `skills/sc-issue-protocol/scripts/estimate_lookup.py` | IronClaude-only by design |
| `skills/sc-issue-protocol/scripts/jev_trial.py` | IronClaude-only by design |
| `skills/sc-recommend/SKILL.md` | IronClaude-only by design |
| `skills/sc-release-pipeline-protocol/SKILL.md` | IronClaude-only by design |
| `skills/sc-release-protocol/SKILL.md` | IronClaude-only by design |
| `skills/sc-release-protocol/scripts/release.sh` | IronClaude-only by design |
| `skills/sc-release-testing-protocol/scripts/common.sh` | IronClaude-only by design |
| `skills/sc-release-testing-protocol/scripts/live-session.sh` | IronClaude-only by design |
| `skills/sc-release-testing-protocol/scripts/preflight.sh` | IronClaude-only by design |
| `skills/sc-release-testing-protocol/scripts/run-test.sh` | IronClaude-only by design |
