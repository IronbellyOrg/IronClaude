# Release and Approver Protection: QA Specification

## Decisions and evidence

Choose an approval-row prerequisite plus an explicitly documented best-effort guard (options b + d). Keep the existing text patterns; do not widen them (a), and do not introduce another OS account (c).

The live release helper currently checks session shape, store ownership and launch level, then creates an empty release file. It never reads an approval row: `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/release.py`. Its CLI accepts only session and store: `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/cli.py`. Putting the prerequisite in the helper catches both CLI misuse and direct imports. More text patterns cannot cover constructed names. Separate-account storage would require deployment changes outside this issue and conflicts with the accepted one-account setup.

Choose **approvers-file only**, using numeric account IDs for both label and comment channels. Current assignment is not approval authority. In `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/stage_predicates.py`, both channels call the same actor predicate, whose current rule is assignee login OR configured ID. Removing the assignee branch fixes retroactive assignment without timeline reconstruction, extra GitHub calls or a new plan snapshot schema. Keeping the current rule knowingly preserves the reported defect. A frozen plan-time assignee list would still authorize approvals by former assignees and would need new stored evidence.

These choices reduce accidental release and implicit authority; they do not establish a security boundary against another process with the same OS user or GitHub identity.

## Numbered requirements

**FR-1. Required release evidence.** Extend the release helper and CLI to require an approvals directory, positive issue number and full plan hash, in addition to session ID and optional launch store. Add the existing positional `approvals_dir` convention after `session_id` and reuse `--issue` and `--plan-hash`; stage is fixed to `plan`. Omitting these inputs must not retain the old release behavior. The coordinator must pass the current issue and current plan hash; the helper checks the supplied key, not GitHub or plan files.

**FR-2. Fail-closed row check.** Before creating the release file, read the exact `(issue, plan, hash)` row through existing structural validation. Accept only `recorded`, `instructed` or `acked`; refuse absent, malformed, unreadable, symlinked or revoked rows. Reuse the approvals store's existing `FileStore.lock()` across validation and release-file creation, so a cooperating revocation cannot interleave between them. Lock contention or invalid lock must refuse without creating a file. Map errors to closed reasons, without filesystem contents or tracebacks.

**FR-3. Preserve release safety.** Keep existing session/store/level checks, exclusive no-follow creation and mode 0600. Check approval even when a release file already exists: active approval returns `already-released`, otherwise refuse without deleting that file. Approval records remain unchanged. Revocation after release does not retract an existing release; document that limitation rather than quietly expanding this issue into ongoing authorization.

**FR-4. Explicit approvers.** Both channels accept only an actor of type `User` whose numeric ID is in the currently configured approvers set. Empty approvers means neither channel approves. Assignment before or after the comment or label has no effect. Preserve `assignee_is_host_login` as diagnostic output only. Preserve current plan ordering, edit checks, long-form hash/record matching, label removal and output shape.

**FR-5. Scope of authority.** The current approvers file is policy at evaluation time. Adding an ID can authorize an earlier otherwise valid comment; removing one disqualifies it on later evaluation. Do not promise approval-time membership. Assignment alone must never have this effect.

**FR-6. Compatibility and guard.** Keep approval-row schema and approvers-file format unchanged. Existing release callers must supply the new required inputs. Keep the shell guard's classification unchanged for release, row-writing and `complete` commands; describe it as a seatbelt, including constructed-name bypasses. No hook code change is required. If implementation nevertheless changes either hook copy, require byte identity and independent security review.

## Change surface and acceptance tests

Production changes are confined to the three source files named above. Reuse the validated reader in `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/approval_record.py`; no schema or helper refactor is required. Tests use temporary stores, injected runners and synthetic timestamps, never live GitHub.

1. **Release prerequisites and storage (FR-1 to FR-3):** change `/home/coder/workspaces/worktrees/IronClaude/issue-698/tests/issue_pipeline/test_release.py`. Add `test_release_requires_matching_active_approval` parameterized over all four row states; `test_missing_wrong_issue_wrong_hash_and_invalid_row_do_not_release`; `test_symlink_unreadable_row_and_missing_lock_refuse`; `test_existing_ok_still_requires_active_approval`; and `test_release_and_revoke_share_the_lock`. The last case must prove that a held approval lock prevents creation and that a completed revoke wins against a subsequent release. Assert no new release file and no approval-row mutation on every refusal. Keep the existing invalid-ID, wrong-level, missing-store, linked-record and private-empty-file cases, supplying valid approval fixtures.

