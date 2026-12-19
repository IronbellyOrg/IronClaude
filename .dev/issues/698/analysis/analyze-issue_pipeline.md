# Analysis: issue_pipeline release and approver checks (issue 698)

Depth: deep. Method: Read and Grep on current master (e20e8cce6); codegraph was not used. Read-only; nothing was executed or bypassed.

## Findings

1. Guard text match (src and plugins copies identical). `launch-level-guard.sh:455` classifies a command as TAMPER when its text contains `release-worker`, `release_worker`, `issue-pipeline*adopt-*`, `issue-pipeline*record-*`, `issue_pipeline*release*`, `issue_pipeline*approval_record*` and several `complete` forms. The comment at lines 448-454 says "Best effort, not a control" and "Not matched: names built from strings". The text match is the only barrier: `release.release()` (`release.py:38`) writes `sessions/<id>.ok`, and `release_worker_command` (`cli.py:201-215`) does not check that an approval exists. Residual bypass: split-string calls, `getattr`, `importlib`, or any Python call that does not put `issue_pipeline` and `release` in the command text.
2. Approver rule unchanged. `_is_allowed_actor` (`stage_predicates.py:130-138`) accepts the assignee login OR an approvers-file account id. Callers: `stage_predicates.py:180` (label channel) and `:208-209` (comment channel). A comment from someone who later becomes an assignee is then valid, because the assignee set is read at check time. `assignee_is_host_login` (`:300`) is reported at `cli.py:371` only.
3. Same-login limit stays accepted (`docs/designs/issue-pipeline-fu1.md`, section 4). With one login, options (b) and (c) of the issue cannot fully close the hole unless the store is made unwritable for the worker account or the approval comes from a different account.
4. Scope grew since the issue was filed: `complete.py` (result comment and Status move) is now also guarded by the same text match, so a fix of the guard approach also covers `complete`.

## Options (not chosen here)

- (a) Widen text match: cheap, cannot be closed; needs independent review and both hook copies.
- (b) `release-worker` refuses without an approval row: defense in depth only, because the approval rows are written by commands the same guard protects.
- (c) Store not writable by the worker account: the only strong option; needs OS-level permissions.
- (d) Owner records the guard as a seatbelt: the guard comment already says so; the docs (`issue-pipeline-fu1.md`) need the same sentence.

## Tests that exist or are missing

Not run. Existing guard and issue_pipeline tests are under `tests/`; a test that pins the chosen behavior for release and for the approver rule is still missing for whichever option the owner picks.
