---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-localRehearsalPl-20261222-000238
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Rehearse the release pipeline entirely locally (issue 1476, Clay's ruling of 21 Dec)

Source: ./source.md
Goal: The release pipeline's stage scripts have run in order against a local bare origin and a stand-in `gh`: the version pick, prep and the prep pull request step, the wait for the prep merge (W1) with one stop and resume, promotion, the test issues and the scripted tests, and the wait for the promotion approval (W2) with one stop and resume. At each stop the resume table of the pipeline skill picks the right row and nothing was done twice. One record file and only the fixes the run needed sit in one pull request.

## Constraints

- Entirely local: no GitHub scratch repository, second login, Project, Actions or Coder build, and no change to `IronbellyOrg/rehearsal-release-pipeline-20261221` or Project 9. The only write to a real repository is the one pull request of the last task; nothing is merged.
- Reuse the stand-ins of `tests/skills/release_testing_fakes.py` (`ScratchRepo`, `FakeGh`, `FakePrepare`, the thin `git` wrapper). No new framework, no new test suite. The throwaway driver and its log live in `.dev/issues/1476/local-rehearsal/`, not in `src/` or `tests/`.
- Stage bodies that need a model or the network cannot run locally (the docs update and planning commands inside release prep, the review loop of `/sc:pr-submit`, the live tests, the Coder template build and the Coder pin pull request). The record names them and leaves them to the first real release, which a person starts later.
- Use `uv run`, never bare `python`. One line per step goes to `.dev/issues/1476/worker-status.md`. Plain English, no em or en dashes in changed text.

## Phase 1: Build the local world and run to the prep merge

## Task 1: Build the local world and the driver

The driver `.dev/issues/1476/local-rehearsal/run.py` imports `ScratchRepo`, `FakeGh` and `FakePrepare` from `tests/skills/release_testing_fakes.py`, builds a throwaway folder outside the repository [R3:M-01: its HOME has a skills folder that is a copy of the skills folder of this worktree, so the run uses this checkout, not the installed copy; R3:M-03: the same copy holds the branch-landed.sh of the closeout skill that `release.sh wait` reads] (a bare origin with the development, staging and release branches read from `.github/branch-roles.conf` roles, a release tag with a `(parent issue #N)` tag message, and a development branch that is ahead of the tag with a changelog entry), puts the stand-in `gh` and the thin `git` wrapper first on `PATH`, and has one subcommand per step so each step is a separate process (a stop is the end of one process and a resume is a new one). Every stand-in call goes to the log files of the stand-ins and the driver copies each step's output to `.dev/issues/1476/local-rehearsal/log.md`. Add to the fixture only the files a stage script reads (for example `CHANGELOG.md`, the version files and `scripts/release_prep.py`), and nothing else.

Acceptance criteria:
- `uv run python .dev/issues/1476/local-rehearsal/run.py setup` exits 0 and prints the refs of the bare origin: three branches and the release tag.
- The call log of the stand-in `gh` is empty after `setup`, and `git remote get-url origin` and `git remote get-url --push origin` in the working clone both print the fork URL as text (the driver fakes the fetch and the push URL so the origin check of `release.sh` passes, R3:M-02 and R1:H1; pushes still go to the local bare origin), and no GitHub host is reached.
- `tests/skills/release_testing_fakes.py` is unchanged (`git diff --stat` lists no change to it).

## Task 2: Run the version pick, prep and the prep pull request step to the W1 stop

Depends on: Task 1

Run, as separate driver steps, what the pipeline skill's `## Prep and its merge` says: the prep checkout command with a branch named `release-prep-<date>-<time>`, `scripts/release_prep.py propose` with no version from that checkout (the version it proposes is written to the log), the prep pull request step (the stand-in `gh` logs the one `gh pr create` write, standing in for what `/sc:pr-submit` would do, and answers `gh pr list` with that open request, titled `chore(release): prepare X.Y.Z`), and `release.sh state X.Y.Z` with its exit code. Then run `RELEASE_WAIT_SECONDS=1 release.sh wait X.Y.Z --pr <n>` under `timeout 5` while the request is open. It prints `CHECK origin pass` and no `CHECK wait` line then, and the end of that bounded run is W1. The stand-in answers `gh pr view <n>` with state OPEN and no approval, and the log note of the bounded run cites those reads (R2:G2).

Acceptance criteria:
- The log holds the version `propose` gave, its `PROPOSED` or `PREP_IN_PROGRESS` line, the `release.sh state` lines and exit code, and a note that the bounded `wait` run printed no `CHECK wait` line, so it was still waiting.
- The stand-in `gh` call log holds exactly one write (the `pr create`) and the other calls are reads; `git worktree list` in the working clone shows exactly one `release-prep-` checkout.
- Any refusal that stems from the fixture, not from a script, is noted in the log as a fixture adjustment and not as a finding.

## Task 3: Resume at W1 and run the prep merge

Depends on: Task 2

In a new process, rebuild progress the way the skill's `## Resume` section says: fetch origin, list the prep requests in all states with `gh pr list`, run `git worktree list --porcelain`, read `release.sh state X.Y.Z`. Compare the evidence with the ten rows of the table in `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` and write the row it picks and why. Then make the stand-in `gh` report the request approved and then merged (a rule whose `run` list lands the prep commit on the development branch of the bare origin, as the existing release tests do), read `release.sh wait X.Y.Z --pr <n>` until `ended=merged`, and remove the prep checkout the way the skill says (clean, no force).

Acceptance criteria:
- The recorded row is "Open prep: Prep merge wait only", and the evidence for each earlier row of the table is shown to be false.
- After the resume the stand-in `gh` call log holds no second write, `git worktree list` still shows one prep checkout, and there is one prep request.
- `release.sh wait` printed an approved line before the merged line and merged nothing itself; `git worktree remove` removed the clean checkout.

## Phase 2: Promotion, test issues, scripted tests and W2

## Task 4: Run promotion, the test issues and the scripted tests to the W2 stop

Depends on: Task 3

From the working clone of the merged development branch, run `sc-release-testing-protocol/scripts/preflight.sh`, `promote.sh check` and `promote.sh run` (it must print `NEXT open_pr` and then, once the stand-in has an open promotion request into the staging branch, `WAITING needs_approval pr=<n>`), `file-tests.sh open --tests fast` (the candidate parent issue) and `file-tests.sh rows` (the row issues), then `run-test.sh plan` and `run-test.sh run` for one group row and one cross-cutting row that the stand-ins can run, and `record.sh result` and `record.sh build` for them. Order the steps as the testing skill's own `SKILL.md` orders them. The stop at the `WAITING needs_approval` line is W2.

Acceptance criteria:
- `promote.sh run` printed `WAITING needs_approval` and exited 1 before any approval, and `promote.sh check` printed `CHECK_OK` or the named `REFUSE` token (a refusal is a log entry and a finding only if the fixture was correct).
- The stand-in `gh` bodies show one candidate parent issue titled with the prefix `[RELEASE TEST] candidate ` and its row issues, and one result comment per posted row.
- Each script's own output line and exit code are in the log; a script that cannot run locally without a model or the network is named in the log with the reason and skipped.

## Task 5: Resume at W2 and run the approval and merge

Depends on: Task 4

In a new process, rebuild progress as in Task 3, using the candidate lookup (the signed-in author's open `[RELEASE TEST] candidate ` issue with the candidate marker in its body) and `record.sh check --staging <staging> --repo <repo> --head <staging head>`. Write the row of the skill's table the evidence picks. Then have the stand-in `gh` report the promotion request `APPROVED` and run `promote.sh run` again so the script, not a person, merges it, and read `PROMOTED`. The run ends there, after the scripted tests.

Acceptance criteria:
- The recorded row is "Open parent without valid GO: Testing with its X", and the evidence for each earlier row of the table is shown to be false.
- After the resume there is one candidate parent issue, one promotion branch and one promotion request in the stand-in log and in the bare origin (no second `issue create`, no second `pr create`, no second `promote-` branch).
- `promote.sh run` printed `PROMOTED` only after the stand-in reported `APPROVED`, and the stand-in log holds one `gh pr merge` that the script made.

## Phase 3: Record, fixes and the pull request

## Task 6: Write the local run record

Depends on: Task 5

Write `.dev/issues/1476/local-rehearsal-record.md` from the driver log: setup, the commands run in order, each stop and resume with the table row chosen and the evidence that nothing was done twice, what could not run locally and why, and every defect or surprise with its evidence and whether a fix is in this pull request.

Acceptance criteria:
- The record holds the sections setup, steps in order, stops and resumes, not run locally, and findings, each filled from the driver log.
- Each finding names its evidence (a log line, a command and its output) and says whether its fix is in this pull request.
- The record states in one line that the live parts (the live tests, a published release, a closed parent issue, the Coder pin step, a stop and resume at W5 or W6) are left to the first real release.

## Task 7: Fix only the defects the record names

Depends on: Task 6

For each finding the record marks as fixed in this pull request, make the smallest change in the file the record names (the already applied one-path fix of the Coder Dockerfile in `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` is one of them), run the tests that cover that file, and let a fix add one test when the existing tests cannot show it. A finding the record only reports is not fixed here. The pull request file list is: the record, the driver folder `.dev/issues/1476/local-rehearsal/`, `.dev/tasks`, `.dev/issues/1476` and the file of every fix.

Acceptance criteria:
- Each fix named in the record is in the diff and its test passes (`uv run pytest tests/skills/test_release_protocol.py tests/skills/test_release_testing_protocol.py -q` passes with the Dockerfile path fix).
- `uv run ruff check` passes on every changed Python file, and no path outside the pull request file list changed.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-protocol/scripts/release.sh:4

## Task 8: Commit, push and open the one pull request

Depends on: Task 7

Stage exactly the pull request file list of Task 7, commit on `clayphi/issue-1476` with a conventional message and `Refs #1476` in the body (the first real release is still to run, so `Fixes` would close the issue early), push to `origin`, then run `/sc:pr-submit --monitor 3 --base integration --head clayphi/issue-1476`. The body states the lines added and removed (code and tests apart), what was reused (the fakes of `tests/skills/release_testing_fakes.py`), the Dockerfile path fix, and that the first real release is left to a person. Stop with a status line when the pull request is green and clean; the first real release is started by a person later.

Acceptance criteria:
- `gh pr view <n> --repo IronbellyOrg/IronClaude --json files -q '.files[].path'` lists only files of the pull request file list, the URL printed is under `https://github.com/IronbellyOrg/IronClaude/pull/`, and exactly one pull request exists for the branch.
- Every check is green and every review thread is answered, and `.dev/issues/1476/worker-status.md` ends with `PR <n> green-and-clean`.
