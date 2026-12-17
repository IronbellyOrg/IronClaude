db78db932d4bfa0f272fc6994f80c5c9299837ca
family: ac5-r19-unverified-record
defect form: the plan asks for a record that the runtime effect of --worktree is UNVERIFIED, and no file holds it
command: grep -n -F -e "R-19" -e "UNVERIFIED" -- .dev/issues/1384/progress.md
before: (no line names R-19)
coupled sites: Task 21 copies the record into the findings ledger line of R-19
after:
37:- R-19 (Task 4): FIXED in text and tests: promote.sh prints one pr-submit line with --worktree and no cd line. The ru
