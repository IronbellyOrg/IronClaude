---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-releaseTestP2-20261227-181755
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Fix the low release-testing findings (issue 1782, part 2 of 4)

Source: ./source.md
Goal: Each of the six audit statements of the source has a recorded outcome, and the real defects are fixed with tests.

## Constraints

- One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part2.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.

## Phase 1: Wording

## Task 1: Correct the role-value sentence and the row-expansion comments

C-0957: state one role-flag exception list, confirmed against each script (the scripts win), in three places: the `<skill base>` paragraph of `src/superclaude/skills/sc-release-testing-protocol/SKILL.md`, the `Resolve <R>` bullet of the same file, and that bullet in `src/superclaude/commands/release-testing.md`. The list: `preflight.sh`, `build-template.sh` and `live-session.sh` take no role flag; `run-test.sh` and `record.sh check` take only `--staging`. Update the quoted sentence in `tests/commands/test_release_testing_command.py`. C-0838: in `scripts/file-tests.sh` keep the one `Expansion` header paragraph that matches the code, delete the other and finish its cut-off sentence; in `scripts/common.sh` correct the `select_rows` comment that names a `GnnC` row.

Acceptance criteria:
- All three places state the same exception list, it matches the scripts, and `tests/commands/test_release_testing_command.py` and `tests/skills/test_release_testing_protocol.py` pass.
- No comment in the two scripts describes a `GnnC` row that the code does not make.
- Start state: none, launch path unchanged: src/superclaude/commands/release-testing.md:63
- `./artifacts/outcomes-part2.md` has a line for C-0957 and for C-0838.

## Phase 2: Script behaviour

## Task 2: Read the dispatch list fresh before starting a template build

C-0837: in `cmd_run` of `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh`, keep the first read of the dispatch list and `check_in_flight` on it, and after `scan_runs` read the list a second time and run `check_in_flight` on that read too, so that an unfinished run in either read refuses with no dispatch. Take the baseline ids from the second read. A failed read refuses as the first read does. In `tests/skills/test_release_testing_build_template.py`, every scripted sequence of dispatch list answers and every assertion on call order that reaches the new read gains that one read, and each test keeps what it proves.

Acceptance criteria:
- A new test in `tests/skills/test_release_testing_build_template.py` fails on the old code: a run that appears during the scan is seen as in flight and no build is dispatched.
- A second test keeps today's protection: a run unfinished at the first read and finished at the second still dispatches nothing.
- The existing tests of that file pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:336
- `./artifacts/outcomes-part2.md` has a line for C-0837.

## Task 3: Check the values and protect the saved environment in the live-session script

In `src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh`. C-0839: refuse with a usage error a `--workspace`, `--version`, `--folder` or `--terminal` value that starts with a dash or holds a control character; limit workspace and version to plain names (workspace may hold one `/`). C-0840: state the provenance file path and the remote port in the header, and when the installed commit cannot be read, say in the `commit_differs` line that the file at that path could not be read. C-0841: in the save step of `setup`, set `umask 077`; for both outputs (the env file and `settings.local.json`) create the temporary file with `mktemp` beside its target, move it into place with `mv -T`, and remove it when the save fails, so no existing file or symbolic link at a predictable temporary name is written through (a folder at the target then fails the save, so the fixture of `test_setup_refuses_when_the_save_cannot_write` changes to make `$S.rt-env` a folder), and say in the comment that values from the `--source` file are saved on purpose. The umask must not change the permissions of files the caller's block creates: set it only inside the save step, after the block has run. Keep `SKILL.md` text that describes these flags or files true.

Acceptance criteria:
- New tests in `tests/skills/test_release_testing_live_session.py` fail on the old code for: an option-shaped workspace, version, folder and terminal; a control character; a workspace or version that is not a plain name; the saved env file and `settings.local.json` being readable by group or others; and a symbolic link at the old temporary name of either output being written through. The workspace `clay/rt-staging-1478` is still accepted. The permission test runs the script under `umask 022`.
- A test fails when the header no longer names the provenance file and the remote port, or the `commit_differs` line of an unreadable commit does not name the file.
- The existing tests of that file pass.
- `uv run pytest tests/skills tests/release_prep -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:58
- `./artifacts/outcomes-part2.md` has a line for C-0839, C-0840 and C-0841.
