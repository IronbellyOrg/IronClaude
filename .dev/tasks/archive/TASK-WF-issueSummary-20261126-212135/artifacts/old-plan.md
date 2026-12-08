---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261126-190906
version: "1"
priority: Medium
created_date: "2026-11-26"
---

# Implement Status and stepwise Status movement for the issue pipeline (issue 891), revision 2

Source: ./source.md
Goal: An approved, assigned and labelled issue that a person moves to Implement from Backlog, Ready or In review runs `/sc:implement` on its existing tasklist; the Research, Spec, Plan, Implement, Full, Full + Submit and Worktree pipelines move the Project Status step by step and end in In review; a person's move out of In review, or an in-session go-ahead, is followed by the coordinator; every existing safeguard stays; the blocking findings B1 to B10 and F-01 to F-06 of source.md are fixed and its medium findings are not repeated.

## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.

## Phase 1: Record the design decisions

## Task 1: Add the Implement and stepwise-movement addendum to the status-pipelines design

Edit `docs/designs/issue-watcher-status-pipelines.md`. Add a section 14 "Implement and stepwise Status movement (issue 891)" and update section 1 (acting Statuses), the section 2 decision table (an Implement row), section 3 (the stage list of the launch prompt) and section 9 (end Status table) so they agree with it. Section 12 gets a table of the files Tasks 2 to 15 change. Before writing, read `src/superclaude/cli/issue_watch/record.py` (`mark_pending` line 538, `mark_claimed` line 654, `day_cap_count` line 699, `reset_entry` line 706), `src/superclaude/cli/issue_watch/cycle.py` (`_examine` line 976, `_hit` line 905, `_launch` line 1115, `_locked_body` line 734) and `src/superclaude/cli/issue_pipeline/complete.py`. Section 14 records these decisions, each with its reason:

- Previous-Status evidence. GitHub keeps no history of a Project Status value, so the watcher records, per issue, the last Status it observed and the time (`seen_status`). Implement is eligible only when the recorded value is Backlog, Ready or In review; a missing record means no trigger (`implement_source_unknown`). The watcher records every Status it reads except Implement; Implement is recorded only when the launch reaches `mark_pending` (see the next item), so a skipped or failed attempt leaves the earlier value and the retry is judged on it. An issue skipped before its Project is read (for example not yet approved) has no record, and an approval granted after the move to Implement does not trigger: the person moves the issue away and back. An issue not examined between two moves (candidates are capped at `MAX_CANDIDATES = 10`) can also miss a record; both limits are stated.
- Re-arm (B1, B2, B3, F-04). A person's move to Implement re-arms an issue whose store entry is `claimed`. `rearm` removes the entry exactly as `reset_entry` does (the old `consumed_at` moves to `consumed_log`, so the day-cap count is unchanged) and records `rearmed[n] = now`. The marker check of `_examine` (`_hit`, lines 972 and 1009) uses `max(approved_at, rearmed[n])` as its floor, so the first run's claim marker no longer counts and a marker posted after the re-arm does. The document as it was before `rearm` is kept and put back when the issue leaves `_examine` (a skip, a stop or a transient) before `mark_pending`, so nothing is stranded; the local variables `e` and `state` are re-read after `rearm`. All approval, assignment, label and edit checks run unchanged.
- Coordinator moves (B4). Only a move to Implement can re-arm. Before the coordinator moves a Status to Implement it posts one own-login comment that is the HTML comment `sc:issue:advance issue=<N> to=Implement at=<UTC time>` (the same form as the claim marker); the watcher refuses to re-arm when such a comment is newer than the time it last observed a Status other than Implement for that issue (`implement_coordinator_move`). The coordinator and the watcher share one `gh` login, and own-login comments do not void an approval.
- Level none. `src/superclaude/commands/implement.md` has no `--unattended` mode, so a level none claim has no worker that can run `/sc:implement`. The watcher ends an Implement at Pipeline None or empty with the closed reason `implement_level_none` before any launch; no worker-brief row is added.
- Level matrix. Levels none, worktree, full, full submit; stages research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends In review. At levels full and full submit: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The Status moves Research, Spec, Plan, Implement as each step starts and ends In review at completion.
- Progress and completion files, all inside the worktree. At the start of every stage, including a stage a person told the agent in the session to begin, the agent deletes `.dev/issues/<N>/result.md` if it exists and writes `.dev/issues/<N>/stage.md` with the one line `stage: <research|spec|plan|implement|debug>` (F-05). The coordinator keeps, per issue, a run note with the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. It acts on `stage.md` only when the file is newer than that time and on `result.md` only when it is newer than `stage.md`; it never moves a Status backward. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake. The `--stage` word of `complete` is the last stage of the chain the agent ran.
- Continuation file (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made). The coordinator is the only reader; after a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt, otherwise it tries again at the next wake. A person's move to Implement is continued only through this file.
- Evidence for a person's move out of In review. The coordinator compares the live Status (from `claim-status`) with its run note: a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`.
- Guard at level worktree (B6). The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351-354`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. At levels full and full submit the guard allows the agent to run it itself (`:805`).
- Tasklist locator (B8, B9). The tasklist of issue N is the one package in the `to-do` folder of `.dev/tasks` whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines (the tier fallback summary may start with a "Handled by" line), ignoring packages whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Zero or several end the run `blocked`. It needs no `result.md`, so it works from Backlog, Ready, a second Implement of an unfinished plan and right after the plan step of a Full chain. A package that `/sc:implement` moved to `done/` is not considered: a repeat Implement of a finished plan ends `blocked` and the owner plans again.
- Claim-time check (B10, F-03). A new read-only coordinator verb `claim-status` reports approval, assignment, labels and edits since approval, and the live Status as data. It gates on those four only and refuses no Status.
- Result comments. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).
- Moves. `advance` allows the adjacent pairs Research to Spec, Spec to Plan, Plan to Implement and In review to each of Research, Spec, Plan, Implement and Debug.
- Guard text layer (F-06). The TAMPER pattern of the launch guard names the `advance` verb beside `complete`, in both guard script copies.
- Store versions and call budget. The dispatch store `SCHEMA_VERSION` (`record.py:31`) becomes 2; the dry-run file keeps its own version 1 through a separate constant; the config version at `cycle.py:54` stays 1. The watcher adds one Project read for each `claimed` entry per cycle, at most `MAX_CANDIDATES` (10) reads of the `CALL_CAP` of 35 (`github.py:49`); the existing budget refusal ends an issue with `budget_exhausted`. A dry run on a store no real cycle has seen shows `implement_source_unknown`; the note says dry run and real run agree only for the same store state.

Acceptance criteria:
- `docs/designs/issue-watcher-status-pipelines.md` has section 14 with each decision above and its reason, the Implement row in the section 2 table, and states that `GOVERNED_LEVELS_ALLOWED` is unchanged.
- Sections 1, 2, 3 and 9 name Implement consistently with section 14 and no stale four-Status statement remains.
- A search of section 14 finds the names `continue.md`, `stage.md`, `claim-status`, `advance`, `implement_level_none` and `rearmed`, and each of the stated limits (late approval, uncovered candidate, finished plan, dry run).

## Phase 2: Implement in the watcher

## Task 2: Add Implement to the three closed Status tables

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`: `ALLOWED_STATUSES` (line 300) becomes `("Research", "Spec", "Plan", "Implement", "Debug")`. Edit `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (line 40) gets `"Implement": "implement"`, `PROMPT_PATTERN` (line 33) gets `implement` in its `--stage` alternation and the `ValueError` text of `build_claim_prompt` (line 133) names Implement. Edit `src/superclaude/cli/issue_pipeline/complete.py`: `END_STATUS` (line 55) gets `"Implement": "In review"`. Do not touch `GOVERNED_LEVELS_ALLOWED`. Update the tests that enumerate four Statuses: `tests/issue_watch/test_predicates.py` (lines 479 to 491), `tests/issue_watch/test_launch.py` (line 72), `tests/issue_pipeline/test_complete.py` (lines 157 to 165), `tests/issue_watch/test_cycle.py` (line 2779) and `tests/issue_watch/test_cli.py` (line 993).

Acceptance criteria:
- `project_check` accepts a live item at Implement; `build_claim_prompt(9, "Implement", "Full")` returns `/sc:issue --claim 9 --pipeline full --stage implement`, which fullmatches `PROMPT_PATTERN`; `launch_argv` still refuses any other prompt.
- `test_the_end_status_table_is_keyed_by_exactly_the_allowed_statuses` passes with five keys and a succeeded run at Implement moves the Status to In review.
- Callers keep working: `cycle._examine` and `cycle._revalidate` (through `project_check`), `cycle.py:1149` (`build_claim_prompt`), `cycle.py:1449` (`PROMPT_PATTERN`), `complete.complete` and `tests/commands/test_issue_command.py` (lines 131 and 152).
- `uv run pytest tests/issue_watch/test_predicates.py tests/issue_watch/test_launch.py tests/issue_pipeline/test_complete.py -q` passes.

## Task 3: Store the observed Status and add the re-arm transition

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/record.py`. Add two fields to `StoreDoc`: `seen_status: Mapping[int, tuple[str, datetime]]` (the last observed Status word and its time) and `rearmed: Mapping[int, datetime]`. Raise `SCHEMA_VERSION` (line 31) from 1 to 2 and register `MIGRATIONS[1]` that adds two empty maps. The dry-run file checks `SCHEMA_VERSION` at lines 820 and 856: give it its own constant `DRY_RUN_SCHEMA_VERSION = 1` so a dry-run file written before this change stays valid; leave the config version at `cycle.py:54` alone. Extend `validate`, `_to_raw` and `init_state` (line 753) for the new keys. Add `set_seen_status(doc, n, status, now)` (keeps only closed Project Status words of at most 40 characters, prunes issues no longer discovered, like `set_considered` at line 738) and `rearm(doc, n, now)`: it requires state `claimed` (any other state raises `TransitionError`), removes the entry as `reset_entry` (line 706) does, moves a non-null `consumed_at` into `consumed_log`, prunes the log and sets `rearmed[n] = now`. Add tests to `tests/issue_watch/test_record.py`: migration of a version 1 file, round trip, `rearm` from `claimed` with `day_cap_count` (line 699) equal before and after, refusal from every other state, pruning and a version 1 dry-run file still loading. Find every test that asserts the store version with a search for `SCHEMA_VERSION` and `schema_version` in `tests/issue_watch/` (about 20 sites in `test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py`, `test_first_run.py`) and update only the store-version ones.

