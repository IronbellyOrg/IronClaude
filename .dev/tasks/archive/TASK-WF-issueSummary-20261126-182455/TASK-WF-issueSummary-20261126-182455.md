---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261126-182455
version: "1"
priority: Medium
created_date: "2026-11-26"
---

# Implement Status and stepwise Status movement for the issue pipeline (issue 891), revision 1

Source: ./source.md
Goal: An approved, assigned and labelled issue that a person moves to Implement from Backlog, Ready or In review runs `/sc:implement` on its existing tasklist; the Research, Spec, Plan, Implement, Full, Full + Submit and Worktree pipelines move the Project Status step by step and end in In review; a person's move out of In review, or an in-session go-ahead, is followed by the coordinator; every existing safeguard stays and the ten blocking findings of source.md (B1 to B10) are fixed.

## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened by any task. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval, and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed by any task. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8, 9, 12), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 9, 14), in-session go-ahead (Tasks 9, 11, 14). Findings: B1 to B3 in Tasks 3 and 6, B4 in Tasks 5, 6 and 11, B5 and B6 in Tasks 9 and 14, B7 in Task 9, B8 and B9 in Tasks 8 and 9, B10 in Task 12.

## Phase 1: Record the design decisions

## Task 1: Add the Implement and stepwise-movement addendum to the status-pipelines design

Edit `docs/designs/issue-watcher-status-pipelines.md`. Add a section 14 "Implement and stepwise Status movement (issue 891)" and update section 1 (acting Statuses), the section 2 decision table (an Implement row), section 3 (the stage list of the launch prompt) and section 9 (end Status table) so they agree with it. Section 12 gets a table of the files Tasks 2 to 14 change. Before writing, read `src/superclaude/cli/issue_watch/record.py` (`mark_claimed` line 654, `reset_entry` line 706, `day_cap_count` line 699), `src/superclaude/cli/issue_watch/cycle.py` (`_examine` line 976, `_hit` line 905) and `src/superclaude/cli/issue_pipeline/complete.py`. Section 14 records these decisions, each with its reason:

