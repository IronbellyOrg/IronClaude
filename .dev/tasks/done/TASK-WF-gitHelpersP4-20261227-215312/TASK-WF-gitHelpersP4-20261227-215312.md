---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-gitHelpersP4-20261227-215312
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Fix the git helper findings (issue 1782, part 4 of 4)

Source: ./source.md
Goal: Each of the six audit statements of the source has a recorded outcome, and the real defects are fixed with tests.

## Constraints

- One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Do not weaken any guard or check: the allow-list of `vcs_rules.py`, the private-index rule, the 10 second limit of the other calls, the ledger patterns and every refusal stay as strict as they are.
- Each task records one line per statement it handles in `./artifacts/outcomes-part4.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.

## Phase 1: The git helpers

## Task 1: Keep the helpers inside their documented exit codes

C-0853: in `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`, `main` catches only `LookupFailed` and `OSError`; let it also turn `ForbiddenArgv` and any other `Exception` into exit 69, with the exception type named on standard error in the same `vcs <verb>: lookup failed:` line and nothing on standard output. A usage error stays exit 64 and `SystemExit` and `KeyboardInterrupt` are not caught. Move the `os.getcwd()` call of `main` inside the same `try`. Do not change `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`: `tests/skills/test_workflow_archive.py::test_archive_helper_is_unchanged_against_the_recorded_base_commit` holds that file unchanged, and no guard is edited. Its part of the statement (a ledger or plan that is not UTF-8 ends in a traceback; it still moves nothing) is a `known note`. The `models.py` part of the statement was fixed by pull request 1928. Read `src/superclaude/skills/sc-crash-recovery/scripts/parse_session_log.py` and record its part as `not a defect` or `known note` without changing it. C-0793: in `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, wherever the `q0-head` file is read to become the parent commit, accept its text only when it is 40 hexadecimal characters; any other text counts as no recorded commit. The comparison of `q0-head` with HEAD in `_check_boundary` stays as it is.

Acceptance criteria:
- A new test in `tests/vcs/test_contract.py` fails on the old code: a verb that raises an unexpected exception, and one that raises `ForbiddenArgv`, exit 69 with the type on standard error and empty standard output.
- A new test in `tests/vcs/test_resolution.py` fails on the old code for a `q0-head` holding a branch name, and the existing `q0-head` tests of `tests/vcs` pass.
- `archive_workspace.py` and every existing test are unchanged.
- `uv run pytest tests/vcs tests/skills/test_workflow_archive.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs.py:767
- `./artifacts/outcomes-part4.md` has a line for C-0853 and C-0793.

## Task 2: Fix the time limit, the private index and the moved submodule

Depends on: Task 1

In `src/superclaude/skills/sc-git-protocol/scripts/`. C-0791: in `GitRunner.run` of `vcs_plan.py`, give the calls that read the whole tree (`add` and `read-tree` and `write-tree` in a private index, `status`, `ls-tree` and `ls-files`) a 120 second limit and keep 10 seconds for every other call. The 120 seconds apply only when the caller passed no limit; a limit the caller passed applies to every call. A call that timed out says `timeout` in the `LookupFailed` text instead of only exit 124, at every place that builds that text for such a call (`_read` of `vcs.py`; `_read`, the private-index tree builder and `_snapshot` of `vcs_plan.py`). C-0792: `private_index` raises `LookupFailed` when the folder it made resolves inside the work tree, and removes that folder. C-0794: in `_status_fields` of `vcs_submodules.py`, a rename or copy record (`2`) of a submodule is skipped together with its original path; read its submodule field first (9 fields come before the path) and record it under the new path, then skip the original path; correct the comment that gives 9 fields for a `1` record (it has 8). C-0855: keep the pattern parity test; state once, in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` outside its fenced grammar, below line 127 (a test pins that line) and without the words `halt` or `Ruling` (another test lists every line that holds them), how the three ledger readers differ in strictness (`_parse_ledger` of `archive_workspace.py`, `read_ledger` of `unattended_report.py`, and the ledger reader of `vcs_plan.py`; read each before writing), and point to that paragraph with one comment line in `vcs_plan.py` and in `unattended_report.py`, named by its installed path `~/.claude/skills/sc-implement-protocol/refs/ledger.md`. The pointer in `archive_workspace.py` is a `known note`, for the reason of Task 1.

Acceptance criteria:
- New tests in `tests/vcs/` fail on the old code for: a temporary folder inside the work tree on the verify path after a commit call that exited 0 (the result is `outside-unverified` and nothing is left in the work tree), a moved submodule with changes inside, the 120 second limit of the snapshot call, and `timeout` in the failure text.
- `tests/vcs/test_helper_readonly.py` passes unchanged (10 seconds for `rev-parse`, and a caller's 3 seconds kept for `read-tree`).
- `tests/vcs/test_eligibility.py` and `tests/test_progress.py` pass, so the ledger patterns and the fenced grammar are unchanged.
- `uv run pytest tests/skills tests/release_prep tests/vcs tests/test_progress.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py:997
- `./artifacts/outcomes-part4.md` has a line for C-0791, C-0792, C-0794 and C-0855.
