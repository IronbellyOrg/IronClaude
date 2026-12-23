c5fdc3a42cbced0020683aacbd4206d994ce3038

families of review r1-1: trial-results-rows-lost
search: grep -n -e 'git apply' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/hosted-run-commands.md
before:
89: git apply "$PKG/artifacts/trials/S-xx.patch"
after:
89: git apply --index "$PKG/artifacts/trials/S-xx.patch"
search: grep -n -e 'results table below' .dev/tasks/to-do/TASK-WF-issue1420Stage3R-20261223-042138/artifacts/hosted-run-commands.md
before:
124: Then add a row to the results table below. One pair of runs is indicative only.
after:
124: Then add a row to the results table below. One pair of runs is indicative only. The commit above holds only the patched files (no `-a`), so rows you have added and not committed stay in your checkout when you switch branches.
