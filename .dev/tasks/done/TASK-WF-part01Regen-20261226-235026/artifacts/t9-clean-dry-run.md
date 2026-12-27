# Task 9: clean-up dry run

Command (run at HEAD c6982b3891, after the branch update; it changes nothing):

    superclaude dev-archive clean --not-a-record .dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts --list-out .dev/evidence/dev-archive/clean.list --hits-out .dev/evidence/dev-archive/clean-hits.tsv

Every number below comes from that command's output, `.dev/evidence/dev-archive/t9-clean.out` (sha256 `4a5baae1207e56170bd1072df99680781a3497faea0c4eb5fad59c42788735da`).
List file: `.dev/evidence/dev-archive/clean.list`, sha256 `84eebfa7cf0675c51faa23fa30ca9874be6523ee544315c362f8fe1c07644d38`, 3 rows. Minimum age 7 days, shared ref `origin/integration`.

## Class `jsonl-streams`: `*.jsonl` of 1,000,000 bytes or more

Would be deleted: 1 files, 1068528 bytes. Kept: 8 files, 123329819 bytes.

| Keep reason | Files | Bytes |
|---|---|---|
| a record names it | 6 | 95260651 |
| under .dev/tasks/ | 1 | 26634781 |
| on the keep list | 1 | 1434387 |

Largest files that would be deleted (up to twenty):

| Bytes | File |
|---|---|
| 1068528 | `.dev/archive/worktree-reports-20261126/issue-597/.dev/issues/597/captured-run/t34b/glm_5.3-p5-r3.jsonl` |

## Class `run-logs`: `*.log`, any size

Would be deleted: 2 files, 162 bytes. Kept: 2176 files, 49497637 bytes.

| Keep reason | Files | Bytes |
|---|---|---|
| under .dev/tasks/ | 2035 | 47527113 |
| git does not track the file | 71 | 1300923 |
| a record names it | 69 | 663909 |
| on the keep list | 1 | 5692 |

Largest files that would be deleted (up to twenty):

| Bytes | File |
|---|---|
| 81 | `.dev/issues/1385/artifacts/t11-tests-2.log` |
| 81 | `.dev/issues/1385/artifacts/t5-tests-2.log` |

## Two points on what is listed

- The one `jsonl-streams` file lies inside `.dev/archive/worktree-reports-20261126`, one of the five items with a secret hit. The coordinator's condition of 2026-12-27 01:38 UTC says those items stay as they are and are not cleaned in any later task, so this file must not be deleted.
- The two `run-logs` files are under `.dev/issues/`, which is never staged by this task, and hold 162 bytes together. A summary row for each would be larger than what is removed.

## Before values

    git ls-files .dev | wc -l : 54267
    du -sb .dev               : 1207107302 bytes

## Baseline (everything outside this package's folder)

- before: sha256 `227b1ee9a0ab2380ccc0533c0e3feffda12dc260657579f387772be63ef838ab`, 11401 lines (`git status --porcelain=v1 -- . ':(exclude).dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026'`)
- after: sha256 `227b1ee9a0ab2380ccc0533c0e3feffda12dc260657579f387772be63ef838ab`, 11401 lines (`git status --porcelain=v1 -- . ':(exclude).dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026'`)
