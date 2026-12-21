# pr-submit Merge Guard and `--frozen-head`

This page describes two features of `/sc:pr-submit` for an engineer who maintains them: the merge guard (a whole-run hold of the pull request as a draft, issues 375 and 1047) and `--frozen-head` (a run that must not change the pull request head, issue 1276). The user-facing flags are in `docs/user-guide/flags.md` and `src/superclaude/commands/pr-submit.md`; the step-by-step protocol the agent follows is in `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and `SKILL.md`. That ref deliberately holds no source paths (`tests/pr_submit/test_merge_guard_protocol.py:112`), so this page is where the code is mapped.

Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Anything not read at the tag is marked `[UNVERIFIED]`.

## How the code is split

| Layer | File | Job |
|---|---|---|
| Decisions | `src/superclaude/pr_submit/merge_guard.py` | Pure functions; they only decide, no I/O. Imports only `enum`, `dataclasses`, `re` and `is_conflict_cycle` (`merge_guard.py:10-17,24-30`) |
| GitHub I/O | `src/superclaude/skills/sc-pr-submit-protocol/scripts/set-draft-state.sh` | The only caller of GitHub for draft state: `--read`, `--to draft`, `--to ready [--expect-head <sha>]`; one JSON line out; idempotent (`set-draft-state.sh:3-41`) |
| Orchestration | `SKILL.md` and `refs/merge-guard.md` | The agent reads, calls a decision function, appends the run-log event and performs the mutation (`merge_guard.py:10-13`; `merge-guard.md:11-19`) |
| State | `src/superclaude/pr_submit/run_log.py` | `rebuild_state()["draft_guard"]` is `fold_draft_guard(events)` (`run_log.py:24,206,364`) |
| Flags | `src/superclaude/pr_submit/fsm.py` | `--merge-guard {draft,off}` (default `draft`), `--frozen-head`, `--worktree` (`fsm.py:45,130-137`) |

The guard adds no state, transition or counter to the state machine. Its phases (`engage_pending`, `held`, `release_pending`, `released`, `disabled`) are values of the fold, not `MonitorState` members (`merge_guard.py:82-89`; `merge-guard.md:17-19`). Everything the module exposes is exported from `superclaude.pr_submit` (`src/superclaude/pr_submit/__init__.py:74-103`).

## When the guard acts

The guard acts only at `--monitor 3` (`_MIN_ORDINAL = 3`, `merge_guard.py:45,418-419`). The engage, final-release and checkpoint decisions start with the same inert test, first match wins (`merge_guard.py:488-495`; `post_ready_decision` has no such test and `resume_decision` applies it inline):

1. `--merge-guard off` gives `NOOP` with reason `mode_off`.
2. An ordinal below 3 gives `NOOP` with reason `ordinal`.
3. A conflict-merge cycle gives `NOOP` with reason `conflict_cycle`.

`--merge-guard off` also makes the skill print "Remediation is unprotected: --merge-guard off." once and make no draft-state call (`SKILL.md:241,327`).

`mode_off` does not disable the universal open check: the Wave 6 open check of `SKILL.md` (and step 10(d) of `refs/conflict-mechanical.md` before a sync push) still reads the PR state and the head branch on origin before every remediation push and halts with `pr_not_open`, whatever `--merge-guard` says.

## The lifecycle of a guarded run

```text
create or attach  ->  held (draft) ... checkpoints ...  ->  one final decision
                                                              |-- HOLD: stays a draft, run ends with the reason
                                                              `-- RELEASE: one ready call -> post-ready window
                                                                            |-- clean: ready
                                                                            `-- anything else: re-draft
