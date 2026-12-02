start=0b62d5f94e937519c4f6ee8e40abf331139113b2 tree=c2520e5d48056382f77709bd6bea18e415096004
T7.AC1 met docs/designs/issue-watcher-setup.md:585-614
T7.AC2 met docs/designs/issue-watcher-setup.md:467,729
T7.AC3 met docs/designs/issue-watcher-setup.md:218,243-245
T7.AC4 met docs/designs/issue-watcher-setup.md:607
T7.AC5 unmet .dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/t7b-checks.log:6 findings F2.1
F1.1 resolved
F1.2 open
F2.1 sev=blocking trigger=B1 ac=T7.AC5 at=.dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/t7b-checks.log:6 anchor="`make test`, `make lint` and `uv run ruff format --check src/ tests/` pass after the whole plan" chk=y,n,n,n family=gate-make-test fix=Treat the failures as pre-existing and outside this plan's scope, and have the orchestrator or owner accept AC5 with that exception. Without that, show a clean `make test` and `ruff format --check`, for example by fixing the venv `ruff` module and reformatting the 6 listed files. Do not edit those files inside this task unless the owner agrees. covers="`make test`, `make lint` and `uv run ruff format --check src/ tests/` pass after the whole plan" first=A1 origin=new: `make test` still has 3 failures after `make sync-dev` (two Ruff-adapter tests that run `<venv>/bin/python -m ruff`, one API-error-recovery test), and `uv run ruff format --check src/ tests/` reports 6 unformatted files this task did not touch; both gates still do not pass as AC5 words them (same family as F1.2, still open; the reviewer's own runs reproduced the failures).