Acceptance criteria:
- A version 1 store loads, is migrated in memory to version 2 with empty maps and is saved at version 2; a version 3 file is still refused with the existing `StoreError`; a version 1 dry-run file still loads.
- After `rearm` the entry is absent and `day_cap_count` is unchanged, so repeated runs of one issue cannot exceed `DAY_CAP` (`cycle.py:36`).
- `FileStore` (line 334) writes the new keys through its existing atomic save; `tests/issue_watch/test_record.py`, `test_concurrency.py` and `test_crash_injection.py` pass.

## Task 4: Add the Implement source check, the advance marker predicate and the audit reasons

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/predicates.py`: add `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")` and `implement_source_check(status_name, seen_status)`, returning None when `status_name` is not Implement or `seen_status` is in the tuple, `implement_source_unknown` when `seen_status` is None and `implement_source_invalid` for any other value. Add the constant `ADVANCE_MARKER_PREFIX` (the text `sc:issue:advance` inside the HTML comment form) next to `CLAIM_MARKER` (line 14), and `advance_marker_newer(markers, own_login, since)`, which is True when an own-login advance marker comment has `marker_time` later than `since`. Edit `src/superclaude/cli/issue_watch/audit.py`: add the reasons `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move` and `implement_level_none` to `REASON_TABLE` (line 25) as skips with exit 0, beside `level_gated`. Update `tests/issue_watch/test_audit.py` (the pinned reason count at lines 217 to 221 rises from 60 to 64 and the name tables near lines 84 and 148) and add the full Status matrix and the marker cases to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
- The matrix covers every Status word and None for both arguments; Backlog, Ready and In review pass, every other value fails and a missing value fails closed.
- `advance_marker_newer` ignores a marker by another login, a marker older than `since` and a comment without the marker.
- `audit.py` still rejects unknown reason words; the pinned count is exactly 64; `tests/issue_watch/test_audit.py` and `tests/issue_watch/test_predicates.py` pass.

