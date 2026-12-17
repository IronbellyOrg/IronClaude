---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-171521
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Whole-run draft guard for `/sc:pr-submit --monitor 3` (issue 1047)

Source: ./source.md
Goal: A guarded run (`--monitor 3`, `--merge-guard draft`) creates its pull request as a draft, holds it as a draft until one verified final release decision marks it ready, waits one bounded post-ready window, and on every other exit leaves the draft held and reports the live state; the skill never merges.

## Constraints

- Python work uses UV only: `uv run pytest <path> -v`, never bare `python`, `python -m` or `pip`.
- Edit primitives under `src/superclaude/` (commands, skills, refs) and docs under `docs/`, then run `make sync-dev`. Stage only the `src/` and `docs/` side. Never stage anything under `.claude/` (only `.claude/settings.json` is tracked) and never use `git add -f` on a `.claude/` path.
- `src/superclaude/pr_submit/merge_guard.py` stays a pure decision core: no I/O, imports only `__future__`, `re`, `dataclasses`, `enum` and `.conflicts`, and no line may contain the words `gh` or `git` (test at `tests/pr_submit/test_merge_guard.py`, search for `test_module_has_no_version_control_or_hosting_command_word` and `test_module_imports_only_the_allowed_modules`). No docstring line may start with `from ` or `import ` at column 0.
- `tests/pr_submit/test_static_grep.py` holds a second purity set: `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` (all under the skill folder or `src/superclaude/pr_submit/`) must contain zero `gh` or `git` tokens, so any sentence added to those files avoids both words; `refs/review-retrigger.md`, `refs/merge-guard.md` and `refs/thread-reply.md` are outside that set but every `gh` line in them stays repo-scoped.
- No new run-log event type (the enum in `src/superclaude/pr_submit/models.py` stays at 45 members), no new `MonitorState`, no FSM transition, no change to `src/superclaude/pr_submit/fsm.py` or `src/superclaude/pr_submit/loop_guard.py`, and one round counter only.
- The skill never merges, never enables auto-merge and never asks for a merge: no `gh pr merge`, no `--auto`, no `--admin` in `src/superclaude/skills/sc-pr-submit-protocol/`.
- Levels 0 to 2 and `--merge-guard off` make no draft or ready call, post no initial trigger and add no `--draft`; a draft that a person owned before the run is never marked ready by the run.
- Installed primitives (the skill, its refs, the command file) never tell an agent to read or verify another primitive through a `src/superclaude/...` path; maintainer notes about editing this repository are the only exception.
- The disposable-pull-request probe (rows D1 to D8 of the source) is the owner's step and is not run by this plan. Every probe cell ships as `unknown`, and the pull request body states that release gates G4 and G5 (reviewer and CI behaviour on a draft and on a ready transition) stay unverified.
- Line numbers quoted in a task come from a read made while the design was written and drift: re-locate each by its quoted text before editing.
- Pull requests target `IronbellyOrg/IronClaude` only, through `/sc:pr-submit --monitor 3`; this plan opens none.

## Phase 1: Core decisions in the pure module

## Task 1: Add the run cycle, fold fields, create-time reconcile and engage changes to merge_guard.py

Edit `src/superclaude/pr_submit/merge_guard.py` and `tests/pr_submit/test_merge_guard.py`. Source sections 4.1, 4.2 and 4.6.

Add the constants `RUN_CYCLE = "run"`, `PURPOSE_CREATED_DRAFT = "created_draft"`, `PURPOSE_FINAL = "final"`, `PURPOSE_POST_READY = "post_ready"` and `POST_READY_OUTCOMES` (clean, findings_fixable, findings_capped, pending, head_moved, auto_merge_armed). Add the member `GuardAction.POST_READY_WINDOW = "post_ready_window"`.

Extend `_new_record` and the fold (`fold_draft_guard`, `_fold_requested`, `_fold_settled`) with six fields and the rules of source section 4.2: `expected_head` (the first request's `expected_head`, then the `target_sha` of every later `push_completed`, any kind), `release_cause` (on a confirmed settle to ready, the `purpose` of the request with the same `idempotency_key`, kept in a local `purposes` dict passed beside `pending`; else the settle's own `cause`), `run_owned` (set on a confirmed settle to draft; cleared by a `skipped` settle that is not `not_applied`), `ready_calls` (a confirmed ready with `changed` true, plus a resolved failed ready attempt counted as landed), `progress_since_ready` (false on a counted ready, true on a `push_completed` whose `kind` is not `sync`; an absent kind means `fix`) and `redraft_pending` (true on a failed settle to draft while `run_owned` and `release_cause` is `final`; false on a confirmed settle to draft). The fold stays a single pass.

