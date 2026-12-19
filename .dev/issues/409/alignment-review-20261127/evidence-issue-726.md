# #726 [FEATURE] Dashboard vote: record whether a human intervention was the right call


<!-- /sc:issue feature template (simple). Filled by issue-worker-t3, 2026-11-22. -->

## Feature Summary

Add a way for the person watching the `superclaude observe` dashboard to mark, per coordinator question shown on the questions screen / Decision Desk, whether their intervention was the right call. When it was not, keep a stored record of what was asked and what the decision was, so later work can train when and how the agent should have handled that case autonomously to reach the same result.

## Problem Statement

The observer shows the coordinator's open questions (questions panel and Decision Desk under `src/superclaude/cli/observe/questions.py` and `view.py`), but the person's judgement about their own intervention is lost: there is no place to record "this interruption was necessary" or "the agent should have handled this itself", nor the question and decision text to go with it. Without that record, nothing can later be mined for when the agent should have been left autonomous.

## User Story

As a person supervising a coordinator through the observer dashboard, I want to record, for each question I answered, whether my intervention was the right call and (when it was not) what was asked and decided, so that later work can learn when and how the agent should have handled it autonomously.

## Proposed Solution

Not known yet (no scoring scheme, storage format or training method is given by the description; the storage location and the read-only tension below are the only code-informed parts).

The dashboard already retains each question under a stable key `(Run id, message id)` in `QuestionRecord` (`src/superclaude/cli/observe/questions.py`), so a vote can be attached to that key. A natural place for the stored record is the observer's state directory `$XDG_STATE_HOME/superclaude/observe` (`state_dir()` in `src/superclaude/cli/observe/export.py`), which already writes files atomically via `write_atomic()`.

Tension the owner must decide: the observer is read-only by design. `commands.py` opens with "Read-only. The only Orca calls are the ones `adapter.py` makes", and `Effect` in `view.py` says "no effect ever reaches Orca"; issue #409's dashboard text says the view shows no approval, dispatch, retry or merge actions. A vote does not have to reach Orca (it can stay a local file), but it is the first write-from-input the dashboard would perform, so the owner must confirm that this is acceptable and where it does not violate the read-only contract (local state file: yes; any Orca call: no).

## Acceptance Criteria

- [ ] From the questions screen / Decision Desk, the person can record a yes/no judgement ("was my intervention the right call") for the selected question, keyed by `(Run id, message id)`.
- [ ] When the judgement is "not the right call", the record keeps what was asked and what the decision was.
- [ ] The stored record survives restarts (written under the observer state directory) and later work can read it back.
- [ ] No approval, dispatch, retry or merge action is added to the dashboard; the vote is recorded locally only.

## Out of Scope

