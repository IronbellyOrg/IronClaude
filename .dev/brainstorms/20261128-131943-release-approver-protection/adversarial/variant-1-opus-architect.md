# Variant 1 (architect): release-worker protection and approver rule, issue 698

Persona: architect. Priority: maintainability, one seam per decision, no guard change.
Verified against live source on branch ironbelly/issue-698 (master e20e8cce6).

## 1. Decisions

### 1.1 Release protection: choose (b) plus (d). Do not build (a). Record (c) as the only real closure, owned by the owner outside the repo.

Evidence from the code:

- `release.release()` (`src/superclaude/cli/issue_pipeline/release.py:38-66`) creates `sessions/<id>.ok` after checking only id shape, store ownership and that the record holds `worktree`. `release-worker` (`cli.py:201-215`) takes `session_id` and `--store` and nothing else, so it cannot check an approval.
- The guard (`launch-level-guard.sh:455`) is a text match on a normalized string. Its own comment (lines 451-454) says "Best effort, not a control" and "Not matched: names built from strings". Widening (a) only moves the line: any run-time string build still passes, and every widening adds over-matches (the comment already accepts one). A guard edit also needs both script copies identical plus an independent review. Cost high, protection near zero.
- Approval rows are written by `approval_record.record_create` (`approval_record.py:313`), keyed by (issue, stage, plan_hash) (`_approval_path`, line 132); `record_show` (line 374) raises `ApprovalError("no-row")` when absent. A row is therefore a ready-made, plan-hash-bound proof the coordinator recorded an approval. (b) reuses it with no schema change.
- Under one login and one OS user, (b) does not stop a worker that can run arbitrary Python (it can forge a row or touch `.ok`). Only (c) does. (b) still earns its place: it stops the verb being run early by a coordinator mistake, by a worker that reaches the verb by a split name, or by a stale runbook, and it makes the verb's contract match its docstring ("after a plan approval is recorded").
- (d) is free and required by the success criteria: say in docs what the guard is.

Why the guard stays untouched: no pattern is added, so no dual-copy edit and no guard review is triggered. The CLI words `release-worker` still match line 455; the new options add no new match need.

### 1.2 Approver rule: approvers file only. Remove the assignee clause from `_is_allowed_actor`.

Evidence:

- `_is_allowed_actor` (`stage_predicates.py:130-138`) is `login in assignees or account_id in approvers`. `assignees` comes from a fresh read at check time (`cli.py:351`, `snapshot.value.assignees`), so an old comment becomes valid once its author is assigned. That is the defect.
- Alternatives cost more and leave a mutable input: freezing the assignee set at plan time or reading assignment at comment time both need `assigned` / `unassigned` timeline events. The events read (`issue_watch/github.py:997`, parser `_event`, typed `LabelEvent`) is built for label events; whether it keeps assignment events is UNVERIFIED and would need a new parser, extra pages against the call budget, and a new closed failure reason. Assignment stays a GitHub-side value anyone with triage rights can change.
- The approvers file is already mandatory (`issue-watcher.md:142`, `approvers_file` required; `cli.py:274` calls `cycle.validate_approvers`). It is a local file under the coordinator's control, holds immutable numeric account ids, and needs no extra API call. The change is a deletion, and it closes the late-assignment hole in both channels (label `:180`, comment `:208-209`) because both call the same function.
- "Keep and document" is rejected: the success criterion says a comment from a later-assigned user must not be accepted unless the owner explicitly records the current rule. This spec makes the opposite recommendation; the owner may still choose the documented-only path.

Cost stated plainly: an owner who relied on being an assignee and is not in the file is now refused (fail closed, reason `actor-not-allowed` / `author-not-allowed`). Migration note in FR-9.

## 2. Requirements