Add the first case of `_reconcile`: a dangling request with purpose `created_draft` and `original_is_draft` false, a live read showing a draft and zero observed transitions since the baseline, returns `RECONCILE` with reason `created_draft_confirmed` and cause `created_draft`; any other reading falls to the existing cases.

Change `guard_status`: no guard record with the guard on (mode draft, ordinal 3) returns `unavailable`. Change `engage_decision`: row 7 returns `NOOP already_held` when the held cycle id is `run` (never `REBIND`); add row 6a (between rows 6 and 7) `NOOP finalized` when the phase is `released` and `release_cause` is `final`; split row 6 so that `release_pending` with `owned_draft` stays `RETRY_RELEASE`, `release_pending` with `run_owned` and `redraft_pending` returns `HOLD redraft_pending`, and any other `release_pending` stays `HOLD ownership_unproven`. Leave `release_decision` and `resume_decision` untouched in this task.

Update the existing tests that assert the old `guard_status` mapping for a missing record (`test_guard_status_mapping`, `test_failed_engage_reports_unavailable` in `tests/pr_submit/test_merge_guard.py`; re-locate by name) and add tests for: each new fold field (including `release_cause` surviving a settle with cause `resume_reconciled`), `fix_cycle_id` still refusing to mint `run`, the `_reconcile` created-draft case and its fall-through, `guard_status` for no record, engage row 7 with held id `run` and caller ids `run`, `fix-1` and `ci-1`, engage row 6a and the split row 6.

Covers: REQ-1047001, REQ-1047003, REQ-1047008, REQ-1047009

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard.py -v` passes, including the two existing purity tests (no `gh` or `git` word on any line, imports within the allowed set).
- A hand-built event list with a created-draft request and settle folds to phase `held` with `owned_draft`, `run_owned` and `expected_head` set; adding a final ready request and a settle with cause `resume_reconciled` gives `release_cause == "final"` and `ready_calls == 1`.
- `engage_decision` with a guard held under `run` returns `NOOP already_held` for caller ids `run`, `fix-1` and `ci-1`, and `REBIND` is still returned for a guard held under another id (old logs).
- `guard_status(None, "draft", 3)` returns `unavailable`; `guard_status(None, "off", 3)` and a ordinal below 3 still return `off`.
- `src/superclaude/pr_submit/merge_guard.py` still contains `release_decision` and `resume_decision`, and no caller outside this file's tests changed behaviour yet.

## Task 2: Add the final release, checkpoint and post-ready decisions to merge_guard.py

Depends on: Task 1

Edit `src/superclaude/pr_submit/merge_guard.py` and `tests/pr_submit/test_merge_guard.py`. Source sections 4.3, 4.4 and 4.5.

Add the frozen dataclass `FinalEvidence` with the ten fields of source section 4.3, each defaulting to `None` (`reviews_unanswered`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `pushes_unconfirmed`, `security_review`, `ci_green_sha`, `ci_vacuous`, `final_head_reviewed`, `unverified_medium_plus_count`; the last two are disclosure only and never gate).

Add `final_release_decision(*, mode, ordinal, guard, read, evidence)`: no cycle id, `_inert(mode, ordinal, RUN_CYCLE)`, and the 16 ordered rows of source section 4.3 (first match wins; reasons exactly as written there: `finalized`, `off`, `not_held`, `guard_unsettled`, `ownership_unproven`, `read_failed`, `pr_not_open`, `timeline_unreadable`, `user_override`, `auto_merge_armed`, `<field>_unknown` and `ci_green_sha_unknown`, `push_unconfirmed`, `redraft_without_progress`, `review_pending`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `head_mismatch`, and `RELEASE` with cause `final`). It takes no round or cap input. `GuardAction.RELEASE` is returned from this one function only.

Add `checkpoint_decision(*, mode, ordinal, guard, read)` with the 7 rows of source section 4.4; it returns only `NOOP`, `HOLD`, `SKIP_USER_OVERRIDE` or `HALT_PR_NOT_OPEN`, and never `NOOP` for a guard in phase `engage_pending` or with an unsettled request.

Add `post_ready_outcome(*, auto_merge_armed, head_moved, findings, rounds_left, pending)` (any `None` input gives `pending`; precedence auto_merge_armed, head_moved, findings fixable or capped by `rounds_left`, pending, clean) and `post_ready_decision(*, guard, read, outcome)` with the 10 rows of source section 4.5 (an outcome other than `clean`, including an unknown string, ends in `ENGAGE` with reason `post_ready_<outcome>` and cause `post_ready`; `failed_mutations >= 2` gives `HOLD redraft_failed`).

Add tests, one per row of each table, plus: each required evidence field set to `None` in turn, each failing value in turn, the `ci_green_sha` corners (empty, different from the expected head, `ci_vacuous` true with no SHA), a clean run at the highest round count releasing, a second release with no non-sync push since the last ready holding `redraft_without_progress`, the security stream `pending` and `unobservable` holding, and a test that reads the module source and asserts `GuardAction.RELEASE` appears in exactly one function.

Covers: REQ-1047002, REQ-1047004, REQ-1047006, REQ-1047007

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard.py -v` passes with the new rows and the unchanged purity tests.
- `final_release_decision` returns `RELEASE` only when the read is an open, owned, unchanged draft with no foreign toggle, no armed auto-merge, every required evidence field present and clean, `read.head_sha == guard["expected_head"]` and the CI proof equal to that head (or `ci_vacuous` true); every other input returns the HOLD, SKIP, HALT or NOOP of its row.
- `checkpoint_decision` never returns `GuardAction.RELEASE`, and returns `HOLD guard_unsettled` for phase `engage_pending`.
- `post_ready_outcome` returns `pending` when any input is `None`, and `post_ready_decision` returns `NOOP clean` for a clean outcome and never returns `RELEASE`.
- The single-release-site test passes: it reads the module source and asserts that `GuardAction.RELEASE` is returned from `final_release_decision` and from no function other than `final_release_decision` and the old `release_decision`, which Task 11 removes and then tightens this test to `final_release_decision` alone.

