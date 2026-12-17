# Codebase context (issue 698)

Method: native Read and Grep on this worktree (branch ironbelly/issue-698, based on master e20e8cce6). quality_tier: fallback_1 (neither Augment search nor codegraph was used; the files were named by the issue's accuracy check).

## Release path
- `src/superclaude/cli/issue_pipeline/release.py:38` `release(session_id, store)` creates `sessions/<id>.ok` (O_EXCL, 0600). It checks: id shape, store dir owned by this user, session record exists and holds `worktree`. It does NOT check that a plan approval exists. Docstring: "The worker itself cannot do this: a command that names the store is blocked for a bound session (LL-TAMPER)."
- `src/superclaude/cli/issue_pipeline/cli.py:201-215` `release-worker` command: takes `session_id` and `--store`, calls `release.release`, prints a closed word. No approval lookup, no issue argument.
- Store default: `~/.claude/state/launch-level` (`release.default_store`), written by the same OS user as the worker.

## The guard
- `src/superclaude/hooks/scripts/launch-level-guard.sh:455` (identical copy under `plugins/superclaude/hooks/scripts/`): `case $T in *release-worker* | *release_worker* | *issue-pipeline*adopt-* | *issue-pipeline*record-* | *issue_pipeline*release* | *issue_pipeline*approval_record* | ... complete forms) LL_CLASSES+='TAMPER '`.
- Comment lines 445-454: "Best effort, not a control: the grant-row rule of WORKER-CONTRACT.md is the control." and "Not matched: names built from strings (getattr, importlib with a split name)."
- The text T is normalized first (quotes and backslashes deleted, slashes squeezed), so simple quoting tricks are already caught; string building at run time is not.

## Approver rule
- `src/superclaude/cli/issue_pipeline/stage_predicates.py:130-138` `_is_allowed_actor(login, account_id, assignees, approvers)` is true when the login is in `assignees` OR the numeric account id is in `approvers`.
- Callers: label channel (`:180`) and comment channel (`:208-209`). `assignees` is read when the check runs, so a comment written before its author was assigned becomes valid after the assignment.
- `evaluate(...)` (`:247`) takes `assignees` and `approvers` as plain collections; `assignee_is_host_login = host_login in assignees` (`:300`) is only reported (`cli.py:371`).
- Comment checks already present: comment is later than the plan reply, comment never edited, long form must carry the plan hash and record id, author type must be User.

## Docs
- `docs/designs/issue-pipeline-fu1.md` line 32: the worker holds the one GitHub login on the host, so it can apply the approval label or comment as the same login and nothing tells the two apart; GitHub approvals stay accepted inputs.
- `docs/designs/issue-pipeline-guard-g2.md`: guard design note; a guard change needs independent review (per the summary).

## Facts that constrain the options
- The approval rows are written by `issue-pipeline record-*` commands that the same guard protects, so an approval-row check inside `release-worker` (option b) is only as strong as that guard.
- Only an OS-level split (store not writable by the worker account, or release done by a different account) closes the hole against a worker that can run arbitrary Python.
- Same-login limit is an accepted limit in fu1 section 4.
