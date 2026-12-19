---
title: "Requirements for issue 698: release-worker protection and approver rule"
base: variant-1-opus-architect.md
incorporated: variant-2-sonnet-refactorer.md, variant-3-haiku-qa.md, invariant-probe.md
adversarial_status: partial
---

<!-- Provenance: base = Variant 1 (architect). Incorporated from Variant 2 (refactorer), Variant 3 (qa) and the invariant probe (INV-001 to INV-010), per refactor-plan.md changes R-1 to R-14. Debate text is not copied. Code claims below are taken from the variant and probe texts; nothing was re-read in source by the merge. Nothing here has been run. -->

# Issue 698: release-worker protection and approver rule (requirements)

## Owner decisions

<!-- Source: Base (original), reworked per Change #R-9, #R-12, #R-13 -->

### Decision 1: how `release-worker` is protected

Chosen: option (b) plus (d). `release()` itself refuses unless a live approval row exists for the issue and plan hash, and the docs say plainly that the launch-level guard (the hook that blocks workers by matching command text) is a seatbelt, not a control. Option (a), widening the text match, is not built. Option (c), making the store unwritable for the worker's account, is the only real closure and is owner-run work outside this repo.

Why: the guard is a text match on a normalized string, and its own comment says "Best effort, not a control" and does not match names built from strings (`launch-level-guard.sh:451-454`, match at `:455`). Widening it only moves the line and needs two identical hook copies plus an independent review. Today `release-worker` never reads an approval row (`release.py:38-66`; `cli.py:201-215`). Under one login and one OS user, (b) does not stop a worker that can run its own Python. It does stop an early release by a coordinator mistake, a stale runbook, or a text-match miss that on its own writes the release file.

- Yes (b plus d, as written): `release-worker` needs four new options, the old one-argument form stops working (usage error, nothing released), and the docs state the limits.
- No (choose something else): this spec holds; say which of (a), (c) or (d) alone you want and the requirements are redrawn.

### Decision 2: how approvers are decided

Chosen: approvers file only. The assignee clause is removed from `_is_allowed_actor` (`stage_predicates.py:130-138`). Only a numeric account id in the approvers file approves, on both the label and comment channels. The pipeline also subtracts `approval_excluded_ids` from that set, as the watcher already does (R-9 below).

Why: `assignees` is read fresh at check time (`cli.py:351`), so an old comment becomes valid once its author is assigned. Freezing the assignee set needs a schema change. Reading assignment at event time needs a wider GitHub events read (`EVENTS_JQ` drops the assignee, `github.py:57-60`; whether it keeps assignment events is UNVERIFIED) and has a fallback that re-admits the shortcut under one login. The approvers file is already required (`cli.py:274`), holds immutable numeric ids, and needs no extra API call.

- Yes (approvers file only): being the issue's assignee no longer approves. Add your numeric id to the approvers file before deploy; an approver not in the file is refused (fail closed).
- No (keep and document the current rule): the assignee clause stays, the defect stays, the docs record it, and FR-8 to FR-10 are dropped.

### Decision 2a: excluded ids parity (R-9)

The watcher passes `excluded_ids=cfg.approval_excluded_ids` (`cycle.py:950`, `:1083`). The pipeline loads the raw approvers file (`cli.py:266-276`) and `evaluate` has no excluded-ids input (`stage_predicates.py:247-258`). Without parity, a shared account that is in the file but excluded stays an approver once the assignee clause goes.

- Yes (subtract excluded ids in the pipeline too): an id in both the file and `approval_excluded_ids` approves nowhere. If you rely on the old behaviour, that approval stalls at `awaiting-approval`.
- No (leave the pipeline reading the raw file): the pipeline and watcher disagree on who approves; this is named as a risk, not fixed.

### Decision 2b: later follow-up (R-13)

Plain text for you: "Only people on the approvers list can approve a plan; being the issue's assignee no longer counts, because anyone with triage rights can change the assignee after the fact. If you would rather keep assignees working, a later change can check who was assigned at the time of approval, but it needs a wider GitHub events read and tests, so I have not done it here."

- Yes (record "assigned at the time of approval" as a possible later change): a decision record under `.dev/issues/698/` names it; no code, no issue filed automatically.
- No (do not record it): the option is not kept visible.