## Task 3: Add the post-ready resume rows, package exports and the run-cycle trigger exclusion

Depends on: Task 1, Task 2

Edit `src/superclaude/pr_submit/merge_guard.py` (`resume_decision`, `__all__`), `src/superclaude/pr_submit/__init__.py` (the `from .merge_guard import (...)` block near lines 74-92 and the `__all__` list near lines 192-195; re-locate by text), `src/superclaude/pr_submit/run_log.py` (the `REREVIEW_REQUESTED` branch of `rebuild_state`, near lines 251-257) and the tests `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_run_log.py`. Source sections 4.1, 4.6, 5.2 and 5.6.

In `resume_decision` add, after row 3 (the reconcile row), row 3a: phase `released` with `release_cause == "final"` returns `POST_READY_WINDOW` with reason `finalized_resume`; and row 3b: phase `release_pending` with `run_owned` and `redraft_pending` returns `POST_READY_WINDOW` with reason `redraft_resume`. Leave row 4 and the existing keyword arguments unchanged in this task.

Export the new names from `merge_guard.__all__` and `pr_submit/__init__.py`: `RUN_CYCLE`, `FinalEvidence`, `final_release_decision`, `checkpoint_decision`, `post_ready_decision`, `post_ready_outcome`, `PURPOSE_CREATED_DRAFT`, `PURPOSE_FINAL`, `PURPOSE_POST_READY`, `POST_READY_OUTCOMES`. Keep `release_decision` exported until Task 11.

In `run_log.py`, make the `rereview_request_count` fold skip an event whose `cycle_id` equals the string `run` (import `RUN_CYCLE` from `.merge_guard`, which `run_log.py` already imports `fold_draft_guard` from). An event without `cycle_id` still counts once, as today.

Add tests: resume rows 3a and 3b (and that rows 1, 2 and 3 still win first); the exports; in `tests/pr_submit/test_run_log.py`, an event stream with `rereview_requested{cycle_id:"run", reviewer:"augment"}` and `{cycle_id:"run", reviewer:"codex"}` leaves `rereview_request_count` at 0 while a `fix-1` cycle with two reviewers still counts 1.