- Previous-Status evidence. GitHub keeps no history of a Project Status value, so the watcher records, per issue, the last Status it observed and the time it observed it (`seen_status`). Implement is eligible only when the recorded value is Backlog, Ready or In review; a missing record means no trigger (reason `implement_source_unknown`). An issue skipped before its Project is read (for example not yet approved) has no record, so an approval granted after the move to Implement does not trigger; the person moves the issue away and back, and the design note states this limit and that the watcher already reads the Project item once per cycle for each examined issue, so no extra Project read is added (B-medium: call budget).
- Re-arm (B1, B2, B3). A person's move to Implement re-arms an issue whose store entry is `claimed`. The target state is no entry: `rearm` removes the entry exactly as `reset_entry` does (the old `consumed_at` moves to `consumed_log`, so the day-cap count is unchanged) and records `rearmed[n] = now`. The marker check of `_examine` (`_hit`, lines 972 and 1009) is given `max(approved_at, rearmed[n])` as its floor, so the first run's claim marker no longer counts, and a claim marker posted after the re-arm still does. All approval, assignment, label and edit checks run unchanged.
- Coordinator moves (B4). Only a move to Implement can re-arm. Before the coordinator moves a Status to Implement it posts one own-login comment that is the HTML comment `sc:issue:advance issue=<N> to=Implement at=<UTC time>` (the same form as the claim marker of `predicates.CLAIM_MARKER`); the watcher refuses to re-arm when such a comment is newer than the time it last observed a Status other than Implement for that issue (reason `implement_coordinator_move`). The coordinator and the watcher share one `gh` login, and own-login comments do not void an approval (`unchanged_since`).
- Level matrix. Levels none, worktree, full and full submit; stages research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends In review. At levels full and full submit the chains are: research alone; spec then plan then implement; plan then implement; implement alone; debug alone. The Status moves Research to Spec to Plan to Implement as each step starts and ends In review at completion.
- Progress signal. The agent writes the one-line closed file `.dev/issues/<N>/stage.md` (`stage: research|spec|plan|implement|debug`) when a stage starts, including a stage a person told it in the session to start. When the file and the Status differ by more than one step the coordinator walks the allowed pairs in order within one wake (Spec to Plan, then Plan to Implement).
- Tasklist locator (B8, B9). The tasklist of issue N is the one package in the `to-do` folder of `.dev/tasks` whose `source.md` has the first line starting `# Summary: #<N> ` (the heading of `.dev/issues/<N>/issue-summary.md`, which the plan stage snapshots). Zero or several packages end the run `blocked`. It needs no `result.md`, so it works from Backlog, Ready, a repeat Implement and inside a Full chain right after the plan step.
- Implement at launch level worktree (B5, B6). The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351-354`). So at level worktree the agent stops after its claim steps, and the coordinator, after reading approval, assignment and labels, sends one closed instruction whose first line is `/sc:implement <tasklist path>`. When the claim for a re-armed Implement finds its worktree already launched (`already_launched` in `orca_worktree.py`), it launches nothing and writes `.dev/issues/<N>/continue.md` holding the line `continue: implement`; the coordinator reads that file like `stage.md`. At levels full and full submit the guard allows the agent to run `/sc:implement` itself (`launch-level-guard.sh:805`).
- Claim-time check (B10). A new read-only coordinator verb `claim-status` reports approval, assignment and labels without a plan reply; `stage-status` stays for the plan-hash channel.
- Result comments. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed, and the note says so.
- Store versions. The dispatch store `SCHEMA_VERSION` (`record.py:31`) becomes 2; the dry-run file keeps its own version 1 through a separate constant; the config version at `cycle.py:54` stays 1.
- Level none. Read `src/superclaude/commands/implement.md` (no `--unattended` mode) and the `/sc:implement` rules of `src/superclaude/core/WORKER-CONTRACT.md` (lines 261 to 271) and record either the exact worker command the contract permits or the closed outcome `implement_level_none` (no worker started).

Acceptance criteria:
- `docs/designs/issue-watcher-status-pipelines.md` has section 14 with each decision above and its reason, the Implement row in the section 2 table, and states that `GOVERNED_LEVELS_ALLOWED` is unchanged.
- Sections 1, 2, 3 and 9 name Implement consistently with section 14 and no stale "Research, Spec, Plan or Debug" four-Status statement remains.
- The level none decision names the exact command or `implement_level_none` with the line of `implement.md` or `WORKER-CONTRACT.md` it rests on.

## Phase 2: Implement in the watcher

## Task 2: Add Implement to the three closed Status tables

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`: `ALLOWED_STATUSES` (line 300) becomes `("Research", "Spec", "Plan", "Implement", "Debug")`. Edit `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (line 40) gets `"Implement": "implement"`, `PROMPT_PATTERN` (line 33) gets `implement` in its `--stage` alternation and the `ValueError` text of `build_claim_prompt` (line 133) names Implement. Edit `src/superclaude/cli/issue_pipeline/complete.py`: `END_STATUS` (line 55) gets `"Implement": "In review"`. Do not touch `GOVERNED_LEVELS_ALLOWED`. Update the tests that enumerate four Statuses: `tests/issue_watch/test_predicates.py` (lines 479 to 491), `tests/issue_watch/test_launch.py` (line 72), `tests/issue_pipeline/test_complete.py` (lines 157 to 165), `tests/issue_watch/test_cycle.py` (line 2779) and `tests/issue_watch/test_cli.py` (line 993).

Acceptance criteria:
- `project_check` accepts a live item at Implement; `build_claim_prompt(9, "Implement", "Full")` returns `/sc:issue --claim 9 --pipeline full --stage implement`, which fullmatches `PROMPT_PATTERN`; `launch_argv` still refuses any other prompt.
- `test_the_end_status_table_is_keyed_by_exactly_the_allowed_statuses` passes with five keys and a succeeded run at Implement moves the Status to In review.
- Callers keep working: `cycle._examine` and `cycle._revalidate` (through `project_check`), `cycle.py:1149` (`build_claim_prompt`), `cycle.py:1449` (`PROMPT_PATTERN`), `complete.complete`, and `tests/commands/test_issue_command.py` (lines 131 and 152).
- `uv run pytest tests/issue_watch/test_predicates.py tests/issue_watch/test_launch.py tests/issue_pipeline/test_complete.py -q` passes.

## Task 3: Store the observed Status and add the re-arm transition

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/record.py`. Add two fields to `StoreDoc`: `seen_status: Mapping[int, tuple[str, datetime]]` (the last observed Status word and its time) and `rearmed: Mapping[int, datetime]`. Raise `SCHEMA_VERSION` (line 31) from 1 to 2 and register `MIGRATIONS[1]` that adds two empty maps. The dry-run file checks `SCHEMA_VERSION` at lines 820 and 856: give it its own constant `DRY_RUN_SCHEMA_VERSION = 1` so a dry-run file written before this change stays valid; leave the config version at `cycle.py:54` alone. Extend `validate`, `_to_raw` and `init_state` (line 753) for the new keys. Add `set_seen_status(doc, n, status, now)` (keeps only closed Project Status words of at most 40 characters, prunes issues no longer discovered, like `set_considered` at line 738) and `rearm(doc, n, now)`: it requires state `claimed` (any other state raises `TransitionError`), removes the entry as `reset_entry` (line 706) does, moves a non-null `consumed_at` into `consumed_log`, prunes the log, and sets `rearmed[n] = now`. Add tests to `tests/issue_watch/test_record.py`: migration of a version 1 file, round trip, `rearm` from `claimed` with the day-cap count (`day_cap_count`, line 699) equal before and after, refusal from every other state, pruning, and a dry-run file at version 1 still loading. Find every test that asserts the store version with a search for `SCHEMA_VERSION` and `schema_version` in `tests/issue_watch/` (about 20 sites in `test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py`, `test_first_run.py`) and update only the store-version ones.

