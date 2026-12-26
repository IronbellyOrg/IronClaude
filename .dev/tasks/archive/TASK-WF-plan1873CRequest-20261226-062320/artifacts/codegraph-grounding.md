# Codegraph grounding

## Run state

- index_state: error (the status answer said "Changes since index: unknown (measurement timed out or failed; do not assume the index is current)")
- token: graph:parse_failed
- checked_at: 2026-12-26T05:26Z (the one readiness check of this run, made before the first plan was written; this regenerated plan reads that record and makes no second check)
- worktree_root: the checkout of branch ironbelly/issue-1671 (HEAD c6977b1fd35b62ee72b5c94028dba50591541b1e)
- projectPath: the worktree root
- access: mcp tools listed, not used; every lookup below was made with Grep and Read (the floor)

## Resolved symbols

All paths are relative to the repository root. E = `.dev/eval-workspaces/exp-find-then-disprove`.

- `E/ftd/casecheck.py:15` imports `_KEY_OPEN, _PATTERNS` from `superclaude.cli.review.handoff.safety`.
- `E/ftd/casecheck.py:20` `MAX_LINES, MAX_BYTES = 130, 24 * 1024`; `:66-74` `size_rule(task, diff, line)` (bytes in, the record line as text; codes `over-lines`, `over-bytes`); `:78-89` `diff_rule(text)` (codes `cut-short-hunk`, `diff-path`, `no-hunk`, `empty-diff`).
- `E/ftd/casecheck.py:143-145` `line_forms`; `:148-149` `is_secret`; `:152-155` `secret_lines`; `:158-159` `secret_rule`; `:265-271` `list_secret_rule`; `:100-111` `has_criterion`; `:286-302` `task_rule` (reads tuples of line number, record, stored line and name; codes `same-task`, `second-package-no-note`, `package-over-limit`; a second scored record of a package needs a text `note`, in list order); `:305-318` `folder_rule` (an entry of the cases folder other than `case-list.jsonl`, `pilot`, `scored` is `extra-file`).
- `E/ftd/formats.py:22-38` value checks `_any`, `_bool`, `_int`, `_text`; `:52-66` `_nullable`, `_one_of`; `:84-122` `_Obj`, `_ListOf`; `:129-130` `_record`; `:160-179` `_CASE`; `:182-185` `_HEADER`; `:306-312` the table `FORMATS`; `:315-327` `_known` and `validate`; `:338-358` `read_records_raw` (turns only `ValueError` into `FormatError`); `:361-363` `read_records`; `:366-376` `write_records` (the same records always give the same bytes).
- `E/ftd/difflines.py:28-38` `_new_path` (a new-side path that does not start with `b/` raises `DiffError` with code `path`); `:40` `read_diff(text)` (dictionary of new-side paths, deleted count).
- `E/check_cases.py:14-32` `main(arguments)`: hand-parsed arguments, one usage line and exit 2; `:23` catches `formats.FormatError`, `UnicodeDecodeError`, `OSError` and `RecursionError` and exits 2 with one line.
- `E/tests/conftest.py:6` puts the folder on the import path; `E/tests/sample.py` builds made-up case sets; `E/tests/test_check_cases_command.py:13-14` starts the command with `sys.executable`.
- `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py:52-55` the `assignment` pattern; `:63-66` `_NAMED`; `:135-164` `_added_assignment`; `:167-172` `kinds_found`. The file is a script in a folder with a hyphen and no `__init__.py`.
- `src/superclaude/cli/audit/credential_scanner.py:20-46` the shared patterns `aws_secret_key`, `generic_api_key`, `generic_token`, `generic_password`; `src/superclaude/cli/review/handoff/safety.py:42-71` the extra patterns and `_PATTERNS`, `_KEY_OPEN`.
- `src/superclaude/cli/evidence/summarize.py:234-282` the pytest summary keeps the head, the failing lines, the traceback lines and the outcome lines, and a tail of up to 40 lines when the output has no result line.
- Ledger line forms: the installed reference of the implement protocol (`refs/ledger.md`): start line `T<id>: start sha=<40-hex|nogit>`; verdict line `T<id>: <complete|blocked> verdict=... files=<comma-separated paths>` (the `files=` token is last and its paths may hold spaces); `T<id>: Ruling: ...`; `T<id>: retry ...`; `T<id>: halt ...`. Read on a real ledger: `.dev/tasks/done/TASK-WF-designSpec-20261222-080833/progress.md`.
- Plan form of schema `workflow-plan/1.2`, read on `.dev/tasks/done/TASK-WF-designSpec-20261222-080833/TASK-WF-designSpec-20261222-080833.md`, `.dev/tasks/done/TASK-WF-designSpec-20261211-194345/TASK-WF-designSpec-20261211-194345.md` and `.dev/tasks/done/TASK-WF-plan1873BRequest-20261226-004357/TASK-WF-plan1873BRequest-20261226-004357.md`: one `## Constraints` section of `- ` bullets, `## Task N: <title>` sections, each with one line `Acceptance criteria:` followed by `- ` bullets.
- `pyproject.toml:103` `testpaths = ["tests"]`: the default test run does not collect the folder.

