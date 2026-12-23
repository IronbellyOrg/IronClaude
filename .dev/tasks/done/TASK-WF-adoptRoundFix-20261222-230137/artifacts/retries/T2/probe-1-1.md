9de26463204fdbe6ace6cc107912b362dadf6cc7
## family lstat-oserror (from review r1-1, finding F1.1)

- defect form: an `OSError` other than `FileNotFoundError` raised by the `os.lstat` inside `_read_row` (a `PermissionError`, a `NotADirectoryError`) escapes `_rounds` and `adopt_show` as a raw exception; only the scan is mapped to `row-invalid`.
- search command: `git grep -n -F -e "_read_row(" -- src/superclaude/cli/issue_pipeline`
- before-output (the read sites of `_rounds` are lines 362 and 369; lines 276, 313, 411, 419, 451 and 635 are existing callers whose behaviour this task does not change):

```
src/superclaude/cli/issue_pipeline/approval_record.py:226:def _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:276:        existing = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:313:        row = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:362:    first = _read_row(round_1, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:369:        row = _read_row(directory / found[n], "adoption", issue, stage, round=n)
src/superclaude/cli/issue_pipeline/approval_record.py:411:        if _read_row(_adoption_path(d, issue, stage), "adoption", issue, stage) is None:
src/superclaude/cli/issue_pipeline/approval_record.py:419:        row = _read_row(path, "approval", issue, stage, plan_hash)
src/superclaude/cli/issue_pipeline/approval_record.py:451:    row = _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:635:        row = _read_row(path, "approval", issue, stage, plan_hash)
```

- coupled sites: the scan's own `except OSError` clause in `_rounds` (already maps to `row-invalid`) and the two `_read_row` calls at lines 362 and 369, which must map the same way.

- after-output (after the fix pass):

```
src/superclaude/cli/issue_pipeline/approval_record.py:226:def _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:276:        existing = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:313:        row = _read_row(path, "adoption", issue, stage)
src/superclaude/cli/issue_pipeline/approval_record.py:365:            return _read_row(path, "adoption", issue, stage, **kwargs)
src/superclaude/cli/issue_pipeline/approval_record.py:421:        if _read_row(_adoption_path(d, issue, stage), "adoption", issue, stage) is None:
src/superclaude/cli/issue_pipeline/approval_record.py:429:        row = _read_row(path, "approval", issue, stage, plan_hash)
src/superclaude/cli/issue_pipeline/approval_record.py:461:    row = _read_row(
src/superclaude/cli/issue_pipeline/approval_record.py:645:        row = _read_row(path, "approval", issue, stage, plan_hash)
```
