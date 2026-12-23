start=9172b864391433c12b40da426d23206085dbeccd
## family=precommit-note
Defect form: a fact that the plan says to record in probe-notes.md is missing from it.
Command: grep -n -i -E 'pre-commit|hooks could not run' .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/probe-notes.md
before:
- no hit (the file names no hook and no pre-commit).
Coupled sites: probe-notes.md only (not a frozen file); the same plan sentence names the double hook run, which cannot run here (uv run pre-commit --version fails).
after:
- probe-notes.md section "Hooks could not run (Task 7)" records the failure, the pinned-ruff check, the JSON checks, the detect-secrets exclusion and what was not run.
