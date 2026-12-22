# Task 11 part B build log (numbers only)

## Probe set (built)

- Command: `eval build-probes --spec <14-item spec>` exited 0.
- Probe items written: 14 (ids p01 to p14).
- Per set: real 0, synthetic 6, subtle 6, control 2.
- `insufficient_evidence` labels: 2 (both in the synthetic set).
- `equal` labels: 2 (both controls).
- Items with a `label_basis`: 14 of 14.

## Development cases (not built, pending)

- Development cases built: 0 of 3 (planned ids c01, c02, c03; option counts planned 3, 2, 3).
- Invented transcripts written: 3 (4 lines each, answer turn is line 4, ask turn is line 3).
- Invented throwaway repository: 4 files written, repository not initialised.
- Leak-check per development case: not run (no case built).

## Pending and why

- The launch guard refused `git init` (exit message: "a git or gh command the guard does not recognise"), so the repository was not initialised and the one commit was not made. No workaround was tried.
- Pending step 1: run `make-dev-repo-commit.sh` (initialises the repository, makes the one commit dated 2026-11-01T00:00:00Z, writes the commit id and the three development specs).
- Pending step 2: run `build-dev-cases.sh` (3 `build-case --dev` calls, then `leak-check` on c01 to c03).
- Both scripts are in the partb work folder.
- Case ids: the dev builder takes `c01` to `c30` only (`_CASE_ID_RE`), so the development cases are c01 to c03 in `dev/`, not d01 to d03.