- FR-1. Add `release.release_with_approval(session_id, store, approvals_dir, issue, stage, plan_hash)` in `release.py`. It validates the approval, then calls the existing `release()`. `release()` stays the low-level, unchecked primitive and its docstring says so.
- FR-2. The approval check calls `approval_record.record_show(approvals_dir, issue, stage, plan_hash)`. Any `ApprovalError` (no row, invalid row, bad argument) raises `ReleaseError("no-approval")`. A row whose `state` is `revoked` raises `ReleaseError("approval-revoked")`. States `recorded`, `instructed`, `acked` pass. A row with an empty `evidence` list raises `ReleaseError("no-approval")` (confirm during implementation that `record_create` always writes at least one entry; if it does not, drop this clause and say so in the PR).
- FR-3. The check runs before the `.ok` file is created. A refused call leaves no `.ok` file.
- FR-4. `release-worker` (`cli.py:201-215`) gains required options `--approvals-dir`, `--issue` (int), `--stage`, `--plan-hash`, keeps `--store`, and calls only `release_with_approval`. Refusals print `refused:<reason>` and exit `_EXIT_REFUSED`, as now. No file or user text is ever printed (module rule at `release.py:9`).
- FR-5. Remove the `assignees` parameter from `_is_allowed_actor`, `_label_channel` and `_comment_channel`; drop `assignees` from their call sites in `evaluate` (`stage_predicates.py:272-275`). `evaluate` keeps its `assignees` keyword only because it feeds `assignee_is_host_login` (line 300) and `cli.py:371`; the JSON output shape does not change.
- FR-6. `_is_allowed_actor` becomes the only approver policy; its docstring states: allowed means the numeric account id is in the approvers file; an assignee, a login string or a host-login match is not enough.
- FR-7. No change to `launch-level-guard.sh` (either copy), to the session record format, to approval row keys (`_APPROVAL_KEYS`) or to the approvers file format.
- FR-8. Docs, exact edits:
  - `docs/designs/issue-pipeline-fu1.md` section 4: add "Release protection" and "Approver rule" subsections with the stops and does-not-stop lists of section 5 below, the marker line `RELEASE-SEATBELT: the launch-level guard is a text match, not a control`, and the marker line `APPROVER-RULE: approvers file only`.
  - `docs/designs/issue-pipeline-guard-g2.md`: one paragraph that the guard is a seatbelt and `release-worker` now needs a recorded approval row.
  - `docs/user-guide/cli-groups.md:84`: note the four new `release-worker` options.
  - `docs/designs/issue-watcher.md` near line 142: one sentence that the approvers file is now the only source of approvers.
  - `docs/designs/sc-issue-launch-level-hook.md` line 174 mentions `release-worker`: reread it and update only if it shows the old one-argument form.
- FR-9. Migration note (in the PR body and fu1 section 4): before deploying, run `superclaude issue-pipeline stage-status` on each open plan-only issue; for any whose approver is not in the approvers file, add that person's numeric account id first. No row or file is rewritten.

## 3. Files to change

