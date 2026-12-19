review: 2 of 3

# Re-review 2 of 3: revised plan TASK-WF-issueBody-20261216-214655 against baseline 203255

Saved by the orchestrator from the reflect-reviewer reply (sonnet class, read-only). Inputs: candidate sha256 ea2229347bfe71d4..., baseline 0db4339a17f056ae..., prior report f66486c308f7b50d... (review 1 of 3), diff at rereview-1/diff-w.txt (4 hunks, all checked against both files).

## Prior blocking findings

- reviewer-1:F2: resolved. Task 2 criterion 2 (candidate line 50) now proves the refusal with a `jq` wrapper in `repo.bin_dir` that fails only the call binding `subs`, and says why a non-JSON list cannot (read_subs refuses first, common.sh:259-264). Task 3's last criterion (line 65) keys on the final computation call; no other jq call in record.sh binds rows, carry or w (record.sh:643, 682, 737-743).
- reviewer-2:F1: resolved. Candidate line 97 requires `make lint`, `uv run pytest -q`, `make sync-dev` and `make verify-sync` (matches source.md:29, :106, :114).

## Findings

Finding 1 (origin=changed, Medium): the gate bullet sits in Task 5, before Tasks 6 to 8; Task 8 edits a Python test file and its criteria run only the step-files tests, so nothing lints or fully tests the final tree. Fix: move the bullet into Task 8 or add a final gate there.

Finding 2 (origin=changed, Note): "a clean origin/integration checkout" does not say how to make it; raw `git worktree add` is banned for project worktrees, so a temporary clone is the reading that fits.

## Follow-up candidates

Origin=unchanged, from review 1, not touched by this revision: reviewer-1:F1, reviewer-1:F3, reviewer-2:F2 (Medium); reviewer-1:F5, F6, F7, reviewer-2:F3 (Notes); debate observations INV-006 (HIGH, plan line 109 "the script adds each row itself" is unverified), INV-008 (`G16C` does not exist), INV-017 (quadratic waiver timeout).

scoped PASS: changed lines + prior blockers; 6 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v2
{"id":"rereview-2:F1","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Medium: the lint, full-suite, sync-dev and verify-sync gate was added to Task 5, which runs before Tasks 6 to 8. Task 8 edits a Python test file and its criteria run only the step-files tests, so nothing in the plan lints or fully tests the final tree. Move the bullet into Task 8 or add a final gate there.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-214655/TASK-WF-issueBody-20261216-214655.md","line_start":85,"line_end":97},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-214655/TASK-WF-issueBody-20261216-214655.md","line_start":131,"line_end":145},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-214655/source.md","line_start":29,"line_end":29},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-214655/source.md","line_start":114,"line_end":114}]}
{"id":"rereview-2:F2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: 'a clean origin/integration checkout' in Task 5 does not say how to make it; raw git worktree add is banned for project worktrees, so a temporary clone is the only reading that fits the repository rules.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueBody-20261216-214655/TASK-WF-issueBody-20261216-214655.md","line_start":97,"line_end":97}]}
{"prior": "reviewer-1:F2", "status": "resolved"}
{"prior": "reviewer-2:F1", "status": "resolved"}
```

reviewer_model_self_report: claude-gw-tier1b[1m]
