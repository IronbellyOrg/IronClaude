# Variant 2 (refactorer): release-worker protection and approver rule, issue 698

Persona: refactorer. Aim: smallest, lowest-risk change that makes each protection do what its name says, and docs that stop overclaiming.

## 1. Decisions

**Release: option (b) plus (d). Reject (a). Defer (c) to the owner as an OS task.**

**Approvers: assignee at event time, read from the issue's assigned/unassigned events, failing closed when the history cannot be read. Approvers file and row schema unchanged.**

## 2. Evidence from live source

- `release.release()` (`src/superclaude/cli/issue_pipeline/release.py:38-66`) checks id shape, store ownership, session record text `worktree`, then creates `<id>.ok`. It takes no issue, no plan hash and never opens an approval row. The `release-worker` command (`cli.py:201-215`) passes only `session_id` and `--store`.
- The only barrier is `launch-level-guard.sh:455`, a `case` over normalized text. Its own comment (lines 451-454) says "Best effort, not a control" and "Not matched: names built from strings (getattr, importlib with a split name)". Widening (a) can never reach run-time-built names; it only grows a 12-pattern glob that already over-matches (line 453). It also needs two byte-identical hook copies plus independent review for no new guarantee. Rejected.
- Approval rows are written by `approval_record.record_create` (`approval_record.py:313`), which already refuses without an adoption row (`no-adoption`, line 337) and writes mode 0600. A check inside `release` can reuse `approval_record.record_show` (line 374), which already returns `no-row` or `row-invalid`. Cost is about 15 lines and zero new storage.
- Honest limit of (b): `record-*` is protected by the same text guard (`launch-level-guard.sh:455`, `*issue-pipeline*record-*`), and a worker that can run arbitrary Python can call `record_create` itself, then `release`. So (b) does not stop a hostile worker. What it does stop: the coordinator or a script releasing a worker with no approval at all, and a text-match miss that on its own writes `.ok`. After (b) a bypass must forge two files in the right order (adoption row, approval row) instead of one. That is the gain, and docs must say it is no more.
- Approver defect: `_is_allowed_actor` (`stage_predicates.py:130-138`) tests `login in assignees` where `assignees` is `snapshot.value.assignees` read at check time (`cli.py:351`). Both channels call it (`:180` label, `:208-209` comment), so a comment made before assignment turns valid on assignment. `evaluate` already holds the plan reply time, so the comparison time is available.
- Why not the other approver options:
  - Freeze set at plan time: the plan marker and the exact-key approval row (`_APPROVAL_KEYS`, `approval_record.py:140-151`) have no field for it, so it needs a schema change and a migration the brief forbids.
  - Approvers file only: removes the assignee path that every current issue uses; the approvers file holds numeric ids that nobody has populated for existing flows. Large behavior change, wrong size for this issue.
  - Keep and document: allowed by the success criteria but leaves a one-comment forgery with no cost to the attacker. Rejected unless the owner prefers it (see section 8).
- Release under the one-login limit (fu1 section 4, `docs/designs/issue-pipeline-fu1.md:32`) is unfixable in code: the worker holds the same OS user and GitHub login. Option (c) is the only real control and lives outside the repo.

UNVERIFIED: whether `gh.events` (called at `reads.py:159`) returns `assigned`/`unassigned` rows or filters to label events. FR-5 starts by confirming it; if filtered, the fetch must be widened and the call budget re-checked.

## 3. Requirements

### Release (b + d)