Source:
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/release.py`
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/cli.py` (lines 201-215 only)
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/stage_predicates.py` (lines 130-138, 145-153, 180, 192-199, 208-209, 272-275)

Docs: the four or five files in FR-8.

After editing under `src/`, run `make sync-dev` and `make verify-sync`. Nothing under `.claude/` is staged. Primitives under `src/superclaude/{commands,skills,agents}` do not name `release-worker` (grep found only the CLI, the guard and docs), so no primitive edit and no dual-surface path change is needed.

## 4. Tests that pin each choice

New tests in `tests/issue_pipeline/test_release.py` (real rows built with `approval_record.init_dir` and `record_create` under `tmp_path`, no GitHub):
- `test_release_with_approval_refuses_when_no_row_exists`: expects `ReleaseError("no-approval")` and no `.ok` file. Removing the FR-2 call makes it fail (the file appears).
- `test_release_with_approval_refuses_a_row_for_another_plan_hash`.
- `test_release_with_approval_refuses_a_revoked_row`: row moved with `record_mark(..., "revoked")`, expects `approval-revoked`.
- `test_release_with_approval_releases_on_a_recorded_row_and_is_idempotent`: first `released`, second `already-released`.
- `test_the_cli_verb_requires_the_four_approval_options`: invoking with only `SID --store` exits 2 (click usage error), no `.ok`.
- `test_the_cli_verb_refuses_without_a_row_with_a_closed_word`: output is exactly `refused:no-approval`.

Existing `test_release.py` cases keep calling `release.release` and stay unchanged. The CLI case at line 80 (`test_the_cli_verb_prints_closed_words_only`) calls the verb with only `--store` and must be rewritten with the four options and a real row.

Changes in `tests/issue_pipeline/test_stage_predicates.py`:
- `test_an_assignee_who_is_not_an_approver_is_refused_on_both_channels`: label event and approving comment by a login present in `assignees` only; expects `actor-not-allowed` and `author-not-allowed`, `approved` false.
- `test_a_comment_by_a_later_assigned_user_is_not_accepted`: comment at t1, then evaluation with that login in `assignees` and `approvers=()`; expects not approved. Same fixture with its account id in `approvers` expects approved (proves the file path still works, so the test cannot pass by refusing everything).
- Fixtures that rely on assignee acceptance must pass `approvers=` instead: audit lines 108, 203, 353, 461-473 and 517 (the grep shows `assignees=` there; I did not trace which depend on it). Existing `test_a_commenter_who_is_neither_assignee_nor_approver_is_ignored` (line 298) stays.

New `tests/issue_pipeline/test_release_docs.py::test_fu1_states_the_release_and_approver_limits`: reads `docs/designs/issue-pipeline-fu1.md` and asserts the two marker lines and the words "same login" are present. This pins decision (d) and the approver result in the docs.

Guard tests: no change. `tests/hooks/test_launch_level_guard_worker.py` lines 259-287 (the `release-worker` text-match cases) remain as the seatbelt's own pin. I add no test asserting a bypass works; the limit is pinned by the docs test.

## 5. What the result stops and does not stop

Stops:
- `release-worker` run before any approval row exists, after revocation, or for a different plan hash.
- A late-assigned user's old comment or label being counted.
- Plain-text `release-worker` and `issue-pipeline record-*` commands from a bound worker (unchanged guard).

Does not stop, under the one-login, one-OS-user limit (fu1 section 4, accepted):
1. A worker running Python that builds the module or `.ok` path at run time and creates the file directly (`os.open` on the sessions path). Needs (c).
2. A worker that forges an approval row through `approval_record` by a split name, then calls the verb. Needs (c).
3. A worker applying the approval label or posting `approved` as the same GitHub login. Closed only if the approver is a different account that is never the host login; keep the host account id out of the approvers file.
4. A worker editing the approvers file, if it is writable by the same OS user.
5. A worker running `issue-pipeline complete` by a built name (the guard text match covers it only as far as the match goes).
6. A coordinator passing the wrong issue: the session record holds only `worktree`, so the check does not bind a session to an issue. Binding needs a session-record format change, out of scope.

(c) shape, for the owner only: the worker runs as a different OS user, and the store (`~/.claude/state/launch-level/sessions`), the approvals directory and the approvers file are owned by the coordinator's user with mode 0700/0600. `release._real_dir` (line 34) requires the store owner to equal the caller, so the coordinator must be the one who runs `release-worker`. Infrastructure outside this repo; no code here is needed or attempted.

## 6. Risks and rollback

- R1: the old one-argument `release-worker` form is gone. Mitigation: no installed primitive uses it (grep), docs updated, usage error exit 2 is loud.
- R2: approvals from assignees outside the file stall at `awaiting-approval`. Mitigation: FR-9 pre-deploy check; fail closed; reason visible in `stage-status`.
- R3: `evidence` empty check could refuse valid rows if `record_create` allows none. Mitigation: FR-2 confirmation step.
- R4: false confidence. Mitigation: the docs markers and section 5 state the limits.
- Rollback: revert the PR. No persisted data changes: no row, session record, approvers file or guard script is rewritten, so a revert needs no migration. The two edits are independent and can be reverted separately (release check: `release.py` and `cli.py`; approver rule: `stage_predicates.py` and its tests).

## 7. Extension seams (kept, not built)

- `release_with_approval` is the single place a later session-to-issue binding or a second-account signature check slots in.
- `_is_allowed_actor` is the single approver policy; a later timeline-based rule replaces its body only.
Nothing else is added: no config key, no new module, no new row field.

## 8. Confidence and open questions

- Confidence in (b) plus (d) and approvers-file-only: about 85%. Lowest part: whether the owner is in the approvers file on the live host (UNVERIFIED; FR-9 checks it).
- Owner question: does the owner want the approvers-file-only rule or the documented current rule? This spec recommends the former.