- Any scoring scheme, weighting or aggregation of votes.
- Any training method or model change that consumes the records.
- Sending the vote to Orca or making the dashboard issue any write to Orca.
- Changing how questions are collected or retained.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/observe/view.py` — questions panel, Decision Desk (`DeskView`, `DESK_TITLE`), `Effect` enum and `apply_key` key handling (currently only NONE/EXPORT/QUIT, docstring "no effect ever reaches Orca").
- `src/superclaude/cli/observe/questions.py` — `QuestionRecord` keyed by `(Run id, message id)`; the retention store the vote attaches to.
- `src/superclaude/cli/observe/commands.py` — interaction loop; module docstring states "Read-only".
- `src/superclaude/cli/observe/export.py` — `state_dir()` (`$XDG_STATE_HOME/superclaude/observe`), `write_atomic()`: the existing local-write pattern a record file can reuse.
- `src/superclaude/cli/observe/keys.py` — POSIX key reader the new key would come through.
- `tests/observe/` — `test_questions.py`, `test_view.py`, `test_export.py`, `test_commands.py` are the neighbouring test homes.

## Related Issues/PRs

- #409 (TUI dashboard, open) — this feature extends its Decision Desk; #409 also states the view shows no approval, dispatch, retry or merge actions.
- #706 (observer follow-up, open)
- #604 (observer remote fleet, open)
- #718 (dashboard items from the 655 split, open)
- #716 (coordinator next release, open)

## Priority

Medium: a planned feature, not a defect blocking work — the rule set puts a planned feature at Medium.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Owner decision first (gate): confirm the vote is a local state-file write only and that this is an accepted exception to the observer's read-only stance; no Orca write is in scope. Record the ruling in the issue before implementation.
- Step 2: Extend `view.py` (`apply_key`, `Effect`, the questions/Decision Desk view) with a key that records the judgement for `session.selected_question`, storing `(run id, message id, judgement, question text, decision note)`; add a record store beside `questions.py` (pure, no I/O in the store itself).
- Step 3: Persist via `export.py`'s `state_dir()` + `write_atomic()` pattern into a new record file under `$XDG_STATE_HOME/superclaude/observe`; keep the existing exports unchanged.
- Step 4: Wire the loop in `commands.py`; update the keys line literal in `view.py` (`QUESTIONS_KEYS_LINE` / `QUESTIONS_LINK_KEYS_LINE`) to name the new key.

## Test plan

- Tests to add or change: new tests in `tests/observe/test_view.py` (key handling produces the record for the selected `(Run, message id)`; no effect reaches Orca — `Effect` stays free of Orca), `tests/observe/test_export.py` or a new `test_votes.py` (record written under a temp `state_dir`, atomic, readable back after "restart"), `tests/observe/test_commands.py` (loop wiring, `--once` path unaffected).
- Regression gate: `uv run pytest tests/observe/ -v`, then `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the new observe tests and the full suite green; optionally run `superclaude observe --questions --run <id>` against a fixture (`tests/observe/` fixtures), press the new key on a selected question, and inspect the record file under a temp `XDG_STATE_HOME`.

<!-- sc:issue:create template=issue-feature-simple -->



## COMMENTS

### ironbelly 2026-11-22T19:14:25Z
Owner ruling recorded 2026-11-22 (given in chat): the dashboard's read-only rule is relaxed. The dashboard is meant to become a two-way platform, as set out in issue #727 (roadmap to version 2.0).

What this changes for this issue: the open decision in "Proposed Solution" (may the dashboard write at all) is answered yes in direction. What it does not change: the vote still waits for the architecture and storage evaluation that #727 puts first, so the local-file storage named here is an assumption to re-check there, not a decision. Nothing is built from this issue yet.


### ironbelly 2026-11-24T14:32:37Z
## Backlog review, 2026-11-24

Read-only review of this issue against the current source and its history (automated analysis, then an independent evidence review that passed).

- **State:** still-relevant
- **Complexity / size:** Medium / M
- **Priority:** P2

#### Concrete next steps
The question display and selected-question foundation are built; the voting extension itself is not. Proposed work after the prerequisite evaluation, not authorization to start implementation:
1. Complete #727's preliminary architecture/state/storage evaluation and obtain the owner's scheduling/go. Record the chosen persistence destination; do not assume the issue's local-file suggestion is final.
2. Resolve the specific question/decision-text retention policy, size limits and redaction, preserving current export exclusions unless explicitly changed. The read-only direction decision is already answered, so do not reopen it as an unanswered permission gate.
3. Specify how the actual decision is captured (for example a user-entered decision note, if approved). Existing parsed questions contain no answer, and source-window disappearance is not closure evidence (`parse.py:416-436`, `questions.py:3-11`).
4. Add yes/no input tied to selected `(Run id, message id)`, display saved judgement, save question and decision for a negative judgement, and implement persistent readback on restart. Keep selection/retention semantics and existing exports unchanged unless the approved design says otherwise. Reuse the current pure-state/loop split and, only if files are selected, `export.py:236-274`'s directory and atomic-write helper.
5. Add tests for selection identity across Runs, negative-judgement completeness, persistence/restart, write failure, privacy limits and absence of any new Orca write. Test homes already exist in `tests/observe/test_questions.py`, `test_view.py`, `test_export.py` and `test_commands.py`; no tests were executed in this review.