## Task 5: Read the advance marker comments

Depends on: Task 4

Edit `src/superclaude/cli/issue_watch/github.py`. `argv_comments` (line 298) builds its jq filter from `CLAIM_MARKER` (line 66); give it an optional `marker` argument that defaults to `CLAIM_MARKER`, so the claim read is unchanged. Add `advance_marker_comments(runner, budget, n, timeout_for, *, repo)` beside `marker_comments` (line 1019), returning `MarkerEvidence` for comments holding `ADVANCE_MARKER_PREFIX`, failing closed with the reason `marker_unreadable` like `marker_comments`. Add tests to `tests/issue_watch/test_github.py` (argv shape with and without a marker, the new read, failure closed) and keep `tests/issue_watch/test_marker_contract.py` passing.

Acceptance criteria:
- `marker_comments` issues the same argv as before for the claim marker (the existing tests of `test_github.py` pass unchanged).
- A failed or incomplete read of the advance comments returns the failure, never an empty tuple, so a failed read cannot let a coordinator move pass as a person's move.
- `github.py` stays read-only: `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.

## Task 6: Wire the source check, the re-arm, the Status record and the level none skip into the watcher cycle

Depends on: Task 3, Task 4, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `_examine` (line 976): for a `claimed` entry read the Project item; when its Status is Implement (a) end with `implement_level_none` when the Pipeline is None or empty, (b) apply `predicates.implement_source_check` with the stored `seen_status`, (c) read `advance_marker_comments` and refuse with `implement_coordinator_move` when `advance_marker_newer(..., since=<observed time of the stored seen_status>)`, and (d) keep the document as it is, call `record.rearm`, re-read `e` and `state` (lines 979 to 980) and continue through the existing owner, approval, label and edit checks. The two `_hit` calls (lines 972 and 1009) receive `max(approval.approved_at, rearmed.get(n))` as their floor. For a first claim at Implement apply (a) and (b) after `project_check` (line 1025). Record each observed Status other than Implement with `record.set_seen_status` whenever `_examine` reads a Project item; record Implement only in `_launch` right after `record.mark_pending` (line 1184) succeeds. When `_examine` leaves the issue through a skip, a stop or a transient before `mark_pending`, the document kept before `rearm` is put back; persist the maps in `_commit_store` (line 1223). `_revalidate` (line 1055) repeats the source check against the value stored before this cycle. Do not change `_launch` ordering, the day cap, the origin check or the gate at line 1032. Add tests to `tests/issue_watch/test_cycle.py` using the `gh_world` fixture: Implement from each of Backlog, Ready and In review launches with the prompt `--stage implement`, also when the first run's claim marker is on the issue (B1); the two-cycle sequence In review then Implement launches once and a third cycle does not launch again (B2); `day_cap_count` is unchanged by the re-arm (B3); from Research, Spec, Plan, Debug, Done and an unseen state nothing launches; Spec then Plan then Implement driven by the coordinator never launches and an advance marker newer than the last non-Implement observation ends `implement_coordinator_move` while a person's move after an old marker still launches (B4); a transient skip (budget exhausted, day cap, marker unreadable) after the move restores the entry and a later cycle launches without another move (F-04); a revalidation failure and a prompt-invalid failure before `mark_pending` leave `seen_status` at In review so the retry after backoff launches (F-04); Pipeline None ends `implement_level_none`; an unapproved, unassigned, unlabelled or edited-after-approval issue does not launch; approval granted after the move fails closed with `implement_source_unknown`; a Status moved between examine and launch ends `revalidation_failed`; with the gate set to False level worktree still ends `level_gated`.

Acceptance criteria:
- An approved, assigned, labelled issue seen at In review in one cycle and at Implement in the next launches once with the closed prompt although its earlier run's claim marker is on the issue.
- A skip or failure before `mark_pending` leaves the store and `seen_status` as they were before the cycle's re-arm, and the next cycle launches; the dry run (`would_launch`) and the real run agree for the same store state.
- `tests/issue_watch/test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_security_invariants.py` and `test_no_text.py` pass; `_candidates` (line 846) and `_launch` keep their signatures and no issue text reaches the prompt.

## Phase 3: Route Implement through the claim

## Task 7: Add the implement stage to the claim command and skill flags

Depends on: Task 2

Edit `src/superclaude/commands/issue.md`: the `argument-hint` (line 9), the `--stage` row of the Options table (line 45) and the STOP rule at line 62 accept `implement` as a fifth value (`research`, `spec`, `plan`, `implement`, `debug`) and say that `implement` runs `/sc:implement` on the issue's existing tasklist. Make the matching flag text edits in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (found with a search for `research|spec|plan|debug`). Update `tests/commands/test_issue_command.py` (the prompt tests at lines 131 and 152 and the stage-value assertions) and `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `/sc:issue --claim 9 --pipeline full --stage implement` parses; `--stage implement` with `--create` still stops with `E-CLAIM-ONLY-FLAG`; an unknown stage lists the five allowed values.
- The `argument-hint`, the Options table and the STOP list name the same five values; `tests/commands/test_issue_command.py` and `tests/skills/test_issue_protocol.py` pass.

