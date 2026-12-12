review: 2 of 3

# Re-review 1 of plan TASK-WF-releaseTesting-20261212-051957 (saved by the orchestrator from the reviewer's final message)

Prior blockers B1 to B8: all resolved. Two new blocking findings, five Medium, six Note.

## Reviser brief

Blocking ids to repair: N1, N2. Leave Medium and Note findings alone.

### N1 (Blocking, Decision): Task 7 acceptance requires `--commit` in all three `version_not_ready` texts, which the design (D3.2) does not give.

Candidate Task 7 says the three texts are given "exactly as D3.2 gives it (entries, tag and file-disagreement cases, each naming `/sc:release-prep V` and `--commit <sha>`)" and its acceptance says "each contains `/sc:release-prep` and `--commit`". Design D3.2: the entries case names `/sc:release-prep V` and `--commit <that sha>`; the tag case says "start the next release with '/sc:release-prep' (no version prints a proposal)" with no version and no `--commit`; the file-disagreement case names which file disagrees and adds "run '/sc:release-prep V'" with no `--commit`. A test written as the acceptance says cannot pass with the design's tag and file texts; making it pass means adding `--commit <sha>` to the tag case, which is wrong because a release already exists there.

Fix text: in Task 7, say the entries case names `/sc:release-prep V` and `--commit <sha>`; the tag case names `/sc:release-prep` with no version; the file case names the disagreeing file and `/sc:release-prep V`; and the test asserts each case's own strings (the acceptance bullet and the task body both change).

### N2 (Blocking, Decision): when commits are made and which branch carries Phase 6 contradict each other, and nothing tests each pull request alone.

Constraints say "The executor commits the tasks of a phase on the branch that phase belongs to", yet Tasks 30 to 32 do the commits at the end ("Commit Tasks 4 to 17 and 26 to 28 on branch ... cut from A's branch"). Phase 5 (pull request C) runs before Phase 6, whose Tasks 26 to 28 belong to B, and Phase 6 has no branch label. Task 29 runs the suite once on the union. No task runs the suite on A's tip, B's tip (without C's files) or C's tip, though the Goal says each pull request "passes their tests".

Fix text (option b): state in Constraints that all work is done on the one build branch `<login>/issue-1267`, committing one commit per task with a prefix `[A]` (Tasks 1 to 3), `[B]` (Tasks 4 to 17 and 26 to 28) or `[C]` (Tasks 18 to 25); Tasks 30 to 32 then create the three stacked branches from those commits (cherry-pick in task order, A first, B on A, C on B), and each of Tasks 30 to 32 gets an acceptance check that `uv run pytest -q` and `make verify-sync` pass on that pull request's tip. Replace the sentence "The executor commits the tasks of a phase on the branch that phase belongs to." and adjust the branch wording of Tasks 30 to 32 and the Goal only as far as needed.

## Medium (follow-up candidates, not repaired)

M1 coverage test misses the complexity check and the D12 Steps 7 and 8 exclusion; M2 Task 8 says `run` prints M2 but a fix is merged by `merge` (Task 9 should print the merge commit); M3 Task 15 `post` lacks role arguments and Tasks 13 and 23 miss Depends on; M4 a waiver comment holding a safety id and a non-safety id (the other ids still count); M5 `complexity` of a `GnnC` row and the parent's Priority and Complexity.

## Findings block

```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "each naming `/sc:release-prep V` and `--commit <sha>`", "claim": "Task 7 requires --commit in all three version_not_ready texts although the design gives it only in the entries case, so the acceptance test cannot pass verbatim."}
{"id": "N2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "The executor commits the tasks of a phase on the branch that phase belongs to.", "claim": "Constraints say commits happen per phase on the phase's branch while Tasks 30 to 32 commit at the end, and no task tests each pull request alone."}
{"prior": "B1", "status": "resolved"}
{"prior": "B2", "status": "resolved"}
{"prior": "B3", "status": "resolved"}
{"prior": "B4", "status": "resolved"}
{"prior": "B5", "status": "resolved"}
{"prior": "B6", "status": "resolved"}
{"prior": "B7", "status": "resolved"}
{"prior": "B8", "status": "resolved"}
```
