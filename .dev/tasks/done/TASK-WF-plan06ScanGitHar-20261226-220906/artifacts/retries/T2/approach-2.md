Implementer claims (not verified by a reviewer) for attempt 2 of Task 2.

1. Built one bash script, `guarded_git.sh`, that finds the repository itself (walks up from the project folder, reads `.git`, `HEAD`, `commondir` as files), then asks git only with a private temporary git folder whose settings file is its own.
2. Chose to re-implement git's repository search in shell so that no git command runs before the private folder exists; believed this met T2.AC2.
3. The search reads `HEAD` with a narrower test than git (`ref: refs/` with exactly one blank, or a line of exactly 40 or 64 hex characters) and goes one folder up when the test fails; believed "narrower" could only refuse more. Review 2 shows it can instead answer about the repository above (F2.2).
4. `commondir` and the `.git` file were first read by their first line only; the fix pass after review 1 reads them whole (`only_line`) and refuses a `HEAD` that is a link, at every folder of the walk. Review 2 shows the link test at a plain folder refuses where git answers (F2.4), and that a `commondir` link to nowhere is still taken as absent (F2.1).
5. Work tree settings: both settings files are read in one pass and only the last `core.worktree` value is compared with the top folder (F2.3 shows the gap when the per-worktree file is not in force).
6. Believed T2.AC3 was met through the 39 cases of `test_guarded_call_names_what_it_does_not_check`, each of which ends with status 4 and one reason line.
7. T2.AC1: `t2-fail.md` (87 failed before the script), `t2-fail-2.md` (3 failed before the fix pass), `t2-test.md` (1999 passed).
