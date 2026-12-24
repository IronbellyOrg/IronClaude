## reflect-pre-issue-1691-20261224063543

- Recurring pattern: a rule written over test ids misses files that skip as a whole, which record no id (`tests/ci_support/record.py` `skipped_files`). Check any comparison rule against the skipped-file list.
