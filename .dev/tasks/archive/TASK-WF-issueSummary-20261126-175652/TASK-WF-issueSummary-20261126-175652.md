---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issueSummary-20261126-175652
version: "1"
priority: Medium
created_date: "2026-11-26"
---

# Implement Status and stepwise Status movement for the issue pipeline (issue 891)

Source: ./source.md
Goal: An approved, assigned and labelled issue that a person moves to Implement from Backlog, Ready or In review runs `/sc:implement` on its existing tasklist; the Research, Spec, Plan, Implement, Full, Full + Submit and Worktree pipelines move the Project Status step by step and end in In review; a person's move out of In review, or an in-session go-ahead, is followed by the coordinator; every existing safeguard stays.

## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label and approval-label checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened by any task.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed by any task. The file currently holds `True` (opened 2026-11-25); the issue summary says `False`, which is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with `blocked`; no task may select a tasklist by guessing.
- Edit only under `src/superclaude/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev` and are not hand-edited.
- Automated checks use fake `gh` and Orca runners (the existing `World` helper in `tests/issue_pipeline/test_complete.py` and the `world` fixtures in `tests/issue_watch/test_cycle.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 5, 12), Full from Research, Spec, Plan and Implement (Tasks 7, 8, 10, 12), Full + Submit (Tasks 7, 8), Worktree to In review (Tasks 7, 9, 12), move out of In review (Tasks 5, 12), in-session go-ahead (Tasks 8, 10, 12).

## Phase 1: Record the design decisions

## Task 1: Add the Implement and stepwise-movement addendum to the status-pipelines design

Edit `docs/designs/issue-watcher-status-pipelines.md`. Add a section 14 "Implement and stepwise Status movement (issue 891)" and update section 1 (acting Statuses), the section 2 decision table (an Implement row), section 3 (the stage list of the launch prompt) and section 9 (end Status table) so they agree with it. Section 12 gets a table of the files that Tasks 2 to 13 of this plan change. Read `src/superclaude/cli/issue_watch/record.py` (`mark_claimed` at line 654, `ENTRY_STATES`), `src/superclaude/cli/issue_watch/cycle.py` (`_examine` at line 976) and `src/superclaude/cli/issue_pipeline/complete.py` (`result_marker`, `complete`) before writing, because the decisions below rest on them. Section 14 records these decisions, each with its reason:

- Previous-Status evidence. GitHub keeps no history of a Project Status value, so the watcher records the last Status it observed for each issue (`seen_status` in its store). Implement is eligible only when the recorded value is Backlog, Ready or In review; a missing record means no trigger (fail closed, reason `implement_source_unknown`).
- Re-arm. Today an entry in state `claimed` ends in `already_dispatched` (`cycle._examine`, line 981), so a second run for the same issue can never start. A person's move to Implement from In review, Backlog or Ready re-arms a `claimed` entry; nothing else does.
- Result marker. The result comment marker is keyed by issue and approval event id, so a second run under the same approval would be suppressed as a duplicate. The marker gets an optional `stage=<word>` token that makes the key unique per stage.
- Transition table, per starting Status and level (none, worktree, full, full submit): Research ends In review; Spec moves to Plan, then Implement, then In review at the levels full and full submit and ends In review at the levels none and worktree; Plan moves to Implement then In review at full and full submit and ends In review elsewhere; Implement ends In review; Debug ends In review.
- Progress signal. The agent writes the one-line closed file `.dev/issues/<N>/stage.md` (`stage: research|spec|plan|implement|debug`) when it starts a stage, including a stage a person told it to start in the session. The coordinator mirrors that value into the Status only through a new coordinator verb and only along the closed forward transitions.
- Tasklist locator. The Implement stage uses the one tasklist package named in the `artifacts:` line of the `.dev/issues/<N>/result.md` written by the plan stage; zero or several candidates end the run `blocked`.
- Level none. Read `src/superclaude/commands/implement.md` and the `/sc:implement` rules of `src/superclaude/core/WORKER-CONTRACT.md` (lines 261 to 271). `implement.md` has no `--unattended` mode, so the section records either the exact worker command that the contract permits, or, when none exists, that level none with Status Implement ends with the closed reason `implement_level_none` and starts no worker.
- Continuation after In review. The coordinator acts on a person's move out of In review only after rereading approval, assignment and labels (`stage-status`); a Status move alone never acts. The instruction it sends the agent is a closed template; issue text is data the agent reads itself.

Acceptance criteria:
- `docs/designs/issue-watcher-status-pipelines.md` contains section 14 with each decision above and its reason, the Implement row in the section 2 table, and states that `GOVERNED_LEVELS_ALLOWED` is unchanged.
- Sections 1, 2, 3 and 9 name Implement consistently with section 14, and a search of the file for "Research, Spec, Plan or Debug" finds no stale four-Status statement.
- The level none decision names the exact command or the `implement_level_none` outcome, with the line of `implement.md` or `WORKER-CONTRACT.md` it rests on.

## Phase 2: Implement in the watcher

## Task 2: Add Implement to the three closed Status tables

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/predicates.py`: `ALLOWED_STATUSES` (line 300) becomes `("Research", "Spec", "Plan", "Implement", "Debug")`. Edit `src/superclaude/cli/issue_watch/launch.py`: `STAGE_OF_STATUS` (line 40) gets `"Implement": "implement"`, `PROMPT_PATTERN` (line 33) gets `implement` in its `--stage` alternation, and the `ValueError` text of `build_claim_prompt` (line 133) names Implement. Edit `src/superclaude/cli/issue_pipeline/complete.py`: `END_STATUS` (line 55) gets `"Implement": "In review"`. Do not touch `GOVERNED_LEVELS_ALLOWED`. Update the tests that enumerate the four Statuses: `tests/issue_watch/test_predicates.py` (lines 479 to 491), `tests/issue_watch/test_launch.py` (line 72), `tests/issue_pipeline/test_complete.py` (lines 157 to 165), `tests/issue_watch/test_cycle.py` (line 2779) and `tests/issue_watch/test_cli.py` (line 993).

Acceptance criteria:
- `project_check` accepts a live item at Implement; `build_claim_prompt(9, "Implement", "Full")` returns `/sc:issue --claim 9 --pipeline full --stage implement` and that string fullmatches `PROMPT_PATTERN`; `launch_argv` still refuses any other prompt.
- `test_the_end_status_table_is_keyed_by_exactly_the_allowed_statuses` in `tests/issue_pipeline/test_complete.py` passes with five keys, and a succeeded run at Implement moves the Status to In review.
- Callers that read these tables keep working: `cycle._revalidate` and `cycle._examine` (through `project_check`), `cycle.launch_argv` use, `complete.complete`, `tests/commands/test_issue_command.py` (lines 131 and 152).
- `uv run pytest tests/issue_watch/test_predicates.py tests/issue_watch/test_launch.py tests/issue_pipeline/test_complete.py -q` passes.

## Task 3: Store the last observed Status and add the re-arm transition

Depends on: Task 1

Edit `src/superclaude/cli/issue_watch/record.py`. Add a `seen_status: Mapping[int, str]` field to `StoreDoc`, raise `SCHEMA_VERSION` from 1 to 2, register `MIGRATIONS[1]` that adds `"seen_status": {}` to an old document, extend `validate`, `_to_raw` and `init_state` (line 753, which builds the empty `StoreDoc`) for the new key, and add two pure functions: `set_seen_status(doc, n, status, now)` (keeps only values of at most 40 characters from the closed Project Status words, drops entries for issues no longer discovered, like `set_considered` at line 738) and `rearm(doc, n, now)` (moves an entry in state `claimed` back so that `_examine` can run it again, resetting `attempts`, `launches`, `operation_id` and `last_reason` and keeping the approval fields; any other state raises `TransitionError`). Add tests in `tests/issue_watch/test_record.py`: migration of a version 1 file, round trip, `rearm` from `claimed` and refusal from every other state, pruning. Update the `SCHEMA_VERSION` readers pinned in `tests/issue_watch/test_cycle.py` (17 occurrences), `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py` and `test_first_run.py` where they assert version 1.

Acceptance criteria:
- A store file written at version 1 loads, is migrated in memory to version 2 with an empty `seen_status`, and is saved at version 2; a version 3 file is still refused with the existing `StoreError`.
- `rearm` on a `claimed` entry yields an entry that `_examine`'s state checks no longer treat as `already_dispatched`; on `pending`, `launched`, `unknown`, `failed` and `abandoned` it raises `TransitionError`.
- `FileStore` (class at line 334) writes the new key atomically through its existing save path, and `tests/issue_watch/test_record.py`, `test_concurrency.py` and `test_crash_injection.py` pass.

## Task 4: Add the Implement source check and its audit reasons

Depends on: Task 2, Task 3

Edit `src/superclaude/cli/issue_watch/predicates.py`: add `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")` and `implement_source_check(status_name, seen_status)`, which returns None when `status_name` is not Implement or when `seen_status` is in `IMPLEMENT_SOURCE_STATUSES`, `implement_source_unknown` when `seen_status` is None, and `implement_source_invalid` for any other value (Research, Spec, Plan, Implement, Debug, Done, In progress). Edit `src/superclaude/cli/issue_watch/audit.py`: add both reasons to `REASON_TABLE` (line 25) as skips with exit 0, next to `level_gated`. Update `tests/issue_watch/test_audit.py` (the pinned reason count near line 78 and the table near line 148) and add the full status matrix to `tests/issue_watch/test_predicates.py`.

Acceptance criteria:
- The matrix test covers every Status word and None for both arguments and passes; Backlog, Ready and In review pass, every other previous value fails, and a missing value fails closed.
- `audit.py` rejects an unknown reason word as before and accepts the two new ones; the pinned count in `test_audit.py` is updated by exactly two.
- `tests/issue_watch/test_audit.py` and `tests/issue_watch/test_predicates.py` pass; nothing else in `audit.py` changes.

## Task 5: Wire the source check, the re-arm and the Status record into the watcher cycle

Depends on: Task 3, Task 4

Edit `src/superclaude/cli/issue_watch/cycle.py`. In `_examine` (line 976) read the Project item before the `already_dispatched` shortcut for a `claimed` entry: when the item's Status is Implement and the entry is `claimed`, apply `predicates.implement_source_check` with the stored `seen_status`; on success call `record.rearm` and continue through the existing approval, assignment, label and edit checks; on failure raise `_Skip` with the returned reason. For a first claim at Implement apply the same source check after `project_check` (line 1025). Record the observed Status with `record.set_seen_status` every time a Project item is read in `_examine`, including the skip paths, and persist it in `_commit_store` (line 1223) so a skipped Backlog, Ready or In review item is remembered. Repeat the source check in `_revalidate` (line 1055) against the value stored before this cycle, so a Status moved between examine and launch cannot launch Implement. Do not change `_launch` ordering, the day cap, the origin check or the `GOVERNED_LEVELS_ALLOWED` gate (line 1032). Add tests to `tests/issue_watch/test_cycle.py` using its `world` fixture: Implement from each of Backlog, Ready and In review launches with prompt `--stage implement`; Implement from Research, Spec, Plan, Debug, Done and from an unseen state does not launch; a coordinator-style sequence Spec then Plan then Implement observed in consecutive cycles never launches Implement; an unapproved, unassigned or unlabelled issue at Implement does not launch; a Status moved between examine and launch ends `revalidation_failed`; with the gate set to False the level `worktree` still ends `level_gated`.

Acceptance criteria:
- An approved, assigned, labelled issue observed at In review in one cycle and at Implement in the next launches once with the closed prompt; the `claimed` entry of its earlier run is re-armed first and the run is recorded under the same approval fields.
- The decision lines of the dry run (`would_launch`) and the real run agree for Implement, and `tests/issue_watch/test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_security_invariants.py` and `test_no_text.py` pass.
- The callers of `_examine` (`_candidates`, line 846) and `_launch` keep their signatures, and no issue text reaches the prompt (`tests/issue_watch/test_no_text.py`).

## Phase 3: Route Implement through the claim

## Task 6: Add the implement stage to the claim command and skill flags

Depends on: Task 2

Edit `src/superclaude/commands/issue.md`: the `argument-hint` (line 9), the `--stage` row of the Options table (line 45) and the STOP rule at line 62 accept `implement` as a fifth value (`research`, `spec`, `plan`, `implement`, `debug`) and say that `implement` runs `/sc:implement` on the issue's existing tasklist. Make the matching flag text edits in `src/superclaude/skills/sc-issue-protocol/SKILL.md` (the lines that list the four stages, found with a search for `research|spec|plan|debug`). Update `tests/commands/test_issue_command.py` (the prompt tests at lines 131 and 152 and the stage-value assertions) and `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `/sc:issue --claim 9 --pipeline full --stage implement` parses; `--stage implement` with `--create` still stops with `E-CLAIM-ONLY-FLAG`; an unknown stage lists the five allowed values.
- The `argument-hint` front matter, the Options table and the STOP list name the same five values, and `tests/commands/test_issue_command.py` and `tests/skills/test_issue_protocol.py` pass.

## Task 7: Give every claim stage its chain per level, including the tasklist locator and plan boundary

Depends on: Task 1, Task 6

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5. Step 2 (line 81) is rewritten so that `--stage` selects a chain by level instead of a single command: at the levels none and worktree every stage runs only its own command (research `/sc:research`, spec `/sc:design` or `/sc:brainstorm` then `/sc:design`, plan `/sc:workflow`, implement `/sc:implement` on the located tasklist, debug `/sc:troubleshoot`) and the run ends In review; at the levels full and full submit the stage chains are research alone; spec then plan then implement; plan then implement; implement alone; debug alone. The sentence "The stage command never runs `/sc:implement` or `/task`" is replaced by the rule that only the implement stage, and the chains that reach it at level full, run `/sc:implement`. Step 4 (line 83) sets `Plan boundary: before step 1` for the implement stage and for the levels full and full submit leaves its existing meaning; the `worktree` level text is amended so that Status Implement counts as the human go for the implement step only. Add the tasklist locator: the implement step names the one package under `.dev/tasks/` listed on the `artifacts:` line of `.dev/issues/<N>/result.md` of the plan stage; if the line is missing, lists no tasklist or lists more than one, `next-steps.md` carries the single step "write result.md with outcome blocked" and no `/sc:implement`. Update `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` (line 6 stage list) and the stage rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md`. Update `tests/skills/test_issue_protocol.py` for the new chains and the locator rule.

Acceptance criteria:
- `claim.md`, `next-steps.md` and `chains.md` give the same chain for each of the five stages at each of the four levels, matching the transition table of section 14 of the design note.
- The locator rule states the three outcomes (one tasklist, none, several) and the two of them that end `blocked`; no rule picks a tasklist by name pattern or by date.
- Callers that read these files keep working: `/sc:recommend` skipping (`recommend.md` line of Wave 5), `scripts/orca_worktree.py prompt`, and `tests/skills/test_issue_protocol.py` pass.

## Task 8: Add the implement launch block and the stage.md progress signal to the launch prompt

Depends on: Task 7

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: add a new block named `implement`, opened by a marker line of the same form as the existing ones (stage implement: run `/sc:implement` on the located tasklist through the Skill tool; Status Implement plus the issue's approval is the owner's go, so the worktree level's "Do not run `/sc:implement`" sentence does not apply to this stage; stop and report `blocked` when the locator finds no or several tasklists), extend the worktree block (lines 22 to 25) with that exception, and add to the `common` block the rule that at the start of every stage, including a stage a person tells the agent in the session to begin, the agent writes `.dev/issues/<N>/stage.md` holding exactly one line `stage: <research|spec|plan|implement|debug>`. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: `STAGES` (line 757) gets `implement`, the `render_prompt` docstring and stage-block selection (lines 782 to 788) treat `implement` like `research`, `spec` and `plan` (one block for every level), and the `--stage` argument choices (line 1918) follow `STAGES`. Update `tests/skills/test_issue_orca_worktree.py` for the new block and the argparse choices.

Acceptance criteria:
- `orca_worktree.py prompt --level worktree --stage implement --number 9 --repo owner/repo ...` renders `common`, `worktree`, `implement` and `result` blocks in that order and no `debug` block; the same for `--level full` with `--submit` adding `submit`.
- The rendered prompt tells the agent to write `stage.md` and still forbids the agent to post, label or change a Project field.
- `tests/skills/test_issue_orca_worktree.py` and `tests/skills/test_issue_protocol.py` pass, and `make verify-sync` reports no drift after `make sync-dev`.

## Phase 4: Move the Status from the coordinator

## Task 9: Key the result comment marker by stage

Depends on: Task 1, Task 2

Edit `src/superclaude/cli/issue_pipeline/complete.py`: `result_marker(issue, run_id)` (line 130) gains an optional `stage: str | None = None`; with a stage from the closed set `research`, `spec`, `plan`, `implement`, `debug` the marker is the existing marker text with ` stage=<word>` added before its closing tag, without one it is unchanged. `complete(...)` (line 346) gets an optional `stage` argument that it validates against that set (`refused:bad_stage` added to `RESULT_WORDS`) and passes to `result_marker` and `_marker_present`. Edit `src/superclaude/cli/issue_pipeline/cli.py`: the `complete` command (line 226) gets an optional `--stage` option. Extend `tests/issue_pipeline/test_complete.py` and `tests/issue_pipeline/test_complete_cli.py`: a second run of the same approval at another stage posts its own comment; the same stage twice posts one; the marker never contains the claim marker; a bad stage is refused before any `gh` call; the module still writes only through the two `gh` forms it names (test at line 417).

Acceptance criteria:
- A call without `--stage` behaves exactly as before (all existing tests of `test_complete.py` pass unchanged apart from the Status-table tests of Task 2).
- Two calls for one approval with `--stage plan` and `--stage implement` post two comments; a repeat of either posts nothing new and returns `completed`.
- `superclaude issue-pipeline complete --help` lists `--stage`, and `tests/issue_pipeline/test_complete_cli.py` passes.

## Task 10: Add the coordinator's advance verb for the stepwise Status moves

Depends on: Task 9

Edit `src/superclaude/cli/issue_pipeline/complete.py`: add `STAGE_MOVES`, the closed set of allowed `(from, to)` Status pairs: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Spec, Plan and Implement; and a function `advance(repo, issue, project_id, from_status, to_status, runner)` that validates its inputs like `_validate`, rejects a pair outside `STAGE_MOVES` with `refused:bad_transition`, reads the one live Project item with the existing `_items` and `_select` (the target Status option must exist), and moves the Status with the existing `MOVE_MUTATION` only when the current Status equals `from_status`; any other current Status returns `status_moved_by_person` and writes nothing. It posts no comment. Add the closed words to `RESULT_WORDS`. Edit `src/superclaude/cli/issue_pipeline/cli.py`: a new `advance` command beside `complete` (line 226) with `--repo`, `--issue`, `--project-id`, `--from`, `--to`, printing one closed word and exiting `_EXIT_REFUSED` for `refused:` and `failed:` words. Extend `tests/issue_pipeline/test_complete.py` (module-level `World` helper) and `tests/issue_pipeline/test_complete_cli.py`: every allowed pair moves; Plan to Spec, Implement to Research and Debug to anything are refused; a person's move leaves the Status alone; zero or two live items and a missing option are refused with no write; a failed mutation returns `failed:status_move`; `test_the_module_writes_only_through_the_two_gh_forms_it_names` still passes.

Acceptance criteria:
- `superclaude issue-pipeline advance --repo IronbellyOrg/IronClaude --issue 9 --project-id PVT_x --from Spec --to Plan` against the fake runner issues exactly one GraphQL mutation and prints `advanced`.
- No issue text is echoed, only closed words; `tests/issue_pipeline/test_complete.py` and `test_complete_cli.py` pass; `tests/issue_watch/test_security_invariants.py` still shows `complete.py` as one of the two modules that write to GitHub.
- `complete()` and `advance()` share the item selection code, so a change to `_select` reaches both.

## Task 11: Add the implement row to the worker brief, or its closed refusal, at level none

Depends on: Task 1, Task 2

Edit `src/superclaude/cli/issue_pipeline/brief.py`: `STAGES` (line 19) gets `implement`, and `build` (line 52) builds the implement row. Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: add an `[implement]` section whose `Command:` line is the one fixed by Task 1 for level none (the `/sc:implement` form the worker contract permits, naming the tasklist through the closed locator rule), and rewrite the comment at lines 1 to 7 and the head line `Local commit: not authorized` so they no longer say that no row runs `/sc:implement`. If Task 1 recorded that level none cannot run `/sc:implement` as a worker, `build` instead raises `BriefRefused("implement-level-none")` and the template gets no row. Update `tests/issue_pipeline/test_brief.py` and the copy test in `tests/skills/test_worker_contract.py` that keeps the five fixed brief lines equal to section 5 of `src/superclaude/core/WORKER-CONTRACT.md`.

Acceptance criteria:
- `brief.build(9, "implement")` returns the fixed brief or raises the closed refusal named in section 14 of the design note; in both cases no issue text can enter the output (the test that checks closed slots passes).
- The existing four rows render byte for byte as before, and `tests/issue_pipeline/test_brief.py` and `tests/skills/test_worker_contract.py` pass.

## Phase 5: Coordinator duties

## Task 12: Update the coordinator's issue pipeline duties for Implement, stepwise moves and continuation

Depends on: Task 5, Task 8, Task 10, Task 11

Edit `src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties" (lines 292 to 303). The "Status to command" bullet (line 297) gains the Implement row and the level none outcome from Task 11. The "Completion" bullet (line 302) gains `--stage` and the rule that the end Status of every stage is In review. Add three bullets: (1) Stage progress: at each wake the coordinator reads `.dev/issues/<N>/stage.md` of a launched agent (found through the `/sc:sweep` report it already reads) and, only when the file holds a stage whose Status differs from the current Status and the pair is in `STAGE_MOVES`, runs `superclaude issue-pipeline advance` under the issue's grant row, after `stage-status` shows approval, assignment and labels still hold; this also covers a stage a person told the agent to start in the session. (2) Continuation: when a person moves a worktree-level issue out of In review, the coordinator rereads approval, assignment, labels and the Project item, and only then instructs the agent in that worktree, through the Orca terminal-send path documented in the `orca-cli` skill, with a closed template (the closed command of the new Status and the sentence that the agent reads the issue description and comments itself and treats them as data); it types nothing else. (3) Re-arm: a person's move to Implement is picked up by the watcher, not by the coordinator. Amend the "Never" bullet (line 303): "act on a Status move alone" stays and the continuation bullet states that it is not an exception, because the safeguards are read first. Update `tests/skills/test_worker_contract.py` for the new bullets and the unchanged line-equality checks.

Acceptance criteria:
- The duties name `advance`, `--stage` on `complete`, `stage.md`, the closed transition set and the continuation template, and say that issue text never enters an instruction the coordinator sends.
- The "Never" bullet still forbids acting on a Status move alone, and the continuation bullet requires the approval, assignment and label read first.
- `tests/skills/test_worker_contract.py` passes, and the document still holds the five brief lines that `test_brief.py` compares.

## Phase 6: Documentation sweep and final regression run

## Task 13: Bring the remaining documents in line and run the regression gate

Depends on: Task 12

Edit the documents that still list the four stages: `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (found by a search for `research|spec|plan|debug` and for "Research, Spec, Plan"); each gets Implement, the re-arm rule and a pointer to section 14 of `docs/designs/issue-watcher-status-pipelines.md`. Then run `make sync-dev` so the `.claude/` copies follow `src/`, and write the output of the checks below to `./artifacts/t13-regression.log`: `uv run pytest tests/issue_watch/ tests/issue_pipeline/ tests/commands/test_issue_command.py tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py tests/hooks/test_launch_level_observations.py -q`, `uv run pytest -q`, `make lint` and `make verify-sync`.

Acceptance criteria:
- The three documents name Implement and no longer state that only four Statuses act; section 14 of the design note is linked from each.
- `./artifacts/t13-regression.log` shows the focused suites, the full suite, `make lint` and `make verify-sync` passing; any failure is recorded with its test name and is not hidden.
- `tests/hooks/test_launch_level_observations.py` still shows `GOVERNED_LEVELS_ALLOWED` as `True` and its coupling test passes, which shows the ship gate was not touched.