Covers: REQ-1047005, REQ-1047009

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard.py tests/pr_submit/test_run_log.py -v` passes.
- `from superclaude.pr_submit import final_release_decision, checkpoint_decision, post_ready_decision, post_ready_outcome, FinalEvidence, RUN_CYCLE` works.
- `RunLog.rebuild_state()` on a log holding two `run` triggers reports `rereview_request_count == 0`, and on a log with one `fix-1` cycle posted to two reviewers reports 1.
- `resume_decision` on a guard in phase `released` with `release_cause == "final"` and no pending request returns `POST_READY_WINDOW`, and on a guard in `release_pending` with `run_owned` and `redraft_pending` returns `POST_READY_WINDOW`.

## Phase 2: Helper script

## Task 4: Add classified errors and head confirmation to set-draft-state.sh

Edit `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` and extend `tests/pr_submit/test_set_draft_state.py` (the file exists). Source section 6.1.

Keep the single-line JSON contract, the `OPEN` precondition, the short-circuit when the PR is already in the target state (a `changed:false` answer and no mutation), and idempotency. Capture the stderr of the mutation (the two `gh pr ready` calls, near lines 114 and 116) and of the read (`fetch_view`, near line 69) instead of discarding it. Add two fields to every `--to` and `--read` JSON line: `error_class`, one of `rate_limited`, `permission`, `auth`, `not_found`, `unknown` (null when `ok` is true), chosen by a case-insensitive match of the captured text (rate limit; resource not accessible, or must have write or admin; bad credentials or authentication; not found or 404; anything else), and `detail`, the first 300 characters with control characters collapsed to spaces (null when none). Add an optional argument `--expect-head <sha>` valid with `--to`: after the mutation and the verify read, add `head_matches` (`true`, `false`, or `null` when the flag is absent); a `false` keeps `ok` true because the state was reached. A non-zero mutation answer never proves the mutation did not land, so `mutation_failed` and `verify_failed` stay as they are.

Extend the existing fake-`gh` tests in `tests/pr_submit/test_set_draft_state.py` with: one stderr sample per `error_class`, `detail` truncation to 300 characters, `--expect-head` with a match and with a mismatch, the unchanged short-circuit, and an unchanged `--read` line shape apart from the two new fields.

Covers: REQ-1047004, REQ-1047009

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_set_draft_state.py -v` passes with the new cases.
- A failing `gh pr ready` whose stderr contains "rate limit" yields `ok:false`, `error:"mutation_failed"`, `error_class:"rate_limited"` and a non-empty `detail` no longer than 300 characters.
- A successful `--to ready --expect-head <sha>` where the PR head differs prints `ok:true`, `changed:true`, `head_matches:false`; without the flag it prints `head_matches:null`.
- The script still contains no merge command and every `gh` call still carries `--repo "$REPO"` or a `repos/${REPO}/` path.

## Phase 3: Test driver and scenarios

## Task 5: Extend the Guarded driver with the whole-run operations

Depends on: Task 3, Task 4

Edit `tests/pr_submit/test_merge_guard_scenarios.py` only (the `Guarded` class near line 43 and the module helpers near lines 358-392). Source sections 5.1, 5.3, 5.4, 5.5 and 6.4.

Add to `Guarded` (keeping every existing method so the current tests still run): `create_draft()` (one `--read`, then the `created_draft` request and the confirmed settle with `changed:false`, `expected_head` taken from the read), `checkpoint()` (reads and calls `checkpoint_decision`), `evidence(**overrides)` (builds a `FinalEvidence` from the fake run log with one helper that follows the table of source section 6.4; each field can be overridden to `None` or a failing value), `final_release(**overrides)` (reads, builds the evidence, calls `final_release_decision`, and on `RELEASE` writes the ready request with `purpose:"final"`, a watermark and an absolute deadline, calls the fake script with `--to ready --expect-head`, and settles), `post_ready(outcome)` (calls `post_ready_decision` and on `ENGAGE` writes the draft request with `purpose:"post_ready"` and settles) and a `decide_resume()` variant that passes no `applied_edits`, `target_sha` or `cycle_id`. Extend the fake `gh` script of the fixture (`fake_gh`) so `--to` accepts `--expect-head` and so a test can queue a `mutation_failed` or `verify_failed` answer and a changing head.

Add a short smoke test for each new method (create then fold shows `held` and owned; checkpoint on a held draft is `NOOP held_ok`; a final release with every fact clean marks ready once; `post_ready("findings_fixable")` re-drafts and the fold shows `held` again).

Covers: REQ-1047001

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes, with every pre-existing scenario still passing unchanged.
- The new smoke tests show: a created PR folds to phase `held` with `run_owned`; a final release with clean evidence makes exactly one ready call; a re-draft after the window restores phase `held`.
- `Guarded.final_release` with any one evidence field overridden to `None` makes no ready call and returns a HOLD whose reason is `<field>_unknown`.

## Task 6: Move the existing scenarios from the per-cycle release to the held-from-create model

Depends on: Task 5

Edit `tests/pr_submit/test_merge_guard_scenarios.py`. Source sections 3.1, 5.1, 5.3 and 5.6. Every scenario that calls `run.release(...)`, `full_cycle` (near line 382) or `decide_resume` with `applied_edits` or `target_sha` is rewritten so it no longer expects a per-cycle release; none of them may call `release_decision`.

