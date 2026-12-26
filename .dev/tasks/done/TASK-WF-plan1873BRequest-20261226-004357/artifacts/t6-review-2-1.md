F1.1 resolved

T6.AC1 met: `.dev/eval-workspaces/exp-find-then-disprove/README.md:3` (issue 1671 and its part 01), `.dev/eval-workspaces/exp-find-then-disprove/README.md:7-9` (SPEC.md and how to run the tests), `.dev/eval-workspaces/exp-find-then-disprove/README.md:10-13` (formats and diff reader), `.dev/eval-workspaces/exp-find-then-disprove/README.md:14-19` (case checker, command, exit codes, later work, `private/`). The file has 19 lines, holds no `1873` and names no model.

T6.AC2 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-all-tests.txt:2-13` (288 passed, ruff exit 0). My own run without caches gave the same result.

T6.AC3 met: `T6.AC3@.dev/eval-workspaces/exp-find-then-disprove/check_cases.py:8-11`. The saved search output `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-no-network.txt` is empty, and my own search found nothing.

T6.AC4 met: `T6.AC4@.dev/eval-workspaces/exp-find-then-disprove/check_cases.py:1-36`. The saved search output `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-no-model-name.txt` is empty, and my own search of `ftd/`, `tests/` and `check_cases.py` found nothing.

T6.AC5 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-size.txt:21`. The folder listing shows no `cases/` directory.

T6.AC6 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-size.txt:5-23`. I recounted: 13 files, 1415 added and deleted lines, under 1,500.

T6.AC7 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-scope.txt:1-13` and `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t1-start.txt:1-4`. My own three listings match, and the untracked-file remainder is empty.

T6.AC8 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-repo-checks.txt:1-56` and `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/raw-records.md:7`. The full log's line count and sha256 match. These runs came before the last README wording fix. That fix only touches a file under `.dev/`.

T6.AC9 met: `.dev/tasks/to-do/TASK-WF-plan1873BRequest-20261226-004357/artifacts/t6-repo-checks.txt:58-83`. The nine known failures and the two others are named, the owner's words are quoted with their date, and `make test` stays recorded as not passing. The two others are recorded as accepted by a coordinator decision, not by the owner. I could not check that coordinator message itself.

No new findings.
