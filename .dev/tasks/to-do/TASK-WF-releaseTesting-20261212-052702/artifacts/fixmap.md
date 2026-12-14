# Fix map of the surgical repair (copied from the reviser's output by the orchestrator)

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Edited the Task 7 body hunk and the Task 7 acceptance bullet on the three version_not_ready texts so the entries case names /sc:release-prep V and --commit <sha>, the tag case names /sc:release-prep with no version and no --commit, and the file case names the disagreeing file and /sc:release-prep V, each asserted by its own strings."}
{"id": "N2", "action": "applied", "reason": "Replaced the Constraints sentence 'The executor commits the tasks of a phase on the branch that phase belongs to.' with the one build branch and the [A], [B] and [C] per-task commit prefixes, rewrote the branch wording of Tasks 30 to 32 as cherry-picks in order A, B on A, C on B, renamed B's branch to <login>/issue-1267-skill in the Branches bullet and Task 31, and added a tip-suite acceptance bullet (uv run pytest -q and make verify-sync) to each of Tasks 30, 31 and 32."}
```

Orchestrator note: the reviser could not measure byte sizes (no shell); its figures were hand counts. The checkout digest, the review report hash and the sha256 of the original plan were identical before and after the reviser ran.
