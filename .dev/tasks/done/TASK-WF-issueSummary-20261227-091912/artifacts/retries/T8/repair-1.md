1154d41c868c5474b5d703f84ba1c584689b1ebb
F9.1 sev=blocking trigger=B1 ac=T8.AC4 at=artifacts/t8-pr-notes.md:17 anchor="every file outside the issue's allowed list has a one-line reason" chk=y,n,n,n family=outside-list-reason-missing fix=add the .dev/tasks line first=A1 origin=late: no reason for the task records
F9.2 sev=blocking trigger=B1 ac=T8.AC1 at=artifacts/t8-pr-notes.md:15 anchor="`uv run pytest -q` passes or each failure is shown to happen without this change" chk=y,n,n,n family=local-count-unrecorded fix=record the local run in t8-checks.md first=A1 origin=late: local count had no record in the package
applied: both fixes (notes, checks file, pull request body)