Acceptance criteria:
- A version 1 store loads, is migrated in memory to version 2 with empty maps and is saved at version 2; a version 3 file is still refused with the existing `StoreError`; a version 1 dry-run file still loads.
- After `rearm` the entry is absent and `day_cap_count` is unchanged, so repeated runs of one issue cannot exceed `DAY_CAP` (`cycle.py:36`).
- `FileStore` (line 334) writes the new keys through its existing atomic save, and `tests/issue_watch/test_record.py`, `test_concurrency.py` and `test_crash_injection.py` pass.

## Task 4: Add the Implement source check and its audit reasons

Depends on: Task 2

Edit `src/superclaude/cli/issue_watch/predicates.py`: add `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")` and `implement_source_check(status_name, seen_status)`, returning None when `status_name` is not Implement or `seen_status` is in the tuple, `implement_source_unknown` when `seen_status` is None and `implement_source_invalid` for any other value. Add the constant `ADVANCE_MARKER_PREFIX` (the text `sc:issue:advance` inside the HTML comment form) next to `CLAIM_MARKER` (line 14), and `advance_marker_newer(markers, own_login, since)`, which is True when an own-login advance marker comment (the marker text of Task 1) has `marker_time` later than `since`. Edit `src/superclaude/cli/issue_watch/audit.py`: add the reasons `implement_source_unknown`, `implement_source_invalid` and `implement_coordinator_move` to `REASON_TABLE` (line 25) as skips with exit 0, beside `level_gated`. Update `tests/issue_watch/test_audit.py` (the pinned reason count at lines 217 to 221 rises from 60 to 63, and the name tables near lines 84 and 148) and add the full Status matrix and the marker cases to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
- The matrix covers every Status word and None for both arguments; Backlog, Ready and In review pass, every other value fails and a missing value fails closed.
- `advance_marker_newer` ignores a marker by another login, a marker older than `since` and a comment without the marker.
- `audit.py` still rejects unknown reason words; the pinned count is exactly 63; `tests/issue_watch/test_audit.py` and `tests/issue_watch/test_predicates.py` pass.

## Task 5: Read the advance marker comments

Depends on: Task 4

Edit `src/superclaude/cli/issue_watch/github.py`. `argv_comments` (line 298) builds its jq filter from `CLAIM_MARKER` (line 66); give it an optional `marker` argument that defaults to `CLAIM_MARKER`, so the claim read is unchanged. Add `advance_marker_comments(runner, budget, n, timeout_for, *, repo)` beside `marker_comments` (line 1019), returning `MarkerEvidence` for comments holding the advance marker prefix, failing closed with the reason `marker_unreadable` like `marker_comments`. The read matches on `ADVANCE_MARKER_PREFIX`, defined in `predicates.py` by Task 4. Add tests to `tests/issue_watch/test_github.py` (argv shape with and without a marker, the new read, failure closed) and keep `tests/issue_watch/test_marker_contract.py` passing.