## Dependents

- `casecheck.is_secret`: used by `secret_lines` (`E/ftd/casecheck.py:155`) and `list_secret_rule` (`:270`); no other caller in the repository (Grep of `is_secret` under E).
- `casecheck.secret_lines`: used by `secret_rule` (`:159`) and by `E/tests/test_casecheck_case.py:233`, which scans every file under `ftd/` and `tests/` and expects no match. A new pattern must not match those files, the new ones included.
- `casecheck.diff_rule`, `casecheck.size_rule` and `casecheck.task_rule` are called by the new code and tests and are not changed.
- `formats.FORMATS`: `E/ftd/formats.py:316` and `:323`; `E/tests/test_formats_labels_checks.py:67-69` asserts that the table holds exactly five names. Adding a format changes that test.
- `E/README.md:10` says "the five record formats" and `:18` says the candidate list, the draw and the trimming rule "come in a later change request"; both lines change.
- `E/tests/test_casecheck_case.py:135-138` pins that `ftd/casecheck.py` imports no `subprocess`.

## Pre-check

Checked with Read, Grep and a script that tests file existence and line numbers (no new readiness check):

- 9 existing files the plan names by their full path were found: `E/ftd/casecheck.py`, `E/ftd/formats.py`, `E/README.md`, three test files it changes, two finished plans under `.dev/tasks/done/` and `comment_scan.py`. The files it names by a short path (`ftd/difflines.py`, `check_cases.py`, `tests/test_check_cases_command.py`, `tests/test_formats_case_list.py`, `pyproject.toml`, `.pre-commit-config.yaml`) exist too.
- 10 paths the plan creates do not exist yet: `E/ftd/candidates.py`, `E/ftd/draw.py`, `E/ftd/trim.py`, `E/prepare_cases.py`, `E/TRIMMING.md` and five test files; the folder `E/draw/` does not exist yet either.
- Every line number the plan cites exists in its file. Read for this plan: `E/ftd/casecheck.py:20`, `:66-74`, `:78-89`, `:100-111`, `:148-149`, `:152-155`, `:265-271`, `:286-302`; `E/check_cases.py:23`; `E/ftd/difflines.py:35-36`.
- The tasks named for the trial runs exist: `## Task 1:` and `## Task 7:` in the plan of `TASK-WF-designSpec-20261211-194345`, `## Task 4:` in the plan of `TASK-WF-designSpec-20261212-234656`.
- Dependents of the touched symbols that no task names: none found. `is_secret` has two callers, both in `E/ftd/casecheck.py`, and Task 3 names both.
- Result: 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