## 1. Evidence summary

<!-- Source: Base (original) -->

- `release.release()` creates `sessions/<id>.ok` after checking only id shape, store ownership and that the record holds `worktree` (`release.py:38-66`). `release-worker` takes `session_id` and `--store` only (`cli.py:201-215`).
- Approval rows are written by `approval_record.record_create` (`approval_record.py:313`), keyed by (issue, stage, plan_hash) (`_approval_path`, `:132`). `record_show` (`:374`) raises `ApprovalError("no-row")` when absent and other errors for bad input (`bad-hash`, `bad-issue`, `bad-stage`, `row-invalid`). A row is a ready-made, plan-hash-bound record that the coordinator wrote an approval.
- `_is_allowed_actor` is called only at `stage_predicates.py:180` (label) and `:208` (comment), and `evaluate` only at `cli.py:344` and tests. Both channels share one policy.
- Callers of `release()`: `cli.py`, `tests/issue_pipeline/test_release.py`, `tests/hooks/test_launch_level_guard_worker.py:254`.

## 2. Requirements

### Release check

<!-- Source: Base (original), replaced per Change #R-1, #R-2, #R-3, #R-4, #R-6, #R-7 -->

- **FR-1.** `release.release()` takes required keyword-only `approvals_dir`, `issue` and `plan_hash`. The stage is fixed to `plan`. There is no unchecked sibling function: only `cli.py` and tests call `release()`, so a second function would leave the primitive importable unchecked.
- **FR-2.** After the existing session checks, `release()` reads the row with `approval_record.record_show(approvals_dir, issue, "plan", plan_hash)`. States `recorded`, `instructed` and `acked` pass. There is no empty-evidence refusal.
- **FR-3.** The row check runs before `.ok` handling, including before the `already-released` return. A refused call creates no `.ok`. A revoked row refuses even when `.ok` already exists, and the existing file is kept, not deleted. A repeat call with a valid row still returns `already-released`.
- **FR-4.** Closed refusal words, no file or user text echoed (module rule, `release.py:9`): `no-approval` (no row), `approval-invalid` (row invalid, or any other `ApprovalError`), `approval-revoked` (state `revoked`), `bad-approval-key` (bad issue or plan-hash shape). Every `ApprovalError` from the row check maps to one of these four.
- **FR-5.** `release()` refuses an approvals directory that is a symlink or not a directory, as `_locked` does for writes (`approval_record.py:101-105`); the read path never checks it. The refusal word is `approval-invalid`.
- **FR-6.** `release-worker` (`cli.py:201-215`) gains required `--approvals-dir`, `--issue` and `--plan-hash`, keeps `--store`, and calls only `release()`. Click validates `--plan-hash` as 64 lowercase hex and `--issue` as a positive integer. Missing or malformed options exit 2 (usage error, nothing released). Refusals print `refused:<word>` and exit `_EXIT_REFUSED` (1). There is no default for `--approvals-dir`; a default could point at the wrong watcher directory.
- **FR-7.** No lock is taken. The `release()` docstring and the docs state the sampling contract: authorization is sampled when the row is read; a revoke overlapping the release can lose; a revoke after release does not retract the release. A completed revoke before a later release attempt must refuse. If the owner wants a lock, the `approval_guard = _Guard` alias in `approval_record.py` is the cheap route; it is not built here.

### Approver rule

<!-- Source: Base (original), extended per Change #R-9 -->

- **FR-8.** Remove the `assignees` parameter from `_is_allowed_actor`, `_label_channel` and `_comment_channel`, and from their call sites in `evaluate` (`stage_predicates.py:272-275`). `evaluate` keeps its `assignees` keyword only because it feeds `assignee_is_host_login` (`:300`) and `cli.py:371`. The JSON output shape does not change.
- **FR-9.** `_is_allowed_actor` is the only approver policy. Its docstring states: allowed means the numeric account id is in the approvers file; an assignee, a login string or a host-login match is not enough.
- **FR-10.** In `_load_stage_inputs` (`cli.py:266-276`), subtract `config.approval_excluded_ids` from the approvers set, as the watcher does (`cycle.py:950`, `:1083`). An excluded id that is in the approvers file approves on neither channel. The pipeline and watcher then give the same approver set.
- **FR-11.** No change to `launch-level-guard.sh` (either copy), the session record format, approval row keys (`_APPROVAL_KEYS`) or the approvers file format.