- **FR-1.** `release.release` takes `issue: int`, `plan_hash: str`, `approvals_dir: str | Path` (all required) and, after the existing session checks and before creating `.ok`, calls `approval_record.record_show(approvals_dir, issue, STAGE, plan_hash)`. A returned row with state `recorded`, `instructed` or `acked` passes.
- **FR-2.** Closed refusals: no row gives `ReleaseError("no-approval")`; `row-invalid` gives `ReleaseError("approval-invalid")`; state `revoked` gives `ReleaseError("approval-revoked")`. A bad issue or plan-hash shape gives `ReleaseError("bad-approval-key")`. No row text is echoed (module header: closed words only).
- **FR-3.** The check runs before `os.open`, so a refusal never creates `.ok`. The `already-released` return stays for a repeat call with a valid row.
- **FR-4.** `release-worker` in `cli.py` gains `--issue` (int, required), `--plan-hash` (required) and `--approvals-dir` (required, `click.Path`). It keeps printing `refused:<reason>` and exit `_EXIT_REFUSED`. There is no default for `--approvals-dir`; a default would silently point at the wrong watcher directory.
- **FR-4a.** The command cannot prove `session_id` belongs to `issue`: the session record holds only `worktree` text. Docs say so. Do not add a binding in this issue (scope).

### Approvers (event-time assignee)

- **FR-5.** Add an assignment-history input to `evaluate` and to `_label_channel` / `_comment_channel`: a tuple of `(login, event, created_at)` for `assigned` and `unassigned`. `_is_allowed_actor` gains the event time and returns true for the assignee path only when the login was assigned at that time: take the login's events sorted by `(created_at, id)`; the latest event with `created_at < event_time` must be `assigned`; if the login has no events at all, fall back to current-assignee membership (legacy issues). An event with `created_at >= event_time` counts as after (ties fail closed, same as `label-removed` at `stage_predicates.py:173-175`). The numeric-id `approvers` path is unchanged and ignores history.
- **FR-6.** New closed reason `author-not-assigned-then` (comment channel) and `actor-not-assigned-then` (label channel), reported instead of `author-not-allowed` / `actor-not-allowed` when the login is a current assignee but was not assigned at event time.
- **FR-7.** If history cannot be read, the evidence read in `reads.py` returns its existing unreadable result and `cli.py` raises `_StatusRefused`, exactly like `edit-unknown`. No fail-open.
- **FR-8.** `StageStatus` keys and the `stage-status` JSON keys are unchanged (`cli.py:356-375`). No approval row field changes.

### Guard (d, comment only)

- **FR-9.** `launch-level-guard.sh:445-455` comment is extended in both copies (`src/superclaude/hooks/scripts/` and `plugins/superclaude/hooks/scripts/`) by two lines: the `TAMPER` match is a seatbelt, `release-worker` now also refuses without an approval row, and neither stops a worker that runs arbitrary Python as the same user. No change to the `case` patterns. Both copies byte-identical (existing byte-identity test must pass); independent review requested because it touches the guard.

## 4. Files to change

1. `src/superclaude/cli/issue_pipeline/release.py` (FR-1 to FR-3).
2. `src/superclaude/cli/issue_pipeline/cli.py` (FR-4, and pass history at `:344-354` for FR-5).
3. `src/superclaude/cli/issue_pipeline/stage_predicates.py` (FR-5, FR-6).
4. `src/superclaude/cli/issue_pipeline/reads.py` and the issue_watch events reader it calls (FR-5, FR-7), only if the events feed filters assignments.
5. `src/superclaude/hooks/scripts/launch-level-guard.sh`, then `make sync-dev`, then the `plugins/superclaude/hooks/scripts/` copy (FR-9).
6. Docs (section 6). Then `make verify-sync`.
7. Callers of `release-worker`: grep found only `docs/user-guide/cli-groups.md:84` (names it), `docs/designs/sc-issue-launch-level-hook.md:174` and tests; run the grep again over `src/superclaude/{commands,skills}` before editing and update any coordinator instructions that call it.

## 5. Tests (all offline, no live GitHub)

Release, in `tests/issue_pipeline/test_release.py` (existing helpers; update the two CLI calls at lines 83 and 87 to pass the new options):

- `test_release_refuses_without_an_approval_row`: valid session, empty approvals dir, expect `ReleaseError("no-approval")` and no `.ok` file. Fails if the check is removed.
- `test_release_refuses_a_revoked_row`: row marked `revoked`, expect `approval-revoked`, no `.ok`.
- `test_release_refuses_an_invalid_row`: write a row with a wrong key set, expect `approval-invalid`.
- `test_release_succeeds_with_a_recorded_row`: row via `approval_record.record_create` after `adopt_create`; expect `released`; second call `already-released`.
- `test_release_worker_cli_requires_issue_hash_and_dir`: CLI invoked with only `SID --store`, expect a click usage error (exit 2).
- `test_the_cli_verb_prints_closed_words_only` updated: refusal output matches `refused:<word>` only.