Rewrite these tests by name: `test_guard_modes_ordinals_and_resume_authority`, `test_attach_and_create_preserve_preexisting_draft`, `test_guard_engages_at_routed_finding_once_per_cycle` (now: the guard engages once at create and a fix cycle makes only checkpoints and no second engage), `test_acceptance_trace_event_order` (the new order: create, read, request, settle, then cycle events with checkpoints, then final request and settle), `test_guard_releases_only_after_publication_or_zero_edit_proof` (now: a push or a zero-edit cycle alone never releases; only the final decision does), `test_guard_holds_on_unpublished_or_uncertain_exits`, `test_guard_release_failure_retries_once_and_reports` (now through `final_release` and the D-RETRY sequence of source section 5.4 step 4), `test_guard_external_toggle_and_roundtrip_disable`, `test_guard_missing_timeline_or_ambiguous_intent_never_readies`, `test_guard_crash_boundaries_and_push_recovery_abc` (resume rows now call the checkpoint at row 4), `test_guard_closed_merged_or_moved_head_forbids_mutation`. Keep `test_guard_engage_failure_blocks_edits` and `test_guard_script_contract_scoping_and_legacy_fold` (adjust only the helper calls). Keep `test_guard_rebinds_a_held_guard_to_the_next_cycle` for a guard held under an id other than `run` (old logs) and add the assertion that a guard held under `run` never rebinds.

Covers: REQ-1047001, REQ-1047003

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes.
- `grep -n "release_decision\|\.release(" tests/pr_submit/test_merge_guard_scenarios.py` prints nothing except the retained old-log rebind test, which names `release_decision` only if it must; otherwise nothing.
- Every scenario that ends without a final release asserts that no ready call was made (the existing `ready_calls` helper near line 358) and that the fold's phase is still `held`.
- A scenario with a zero-edit cycle and one with a confirmed push each assert the PR is still a draft afterwards.

## Task 7: Add the new driver scenarios for bound, crash, window and exit statuses

Depends on: Task 6

Edit `tests/pr_submit/test_merge_guard_scenarios.py`. Source sections 5.1, 5.4, 5.5, 5.6 and 6.5.

Add scenarios, each driving the `Guarded` fake and asserting the fake script's recorded calls and the folded guard: the ready-call bound `ready_calls <= 1 + push_count` with reviewers that always produce a finding, on the auggie-fallback path (the single fallback push) and on a CI-fix path, ending with the PR a draft; a lost create response resolved by branch lookup with no second create, and a draft found with no guard record treated as human-owned and never readied; a crash between the two ownership appends reconciled to `held` and owned by the created-draft case; an unreadable timeline during the post-ready window retried with backoff inside the deadline and then ending `terminal_halted` with the ready, not clean, not re-drafted line; a window finding that re-enters wave 2 at `S2_CLASSIFY` and a clean window that sends `clean`; no configured reviewer responding, ending with the draft held and status `terminal_augment_no_response`; attach to a ready PR (engage first, before the plan gate), attach to a human-owned draft (never readied), and levels 0 to 2 and `--merge-guard off` with zero draft or ready calls and zero initial triggers; a person marking the PR ready or draft mid-run (stand down, no further mutation) and a merge or close (`HALT_PR_NOT_OPEN`); the exit-status table of source section 6.5, one case per row, including `findings_capped`, `pending`, `head_moved` and `auto_merge_armed` outcomes that re-draft and the matching terminal status; resume inside the window with the persisted watermark and deadline making zero ready calls, and resume after a terminal event being read-only.