#### Dependencies
- **Needs #727**, the open two-way dashboard roadmap's preliminary architecture/storage evaluation, explicitly required by the owner's comment on #726. The roadmap says not to build before the owner's go and puts that evaluation ahead of the release list.
- #409's question display/Decision Desk foundations already exist in source and merged PR #592; the broader parent remaining open is not by itself a new blocker.
- **Blocks:** no specific downstream issue was verified as blocked on #726. Later learning/training is a stated motivation but explicitly out of scope, not an identified implementation dependency. Whether the future #727 storage decision requires a project database for this feature is UNVERIFIED.

#### Related issues
All six issues named by #726 or its owner comment were checked live on 2026-11-24 and remain OPEN:
- [#727](https://github.com/IronbellyOrg/IronClaude/issues/727): two-way dashboard roadmap and prerequisite architecture/storage evaluation.
- [#409](https://github.com/IronbellyOrg/IronClaude/issues/409): parent terminal dashboard feature.
- [#706](https://github.com/IronbellyOrg/IronClaude/issues/706): observer follow-up on session summaries, links, steps, opening sessions, sweep source and scale testing; related, not an established voting prerequisite.
- [#604](https://github.com/IronbellyOrg/IronClaude/issues/604): remote fleet grouped by host; separate scope, not an established voting prerequisite.
- [#718](https://github.com/IronbellyOrg/IronClaude/issues/718): dashboard/report feature gaps from #655; related backlog, not an established prerequisite.
- [#716](https://github.com/IronbellyOrg/IronClaude/issues/716): coordinator next-release feature gaps from #655; related coordination work, not an established prerequisite.

A supplementary issue-title/body search for vote also returned #731, the release-planning pipeline backlog. Its substantive relationship to this feature was not investigated and is UNVERIFIED; it is not used to determine the verdict, dependency or priority.

#### Related PRs
The issue and its one comment name no PR directly. Read-only PR searches for `726` and `observe`, plus current observer source history, identified these relevant foundations:
- [#592](https://github.com/IronbellyOrg/IronClaude/pull/592), MERGED 2026-11-17, commit `3206bdb9cb6b0fe3c81e6cdbeadcc1455aeeffda`: question text, dispatch link and Decision Desk, with text on screen only and no vote implementation. Body and current source were read.
- [#598](https://github.com/IronbellyOrg/IronClaude/pull/598), MERGED 2026-11-17, commit `10f6ec670bf55f0fe768be8e0ef2067d5c5d879e`: owner's screen-only question-text decision; body and comment were read. This is a privacy constraint to reconcile, not completion of voting.
- [#730](https://github.com/IronbellyOrg/IronClaude/pull/730), MERGED 2026-11-23, commit `98879e631e6d7986d14c0dc94720007cbb2fde0b`: retained dashboard research/spec/review records only; its body explicitly says no code, so it does not implement this feature.
- #673, source-history commit `b68d5eeaf`, is the latest observer-source change in this checkout and covers visual parity; the `gh pr list` result reports it MERGED. Its full diff was not inspected and is UNVERIFIED beyond the title/history result; no voting completion claim relies on it.

The search for `726` returned closed, unmerged #686, a watcher-routing PR. Its body was read and no implementation of this observer-voting feature was found there; a search hit is not a linked or completing PR. No implementing PR for #726 was verified. Search completeness for unmentioned work is UNVERIFIED.

_Limits: the full GitHub event timeline could not be read in this review and is unverified. Nothing was changed on this issue other than this comment and its field values._


### ironbelly 2026-11-26T05:09:41Z
The full findings file for this issue is at https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed/.dev/issuecleanup/g5/726/findings.md. It is part of PR 861.