Acceptance criteria:
- `marker_comments` issues the same argv as before for the claim marker (the existing tests of `test_github.py` pass unchanged).
- A failed or incomplete read of the advance comments returns the failure, never an empty tuple, so a failed read cannot let a coordinator move pass as a person's move.
- `github.py` stays read-only: `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.

## Task 6: Wire the source check, the re-arm and the Status record into the watcher cycle

Depends on: Task 3, Task 4, Task 5

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `_examine` (line 976): for a `claimed` entry, read the Project item, and when its Status is Implement apply `predicates.implement_source_check` with the stored `seen_status`, then read `advance_marker_comments` and refuse with `implement_coordinator_move` when `advance_marker_newer(..., since=<observed time of the stored seen_status>)`; on success call `record.rearm` and continue through the existing owner, approval, label and edit checks. The two `_hit` calls (lines 972 and 1009) receive `max(approval.approved_at, rearmed.get(n))` as their floor. For a first claim at Implement apply the same source check after `project_check` (line 1025). Record the observed Status with `record.set_seen_status` each time `_examine` reads a Project item, and persist it in `_commit_store` (line 1223); the watcher already reads that item once per examined issue, and the read added for `claimed` entries is bounded by the existing `CallBudget` (a budget refusal ends the issue with the existing `budget_exhausted` skip). `_revalidate` (line 1055) repeats the source check against the value stored before this cycle. Do not change `_launch` ordering, the day cap, the origin check or the gate at line 1032. Add tests to `tests/issue_watch/test_cycle.py` using its `world` fixture: Implement from each of Backlog, Ready and In review launches with the prompt `--stage implement`, including the case where the issue already carries the first run's claim marker (B1); the two-cycle sequence In review then Implement launches once and a third cycle does not launch again (B2); the day-cap count is unchanged by the re-arm (B3); from Research, Spec, Plan, Debug, Done and an unseen state nothing launches; the coordinator sequence Spec, Plan, Implement never launches; a coordinator advance marker newer than the last non-Implement observation ends `implement_coordinator_move` and a person's move after an old marker still launches (B4); an unapproved, unassigned, unlabelled or edited-after-approval issue does not launch; approval granted after the move fails closed with `implement_source_unknown`; a Status moved between examine and launch ends `revalidation_failed`; with the gate set to False level worktree still ends `level_gated`.

Acceptance criteria:
- An approved, assigned, labelled issue seen at In review in one cycle and at Implement in the next launches once with the closed prompt although its earlier run's claim marker is on the issue.
- The dry run (`would_launch`) and the real run agree for Implement, and `tests/issue_watch/test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_security_invariants.py` and `test_no_text.py` pass.
- `_candidates` (line 846) and `_launch` keep their signatures and no issue text reaches the prompt.

## Phase 3: Route Implement through the claim

## Task 7: Add the implement stage to the claim command and skill flags

Depends on: Task 2

Edit `src/superclaude/commands/issue.md`: the `argument-hint` (line 9), the `--stage` row of the Options table (line 45) and the STOP rule at line 62 accept `implement` as a fifth value (`research`, `spec`, `plan`, `implement`, `debug`) and say that `implement` runs `/sc:implement` on the issue's existing tasklist. Make the matching flag text edits in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (found with a search for `research|spec|plan|debug`). Update `tests/commands/test_issue_command.py` (the prompt tests at lines 131 and 152 and the stage-value assertions) and `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `/sc:issue --claim 9 --pipeline full --stage implement` parses; `--stage implement` with `--create` still stops with `E-CLAIM-ONLY-FLAG`; an unknown stage lists the five allowed values.
- The `argument-hint`, the Options table and the STOP list name the same five values; `tests/commands/test_issue_command.py` and `tests/skills/test_issue_protocol.py` pass.

## Task 8: Give every claim stage its chain per level with the tasklist locator and the continue request