Covers: REQ-1047002, REQ-1047003, REQ-1047004, REQ-1047005, REQ-1047006, REQ-1047008, REQ-1047009

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_scenarios.py -v` passes.
- The bound scenario shows at most `1 + push_count` ready calls on each of the three paths and ends with the fake PR a draft.
- No scenario ends `terminal_clean` while a ready call failed, was unconfirmed, or a started review is unanswered.
- The scenario for levels 0 to 2 and `--merge-guard off` records zero calls to `set-draft-state.sh --to` and zero initial trigger comments.
- The window scenario with an unreadable timeline never calls the re-draft and never reports clean.

## Phase 4: Protocol prose and its pin tests

## Task 8: Rewrite refs/merge-guard.md to the whole-run contract and update its pin tests

Depends on: Task 3, Task 4

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and `tests/pr_submit/test_merge_guard_protocol.py` (the tests named below; re-locate by name). Source sections 3.1, 5.1 to 5.7, 6.1 to 6.5 and 7.

Rewrite the ref: the title and intro (hold from create or attach until the verified final checkpoint; the split of duties stays); section 1 (the five steps of every mutation and the event table, adding the fields `purpose`, `expected_head`, `watermark` and `deadline` of the ownership and ready requests, and the idempotency key note for cycle `run`); section 2 (engage at create or attach: the create path of source section 5.1, the attach path, the crash-window table, levels 0 to 2 and `--merge-guard off`); section 3 (pre-push, unchanged); section 4 replaced by Checkpoint (the four sites and the answer table of source section 5.3), Final release (Wave 8b disposition replies, evidence, decide, the ready call and the D-RETRY rule of source section 5.4) and Post-ready window (source section 5.5); section 5 (foreign toggle and unreadable timeline, adding the window cases); section 6 (exit report: the `merge_guard` values, the new `merge_guard_live`, `final_head_reviewed` and `unverified_medium_plus_count`, the statuses of source section 6.5, `unavailable` for a guard that never engaged, and the limits: no compare-and-set, a same-direction toggle during an uncertain call looks like the run's own, concurrent guard writers unsupported, a repository whose workflows skip drafts always holds so `--merge-guard off` is its path); section 7 (resume rows 1 to 9 with the new rows 3a and 3b of source section 5.6, taking the push kind from the dangling push record); and a new section with the probe table of source section 6.2 (every cell `unknown`, vendor notes labelled as documentation not observed) and the rules for `unknown` of source section 6.3. The ref must not name `release_decision` after this task, must name only core functions that exist in `merge_guard.py`, must use only reasons the module returns, and must keep every `gh` line repo-scoped and name no source path, python fence or line pointer.

Update these tests in `tests/pr_submit/test_merge_guard_protocol.py`: `test_the_ref_has_a_section_for_each_step` headings, `test_the_cycle_id_is_minted_only_in_the_engage_section`, `test_engage_names_the_trigger_and_once_per_cycle` (now: the ownership record at create or attach), `test_unpublished_or_uncertain_exits_leave_the_pr_draft_and_report_held`, `test_release_runs_after_publication_and_before_reply_resolve_and_retrigger` (replace with a test that the final release is the only release and runs after Wave 8b and the CI wait), `test_resume_runs_below_ordinal_3_and_with_the_flag_off_and_uses_published`, `test_every_core_function_the_ref_names_exists_in_the_module`, `test_every_action_name_in_the_tables_is_a_guard_action`, `test_every_reason_the_ref_names_is_returned_by_the_module`, `test_the_ref_lists_every_guard_status_value`, `test_the_calls_are_written_with_keyword_arguments_that_match_the_signature` (parametrize over `engage_decision`, `checkpoint_decision`, `final_release_decision`, `post_ready_decision`, `resume_decision`), `test_resume_row_4_sends_a_ci_cycle_to_the_ci_wait_and_not_to_the_re_trigger`, `test_resume_row_3_states_the_allowance_for_earlier_failed_mutations`, `test_the_engage_table_names_the_rebind_action_and_the_fold_wording`; add pins for the probe table values, the limits text, and the new resume rows.

Covers: REQ-1047001, REQ-1047002, REQ-1047003, REQ-1047004, REQ-1047005, REQ-1047006, REQ-1047007, REQ-1047008, REQ-1047009

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -v` passes for the ref tests (the SKILL.md, command and user-guide tests of that file are updated in Tasks 9 and 10).
- `grep -n "release_decision" src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` prints nothing.
- The ref names the Final release section as the only place where a ready call is made and states that the skill never merges.
- The probe table in the ref has one row each for Augment, Codex code review, Codex security review and CI, with every unprobed cell equal to `unknown`.
- The ref's fenced commands still start only with an allowed program or an existing script, and every `gh` line carries `--repo "$REPO"`.

## Task 9: Update SKILL.md and the write-verb classification keys

Depends on: Task 8

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `tests/skills/test_worker_contract.py` (`WRITE_VERB_CLASSIFICATION` entries for SKILL.md) and the SKILL.md tests of `tests/pr_submit/test_merge_guard_protocol.py`. Source section 7 (SKILL.md row), 5.1 to 5.5.