## Task 8: Give every claim stage its chain per level with the tasklist locator and the continue request

Depends on: Task 1, Task 7

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5. Step 2 (line 81) is rewritten so `--stage` selects a chain by level: at levels none and worktree every stage runs only its own command (research `/sc:research`, spec `/sc:design` or `/sc:brainstorm` then `/sc:design`, plan `/sc:workflow`, implement `/sc:implement` on the located tasklist, debug `/sc:troubleshoot`) and the run ends In review; at levels full and full submit the chains are research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The sentence "The stage command never runs `/sc:implement` or `/task`" is replaced by the rule that only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`. Step 4 (line 83): `Plan boundary: before step 1` for the implement stage at level worktree. Add the tasklist locator exactly as section 14 of the design note states it (the first-five-lines match of `# Summary: #<N> `, failed and FAIL packages ignored, zero or several end `blocked`, a package in `done/` not considered); in a Full chain the implement step runs the locator right after the plan step. In Wave 8 (line 118) add: when the launch step reports `already_launched` and the stage is implement, launch nothing and write `continue.md` (one line `continue: implement`) into the worktree copy of the issue folder that Wave 7 made (`<wt>/.dev/issues/<N>/`), never into the claim checkout. Update `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` (line 6 stage list), the stage rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and the `launch_status` documentation at `SKILL.md:131`. Update `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `claim.md`, `next-steps.md` and `chains.md` give the same chain for each of the five stages at each of the four levels, matching the matrix of section 14.
- Tests build these locator cases and find exactly one package or `blocked`: a fresh Full run with no `result.md`; a Backlog-sourced Implement; a summary starting with a "Handled by" line; a failed package next to a good one; two good packages; a package only in `done/`.
- The `already_launched` rule names the file, the line and the worktree location; a test shows the claim checkout and the worktree are different directories and the file lands in the worktree; `tests/skills/test_issue_protocol.py` passes.

## Task 9: Make the launch prompt level-aware, add the implement block and the stage-start file rules

