---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-rehearsalRunPlan-20261221-212836
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Rehearse the release pipeline on a full-copy scratch repository (issue 1476, revision 1)

Source: ./source.md
Goal: `/sc:release-pipeline` has run from the version pick through prep, the prep pull request, the promotion, the test issues and the scripted tests on a public scratch repository that holds a full copy of IronClaude with its release tags. It stopped and resumed once at W1 and once at W2 with nothing done twice, only merges, approvals and one setup click were person steps, nothing was written to IronbellyOrg/IronClaude or IronbellyOrg/Coder except the one pull request, and one record file plus any fix the run needed sit in that pull request.

## Constraints

- A run, not a build. No new script and no new test; a fix the rehearsal needs may add one. Every task is safe to run again: when its state already holds, it confirms it and changes nothing.
- Never merge, approve or push on `IronbellyOrg/IronClaude`, and never write to `IronbellyOrg/Coder`. The real repositories are only read, except the one pull request of the last task.
- The first real release is out of scope. It waits for the coordinator's word after the pull request is green.
- Person steps allowed: the approver's approvals and merges, and one click that turns on the Project's Auto-add workflow. Any other person step is a finding of the record.
- The approver `ironbelly` is a second login. Whether this machine may hold it, and whether the session may be started by this worker, are open decisions of the coordinator: the task that needs them prints `DECISION NEEDED:` and waits.
- One line per step goes to `.dev/issues/1476/worker-status.md`. Plain English, no em or en dashes in changed text.

## Phase 1: Check the starting point and finish the scratch repository

## Task 1: Read the issue and confirm the starting point

Read `gh issue view 1476 --repo IronbellyOrg/IronClaude --comments` in full (the Correction comments win over the body), and note in `.dev/issues/1476/worker-status.md` that this is a run, not a build. Confirm the newest version in `CHANGELOG.md` is tagged and merged back, as the correction of spec review 4 requires. Covers findings M-17.

Acceptance criteria:
- `.dev/issues/1476/worker-status.md` holds a line that names the Correction comments of 19 Dec read, and the words "a run, not a build".
- The newest `## [x.y.z]` heading of `CHANGELOG.md` equals the newest `v` tag, and `git merge-base --is-ancestor <tag> origin/integration` and the same for `origin/master` both succeed (v6.5.0 on 21 Dec).

## Task 2: Confirm the public scratch repository, its full copy and a complete name swap

Depends on: Task 1

