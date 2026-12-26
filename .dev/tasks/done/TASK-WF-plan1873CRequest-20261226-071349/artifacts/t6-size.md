# Task 6: size of the whole change

Every file of .dev/eval-workspaces/exp-find-then-disprove that differs from the starting commit c6977b1fd35b62ee72b5c94028dba50591541b1e (./artifacts/t1-start.md), listed once. Paths: `git ls-files --cached --others --exclude-standard -- .dev/eval-workspaces/exp-find-then-disprove`, so ignored files such as __pycache__ are left out. Lines: added and deleted against that commit (`git diff --numstat c6977b1fd35b62ee72b5c94028dba50591541b1e`); all lines for a new file.

```
 added deleted  path
    15       2  .dev/eval-workspaces/exp-find-then-disprove/README.md
    40       0  .dev/eval-workspaces/exp-find-then-disprove/TRIMMING.md
    69       0  .dev/eval-workspaces/exp-find-then-disprove/draw/candidates.jsonl
   158       0  .dev/eval-workspaces/exp-find-then-disprove/ftd/candidates.py
     7       1  .dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py
    86       0  .dev/eval-workspaces/exp-find-then-disprove/ftd/draw.py
    22       0  .dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py
    92       0  .dev/eval-workspaces/exp-find-then-disprove/ftd/trim.py
    90       0  .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py
    15       0  .dev/eval-workspaces/exp-find-then-disprove/tests/sample.py
   232       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_candidates.py
    14       1  .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py
    31       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py
   157       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_draw.py
    86       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_draw_files.py
     3       2  .dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py
   188       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_prepare_cases_command.py
   138       0  .dev/eval-workspaces/exp-find-then-disprove/tests/test_trim.py
```

Total of added and deleted lines: 1449. Estimate of the plan: about 1,350. Limit: under 1,500. Result: under the limit.

The folder holds: cases/ directory: none; draw/draw.jsonl: none; draw/rejections.jsonl: none.

The count is taken again from the commit with `git diff --numstat origin/integration...HEAD` without .dev/tasks when the change is submitted, and the pull request text gives the counted lines and the task-record lines apart.
