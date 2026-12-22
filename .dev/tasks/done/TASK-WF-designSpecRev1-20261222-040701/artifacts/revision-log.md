# Revision 3 log

- old package: TASK-WF-designSpecRev1-20261222-040127
- new package: TASK-WF-designSpecRev1-20261222-040701
- old plan sha256: 8ee8369b5484d82e4aae51020ef45fcf08bf6ce1fc9579664bd47689ed64cd28
- review report: .dev/reflect/pre-designSpecRev1-20261222031129/rereview-1/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 14}
- route: medium

## Fix map

```fixmap-v1
R2:D-2 applied: Task 11 now finds the VG-4 item by its bold `**VG-4**` marker instead of "line 356", and Task 8 gained the keep-list-number-and-marker sentence with the `grep -c` check printing 1.
R2:D-3 applied: the Task 2 script copies and the Task 11 probe project are each stated as created with `mktemp -d` under `/tmp`, outside the worktree and `./artifacts/`, and deleted after the check.
R2:D-4 applied: Task 8's pytest command now includes `tests/pr_submit/test_static_grep.py`, and the new docstring text is barred from containing the words `git` or `gh`.
R2:D-5 applied: Task 11 now starts `make test` only after every other bullet has passed, lets no other command run until it exits, and removes stray byproducts afterwards.
R2:D-6 applied: the clean copy of `origin/integration` is now named as a `git archive` into a fresh `mktemp -d` directory under `/tmp`, `make sync-dev` there, then only the failing tests compared by name and message.
```