Depends on: Task 1, Task 7

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5. Step 2 (line 81) is rewritten so `--stage` selects a chain by level: at levels none and worktree every stage runs only its own command (research `/sc:research`, spec `/sc:design` or `/sc:brainstorm` then `/sc:design`, plan `/sc:workflow`, implement `/sc:implement` on the located tasklist, debug `/sc:troubleshoot`) and the run ends In review; at levels full and full submit the chains are research alone; spec then plan then implement; plan then implement; implement alone; debug alone. The sentence "The stage command never runs `/sc:implement` or `/task`" is replaced by the rule that only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`. Step 4 (line 83): `Plan boundary: before step 1` for the implement stage at level worktree (that step is the coordinator's instruction, not the agent's own, see Task 9) and the existing meaning elsewhere. Add the tasklist locator exactly as section 14 of the design note states it (the one package in the `to-do` folder of `.dev/tasks` whose `source.md` first line starts `# Summary: #<N> `; zero or several end `blocked`); in a Full chain the implement step runs the locator right after the plan step, which has just created that package. In Wave 8 (line 118) add: when the launch step reports `already_launched` and the stage is implement, launch nothing and write `.dev/issues/<N>/continue.md` holding the one line `continue: implement`. Update `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` (line 6 stage list) and the stage rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, and the `launch_status` documentation at `SKILL.md:131`. Update `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `claim.md`, `next-steps.md` and `chains.md` give the same chain for each of the five stages at each of the four levels, matching the matrix of section 14.
- The locator rule states the three outcomes and the two that end `blocked`, and does not read `result.md`; a test builds a fresh Full run with no `result.md` and a Backlog-sourced Implement and finds the package in both.
- The `already_launched` rule names the file and the line; callers keep working: the `/sc:recommend` skip of Wave 5, `scripts/orca_worktree.py prompt`, `tests/skills/test_issue_protocol.py` passes.

## Task 9: Make the launch prompt level-aware and add the implement block and the stage.md signal