```

### 1. Engage at create or attach

The PR is created with `--draft` (at `--monitor 3` with the guard on) or, with `--pr <N>`, converted to a draft before the plan gate (`SKILL.md:322-324`). The guard's own cycle id is the reserved `run` (`RUN_CYCLE`, `merge_guard.py:51`); `fix_cycle_id` never mints it (`merge_guard.py:48-50,142-152`). Fix and CI cycles get ids `fix-<n>` and `ci-<n>` which only label events.

`engage_decision` answers, first row wins: inert, `disabled`, read failed (`HALT_UNAVAILABLE`), PR not open (`HALT_PR_NOT_OPEN`), a pending release (`RETRY_RELEASE` or `HOLD`), already finalized, already held (`NOOP` `already_held`; a guard held under `run` never rebinds), unreadable timeline, foreign toggle (`SKIP_USER_OVERRIDE`), a PR that was already a draft before the run (`SKIP_ALREADY_DRAFT`, human-owned and never marked ready), else `ENGAGE` (`merge_guard.py:498-547`). `REBIND` exists only for old logs held under a per-cycle id (lines 527-534; `merge-guard.md:113`).

Every mutation runs five steps: read, decide, append `draft_guard_requested` (fsynced before the call), mutate, append `draft_guard_settled` (`merge-guard.md:21-30`). The request key is `guard:<run_id>:<cycle_id>:<to>:a<k>` (`merge-guard.md:57-60`). The request `purpose` is `created_draft`, `attach`, `final` or `post_ready` (`merge-guard.md:54`); `merge_guard.py:52-54` defines constants for three of them, and `attach` is written by the skill only.

### 2. Checkpoints

`checkpoint_decision` confirms the PR is still an open draft that nobody else toggled and never releases it; its only answers are `NOOP` (`held_ok`, `not_held`, or inert), `HOLD` (`guard_unsettled`, `read_failed`, `timeline_unreadable`), `SKIP_USER_OVERRIDE` and `HALT_PR_NOT_OPEN` (`merge_guard.py:666-681`). Four sites call it: the end of Wave 3, the Wave 6 pre-push head guard, after every `push_completed`, and the start of the Wave 8 CI wait (`merge-guard.md:164-168`).

Foreign toggles are found by counting: `classify_toggles` compares the draft and ready transitions on the PR timeline with the number the guard made itself, allowing slack for failed or unsettled calls, and checks the live `isDraft` against the phase. No actor identity is used, because one login serves the person and the agent (`merge_guard.py:454-480`). It returns `ok`, `foreign` or `unreadable`.

### 3. The final decision

`final_release_decision` is the only function that returns `GuardAction.RELEASE` (`merge_guard.py:598-676`). It takes no cycle id and no round or cap input (lines 598-605): a run that ended at the round cap, or with a reviewer that never answered, releases like a clean one. It is entered only when CI is clean on the newest commit and the Wave 8a `mergeable` re-read is not conflicting, whatever the review end was (`merge-guard.md:180-186`); a run that never reaches a clean CI (a halt, a timeout, a conflict, failing CI) never reaches it.

Order of the answers, first match wins (`merge_guard.py:616-676`):

1. Inert, already `released`, or `disabled`: `NOOP`.
2. An unsettled request: `HOLD` `guard_unsettled`. Ownership not proven (`owned_draft` is not true): `HOLD` `ownership_unproven`.
3. The shared read gate: read failed (`HOLD`), PR not open (`HALT_PR_NOT_OPEN`), unreadable timeline (`HOLD`), foreign toggle (`SKIP_USER_OVERRIDE`) (lines 572-585).
4. Auto-merge armed: `HOLD` `auto_merge_armed`.
5. Any required fact unknown (`None`): `HOLD` `<field>_unknown`. The required facts are `reviews_unanswered`, `rereview_pending`, `threads_blocking`, `threads_unanswered`, `pushes_unconfirmed`, `security_review` (outside its four values), the guard's `expected_head`, and `ci_green_sha` unless `ci_vacuous` (lines 635-652).
6. Then in order: unconfirmed pushes, a re-draft with no progress since the last ready call (`redraft_without_progress`), blocking threads, unanswered threads, and a head that differs from `expected_head` or a CI-green sha that differs from it (`head_mismatch`) (lines 653-666). Unanswered reviews, a pending re-review and a `security_review` that is not `answered` no longer hold.
7. Else `RELEASE` with reason `final` and cause `final`. Its `notes` name each missing review: `review_unanswered`, `rereview_pending`, `security_review_pending` or `security_review_unobservable` (lines 667-676); the skill prints them and posts one pull request comment.

`FinalEvidence.security_review` takes `answered`, `pending`, `unobservable` or `absent` (`merge_guard.py:63-65,567`). None of the four holds: `pending` and `unobservable` become a note on `RELEASE`, after the skill has waited a fresh `--timeout` for the answer. Any other value, or a value that cannot be hashed, holds as `security_review_unknown` (lines 645-646). `unverified_medium_plus_count` and `final_head_reviewed` are disclosure only and never gate. The facts are computed by the skill from the run log and one live read; the table of sources is `merge-guard.md:194-207`.

The ready call takes no head condition, so a push landing between the read and the call is detected afterwards, through `head_matches` of the `--expect-head` answer, not prevented (`merge-guard.md:333-336`). The number of ready calls in one run is bounded by 1 plus the push count (`merge-guard.md:231-233`).

### 4. The post-ready window

After a confirmed ready call the skill waits in a sub-wait that is not a state (`source=post_ready`, `merge-guard.md:235-239`). `post_ready_outcome` reduces its facts to one of the six values of `POST_READY_OUTCOMES`: `clean`, `findings_fixable`, `findings_capped`, `pending`, `head_moved`, `auto_merge_armed` (`merge_guard.py:55-62`). Precedence: any unknown input gives `pending`; then `auto_merge_armed`, then `head_moved`, then findings (`findings_fixable` while rounds are left, else `findings_capped`), then `pending`, else `clean` (lines 684-704).

`post_ready_decision` then answers: `NOOP` for `clean` (unless an earlier re-draft landed and its settle failed), for a guard that did not make a final release or does not own the draft, and for a live draft with no pending re-draft; the read gate; `HOLD` `redraft_failed` after two failed draft calls on a PR that is still ready; otherwise `ENGAGE` with reason `post_ready_<outcome>` and cause `post_ready`, which re-drafts the PR (lines 707-739). Only `clean` leaves the PR ready. The exit statuses are in the table at `merge-guard.md:315-327`.

### 5. Resume

`resume_decision` has nine numbered rows, with two sub-rows 3a and 3b (`merge_guard.py:794-851`): no guard record; ordinal below 3 or guard off while a guard is held (`REPORT_HELD`, no mutation); an unsettled request (`RECONCILE` through `_reconcile`, lines 760-791); a finalized run (`POST_READY_WINDOW`, zero ready calls); a pending re-draft (`POST_READY_WINDOW`); a landed or published push (runs the checkpoint); a not-landed push while held (`NOOP`); an ambiguous remote tip (`HOLD`); a pending release (`RETRY_RELEASE` or `HOLD`); and, when no row matches, the fall-through row 9 (`NOOP`, reason `nothing_to_do`, line 851). A resume never marks the PR ready; only the final decision does (lines 808-811).

### 6. What the report says

`guard_status(guard, mode, ordinal)` is the `merge_guard` output field: `off`, `released`, `held`, `user_override` or `unavailable` (`merge_guard.py:422-446`). Every exit also prints `merge_guard_live`, the live read, first when the two disagree (`SKILL.md:283-284`; `merge-guard.md:301-304`). Every exit that made no confirmed final release leaves the PR a draft and reports `held` with the clear command `gh pr ready <N> --repo "$REPO"` (`merge-guard.md:135-140,308-313`).

### Limits stated by the design

- A draft is a workflow barrier, not a lock, and whether a draft is non-mergeable on every repository is unverified (`merge-guard.md:6-9,432-433`).
- Whether Augment starts a review on a draft, or when it comes out of draft, is `unknown` in the probe table; Codex starts one on a comment trigger and not on the ready call (`merge-guard.md:391-396`). The cells are data: changing one is a documentation edit.
- A CI-fix loop has no code bound; the only bound is the prose rule of `refs/ci-poll.md` (`merge-guard.md:337-340`).
- A repository whose workflows skip drafts always holds; `--merge-guard off` is its supported path (`merge-guard.md:336-337`).
- Concurrent guard writers on one PR are unsupported (`merge-guard.md:335-336`).

## `--frozen-head`

Purpose: run a pull request through review and report without changing it. It exists for a promotion or release PR whose head is a tested commit (`commands/pr-submit.md:58`). The release pipeline uses it for the staging-to-release PR and the merge-back PR (`src/superclaude/skills/sc-release-protocol/scripts/release.sh:537`; [Release pipeline](release-pipeline.md)).

### What the flag changes

| Where | Effect | Evidence |
|---|---|---|
| Argument parsing | `monitor = min(monitor, 1)` (0 stays 0) and `conflict_max_tier = 0` | `src/superclaude/pr_submit/fsm.py:49,161-163` |
| The run configuration | `RunConfig.frozen_head`; `_effective_ordinal` returns `min(monitor_ordinal, 1)` and every gate reads that value | `fsm.py:1018-1027,1087,1185` |
| The end report | `_proposal` returns `FROZEN_HEAD_REPORT` instead of `"fix these? y/n"` | `fsm.py:55-62,1030-1032` |
| Wave 0 | The plan gate is skipped, because the commits of a promotion were gated when they entered the development branch | `SKILL.md:328` |
| Wave 8 | CI is waited for only when the review outcome arms it (`should_arm_ci_wait`); a run that ends `proposed` with verified findings does not wait | `SKILL.md:328`; `commands/pr-submit.md:58` |

The flag adds no state, gate or override (`refs/state-machine.md:95-100`). The code has two clamps (parsing and `_effective_ordinal`); the prose in `SKILL.md:328` tells the agent to apply the clamp before any wave and use the clamped values in the skill and every ref.

### What a frozen run never does

At any `--monitor` value: edit, commit, push, reply, resolve, re-trigger a reviewer, toggle draft state, or merge the base into the PR head (`SKILL.md:376`; `refs/state-machine.md:97-99`). Because the ordinal is 1, the merge guard is inert for the whole run (`merge_guard.py:419,491-492`), the create path does not add `--draft` (it does so only at level 3 with the guard on, `SKILL.md:322`), and no conflict tier above 0 is allowed. The run still arms, polls both reviewers, classifies, verifies, diagnoses with `/sc:troubleshoot` and reports (`SKILL.md:328`).

### Report fields

A frozen run reports `status` and `run_log_path` like any run. With verified findings it ends `proposed`; the report is `FROZEN_HEAD_REPORT` ("head is frozen: nothing was edited, committed, pushed or replied to; fixes belong in a separate pull request or a new commit on the source branch", `fsm.py:59-62`). `push_count`, `reply_count` and `applied_edits` are 0. The findings are read from the run-log events `finding_verified` and `route_decision` at `run_log_path`, not from the output block (`SKILL.md:299`).

### Rules for the person who types it

- Type it with `--monitor 3` (the repo rule). The run log records the freeze on the `run_started` event (`frozen_head: true`), so `--resume` keeps it and the flag is not typed again (`commands/pr-submit.md:58`; `SKILL.md:242`; `run_log.py`, `rebuild_state()["frozen_head"]`).
- A frozen run does not fix anything. Fixes belong in a separate pull request or a new commit on the source branch (`fsm.py:60-61`). `/sc:release-testing` does this for staging with its fix loop (`sc-release-testing-protocol/SKILL.md:46`).
- When Augment declines a very large pull request, the Wave 6b fallback review may still post one review comment at the clamped level; the head does not change (`SKILL.md:328`). This is the one comment a frozen run can still write.

### Tests

`tests/pr_submit/test_autonomy_gates.py:225-290` runs the FSM with a requested level 3 and `frozen_head=True` and asserts zero edits, pushes and replies and the frozen report. `tests/pr_submit/test_static_grep.py:900-957` pins that the command, the skill and the state-machine ref name the flag and that the Wave 0 bullet says the plan gate is skipped. `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_merge_guard_protocol.py` pin the decisions and the ref (what each asserts beyond the lines read here is `[UNVERIFIED]`).

## `--worktree <path>`

Added with the same release: run every git, make and uv step in a linked worktree of the same repository, for a branch checked out there. `worktree_same_repo(target_common_dir, current_common_dir)` is a pure string check: both arguments must be absolute strings, equal after `posixpath.normpath`; `None`, an empty string, `"null"` or a relative path fail closed (`fsm.py:692-708`). A failed check halts with `terminal_halted` reason `worktree_invalid` before anything is created (`SKILL.md:261,389`). The run log and output directory stay in the folder the command was started from (`SKILL.md:243,266`). The core functions `worktree_same_repo`, `pr_head_ok` and `lock_trust_findings` must run from the invoking folder, never under `uv --directory "$WT"`, because `$WT` is validated first and its project must not run before that (`SKILL.md:263`). Under `--worktree` the `/sc:impact-protocol` context calls and the Wave 6b fallback review are skipped (`SKILL.md:268-269`).

## Changing it safely

| Change | Also touch | Pinned by |
|---|---|---|
| A decision row in `merge_guard.py` | `refs/merge-guard.md` (the action tables, sections 2 to 7) | `tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_protocol.py` |
| An event name | `models.py:102-103`, `merge_guard.py:34-35` (the module cannot import `EventType`, so a test pins equality, `merge_guard.py:32-33`) | `tests/pr_submit/test_merge_guard.py` `[UNVERIFIED which test]` |
| The `crash recovery` strings `landed`, `not_landed`, `ambiguous` | `recovery.py` and `merge_guard.py:40-42` (repeated because of an import cycle, `merge_guard.py:37-39`) | a test asserts they are equal (`merge_guard.py:38-39`) |
| The frozen report or the clamp | `fsm.py:46-62`, `SKILL.md:242,299,328,376`, `commands/pr-submit.md:58`, `refs/state-machine.md:95` | `tests/pr_submit/test_static_grep.py:900-957`, `tests/pr_submit/test_autonomy_gates.py:225-290` |
| A probe-table cell | `refs/merge-guard.md` section 8 only; no code change (`merge-guard.md:388-389`) | none |