Before editing the `gh pr create` line, run `git fetch origin` and `git log origin/integration --oneline -- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: if issue 956 or the ruff Markdown reformat of issue 618 landed, rebase onto it first (the reformat lands before or after this work, never between its commits).

Edit by quoted text (the line numbers drift): the `--merge-guard` flag row (hold from the start of monitoring until the verified final checkpoint); the Wave 0 `gh pr create` bullet (conditional `--draft` at L3 with the guard on, and the L0 command unchanged; swap its key in the classification table); a new Wave 0 bullet placed before the head-binding bullet (create or attach engage: open the run log right after the PR number is known, the read, the ownership request and settle, and on `--pr <N>` the engage before the plan gate) that points to the ref instead of repeating it and contains no write verb; the Wave 0 merge-guard hook bullet and the Wave 1 bullet ("continue the run log opened in Wave 0"; the initial triggers right after `baseline_captured`, each posted with `scripts/retrigger-review.sh` and logged as `rereview_requested{cycle_id:"run"}`); the output table (new rows `merge_guard_live`, `final_head_reviewed`, `unverified_medium_plus_count`, and the `merge_guard` row); the `rereview_request_count` row (cycle `run` is not counted); the Wave 3 bullet (an unverified finding still consumes no round and still gets its disposition reply in the final disposition step); the Wave 6 bullet (the clause "an unverified or Low/Nit member gets no reply and no resolve" replaced; swap its classification key); the Wave 3 and Wave 8 merge-guard bullets (mint `fix-<n>` and `ci-<n>` ids only, run the checkpoint, never engage while held); the Wave 6 merge-guard bullet (pre-push read, then checkpoint after `push_completed`, no release; the order is checkpoint, reply and resolve, S5a re-trigger); the Wave 8 and Wave 8a bullets (Wave 8b disposition replies, the final release after the CI wait and the `mergeable` re-read, the post-ready window as a SKILL-owned `source=post_ready`, and the exit statuses). Keep new lines free of write verbs where possible; add a classification row for any new line that has one.

Update the pinned tests (re-locate by name) in `tests/pr_submit/test_merge_guard_protocol.py`: `test_the_wave0_bullet_is_flat_early_and_ungated`, `test_the_pinned_wave0_text_names_no_gate`, `test_the_wave0_check_fails_on_each_way_the_bullet_can_go_wrong`, `test_the_flag_row_follows_the_conflict_flag_and_matches_the_parser`, `test_the_output_row_lists_every_status_and_carries_the_l2_line_in_skill_md`, `test_the_wave_structure_has_one_guard_line_before_wave_1`, `test_the_new_skill_lines_name_no_gh_write_no_python_and_no_second_ref_rule`, `test_each_guard_bullet_is_gated_and_states_its_sentences`, `test_each_guard_bullet_test_fails_when_a_phrase_or_the_bullet_is_removed`, `test_the_wave3_bullet_is_not_an_unconditional_engage`, `test_the_wave6_bullet_puts_pre_push_before_release_and_release_before_the_rest` (now: pre-push, checkpoint, then reply, resolve, re-trigger), `test_the_wave8_text_names_the_ci_kind_and_the_ci_cycle_id`, `test_the_s5a_and_pre_push_sentences_are_byte_identical_to_the_recorded_text` (re-record only what the design changes).

Covers: REQ-1047001, REQ-1047005, REQ-1047007, REQ-1047008

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/pr_submit/test_merge_guard_protocol.py -v` passes, including `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries`.
- `grep -n "gh pr merge\|--auto\|--admin" src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints nothing.
- The Wave 0 `gh pr create` line carries `--draft` only for L3 with the guard on, and still carries `--repo "$REPO"`.
- The Wave 3 and Wave 8 guard bullets no longer contain the Medium-or-higher routed-finding trigger as the first-engage condition.
- The SKILL.md text states the final release happens once, after the CI wait and the `mergeable` re-read, and that every other exit leaves the draft held.

## Task 10: Update the other refs, the command file and the user guides

Depends on: Task 9

Edit `src/superclaude/skills/sc-pr-submit-protocol/refs/review-retrigger.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md`, `src/superclaude/skills/sc-pr-submit-protocol/refs/thread-reply.md`, `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, and the command and user-guide tests of `tests/pr_submit/test_merge_guard_protocol.py`. Source section 7.

In `refs/review-retrigger.md` (the INV-R1 paragraph near line 101) and `refs/loop-guard.md` (near lines 40 and 127) state that cycle `run` is excluded from `rereview_request_count`, and in `refs/review-retrigger.md` add the initial triggers posted while the PR is a draft. In `refs/state-machine.md` (the merge guard overlay near line 189) add one sentence: the post-ready window is SKILL-owned like the CI phase and adds no state or transition. `refs/state-machine.md` and `refs/loop-guard.md` are in the zero-token purity set of `tests/pr_submit/test_static_grep.py`: the sentences added there contain neither the word `gh` nor the word `git`. In `refs/thread-reply.md` add the disposition replies of source section 5.4 step 1 (fixed: cite the fix SHA; Low or Nit: "not changed: Low/Nit, report-only"; unverified: "not established: <what was checked>" and never "fixed"; resolve except a verified Medium-or-higher finding that was not fixed; threads written by people never gate). Rewrite the "Merge guard" section of `src/superclaude/commands/pr-submit.md` (near lines 81-94) to the whole-run contract: when the PR becomes a draft (at create or attach), when it becomes ready (only the final decision), the held outcomes, the unreadable-timeline rule, the post-ready window, and keep the sentence that release gates G4 and G5 stay unverified until the owner's disposable-PR run. In `docs/user-guide/commands.md` (the `--merge-guard` paragraph near line 517) and `docs/user-guide/flags.md` (the flag row near line 184) state the same contract plus the limits of source section 7: no compare-and-set, a same-direction toggle during an uncertain call looks like the run's own, concurrent guard writers unsupported, and a repository whose workflows skip drafts always holds so `--merge-guard off` is its supported path. Read the long `commands.md` line before editing it.