Depends on: Task 8

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`. Split the plan block (line 45) as the debug blocks are split: `plan` (levels none and worktree: stop at the tasklist package, never run `/sc:implement` or `/task`) and `planfull` (levels full and full submit: after the tasklist package exists continue with the implement step of the chain). Add an `implement` block: at levels full and full submit run `/sc:implement` on the located tasklist through the Skill tool, treating the Status Implement plus the issue's approval as the owner's go, and write `blocked` when the locator finds none or several; at level worktree the agent runs no implement step itself (the guard would refuse it) and instead prints the tasklist path and the words `Waiting for the coordinator`, then waits for the coordinator's first-line `/sc:implement` instruction. Extend the worktree block (lines 22 to 25) with that exception. Add to the `common` block the rule that at the start of every stage, including a stage a person tells the agent in the session to begin, the agent writes `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>`. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `STAGES` (line 757) gets `implement`; `render_prompt` (line 760) chooses `plan` or `planfull` and `implement` by level the way it chooses `debugworktree` or `debugfull` (lines 782 to 788), and its docstring says so; the `--stage` argument choices (line 1918) follow `STAGES`. Update `tests/skills/test_issue_orca_worktree.py` for the blocks and the argparse choices.

Acceptance criteria:
- A rendered prompt for `--level full --stage plan` and for `--level full --submit --stage plan` contains the continue-to-implement text and does not contain the unconditional prohibition; `--level worktree --stage plan` still contains the prohibition (B7).
- `--level worktree --stage implement` renders `common`, `worktree`, `implement`, `result` in that order and tells the agent to wait; `--level full --stage implement` tells it to run `/sc:implement`.
- Every rendered prompt tells the agent to write `stage.md` and still forbids it to post, label or change a Project field; `tests/skills/test_issue_orca_worktree.py` passes and `make verify-sync` shows no drift after `make sync-dev`.

## Phase 4: Coordinator movement

## Task 10: Key the result comment marker by stage

Depends on: Task 2

Edit `src/superclaude/cli/issue_pipeline/complete.py`: `result_marker(issue, run_id)` (line 130) gains an optional `stage: str | None = None`; with a stage from the closed set `research`, `spec`, `plan`, `implement`, `debug` the marker is the existing marker text with ` stage=<word>` added before its closing tag, without one it is unchanged. `complete(...)` (line 346) gets an optional `stage` argument that it validates against that set (`refused:bad_stage` joins `RESULT_WORDS`) and passes to `result_marker` and `_marker_present` (line 312). Edit `src/superclaude/cli/issue_pipeline/cli.py`: the `complete` command (line 226) gets an optional `--stage`. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: a second stage under one approval posts its own comment; the same stage twice posts one (the known limit, stated in the design note); the marker never contains the claim marker; a bad stage is refused before any `gh` call; the module still writes only through the two `gh` forms it names (test at line 417).

Acceptance criteria:
- A call without `--stage` behaves exactly as before.
- Two calls for one approval with `--stage plan` and `--stage implement` post two comments; repeating either posts nothing new and returns `completed`.
- `superclaude issue-pipeline complete --help` lists `--stage`; `tests/issue_pipeline/test_complete_cli.py` passes.

## Task 11: Add the coordinator's advance verb with the advance marker

Depends on: Task 5, Task 10

Edit `src/superclaude/cli/issue_pipeline/complete.py`: add `STAGE_MOVES`, the closed set of adjacent `(from, to)` pairs: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Spec, Plan and Implement; and `advance(repo, issue, project_id, from_status, to_status, runner)`. It validates its inputs like `_validate`, refuses a pair outside `STAGE_MOVES` with `refused:bad_transition`, reads the one live Project item with the existing `_items` and `_select`, and moves the Status with `MOVE_MUTATION` only when the current Status equals `from_status`; any other current Status returns `status_moved_by_person` and writes nothing. For `to_status == "Implement"` it first posts one own-login comment with the advance marker of Task 1 (prefix `ADVANCE_MARKER_PREFIX` from `predicates.py`, with the UTC time) through the same `gh` comment form `complete` uses, and refuses with `failed:advance_marker` and no move when that post fails. Add the closed words to `RESULT_WORDS`. Edit `src/superclaude/cli/issue_pipeline/cli.py`: a new `advance` command beside `complete` (line 226) with `--repo`, `--issue`, `--project-id`, `--from`, `--to`, printing one closed word and exiting `_EXIT_REFUSED` for `refused:` and `failed:` words. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: every allowed pair moves; Plan to Spec, Implement to Research and Debug to anything are refused; the marker is posted before the mutation and only for Implement; a failed marker post means no mutation; a person's move leaves the Status alone; zero or two live items and a missing option are refused with no write; a failed mutation returns `failed:status_move`; `test_the_module_writes_only_through_the_two_gh_forms_it_names` still passes.

Acceptance criteria:
- `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Plan --to Implement` against the fake runner issues one comment write, then one GraphQL mutation, and prints `advanced`; `--from Spec --to Plan` issues no comment.
- No issue text is echoed, only closed words; `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` and `tests/issue_watch/test_security_invariants.py` pass.
- `complete()` and `advance()` share the item selection code, so a change to `_select` reaches both.

## Task 12: Add the claim-time status verb for the coordinator's safeguard read

Depends on: Task 4

`stage-status` (`src/superclaude/cli/issue_pipeline/cli.py:409`) answers `no-plan-reply` when no coordinator plan reply exists (`stage_predicates.py:262-264`), so it cannot confirm claim-time approval at levels other than a plan boundary, or after an in-session go-ahead. Add a read-only module `src/superclaude/cli/issue_pipeline/claim_status.py` that composes the existing reads of `src/superclaude/cli/issue_watch/github.py` (`reread` line 1127, `events` line 997, `edits`, `project_items` line 1070) and the predicates `approval_of`, `is_intended_owner`, `unchanged_since` and `project_check`, mirroring `cycle._revalidate` (line 1055), and prints closed keys: `approval` (accepted or the closed refusal reason), `assignee` (own or other), `labels` (trigger and approval label present or the missing one), `status` (the live Status word) and `edited_since_approval`. Add the command `claim-status` to `src/superclaude/cli/issue_pipeline/cli.py` with the options `--repo` and `--config` that `stage-status` has (the config loader `_load_stage_inputs` at line 266 is reused). It writes nothing and prints no GitHub text. Leave `stage-status` unchanged for the plan-hash channel. Add `tests/issue_pipeline/test_claim_status.py` using the fake runner: approved without a plan reply is accepted; a revoked approval, a reassigned issue, a removed trigger label, a removed approval label, an edit after approval and a Status other than the five acting ones each give their closed word.

Acceptance criteria:
- `superclaude issue-pipeline claim-status --repo IronbellyOrg/IronClaude 9` on an approved issue with no plan reply prints `approval: accepted`; every refusal case of the test prints its closed word and exits non-zero.
- The module issues only read calls (`tests/issue_watch/test_security_invariants.py` and the no-write test of the new file pass), and `tests/issue_pipeline/test_stage_status.py` and `test_stage_predicates.py` still pass unchanged.

## Task 13: Add the implement row to the worker brief, or its closed refusal, at level none

Depends on: Task 1, Task 2, Task 4

Edit `src/superclaude/cli/issue_pipeline/brief.py`: `STAGES` (line 19) gets `implement` and `build` (line 52) builds that row. Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: add an `[implement]` section whose `Command:` line is the one Task 1 fixed for level none, naming the tasklist through the locator of section 14, and rewrite the comment at lines 1 to 7 and the head line `Local commit: not authorized` so they no longer say that no row runs `/sc:implement`. If Task 1 recorded that level none cannot run `/sc:implement` as a worker, `build` instead raises `BriefRefused("implement-level-none")`, the template gets no row, and the watcher ends such a launch with the closed reason `implement_level_none` (added to `audit.py` `REASON_TABLE` as a skip, which moves the pinned count of Task 4 to 64 and `test_audit.py` with it). Update `tests/issue_pipeline/test_brief.py` and the copy test in `tests/skills/test_worker_contract.py` that keeps the five fixed brief lines equal to section 5 of `src/superclaude/core/WORKER-CONTRACT.md`.

Acceptance criteria:
- `brief.build(9, "implement")` returns the fixed brief or raises the closed refusal named in section 14; in both cases no issue text can enter the output.
- The existing four rows render byte for byte as before; `tests/issue_pipeline/test_brief.py` and `tests/skills/test_worker_contract.py` pass.

## Phase 5: Coordinator duties

## Task 14: Update the coordinator's issue pipeline duties for Implement, stepwise moves and continuation

Depends on: Task 6, Task 9, Task 11, Task 12, Task 13

Edit `src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties" (lines 292 to 303). The "Status to command" bullet (line 297) gains the Implement row and the level none outcome of Task 13. The "Completion" bullet (line 302) gains `--stage`, and says the end Status of every stage is In review. Replace the use of `stage-status` as the approval, assignment and label read of every new step with `claim-status` (Task 12), and keep `stage-status` for the plan-hash approval of the existing plan boundary. Add these bullets. Stage progress: at each wake the coordinator reads `.dev/issues/<N>/stage.md` of a launched agent (found through the `/sc:sweep` report it already reads) and, only when `claim-status` shows approval, assignment and labels still hold and the file's stage differs from the live Status, walks the allowed pairs of `STAGE_MOVES` in order with `superclaude issue-pipeline advance`; this also covers a stage a person told the agent to start in the session. Continuation: when a person moves a worktree-level issue out of In review, or `continue.md` holds `continue: implement`, the coordinator rereads approval, assignment, labels and the Project item with `claim-status`, and only then sends the agent in that worktree one closed instruction through `orca terminal send`: for Implement the first line is `/sc:implement <tasklist path>` (the tasklist from the locator of section 14; zero or several: it sends nothing and reports `blocked`), for the other stages the closed command of the new Status; the instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Issue text never enters the instruction. Re-arm: a person's move to Implement is picked up by the watcher, not by the coordinator. The "Never" bullet (line 303) keeps "act on a Status move alone", and the continuation bullet says it is not an exception because `claim-status` is read first. Update `tests/skills/test_worker_contract.py` for the new bullets. Add a behavioural test to `tests/hooks/test_launch_level_guard.py` that binds a real worktree-level guard session and shows that a prompt whose first line is `/sc:implement` releases it while an agent's own `/sc:implement` call in the fresh session stays refused (`LL-IMPL`), which proves the Task 9 and Task 14 split.

