# Task 6: scope of the whole change

An empty block means no path.

1. Paths that differ between the starting commit and HEAD (`git diff --name-only c6977b1fd35b62ee72b5c94028dba50591541b1e HEAD`):

```
```

2. Staged paths (`git diff --name-only --cached`):

```
```

3. Changed tracked paths (`git diff --name-only`):

```
.dev/eval-workspaces/exp-find-then-disprove/README.md
.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py
.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py
.dev/eval-workspaces/exp-find-then-disprove/tests/sample.py
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_case.py
.dev/eval-workspaces/exp-find-then-disprove/tests/test_casecheck_list.py
.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py
```

Paths of the three listings that are neither under .dev/eval-workspaces/exp-find-then-disprove/ nor under .dev/tasks/:

```
```

4. Untracked-file remainder now, taken and filtered exactly as in Task 1 (`git status --short --untracked-files=all` without the lines under the folder, .dev/tasks/, .dev/brainstorms/, .dev/decisions/, .dev/issues/1671/, .dev/reflect/, .dev/pr-monitor/):

```
```

Result: pass. No path lies outside the two allowed places, and the remainder is empty, as the one saved in ./artifacts/t1-start.md.
