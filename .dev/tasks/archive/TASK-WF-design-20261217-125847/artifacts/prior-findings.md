review: 3 of 3

# Review 3 of 3 of plan TASK-WF-design-20261217-060556 (scope: changed lines plus prior blocker N1)

Saved by the orchestrator from the reviewer's message. Candidate sha256 6d054f62e5592c97cb118be285ec3144de8002a2b4ab8d9b89b4f78fdc0d47df. `plan:N` is line N of the candidate plan.

## Prior blockers
- N1: resolved. plan:157 now copies the worktree's working-tree `scripts/release_prep.py` over the clone's copy and logs its sha256, so `check --docs` runs the edited script.

## New findings
- R1 | BLOCKING (Missing; broken plan check) | The copied script is left as a modified tracked file, so the final `propose` refuses with `dirty` instead of printing `state=synced`.
  evidence: plan:157 copies the script over the clone's copy but never commits it or hides it from git. `propose` runs `git status --porcelain` (scripts/release_prep.py:500-509); `_dirty` returns the first path that is not a prep path, the notes page or a `.dev/` path (scripts/release_prep.py:434-446); Task 7 never lets `scripts/` pass because it is in `PROTECTED_DIRS` (plan:116).
  consequence: the check at plan:160 (`propose` printing `state=synced`) cannot pass; the script prints `REFUSED reason=dirty` naming `scripts/release_prep.py`, and plan:157 and plan:162 then send the builder to fix Task 7, which has no defect, inviting a loosened dirty rule.
  fix: in the clone, commit the copy as a setup commit before the prep commit and log it (the `--docs` scope check reads only staged paths, scripts/release_prep.py:916, so the setup commit does not affect it); or run the worktree's script by absolute path with the clone as the current folder (the script reads the current folder, scripts/release_prep.py:254-258).

## Counts
blocking: 1, medium: 0, note: 0
verdict: FAIL

## Checked and clean
- The diff matches the candidate: only the slug line (plan:6), plan:157 and plan:160 changed.
- With the copy left unstaged, the `--docs` check still reaches `CHECKED_OK` (it reads `git diff --cached` only); the byte diff does not cover `scripts/`; the pathspec docs commit leaves the copy out.
- The copy writes only inside the scratch clone, so the write limit at plan:161 holds and nothing is pushed.
- N2, N3 and N4 of review 2 were not re-graded.

Not checked: whether `propose` gets past its pull-request lookup and tag reads in the clone (that text did not change this round).

## Findings block

```findings-v1
{"id": "R1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "copied over the clone's copy, its sha256 recorded in the log", "refs": ["Task 10"], "claim": "The copied script stays a modified tracked file, so propose refuses dirty and the state=synced check cannot pass."}
{"prior": "N1", "status": "resolved"}
```
