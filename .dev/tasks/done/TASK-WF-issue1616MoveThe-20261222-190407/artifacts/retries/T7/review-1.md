start=9172b864391433c12b40da426d23206085dbeccd tree=b840157f8fcd435a5662b616bf7df3c3f2ff639e
T7.AC1 met: cases.json holds the seven cases with every field and base commits that git cat-file accepts; models.json holds the gold entry and eight claude-gw- candidates; prices.json prices every model with a source line that the reviewer checked against MODEL-TIERS.md.
T7.AC2 ruff met (both scripts clean and already formatted, in the format exclude list at pyproject.toml:189-190); verify and the seven manifest hashes met-pending (no manifest before the freeze).
T7.AC3 met: refs/claim.md:180 untouched.
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md:64 anchor="otherwise record in `probe-notes.md` that the hooks could not run" chk=n,n,n,y family=precommit-note fix=add the note to probe-notes.md before the freeze first=A1 origin=new: pre-commit cannot be run here, and the plan requires that fact to be recorded in probe-notes.md; the artifact held no such note.
Parent Read-back: the quoted words are byte-present in the plan's Task 7 text; probe-notes.md held no such note. One fix pass follows.
F1.1 resolved