Update the tests (re-locate by name) `test_the_command_argument_hint_names_the_flag_after_the_conflict_flag`, `test_the_command_options_row_has_the_flag_default_and_off_line`, `test_the_command_flag_appears_in_the_hint_the_row_and_the_section_heading`, `test_the_command_section_states_default_on_clear_command_and_unverified_gates`, `test_the_command_clear_command_is_one_repo_scoped_fenced_line`, `test_the_user_guides_document_the_flag_the_clear_command_and_the_open_gate`, `test_the_state_machine_overlay_says_guard_phases_are_folded_values`.

Covers: REQ-1047003, REQ-1047004, REQ-1047007

Acceptance criteria:
- `uv run pytest tests/pr_submit/test_merge_guard_protocol.py -v` passes in full.
- The words "once per fix cycle" and the Medium-or-higher routed-finding trigger as a first-engage condition appear in none of the seven files edited here.
- `src/superclaude/commands/pr-submit.md` still states that release gates G4 and G5 are unverified, and the clear command `gh pr ready <N> --repo "$REPO"` appears as one repo-scoped fenced line.
- `docs/user-guide/commands.md` and `docs/user-guide/flags.md` describe the hold as lasting from create or attach to the final decision, and list the limits.

## Phase 5: Retire the per-cycle release and close out

## Task 11: Remove release_decision and the dead resume inputs, add the stale-text and no-merge tests, sync the dev copies

Depends on: Task 7, Task 10

Edit `src/superclaude/pr_submit/merge_guard.py`, `src/superclaude/pr_submit/__init__.py`, `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_merge_guard_protocol.py`. Source sections 4.6 and 7.

In `merge_guard.py`: delete `release_decision`; change `resume_decision` row 4 to call `checkpoint_decision` (phase `held` and the push landed, or `published` for an old log); remove the keyword arguments `applied_edits`, `target_sha` and `cycle_id` and their docstring text; rewrite the module docstring (lines 1-19) to the whole-run contract with no `gh` or `git` word and no line starting `from ` or `import ` at column 0; remove `release_decision` from `__all__` and from `src/superclaude/pr_submit/__init__.py` (the import and the `__all__` entry). In `tests/pr_submit/test_merge_guard.py` replace the `release` helper (near line 828) and every test that calls it, the resume helpers that pass the removed keywords (near lines 940 and 1122) and the section heading near line 596, with tests of `checkpoint_decision` and `final_release_decision` (the table of Task 2 already covers the rows; keep only what is still meaningful). Tighten the single-release-site test of Task 2 so the module source contains `GuardAction.RELEASE` as a return value in `final_release_decision` only. Update `test_resume_below_ordinal_3_reports_and_does_not_reconcile` and `test_only_a_failed_or_incomplete_read_halts_at_engage` in `tests/pr_submit/test_merge_guard_protocol.py` if they pass removed keywords.

Add two tests: one that fails when the old contract text ("once per fix cycle" or the Medium-or-higher routed-finding trigger as the first-engage condition) remains in `merge_guard.py`'s docstring or in any of the files edited in Tasks 8 to 10, and one that fails on `gh pr merge`, `--auto` or `--admin` anywhere under `src/superclaude/skills/sc-pr-submit-protocol/`.

Then run `make sync-dev` and stage only the `src/` and `docs/` side, with `.dev/tasks` staged as the repository rule says and nothing under `.claude/` except `.claude/settings.json`.

Covers: REQ-1047002, REQ-1047003

Acceptance criteria:
- `uv run pytest tests/pr_submit/ tests/skills/test_worker_contract.py -v` passes in full, as do `uv run ruff check src tests` and `uv run ruff format --check src tests`.
- `grep -rn "release_decision" src tests` prints nothing (scratch files under `.dev/` are outside this search and are accepted as broken).
- `make verify-sync` passes, and `git status --short` shows no path under `.claude/` staged other than `.claude/settings.json`.
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` has every hit justified against the allowed list of the repository's rule on installed primitives, and none was added by this plan.
- `final_release_decision` is the only function in `merge_guard.py` that can return `GuardAction.RELEASE`.
