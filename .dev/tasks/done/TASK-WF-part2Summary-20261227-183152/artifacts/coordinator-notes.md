# Coordinator notes received during the build (2026-12-27, not blocking)

Verbatim: "[coordinator] While you build part 2, two notes from my review (not blocking): use a 60 second retry cap in clickup_claim.py, not 30, so a wait that succeeds today is not skipped; the new same-repository check in orca_worktree.py must say in its refusal message that pending has to run inside that repository, and must not crash when run outside any repository (note it for WORKER-CONTRACT.md line 501 in the PR body)."

Effect: Task 3 is built with a 60 second cap (the plan text says 30 and stays unchanged, so its pinned hash holds). Task 5 adds the two points on the refusal. Task 6 names WORKER-CONTRACT.md line 501 in the pull request body.