2. **CLI contract (FR-1, FR-2, FR-6):** extend the same file's CLI tests. Missing new required inputs exits 2 with usage; a valid row prints exactly `released` or `already-released`, exit 0; missing/revoked/invalid evidence prints one `refused:<closed-reason>`, exit 1. Lock contention prints `lock-held, retry`, exit 75, matching existing record-command behavior. Include a path/text canary and assert it is absent from application refusal output. Direct helper calls without evidence must never create a release file.

3. **Approver authority (FR-4, FR-5):** change `/home/coder/workspaces/worktrees/IronClaude/issue-698/tests/issue_pipeline/test_stage_predicates.py`. Add `test_later_assignment_cannot_authorize_old_comment`, evaluating identical evidence before and after assignment with no configured ID; parameterize an equivalent label case. Add cases for an already-assigned but unlisted actor, listed non-assignee, renamed login with the same numeric ID, missing ID, listed Bot and empty set. Pin explicit ID addition/removal behavior. Update positive fixtures to list the approving ID rather than globally weakening assertions. Existing equality-time, edited-plan/comment, wrong-hash, label-removal and dual-channel cases must still pass.

4. **Read-only public output (FR-4):** change `/home/coder/workspaces/worktrees/IronClaude/issue-698/tests/issue_pipeline/test_stage_status.py`. Test current host assignment with an empty approver set: the diagnostic remains true but neither channel approves. Then list its ID and assert approval and the existing host-actor warning. Assert unchanged JSON keys and no additional remote calls.

5. **End-to-end guard regression (FR-6):** update `/home/coder/workspaces/worktrees/IronClaude/issue-698/tests/hooks/test_launch_level_guard_worker.py`. Extend the existing marker-bound chain: no row means release refuses and implementation stays blocked; create a valid row, release, implementation becomes allowed. Preserve direct forged-write, coordinator-command, `complete`, heartbeat and ask cases. Keep `/home/coder/workspaces/worktrees/IronClaude/issue-698/tests/hooks/test_launch_level_guard.py` and its source/plugin byte-identity check passing. Do not assert that all runtime-built Python calls are intercepted.

Acceptance requires the affected tests and the full existing issue-pipeline and launch-level guard suites to pass; a failed case cannot be waived as an accepted one-login limitation. This specification has not run those tests.

## Documentation, risks and rollback

Change these documentation files:

- `/home/coder/workspaces/worktrees/IronClaude/issue-698/docs/designs/issue-pipeline-fu1.md`: record both choices, explicit-ID authority, evaluation-time membership and the accepted same-login limit. Keep historical live-test measurements unchanged.
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/docs/designs/issue-pipeline-guard-g2.md`: replace the claim that a worker cannot create its own release with the actual best-effort limit; show approval recording, checked release, then reply. Cover `complete` as the same best-effort case.
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/docs/user-guide/cli-groups.md`: document the new required release inputs, closed refusal results and migration.

**Deployment risk:** assignee-only approvals will stop working. Populate the approvers file deliberately before rollout. Old approval rows do not record which policy accepted them; inspect and revoke inappropriate rows for unreleased workers before resuming dispatch. Do not silently rewrite historical rows or claim they were revalidated. No row/file-format migration is needed; release invocations require updating.

**Still unprotected:** the same OS user can forge rows, modify code or create the release file directly. An approved GitHub identity shared by worker and person cannot prove who typed. Caller-supplied issue/hash is not a trusted binding between a session and its current plan; another active row can satisfy the helper. Existing releases are not automatically revoked. The grant-row workflow remains procedural authority, not an OS permission boundary.

**Rollback:** pause dispatch, restore the prior code and call syntax together, retain stores, and restore truthful limitation notes. Never delete approval history or release files as an automatic rollback step. A separate-account design is deferred, not claimed solved.