Acceptance criteria:
- The duties name `advance`, `claim-status`, `--stage` on `complete`, `stage.md`, `continue.md`, the closed transition set and the continuation template, and say that issue text never enters an instruction the coordinator sends.
- The "Never" bullet still forbids acting on a Status move alone and the continuation bullet requires the `claim-status` read first.
- `tests/skills/test_worker_contract.py` and the new guard test pass, and the five brief lines that `test_brief.py` compares are unchanged.

## Phase 6: Documentation sweep and final regression run

## Task 15: Bring the remaining documents in line and run the regression gate

Depends on: Task 14

Edit the documents that still list four stages: `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (found by a search for `research|spec|plan|debug` and for "Research, Spec, Plan"); each gets Implement, the re-arm rule and a pointer to section 14 of `docs/designs/issue-watcher-status-pipelines.md`. Then run `make sync-dev` and write the output of these checks to `./artifacts/t15-regression.log`: `uv run pytest tests/issue_watch/ tests/issue_pipeline/ tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/hooks/ -q`, `uv run pytest -q`, `make lint` and `make verify-sync`.

Acceptance criteria:
- The three documents name Implement and no longer say only four Statuses act; each links section 14.
- `./artifacts/t15-regression.log` shows the focused suites, the full suite, `make lint` and `make verify-sync` passing; any failure is recorded with its test name and not hidden.
- `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True` and its coupling test passes, which shows the ship gate was not touched.