Depends on: Task 8

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. Split the plan block (line 45) as the debug blocks are split: `plan` (levels none and worktree: stop at the tasklist package, never run `/sc:implement` or `/task`) and `planfull` (levels full and full submit: after the tasklist package exists continue with the implement step of the chain). Add an `implement` block: at levels full and full submit run `/sc:implement` on the located tasklist through the Skill tool, treating Status Implement plus the issue's approval as the owner's go, and write `blocked` when the locator finds none or several; at level worktree the agent runs no implement step itself (the guard would refuse it): after the locator found one tasklist it writes `continue.md` (one line `continue: implement`) in `.dev/issues/<N>/`, prints the tasklist path and the words `Waiting for the coordinator`, and waits. Extend the worktree block (lines 22 to 25) with that exception. Add to the `common` block: at the start of every stage, including a stage a person tells the agent in the session to begin, delete `.dev/issues/<N>/result.md` if it exists and write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>`. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `STAGES` (line 757) gets `implement`; `render_prompt` (line 760) chooses `plan` or `planfull` and `implement` by level the way it chooses `debugworktree` or `debugfull` (lines 782 to 788), and its docstring says so; the `--stage` argument choices (line 1918) follow `STAGES`. Update `tests/skills/test_issue_orca_worktree.py` for the blocks and the argparse choices.

Acceptance criteria:
- A rendered prompt for `--level full --stage plan` and `--level full --submit --stage plan` contains the continue-to-implement text and not the unconditional prohibition; `--level worktree --stage plan` still contains the prohibition.
- `--level worktree --stage implement` renders `common`, `worktree`, `implement`, `result` in that order and tells the agent to write `continue.md` and wait; `--level full --stage implement` tells it to run `/sc:implement`.
- Every rendered prompt tells the agent to delete a stale `result.md` and write `stage.md` at stage start and still forbids it to post, label or change a Project field; `tests/skills/test_issue_orca_worktree.py` passes and `make verify-sync` shows no drift after `make sync-dev`.

## Phase 4: Coordinator movement

## Task 10: Key the result comment marker by stage

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/complete.py`: `result_marker(issue, run_id)` (line 130) gains an optional `stage: str | None = None`; with a stage from the closed set `research`, `spec`, `plan`, `implement`, `debug` the marker is the existing marker text with ` stage=<word>` added before its closing tag, without one it is unchanged. `complete(...)` (line 346) gets an optional `stage` argument that it validates against that set (`refused:bad_stage` joins `RESULT_WORDS`) and passes to `result_marker` and `_marker_present` (line 312). Edit `src/superclaude/cli/issue_pipeline/cli.py`: the `complete` command (line 226) gets an optional `--stage` whose value is the last stage of the chain the agent ran. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: a second stage under one approval posts its own comment; the same stage twice posts one (the stated limit); the marker never contains the claim marker; a bad stage is refused before any `gh` call; the module still writes only through the two `gh` forms it names (test at line 417).

Acceptance criteria:
- A call without `--stage` behaves exactly as before.
- Two calls for one approval with `--stage plan` and `--stage implement` post two comments; repeating either posts nothing new and returns `completed`.
- `superclaude issue-pipeline complete --help` lists `--stage`; `tests/issue_pipeline/test_complete_cli.py` passes.

## Task 11: Add the coordinator's advance verb with the advance marker

Depends on: Task 5, Task 10

Edit `src/superclaude/cli/issue_pipeline/complete.py`: add `STAGE_MOVES`, the closed set of adjacent `(from, to)` pairs: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; and `advance(repo, issue, project_id, from_status, to_status, runner)`. It validates its inputs like `_validate`, refuses a pair outside `STAGE_MOVES` with `refused:bad_transition`, reads the one live Project item with the existing `_items` and `_select` and moves the Status with `MOVE_MUTATION` only when the current Status equals `from_status`; any other current Status returns `status_moved_by_person` and writes nothing. For `to_status == "Implement"` it first posts one own-login comment with the advance marker (prefix `ADVANCE_MARKER_PREFIX` from `predicates.py`, with the UTC time) through the same `gh` comment form `complete` uses, and refuses with `failed:advance_marker` and no move when that post fails. Add the closed words to `RESULT_WORDS`. Edit `src/superclaude/cli/issue_pipeline/cli.py`: a new `advance` command beside `complete` (line 226) with `--repo`, `--issue`, `--project-id`, `--from`, `--to`, printing one closed word and exiting `_EXIT_REFUSED` for `refused:` and `failed:` words. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: every allowed pair moves; Plan to Spec, Implement to Research and Debug to anything are refused; the marker is posted before the mutation and only for Implement; a failed marker post means no mutation; a person's move leaves the Status alone; zero or two live items and a missing option are refused with no write; a failed mutation returns `failed:status_move`; `test_the_module_writes_only_through_the_two_gh_forms_it_names` still passes.

