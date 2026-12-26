# Codegraph grounding

## Run state

- index_state: error (the status answer said "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)")
- token: graph:parse_failed
- checked_at: 2026-12-26T05:26Z
- worktree_root: the checkout of branch ironbelly/issue-1671 (HEAD c6977b1fd35b62ee72b5c94028dba50591541b1e)
- projectPath: the worktree root
- access: mcp tools listed, not used; every lookup below was made with Grep and Read (the floor)

## Resolved symbols

All paths are relative to the repository root. E = `.dev/eval-workspaces/exp-find-then-disprove`.

- `E/ftd/casecheck.py:15` imports `_KEY_OPEN, _PATTERNS` from `superclaude.cli.review.handoff.safety`.
- `E/ftd/casecheck.py:143-145` `line_forms`; `:148-149` `is_secret`; `:152-155` `secret_lines`; `:158-159` `secret_rule`; `:265-271` `list_secret_rule`; `:100-111` `has_criterion`; `:286-302` `task_rule` (codes `same-task`, `second-package-no-note`, `package-over-limit`); `:305-318` `folder_rule` (an entry of the cases folder other than `case-list.jsonl`, `pilot`, `scored` is `extra-file`).
- `E/ftd/formats.py:22-38` value checks `_any`, `_bool`, `_int`, `_text`; `:52-66` `_nullable`, `_one_of`; `:84-122` `_Obj`, `_ListOf`; `:129-130` `_record`; `:160-179` `_CASE`; `:182-185` `_HEADER`; `:306-312` the table `FORMATS`; `:315-327` `_known` and `validate`; `:338-358` `read_records_raw`; `:361-363` `read_records`; `:366-376` `write_records` (the same records always give the same bytes).
- `E/ftd/difflines.py` `read_diff(text)` (dictionary of new-side paths, deleted count), `DiffError`.
- `E/check_cases.py:14-32` `main(arguments)`: hand-parsed arguments, one usage line and exit 2, exit 2 for a list that cannot be read.
- `E/tests/conftest.py:6` puts the folder on the import path; `E/tests/sample.py` builds made-up case sets; `E/tests/test_check_cases_command.py:13-14` starts the command with `sys.executable`.
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:52-55` the `assignment` pattern; `:63-66` `_NAMED`; `:135-164` `_added_assignment`; `:167-172` `kinds_found`. The file is a script in a folder with a hyphen and no `__init__.py`.
- `src/superclaude/cli/audit/credential_scanner.py:20-46` the shared patterns `aws_secret_key`, `generic_api_key`, `generic_token`, `generic_password`; `src/superclaude/cli/review/handoff/safety.py:42-71` the extra patterns and `_PATTERNS`, `_KEY_OPEN`.
- Ledger line forms: the installed reference of the implement protocol (`refs/ledger.md`): start line `T<id>: start sha=<40-hex|nogit>`; verdict line `T<id>: <complete|blocked> verdict=... files=<comma-separated paths>` (the `files=` token is last and its paths may hold spaces); `T<id>: Ruling: ...`; `T<id>: retry ...`; `T<id>: halt ...`. Read on a real ledger: `.dev/tasks/done/TASK-WF-designSpec-20261222-080833/progress.md`.
- Plan form of schema `workflow-plan/1.2`, read on `.dev/tasks/done/TASK-WF-designSpec-20261222-080833/TASK-WF-designSpec-20261222-080833.md`, `.dev/tasks/done/TASK-WF-designSpec-20261211-194345/TASK-WF-designSpec-20261211-194345.md` and `.dev/tasks/done/TASK-WF-plan1873BRequest-20261226-004357/TASK-WF-plan1873BRequest-20261226-004357.md`: one `## Constraints` section of `- ` bullets, `## Task N: <title>` sections, each with one line `Acceptance criteria:` followed by `- ` bullets.
- `pyproject.toml:103` `testpaths = ["tests"]`: the default test run does not collect the folder.

## Dependents

- `casecheck.is_secret`: used by `secret_lines` (`E/ftd/casecheck.py:155`) and `list_secret_rule` (`:270`); no other caller in the repository (Grep of `is_secret` under E).
- `casecheck.secret_lines`: used by `secret_rule` (`:159`) and by `E/tests/test_casecheck_case.py:233`, which scans every file under `ftd/` and `tests/` and expects no match. A new pattern must not match those files, the new ones included.
- `formats.FORMATS`: `E/ftd/formats.py:316` and `:323`; `E/tests/test_formats_labels_checks.py:67-69` asserts that the table holds exactly five names. Adding a format changes that test.
- `E/README.md:10` says "the five record formats" and `:18` says the candidate list, the draw and the trimming rule "come in a later change request"; both lines change.
- `E/tests/test_casecheck_case.py:135-138` pins that `ftd/casecheck.py` imports no `subprocess`.

## Pre-check

Checked with Read, Grep and a file-existence test (no new readiness check):

- 14 existing files the plan names were found: the three modules under `E/ftd/`, `E/check_cases.py`, `E/README.md`, the four test files it changes or cites, the three finished plans it names under `.dev/tasks/done/`, `.pre-commit-config.yaml` and `comment_scan.py`.
- 11 paths the plan creates do not exist yet: `E/ftd/candidates.py`, `E/ftd/draw.py`, `E/ftd/trim.py`, `E/prepare_cases.py`, `E/TRIMMING.md`, `E/draw/`, and five test files.
- The tasks named for the trial runs exist: `## Task 1:` and `## Task 7:` in the plan of `TASK-WF-designSpec-20261211-194345`, `## Task 4:` in the plan of `TASK-WF-designSpec-20261212-234656`.
- Cited lines read: `E/ftd/casecheck.py:100-111`, `:148-149`, `:152-155`, `:265-271`, `:315-317`; `E/ftd/formats.py:306-312`; `E/tests/test_formats_labels_checks.py:67-69`; `E/tests/test_casecheck_case.py:230-233`; `E/README.md:18`; `pyproject.toml:103`; `E/tests/test_formats_case_list.py:203` (the two `open(` calls).
- Dependents of the touched symbols that no task names: none found. `is_secret` has two callers, both in `E/ftd/casecheck.py`, and Task 3 names both.
- Result: 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
