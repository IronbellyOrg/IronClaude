# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-25T23:12:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- access: mcp (`codegraph_status`: 6637 files, 0 added, 0 modified, 0 removed since the index)
- graph tokens: none

## Resolved symbols

Every row was read in the file after the lookup.

| Symbol or file | Where | Note |
|---|---|---|
| `_text` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:36-38` | uses `not value`, so a text of spaces only passes today |
| `_Obj` (`forbidden`, `exact`) | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:84-108` | `forbidden` already refuses named keys |
| `_HEADER`, `_CASE` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:160-181` | header is defined before the case; its unknown keys are kept today |
| `_ARM`, `_STATUS_FIELDS`, `_row_rule`, `_ROW` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:229-281` | `_row_rule` is the second rule that also refuses a wrong `arm` or `state` in today's tests |
| `read_records_raw` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:326-346` | splits at the newline character only; `json.loads(line)` with no duplicate-key check |
| `read_records`, `write_records`, `validate`, `FormatError` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:11, 316-364` | unchanged by this plan |
| open-count test | `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py:163` | asserts `source.count("open(") == 2` |
| `tests/conftest.py` | `.dev/eval-workspaces/exp-find-then-disprove/tests/conftest.py:1-6` | puts the folder on the import path |
| shared test helpers | `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py:5` | imports `DROP, edit, refused_by_writer_and_reader` from `test_formats_case_list` (tests folder is on the path) |
| `_PATTERNS` | `src/superclaude/cli/review/handoff/safety.py:67-69` | the list of `credential_scanner._SECRET_PATTERNS` (`src/superclaude/cli/audit/credential_scanner.py:18-49`) without its private-key entry, plus `EXTRA_PATTERNS` (`safety.py:41-63`); entries are `(name, pattern, shared)` |
| `_KEY_OPEN` | `src/superclaude/cli/review/handoff/safety.py:71` | the private-key opening line |
| `_SECRET_RES` | `src/superclaude/cli/review/decide/eval/cases.py:104-112` | the other candidate; not chosen (narrower, and its module belongs to another study) |
| default test run | `pyproject.toml:103` | `testpaths = ["tests"]`: the folder's tests run by path only |

Import check, run once: `from superclaude.cli.review.handoff.safety import EXTRA_PATTERNS` loads in 0.47 s in the project environment (6 extra patterns, 10 shared).

## Dependents

- `read_records_raw`: called by `read_records` (`formats.py:349`) and by `test_unknown_fields_are_kept_in_record_and_raw_line` (`tests/test_formats_case_list.py:129-141`). Call sites read. No other caller in the repository (codegraph_callers: 2 found).
- `_text`: used as a field check by `_DEFECT` (`formats.py:151`), `_PLACE_OF_FINDING` (`:186`), `_CALL` (`:246`), `_LABEL_FIELDS` (`:292`) and `_check_rule` (`:288`). A stricter `_text` reaches `wrong_result`, a finding's `file`, `requested_model`, `served_model`, `reply_id`, a label's `study`, `root_hash`, `case`, `finding`, and a check record's `first_differing_file`.
- `_HEADER`: used only by `validate` (`formats.py:319`).
- Nothing outside `.dev/eval-workspaces/exp-find-then-disprove/` imports `ftd` (Grep for `read_records`, `ftd` users outside the folder: none).

## Pre-check

Run after the Wave 3 gate passed (6 phases, 6 tasks, 203 lines); read-only, no new readiness check.

- Task 1: `ftd/formats.py`, `tests/test_formats_case_list.py`, `tests/test_formats_rows.py`, `tests/test_formats_labels_checks.py` exist; `_text`, `read_records_raw`, `_HEADER`, `_Obj.forbidden`, `_ROW`, `_STATUS_FIELDS` resolve at the cited lines. Dependents of the three changes are all inside `formats.py` and its three test files, and the task names them.
- Task 2: `ftd/difflines.py` and `tests/test_difflines.py` do not exist yet (new files). No dependent.
- Task 3: `tests/sample.py`, `ftd/casecheck.py`, `tests/test_casecheck_case.py` do not exist yet. `formats.read_records_raw` and `formats.write_records` resolve; `_PATTERNS` and `_KEY_OPEN` resolve at `src/superclaude/cli/review/handoff/safety.py:67-71` and are imported only, not changed.
- Task 4: extends `ftd/casecheck.py` of Task 3; `tests/test_casecheck_list.py` does not exist yet.
- Task 5: `check_cases.py` and `tests/test_check_cases_command.py` do not exist yet; the folder has no `cases/` directory.
- Task 6: `README.md` exists (12 lines) and holds the text "sub-issue 1873", which the task removes.
- Dependents of touched symbols that no task names: none.

Count: 6 tasks checked, 0 missing files among existing ones, 0 unresolved symbols, 0 unnamed dependents.