Acceptance criteria:
- `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Plan --to Implement` against the fake runner issues one comment write, then one GraphQL mutation, and prints `advanced`; `--from Spec --to Plan` issues no comment.
- No issue text is echoed, only closed words; `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` and `tests/issue_watch/test_security_invariants.py` pass.
- `complete()` and `advance()` share the item selection code, so a change to `_select` reaches both.

## Task 12: Add the claim-time status verb for the coordinator's safeguard read

Depends on: Task 4

`stage-status` (`src/superclaude/cli/issue_pipeline/cli.py:409`) answers `no-plan-reply` when no coordinator plan reply exists (`stage_predicates.py:262-264`), so it cannot confirm claim-time approval at levels other than a plan boundary or after an in-session go-ahead. Add a read-only module `src/superclaude/cli/issue_pipeline/claim_status.py` that composes the reads of `src/superclaude/cli/issue_watch/github.py` (`reread` line 1127, `events` line 997, `approval_events`, `edits`, `project_items` line 1070) and the predicates `approval_of`, `with_approval_field`, `is_intended_owner`, `unchanged_since` and `live_item`, mirroring `cycle._revalidate` (line 1055) and the approval merge of `cycle._events` and `cycle._approve` (lines 882 to 955). It needs inputs the cycle has: the store `created_at` (read-only from `dispatch.json`), the config keys for the trigger label, the approval label, the approvers, `approval_excluded_ids` and `project_id`; extend `_load_stage_inputs` (`cli.py:266`) or add a sibling loader for them. It prints closed keys: `approval` (accepted or the closed refusal reason, also for approval given through the Project field), `assignee` (own or other), `labels` (trigger and approval label present, or the missing one), `edited_since_approval` and `status` (the live Status word as data; no Status is refused). Add the command `claim-status` to `cli.py` with the options `--repo` and `--config` that `stage-status` has. It writes nothing and prints no GitHub text. Leave `stage-status` unchanged for the plan-hash channel. Add `tests/issue_pipeline/test_claim_status.py` with the fake runner: approved without a plan reply is accepted; approved through the Project field is accepted; an approved issue at In review is accepted with `status: In review`; a revoked approval, a reassigned issue, a removed trigger label, a removed approval label and an edit after approval each give their closed word.

Acceptance criteria:
- `superclaude issue-pipeline claim-status --repo IronbellyOrg/IronClaude 9` on an approved issue with no plan reply prints `approval: accepted`, and at In review still does (F-03); every refusal case of the test prints its closed word and exits non-zero.
- The module issues only read calls (`tests/issue_watch/test_security_invariants.py` and the no-write test of the new file pass), and `tests/issue_pipeline/test_stage_status.py` and `test_stage_predicates.py` pass unchanged.

## Task 13: Name the advance verb in the launch guard's text layer

Depends on: Task 11

Edit `src/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/launch-level-guard.sh`: the TAMPER `case` pattern (line 455 in the source copy; found with a search for `issue-pipeline[[:space:]]complete`) lists the `complete` forms and the adopt, record and release forms; add the `advance` forms beside the `complete` ones (`*issue-pipeline[[:space:]]advance[[:space:]]*`, `*issue-pipeline[[:space:]]advance` and `*issue_pipeline*advance*`) and extend the comment above it that names the accepted over-match. Add cases to `tests/hooks/test_launch_level_guard.py` next to the existing TAMPER rows: a governed `superclaude issue-pipeline advance ...` command is refused, an ungoverned session is not, and `claim-status` (read-only) is not refused. Run `make sync-dev` so `.claude/` follows.

Acceptance criteria:
- A governed session running `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Plan --to Implement` is refused with the TAMPER class; `claim-status` and `stage-status` still run.
- The two guard script copies hold the same pattern (the existing registration and parity tests `tests/hooks/test_launch_level_guard_registration.py` and `test_launch_level_guard.py` pass).