### Documentation

<!-- Source: Base (original), reworded per Change #R-12, #R-14 -->

- **FR-12.** `docs/designs/issue-pipeline-fu1.md` section 4: add "Release protection" and "Approver rule" subsections with the stops and does-not-stop lists of section 5, the line `RELEASE-SEATBELT: the launch-level guard is a text match, not a control`, and the line `APPROVER-RULE: approvers file only`. Claim wording: the change closes the assignee shortcut and makes the `release-worker` command require a live approval row; direct creation of the `.ok` file by a same-user worker stays a seatbelt-level limit. Do not claim that a worker can no longer release itself.
- **FR-13.** `docs/designs/issue-pipeline-guard-g2.md`: one paragraph that the guard is a seatbelt and `release-worker` now needs a recorded approval row. `docs/user-guide/cli-groups.md:84`: the three new options and the closed refusal words. `docs/designs/issue-watcher.md` near line 142: one sentence that the approvers file is the only source of approvers.
- **FR-14.** `docs/designs/sc-issue-launch-level-hook.md:174` and `docs/designs/issue-pipeline-guard-g2-no-to.md` also name the verb. Reread both; edit only where the old form is shown, and use the full new command form.
- **FR-15.** Decision record under `.dev/issues/698/`: options a, b, c, d, the approver choice, and the follow-up of Decision 2b (needs `EVENTS_JQ` widened, `github.py:57-60`, and tests).

## 3. Files to change

<!-- Source: Base (original), extended per Change #R-9, #R-14 -->

Source:
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/release.py`
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/cli.py` (lines 201-215 for the verb; lines 266-276 for FR-10)
- `/home/coder/workspaces/worktrees/IronClaude/issue-698/src/superclaude/cli/issue_pipeline/stage_predicates.py` (lines 130-138, 145-153, 180, 192-199, 208-209, 272-275)

Docs: the files in FR-12 to FR-15. After editing under `src/`, run `make sync-dev` and `make verify-sync`. Nothing under `.claude/` is staged. Primitives under `src/superclaude/{commands,skills,agents}` do not name `release-worker` (grep found only the CLI, the guard and docs), so no primitive edit is needed.

## 4. Tests

<!-- Source: Base (original), reduced per Change #R-8; groups agreed in Round 2 -->

All offline, real rows built under `tmp_path` with `approval_record`, no live GitHub. Four groups. Each refusal case asserts no new release file and no approval-row mutation.

1. **`release()` matrix** in `tests/issue_pipeline/test_release.py`: no row (`no-approval`), recorded, instructed and acked (release; second call `already-released`), revoked (`approval-revoked`), revoked with `.ok` present (refused, file kept), bad approvals directory (`approval-invalid`), bad hash or issue (`bad-approval-key`). Removing the FR-2 call makes the no-row case fail, because the file appears. CLI cases: only `SID --store` exits 2 with no `.ok`; a missing row prints exactly `refused:no-approval` and exits 1, so usage errors and refusals are told apart. The existing CLI case at line 80 (`test_the_cli_verb_prints_closed_words_only`, calls with only `--store`) is rewritten with the new options and a real row; existing cases that call `release.release` get valid approval fixtures.
2. **Approver predicate** in `tests/issue_pipeline/test_stage_predicates.py`: an unlisted assignee is refused on both channels (`actor-not-allowed`, `author-not-allowed`, `approved` false); a listed approver passes; a comment at t1 followed by evaluation with that login in `assignees` and `approvers=()` is not approved, and the same fixture with its id in `approvers` is approved (so the test cannot pass by refusing everything). Parity case: an id in both the approvers file and `approval_excluded_ids` approves on neither channel. `test_a_commenter_who_is_neither_assignee_nor_approver_is_ignored` (line 298) stays.
3. **Guard end-to-end chain** in `tests/hooks/test_launch_level_guard_worker.py`: with no row, release refuses and implementation stays blocked; with a row, release succeeds and implementation is allowed. The `release-worker` text-match cases at lines 259-287 stay as the seatbelt's own pin. No test asserts that a string-built call is blocked or that a bypass works.
4. **Docs marker** in `tests/issue_pipeline/test_release_docs.py::test_fu1_states_the_release_and_approver_limits`: reads `docs/designs/issue-pipeline-fu1.md` and asserts the two marker lines of FR-12 and the words "same login".