Approver, in `tests/issue_pipeline/test_stage_predicates.py` (existing builders `plan_reply`, `approving`, `label_event`, `run`):

- `test_comment_before_assignment_is_not_accepted`: assignee list contains the author, history shows `assigned` after the comment time; expect `comment.accepted` false, reason `author-not-assigned-then`, `approved` false.
- `test_comment_after_assignment_is_accepted`: `assigned` before the comment; accepted.
- `test_comment_after_unassignment_is_not_accepted`: `assigned` then `unassigned` before the comment while the login is again current assignee only via a later `assigned`; expect rejected.
- `test_same_second_assignment_fails_closed`.
- `test_login_with_no_history_falls_back_to_current_assignee` (legacy).
- `test_approvers_file_id_ignores_history`: numeric id in `approvers`, no assignee history; accepted.
- `test_label_by_late_assignee_is_not_accepted` (label channel, reason `actor-not-assigned-then`).

Status, in `tests/issue_pipeline/test_stage_status.py`: `test_unreadable_assignment_history_refuses` (expect the same refusal path as an unreadable edit read).

Guard, in `tests/hooks/test_launch_level_guard_worker.py` near line 273: no new case for FR-9 (comment only); the existing byte-identity check in `tests/hooks/test_launch_level_guard_registration.py` must still pass. One new documented-limit case is not added: a test asserting a string-built call is not blocked would pin a bug, not a choice.

## 6. Docs

- `docs/designs/issue-pipeline-fu1.md` section 4: replace the single risk paragraph with the three facts: (1) approval comes from the same login so GitHub approval stays an accepted input; (2) the approver rule is now "assignee at the time of the comment or label, or listed in the approvers file", with the event-time method and the unreadable-history refusal; (3) the guard is a seatbelt.
- `docs/designs/issue-pipeline-guard-g2.md`: add a short "what the guard does not stop" list: string-built names, a worker running Python as the same user, `release-worker` now refusing without an approval row.
- `docs/user-guide/cli-groups.md:84`: note that `release-worker` now requires `--issue`, `--plan-hash`, `--approvals-dir`.
- One-paragraph decision record in `.dev/issues/698/` naming options a, b, c, d and the approver choice.

## 7. Risks and rollback

- Breaking CLI signature: any unseen coordinator script calling `release-worker SID` now gets a usage error. Mitigation: FR-4 callers grep; the failure is closed (nothing is released), not open.
- Assignment history may be missing or paged (UNVERIFIED, see section 2): fail closed means approvals stall rather than pass; the owner sees `stage-status` refuse and can add the id to the approvers file as the escape.
- GitHub may not emit an `assigned` event for assignment at issue creation; the no-history fallback covers it, at the price that such a login is judged by current membership.
- Rollback: each of FR-1 to FR-4 and FR-5 to FR-8 is a separate commit and reverts alone; no stored data or row schema changes, so rollback needs no migration. The guard edit is comment-only.

## 8. What stays unprotected under one login and one OS user

- A worker that runs Python (or any shell) as the same user can forge the adoption row, the approval row and the `.ok` file directly, or post the approval comment as the one login (and, as a current assignee, it is assigned at comment time). Nothing in this change stops that.
- A string-built `release-worker` or `complete` call is still not matched by the guard.
- `release-worker` cannot check that the session belongs to the issue named.
- Real closure needs owner-run OS work outside this repo: store and approvals directory owned by a different account the worker cannot write, or approval from a second GitHub account. Owner decision requested: open a separate issue for (c) (yes: tracked, not built here; no: the seatbelt wording stays as the final state).
- Owner fallback on approvers: if event-time history proves costly, the lowest-cost alternative is "keep the rule and document it"; this spec recommends against it because FR-5 is about 25 lines plus tests and fails closed.