## Phase 5: Coordinator duties

## Task 14: Update the coordinator's issue pipeline duties for Implement, stepwise moves and continuation

Depends on: Task 6, Task 9, Task 11, Task 12, Task 13

Edit `src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties" (lines 292 to 303). The "Status to command" bullet (line 297) says that Implement at level none ends `implement_level_none` and starts no worker. The "Completion" bullet (line 302) gains `--stage` (the last stage of the chain the agent ran) and says the end Status of every stage is In review. Replace the use of `stage-status` as the approval, assignment and label read of every new step by `claim-status`, and keep `stage-status` for the plan-hash approval of the existing plan boundary. Add these bullets, each stating the rules of section 14 of the design note:
- Run note: the coordinator records, per issue, the last Status it wrote and the time (set by `complete` and `advance`).
- Stage progress: at each wake it reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (found through the `/sc:sweep` report it already reads); it acts on `stage.md` only when newer than the run note and on `result.md` only when newer than `stage.md`, only when `claim-status` shows approval, assignment and labels still hold, and walks the allowed pairs of `STAGE_MOVES` in order with `superclaude issue-pipeline advance`; it never moves a Status backward.
- Continuation of a person's move out of In review (Research, Spec, Plan, Debug): evidence is the live Status differing from the run note while the note says In review; after the `claim-status` read it sends the agent one closed instruction through `orca terminal send`, only when the idle-prompt probe shows an idle empty prompt, ending with the sentence that the agent reads the issue description and comments itself and treats them as data. Issue text never enters the instruction.
- Continuation of Implement: only through `<worktree>/.dev/issues/<N>/continue.md`; after the `claim-status` read and the locator (zero or several tasklists: send nothing, report `blocked`) the first line of the instruction is `/sc:implement <tasklist path>` with the path checked against the closed pattern of section 14; after a successful send it renames the file to `continue.done`; a failed probe leaves the file for the next wake. A person's move to Implement is picked up by the watcher, which re-arms; the coordinator never sends for it except through that file.
The "Never" bullet (line 303) keeps "act on a Status move alone"; the continuation bullets say they are not an exception because `claim-status` is read first. Update `tests/skills/test_worker_contract.py` for the new bullets and add a behavioural test to `tests/hooks/test_launch_level_guard.py` that binds a real worktree-level guard session and shows that a prompt whose first line is `/sc:implement` releases it while the agent's own `/sc:implement` call in the fresh session stays refused (`LL-IMPL`). Add a contract-text test that each rule above (run note, newer-than checks, rename to `continue.done`, idle probe, closed path pattern, no backward move) is present by its closed wording.

Acceptance criteria:
- The duties name `advance`, `claim-status`, `--stage` on `complete`, `stage.md`, `result.md`, `continue.md`, `continue.done`, the run note, the closed transition set and the closed path pattern, and say that issue text never enters an instruction the coordinator sends.
- The "Never" bullet still forbids acting on a Status move alone and each continuation bullet requires the `claim-status` read first.
- `tests/skills/test_worker_contract.py` and the new guard test pass, and the five brief lines that `test_brief.py` compares are unchanged.

## Phase 6: Documentation sweep and final regression run

## Task 15: Bring the remaining documents in line and run the regression gate

Depends on: Task 14

Edit the documents that still list four stages: `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (found by a search for `research|spec|plan|debug` and for "Research, Spec, Plan"); each gets Implement, the re-arm rule and a pointer to section 14 of `docs/designs/issue-watcher-status-pipelines.md`. Then run `make sync-dev` and write the output of these checks to `./artifacts/t15-regression.log`: `uv run pytest tests/issue_watch/ tests/issue_pipeline/ tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/hooks/ -q`, `uv run pytest -q`, `make lint` and `make verify-sync`.

Acceptance criteria:
- The three documents name Implement and no longer say only four Statuses act; each links section 14.
- `./artifacts/t15-regression.log` shows the focused suites, the full suite, `make lint` and `make verify-sync` passing; any failure is recorded with its test name and not hidden.
- `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True` and its coupling test passes, which shows the ship gate was not touched.