Implementation step (not a test group): audit the fixtures in `tests/issue_pipeline/test_stage_predicates.py` at lines 108-109, 203-204, 298, 353-354, 461-473 and 517-518. Any that approve through the assignee must pass `approvers=` instead. Which ones depend on it has not been traced.

## 5. What the result stops and does not stop

<!-- Source: Base (original), extended per Change #R-5, #R-11, #R-12 -->

Stops:
- `release-worker` run with no approval row, after revocation, or for a different plan hash.
- A late-assigned user's old comment or label being counted, and an excluded id approving through the file.
- Plain-text `release-worker` and `issue-pipeline record-*` commands from a bound worker (guard unchanged).

Does not stop, under the one-login, one-OS-user limit (`docs/designs/issue-pipeline-fu1.md` section 4, accepted):
1. A worker running Python that builds the `.ok` path at run time and creates the file directly. Needs option (c).
2. A worker that forges an approval row through `approval_record` by a split name, then calls the verb. A row is the coordinator's record after its own check, not proof that a person approved. Needs (c).
3. A worker applying the approval label or posting `approved` as the same GitHub login. Closed only if the approver is a different account that is never the host login; keep the host account id out of the approvers file.
4. A worker editing the approvers file, if the same OS user can write it.
5. A worker running `issue-pipeline complete` by a built name (guard covers it only as far as the text match goes).
6. Supplied issue and hash are not bound to the session and not recomputed (`release.py:38-66`): a stale but active hash, or another issue's active row, satisfies the check, and the session record holds only `worktree`. Binding needs a session-record format change, out of scope.
7. `_real_dir` requires the store owner to equal the caller (`release.py:34`), which identifies an OS user, not coordinator versus worker sharing that user.
8. Authorization is sampled at row read (FR-7); revoking after release does not retract an existing release.

Option (c), for the owner only: the worker runs as a different OS user, and the store (`~/.claude/state/launch-level/sessions`), the approvals directory and the approvers file are owned by the coordinator's user with mode 0700/0600, and the coordinator runs `release-worker`. Infrastructure outside this repo; no code here attempts it.

## 6. Migration

<!-- Source: Base (original), extended per Change #R-10 -->

Before deploy, on the live host:
1. Run `superclaude issue-pipeline stage-status` on each open plan-only issue.
2. Confirm the owner's numeric account id is in the approvers file and not in `approval_excluded_ids`. Whether it is on the live host is UNVERIFIED until this is run.
3. For unreleased workers, inspect rows written under the old rule (a row does not record which rule accepted it, `approval_record.py:313-371`) and revoke inappropriate ones before dispatch resumes. Do not rewrite historical rows or claim they were revalidated.

No row, session record, approvers file or guard script is rewritten. Update every `release-worker` invocation to the new options. Put this text in the PR body and in fu1 section 4.

## 7. Risks and rollback

<!-- Source: Base (original), extended per Change #R-1, #R-6, #R-9, #R-10 -->

- R1: the old one-argument `release-worker` form is gone. Loud (exit 2), nothing released. No installed primitive uses it.
- R2: approvals that relied on assignment or on an excluded id stall at `awaiting-approval`. Fail closed; the reason shows in `stage-status`. Mitigation: Section 6.
- R3: false confidence. Mitigation: docs markers and Section 5.
- R4: pipeline and watcher approver sets diverge if FR-10 is declined (Decision 2a).
- Rollback: revert the PR. No persisted data changes, so no migration. The release check (`release.py`, `cli.py` verb) and the approver rule (`stage_predicates.py`, `cli.py:266-276`, its tests) are independent and can be reverted separately. Retain stores and approval history; never delete rows or release files as a rollback step.

## 8. Confidence and open items

<!-- Source: Base (original) -->

Confidence in (b) plus (d) and approvers-file-only: about 85%. Lowest part: whether the owner is in the approvers file on the live host (UNVERIFIED; Section 6 checks it). The `approval_guard` alias and the "assigned at the time of approval" rule are recorded, not built.