The scratch repository is `IronbellyOrg/rehearsal-release-pipeline-20261221` and it is public, because the organization is on the free plan and a ruleset needs a public repository (finding M-02; IronClaude is itself public, so nothing new is exposed; a person may overrule the decision). It holds `integration`, `staging` and `master` as on `origin` and every release tag. One commit on top of `integration` replaces the repository name case-insensitively (`IronbellyOrg/IronClaude` and `ironbellyorg/ironclaude`) in `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md`, `src/superclaude/skills/sc-release-protocol/SKILL.md`, `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (lines 37, 38 and 735) and `CLAUDE.md`, and replaces the scratch `Tests` workflow with a stub of one job that prints a line, so the swap breaks no pinned test and no test file is edited (finding N-01). The pin step of the same pipeline skill reads `ARG IRONCLAUDE_GIT_SHA=` from `templates/VSCode-AIDev02/Dockerfile.coder`, but the Coder file is `templates/VSCode-AIDev02/image/Dockerfile.coder`; that one path is corrected in the issue-1476 worktree and in the scratch clone when it still reads the old one, and Task 4 copies from the scratch clone, so the session uses the fix (finding N-03). The scratch clone's `origin` names only the scratch repository. Create what is missing; change nothing that already holds.

Acceptance criteria:
- `gh repo view IronbellyOrg/rehearsal-release-pipeline-20261221 --json visibility -q .visibility` prints `PUBLIC`.
- `git ls-remote --heads` on the scratch repository lists `integration`, `staging` and `master`, and `git ls-remote --tags` lists the same tags as `origin`, including `v6.5.0`.
- A case-insensitive Grep for `ironbellyorg/ironclaude` over the release stage files (`src/superclaude/skills/sc-release-*`, `src/superclaude/commands/release*.md`, `scripts/release_prep.py`) and `CLAUDE.md` in the scratch clone finds no match.
- `git remote -v` in the scratch clone names only the scratch repository.
- A Grep for `VSCode-AIDev02/Dockerfile.coder` over `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` finds no match in the worktree and in the scratch clone, and a Grep for `VSCode-AIDev02/image/Dockerfile.coder` finds a match in both (finding N-03).
- The latest run of the stub `Tests` workflow on the scratch `integration` branch has conclusion `success` (finding N-01).

## Task 3: Confirm the staging rule, the approver, the Project and the parent issue

Depends on: Task 2

Apply `.github/rulesets/protect-staging.json` to the scratch repository if it is not applied. Leave `.github/CODEOWNERS` as copied: it already names `@ironbelly` for two paths, and `ironbelly` is the approver (finding M-04). Project 9 (a copy of the organization template Project) is linked and its `Status` and `Iteration` fields work: the Iteration field holds an iteration that contains today, and a person turns on the Project's "Auto-add to project" workflow for the scratch repository once, because the API cannot (finding M-07). The scratch repository holds one closed parent issue, and the message of the `v6.5.0` tag on the scratch remote ends with `(parent issue #<that issue>)` so the pipeline's read of the latest tag's parent finds it; the tag still points at the same commit (finding M-08). The scratch repository also holds a GitHub release `v6.5.0`, made with `gh release create v6.5.0 --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --verify-tag` only when `gh release view` finds none, because pushing tags makes no release and the pipeline's entry check needs the published release (finding N-04). When the person step is missing, print `DECISION NEEDED:` with the recommendation and wait.

Acceptance criteria:
- `gh api repos/IronbellyOrg/rehearsal-release-pipeline-20261221/rules/branches/staging --jq '.[].type'` prints `deletion`, `non_fast_forward` and `pull_request`.
- The blob hash of `.github/CODEOWNERS` on the scratch `integration` branch (`git rev-parse integration:.github/CODEOWNERS`) equals the blob hash of the same file on the real repository's `integration` branch (`gh api "repos/IronbellyOrg/IronClaude/contents/.github/CODEOWNERS?ref=integration" -q .sha`), and `gh api repos/IronbellyOrg/rehearsal-release-pipeline-20261221/collaborators/ironbelly/permission -q .permission` prints `admin`.
- A GraphQL read of the workflows of Project 9 lists an enabled auto-add workflow for the scratch repository, and `gh project field-list 9 --owner IronbellyOrg --format json` shows an `Iteration` field with an iteration whose range contains today.
- `gh issue view <parent> --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --json state` prints `CLOSED`, and, after `git fetch --force origin tag v6.5.0` (the pipeline reads the remote tag, finding N-06), `git tag -l --format='%(contents)' v6.5.0` ends with that issue number, with `git ls-remote origin 'refs/tags/v6.5.0^{}'` printing `cac7829277219766864fd123634a88aef2ce982c`.
- `gh release view v6.5.0 --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --json tagName -q .tagName` prints `v6.5.0` (finding N-04).

## Phase 2: Make the session safe to run

## Task 4: Prepare a session that cannot reach the real repositories

Depends on: Task 3

The skills name `~/.claude/...` under `HOME`, so the session runs with its own `HOME` whose `.claude` folder holds `skills` and `agents` folders and a `commands` folder with an `sc` folder inside it, all copied from `src/superclaude` in the scratch clone after Task 2 (the source `commands` files are flat and go into the `sc` folder, which gives them their /sc: names; finding F1), because `release.sh` and `file-tests.sh` look only in the `skills` folder of `~/.claude` and then in the clone (findings M-10 and N-05). The person's git identity and `gh` sign-in are set in that `HOME` too (finding N-05). In that copy the `CODER_REPO` default of the testing skill (`sc-release-testing-protocol/SKILL.md:60`) names the scratch repository, so the template build fails safe and writes nothing to Coder (finding M-01; the pipeline passes no Coder option). The session's `gh` login is the person's, the approver's `GH_CONFIG_DIR` is never set in it, the venv with `superclaude` 6.5.0 is first on its `PATH` (the installed one is 6.4.1, finding M-19), and the scratch clone is registered with Orca (`orca repo add --path <clone> --kind git --json`). The pipeline refuses workers and anyone but a person: print `DECISION NEEDED:` with the recommendation unless the coordinator has already relayed Clay's words that this worker may start the session.

Acceptance criteria:
- In the session's `HOME`, running `release.sh` from the session's skill copy with `state 6.5.0` prints `CHECK origin pass`, and the `CODER_REPO` default row of `sc-release-testing-protocol/SKILL.md` in the session's skill copy does not name `IronbellyOrg/Coder`; the pin steps of the pipeline skill keep naming it and are left alone (finding N-02).
- In the session's `HOME`, `sc-release-testing-protocol/scripts/record.sh` exists in the `skills` folder of the `.claude` folder, `gh api user -q .login` prints the person's login (not `ironbelly`) and `git config user.name` prints a name (finding N-05).
- In the session's `HOME`, `release-pipeline.md` exists in the `sc` folder under the `commands` folder of the `.claude` folder, so `/sc:release-pipeline` is found (finding F1).
- `env | grep -c GH_CONFIG_DIR` in the session prints `0`, and `which superclaude` resolves to the venv and `superclaude --version` prints `6.5.0`.
- `orca repo list --json` lists the scratch clone.
- `.dev/issues/1476/worker-status.md` holds the coordinator's relayed answer on who starts the session, or the `DECISION NEEDED:` line and a wait.

## Phase 3: Run the pipeline

## Task 5: Run to the prep merge, then stop and resume once at W1

Depends on: Task 4

Start the session in the scratch clone and type `/sc:release-pipeline --tests fast`. Fast keeps the scripted tests short and skips the pipeline's own mode pick, so the record names the version the pipeline proposed, the mode its rule would pick and the reason fast was forced (finding M-13). Let it make the prep checkout, run prep and open the prep pull request through `/sc:pr-submit --monitor 3`; the green `Tests` check of Task 2 keeps that fix loop idle (finding M-16). While the prep pull request is open, interrupt the session once at W1 (the wait for the prep merge), start it again with the same command, and check from the transcript and from git and GitHub that the resume table chose "Open prep: Prep merge wait only" and that nothing was done twice. The approver `ironbelly` merges the prep pull request, signed in outside the session.

Acceptance criteria:
- While the prep pull request is open, `git worktree list` in the scratch clone shows exactly one `release-prep-` checkout; after the merge the pipeline has removed it or names it as dirty (finding M-05).
- `gh pr list --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --state all --search "chore(release): prepare"` shows exactly one prep pull request, and it reaches `MERGED` through the approver's login, not through the session.
- The resumed session's stage line names the prep merge wait.
- The times of the start, the stop, the resume and the merge are written to `.dev/issues/1476/rehearsal-record.md` (US Central).

## Task 6: Run promotion and the scripted tests, then stop and resume once at W2

Depends on: Task 5

Let the pipeline start `/sc:release-testing`: the test issues, the promotion pull request into `staging` and the scripted tests. The candidate issue is found by its title prefix `[RELEASE TEST] candidate `, not by a word search that also matches every row issue (finding M-15). `promote.sh` prints `WAITING needs_approval` before the approval; `ironbelly` approves outside the session, and the script, not the approver, merges the pull request once the review reads `APPROVED` (finding M-12). At W2 (waiting for the approval) interrupt the session once, start it again with the same command, and check that the resume table chose "Open parent without valid GO: Testing with its X". The testing stage has no stop after the scripted tests and enters its fix loop (finding M-11): stop the session after the last scripted row result and before any fix pull request, or, when a fix loop starts, stop it and record that start as a finding.

Acceptance criteria:
- `gh issue list --repo IronbellyOrg/rehearsal-release-pipeline-20261221 --state open --json number,title -q '[.[]|select(.title|startswith("[RELEASE TEST] candidate "))]|length'` prints `1`, and `gh pr list --state all --base staging` shows one promotion pull request.
- `promote.sh` printed `WAITING needs_approval` before the approval, and the pull request merged only after the approver's review read `APPROVED`.
- `gh run list --repo IronbellyOrg/Coder --workflow coder-staging-template.yml --created ">=<start of Task 5>"` lists no run for the scratch commit (finding M-01).
- No second candidate issue, promotion branch or promotion pull request exists after the resume, and the session approved no pull request and merged one only through `promote.sh` (finding N-07).
- The stop, the resume and the end of the scripted tests are timed in `.dev/issues/1476/rehearsal-record.md`.

## Task 7: Write the rehearsal record

Depends on: Task 6

Write one record, `.dev/issues/1476/rehearsal-record.md`, in the issue-1476 worktree (not in the scratch clone, finding M-19): setup (the scratch repository, the public decision, the approver, the choices), the time of each stop, resume and merge, what the resume table chose each time and the evidence that nothing was done twice, the person steps counted, every defect or surprise with its evidence, and where the run ended and why. Include the check that the `promote.sh check` guards `release_not_contained` and `staging_differs` passed (finding M-19).

Acceptance criteria:
- The record holds the four sections setup, stops and resumes, person steps and findings, each filled from the run's output.
- Each finding names its evidence (a command output, a pull request or an issue link) and states whether a fix is in this pull request.

## Phase 4: Runbook, fixes and the pull request

## Task 8: Update the rehearsal runbook to the full-copy method

Depends on: Task 7

Edit `docs/testing/release/rehearsal.md` so it says what was run: a full copy of IronClaude with its release tags (taken only when the newest `CHANGELOG.md` version is tagged and merged back), a public scratch repository and why, the case-insensitive name swap and the stub `Tests` workflow (finding N-01), the Coder default and the session's own `HOME`, the approver `ironbelly`, the one setup click, and that the rehearsal ends after the scripted tests with one stop and resume at W1 and one at W2. Delete the stub-seed block 3, the stub-only commit of block 5 and the paragraph that says the seed proves only C1 and R1. In `tests/skills/test_release_testing_step_files.py` delete only the checks that pin that removed seed text (the `SEED=` damage case, `seed_paragraph` and the test of the seed paragraph); the rules of `rehearsal_problems` that pin no seed text stay (finding M-09). `docs/testing/release/README.md` links the runbook and keeps working. The pull request file list, used by Tasks 8, 9 and 10, is: the runbook, its test file, `.dev/tasks`, `.dev/issues/1476` and the file of every fix (the Dockerfile path fix of Task 2 and each fix of Task 9) (finding N-08).

Acceptance criteria:
- `grep -c "full copy" docs/testing/release/rehearsal.md` prints a number of 1 or more, `grep -c "ends after the scripted tests" docs/testing/release/rehearsal.md` prints 1 or more, and `grep -n "stub" docs/testing/release/rehearsal.md` finds no description of the seed as a stub.
- `uv run pytest tests/skills/test_release_testing_step_files.py -q` passes, and `uv run ruff check` passes on the changed files.
- `git diff --stat` shows this task's changes in `docs/testing/release/rehearsal.md` and `tests/skills/test_release_testing_step_files.py`, and no path outside the pull request file list (finding N-08).

## Task 9: Fix only the defects the record names

Depends on: Task 8

For each defect that `.dev/issues/1476/rehearsal-record.md` marks as fixed in this pull request, make the smallest change that removes it, in the file the record names, and run its test (finding M-14; source step 7). A defect the record only reports is not fixed here.

Acceptance criteria:
- Each fix named in the record is in the diff and its test passes; no path outside the pull request file list of Task 8 changes (finding N-08).

## Task 10: Commit, push and open the one pull request

Depends on: Task 9

Stage exactly the pull request file list of Task 8 (findings M-06 and N-08), commit on `clayphi/issue-1476` with a conventional message and `Refs #1476` in the body, because the first real release is still to run and `Fixes` would close the issue early (finding M-18). Push to `origin`, then run `/sc:pr-submit --monitor 3 --base integration --head clayphi/issue-1476`. The pull request body states the lines added and removed, code and tests apart, what was reused, names the scratch repository and names the Dockerfile path fix of Task 2 (finding N-03). Stop with a status line when the pull request is green and clean; the first real release waits for the coordinator.

Acceptance criteria:
- `gh pr view <n> --repo IronbellyOrg/IronClaude --json files -q '.files[].path'` lists each file of the pull request file list that changed (the runbook, its test file, the record, each fix file) and no path outside it (finding N-08), and the URL printed is under `https://github.com/IronbellyOrg/IronClaude/pull/`, with exactly one pull request for the branch.
- Every check is green and every review thread is answered, and `.dev/issues/1476/worker-status.md` ends with `PR <n> green-and-clean`.
