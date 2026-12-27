---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-022538
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Issue 716 leftovers: Run rule step, typed-send rule, dropped-command mentions

Source: ./source.md
Goal: The coordinator skill gains the startup step that finds and rebinds the project's Orca Run (item C5, issue 786), the worker rules file gains the owner's added typed-send rule of item C12, the skill and command text no longer name the dropped `report-entry` and `merge-gate` commands, and every one of the 27 items of issue 716 has a recorded status with evidence.

## Constraints

- Scope is the open leftovers only. The accuracy check of 2026-12-25 (`.dev/issues/716/accuracy-check.md`) found 15 of the 27 items done, 2 partly done, 9 dropped and 1 moved to issue 727. No task rebuilds a done item and no task brings back a dropped one.
- Stop-and-ask point A (no owner answer yet; asked as message msg_eac0be50ce58): do the seven placeholder step files of the coordinator skill (`refs/wake.md`, `refs/start-worker.md`, `refs/plan-approval.md`, `refs/chain.md`, `refs/pull-request.md`, `refs/merge-gate.md`, `refs/closeout.md`) stay in issue 716 or move to issue 1152. No task writes a body for any of these files. A task that would need to do so stops and asks.
- Stop-and-ask point B (no owner answer yet; asked as message msg_b824aa72290e): is the `--take` option of `/sc:coordinator` still wanted. No task adds a flag or an argument to `src/superclaude/commands/coordinator.md`; `tests/commands/test_coordinator_command.py::test_the_command_takes_no_flags` must keep passing unchanged.
- Stop-and-ask point C (no owner answer yet; asked as message msg_d21de7200b11): where the coordinator spec lives. No task writes a sentence that names a home for the coordinator spec.
- An answer to point A, B or C that asks for work starts a separate plan; it never widens a task of this plan.
- Out of scope, named so it is not done by accident: the `round` field of the result block (`refs/return-contract.md`, section "Not in the block yet"), the loader time limit (issue 1141), the capped notice of issue 727, and any `superclaude coordinator` command.
- Edit only under `src/superclaude/`, `tests/` and `docs/`. The `.claude/` copies are refreshed with `make sync-dev` and are not edited by hand; `make verify-sync` must pass after each task that changes a skill or command file.
- Skill and command text never names a `src/superclaude/` path (`tests/skills/test_coordinator_protocol.py::check_text_rules` fails on it); use `~/.claude/WORKER-CONTRACT.md` and the project `.claude/` copy wording that the files already use.
- No em dash and no en dash in any changed text.
- While building, run only the affected test files named in each task with `uv run pytest <file> -q`. Never run `superclaude install` on this machine.
- `.dev/tasks/` is always staged, this package and its `artifacts/` included.

## Phase 1: Record what issue 716 still holds

## Task 1: Write the status record of the 27 items and the three open questions

Covers: REQ-716001, REQ-716002, REQ-716003, REQ-716004, REQ-716006, REQ-716007, REQ-716008, REQ-716009, REQ-716010, REQ-716011, REQ-716013, REQ-716015, REQ-716018, REQ-716019, REQ-716020, REQ-716021, REQ-716022, REQ-716023, REQ-716024, REQ-716025, REQ-716026, REQ-716027

Write `./artifacts/t1-item-status.md`: one table row per item C1 to C27 of issue 716 with the columns item, status (done, done in a smaller form, partly done, dropped, moved), evidence (a repo-relative path that exists in this checkout, a pull request number or an issue number) and "handled by" (a task of this plan, another issue, or nothing left). Take the status of each item from `.dev/issues/716/accuracy-check.md` and confirm every cited path exists before writing its row; a path that no longer exists is replaced by the current one or the row says "evidence path not found". The items this task records are: skill layout (C1), named STOP codes table (C2), return contract printed last (C3), loading Orca's orchestration guide (C4), allowed Orca verbs per step (C6), worker start (C7), issue body re-read (C8), handoff prompt template (C9), check-in template and hourly pass (C10, dropped), valid worker_done (C11), decision gates (C13, dropped), plan request handling (C15, dropped), hand-back rounds (C18), settling each worker (C19), limits and escalation rules (C20), text hygiene (C21), per-repo tier defaults (C22, dropped), repo overview file (C23, dropped), home of the coordinator spec (C24, dropped, with stop-and-ask point C still open), template tests (C25), build process (C26) and the capped notice (C27, moved to issue 727). The rows for C5, C12, C14, C16 and C17 name Tasks 2, 3 and 4 of this plan. Under the table, a section "Open questions" lists stop-and-ask points A, B and C from the Constraints with their message ids and the sentence that nothing in this plan was built for them. This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t1-item-status.md` exists and its table has exactly 27 rows, C1 to C27, each with a status word from the list above and a non-empty evidence cell.
- The counts in the file add up to the accuracy check: 15 done (in full or in a smaller form), 2 partly done, 9 dropped, 1 moved.
- Every repo-relative path in an evidence cell exists in the checkout (checked with a file listing, the listing saved as `./artifacts/t1-paths.log`).
- The "Open questions" section names the placeholder steps question, the `--take` question and the spec home question, and states that no task of this plan depends on an answer.
- No dropped item (C10, C13, C14, C15, C16, C17, C22, C23, C24) is marked as work to do.

## Phase 2: Add the Run rule step to the coordinator skill

## Task 2: Add the startup step that finds and rebinds the project's Run

Depends on: Task 1

Covers: REQ-716005

Build the shrunk form of item C5 that issue 786 holds since the owner ruling of 2026-12-03: one startup step, no stored Run id, no live restart test, and no creation of a Run on first start. In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` add a section between the `## Wave 0: Load the orchestration guide` section and the `## Waves` section. Its heading must not start with `## Wave` followed by a number, because `tests/skills/test_coordinator_startup_contract.py::check_ordering` allows only the Wave 0 step heading; use `## Run rule step`. The step says, in the skill's own plain wording: after Wave 0 succeeded and before any `task-create` or `worker-start`, apply the Run rule of `~/.claude/WORKER-CONTRACT.md`; run `orca orchestration run-current`; when a Run is bound, reuse it; when none is bound, run `orca orchestration run-list` and bind the project's one Run with `orca orchestration run-use`, counting only Runs whose objective starts with `COORD-<RepoName>`; with several such Runs or none, stop and report to the person as the Run rule says; never create a Run on the session's own judgement; the Run id is always read from Orca and never stored in a file. The step points at the Run rule for the details and does not copy its full text. In the same file add three rows to the `## Allowed Orca commands` table (`orca orchestration run-current`, `orca orchestration run-list`, `orca orchestration run-use`; Run by `coordinator`; Where `Run rule step`; a condition for each) and replace the sentence "Run commands that issue 786 adds become rows when they land." with one that says these rows are the Run commands of issue 786. Do not add a `run-create` command or row: `tests/skills/test_coordinator_protocol.py::_deny_reason` refuses it without the owner's line. Line 15 of `SKILL.md` (the sentence that lists what is built) names the new step. In `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`, section "Not in the block yet", change only the Run id half of the sentence: no Run id field is added, because the Run id is always read from Orca (issue 786); leave the `round` half as it is. Extend `tests/skills/test_coordinator_startup_contract.py` with a check function in the file's existing style (a function of a skill directory that raises AssertionError) and its tests. Then run `make sync-dev`.

Acceptance criteria:
- `SKILL.md` has one `## Run rule step` section that sits after the Wave 0 section and before `## Waves`, names `run-current`, `run-list` and `run-use` in that order, names `~/.claude/WORKER-CONTRACT.md` and says the Run is never created on the session's own judgement and the Run id is never stored.
- The new check in `tests/skills/test_coordinator_startup_contract.py` passes on the real skill and asserts that the first occurrence in `SKILL.md` of each dispatch verb `worker-start`, `task-create` and `dispatch` comes after the heading of the Run rule step (the key words of the item: on restart or resume the coordinator checks `run-current` and rebinds with `run-use` before it starts a worker).
- Three negative tests break a copy of the skill and assert the new check raises: the step moved after the `## Waves` table, the `run-use` words removed from the step, and the "never stored" rule replaced by a sentence that stores the Run id.
- The allowed Orca commands table has six rows, and `tests/skills/test_coordinator_protocol.py` passes with no change to its deny list; `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` still passes.
- `refs/return-contract.md` no longer says the Run id field waits for issue 786, and `tests/skills/test_coordinator_return_contract.py::test_the_block_has_no_round_and_no_run_id` passes unchanged.
- These files pass: `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/commands/test_coordinator_command.py`; the output is saved as `./artifacts/t2-tests.log`.
- `make verify-sync` passes after `make sync-dev`.
- Start state: a person types `/sc:coordinator`, fresh session, no Run bound; id: Run id from `cmd: orca orchestration run-list (src/superclaude/core/WORKER-CONTRACT.md:105)`; lookups: 1; expected: exactly one Run whose objective starts with `COORD-<RepoName>` is bound with `run-use`, and several or none stops and reports to the person with no Run created; evidence: ./artifacts/t2-start-fresh.md
- Start state: the coordinator session resumed after a restart, Run still bound or lost; id: Run id from `cmd: orca orchestration run-current (src/superclaude/core/WORKER-CONTRACT.md:106)`; lookups: 1; expected: a bound Run is reused, a lost binding is restored with `run-use` on the project's existing Run before any worker start; evidence: ./artifacts/t2-start-resumed.md
- Each of the two evidence files states on its first line whether the start state was run live or not run; a builder that is itself a worker cannot open a coordinator session, so "not run" with the line `issue: pending coordinator` and the passing static test output is the expected content.

## Phase 3: Add the owner's typed-send rule to the worker rules

## Task 3: Add the screen read after every typed send and the proxy port check

Covers: REQ-716012

Item C12 has no separate playbook file: the coordinator rules of `src/superclaude/core/WORKER-CONTRACT.md` are the playbook (state table, the ladder, "Answers and acks"), and that stays so. The open part is the owner's addition of 2026-12-03, quoted from the comment on issue 716: "after every orca terminal send the coordinator reads the screen once to confirm a turn started, because --enter is often swallowed (seen many times on 2026-12-03); on ECONNREFUSED it probes the worker's proxy port. One contract line plus a test; no new code path." Today the rules read the screen only before the typed copy of a reply (bullet A1b, line 198) and name no proxy port check. Add one bullet to `src/superclaude/core/WORKER-CONTRACT.md`, directly after the `Input veto` bullet (line 202) of "Answers and acks", that covers every typed send whichever step typed it (the A1b and A3 copies, the L2 nudge, the L3 ask, the API-error continuation and the continuation bullets of the Issue pipeline duties): after each `orca terminal send` the coordinator reads the worker's screen once to confirm that a turn started, because the Enter key is often swallowed; a send whose turn did not start is reported with its receipt and adds no typing allowance beyond the existing caps; when the screen shows a refused connection (ECONNREFUSED), the coordinator probes the worker's own proxy port, read-only, before anything more is typed, and reports a proxy that does not answer to the person (L5). The bullet adds no new Orca verb, approves no permission prompt and never interrupts a worker. Add the test to `tests/skills/test_worker_contract.py` in that file's existing style: put the bullet's opening words into the `liveness-acks` phrase list (line 568 on) or add a small test function, whichever that file's pattern for a new pinned line is. Do not edit the installed copy under the home folder.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` holds exactly one new bullet after `Input veto` that says a screen read follows every typed send to confirm a turn started, and that a refused connection leads to a read-only probe of the worker's proxy port.
- The bullet keeps the stuck-worker rules intact: it names no permission-prompt approval, no interrupt, and no extra typed copy beyond the caps of the ladder (L2: 1 per incident, 2 per lineage).
- A test in `tests/skills/test_worker_contract.py` fails when the new bullet is removed (shown once by removing it in a temporary copy or by the file's own negative-test pattern) and passes with it.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py -q` passes, including `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt`; the output is saved as `./artifacts/t3-tests.log`.
- No file other than `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` changes in this task (the owner's words: one contract line plus a test, no new code path).
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:202

## Phase 4: Remove the mentions of dropped commands

## Task 4: Remove the report entry and the merge-gate command from the skill and command text

Depends on: Task 2

Covers: REQ-716014, REQ-716016, REQ-716017

Item C14 (the work report entry and its `report-entry` command) was dropped on 2026-12-02 (issue 795), and items C16 and C17 (the `merge-gate` command and its merge-safety file list) were dropped (issues 797 and 798). The skill still tells a session to use both. Remove those mentions and nothing else. In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: the frontmatter description and any sentence that says "three" output templates say two; the file table row of `refs/return-contract.md` (line 33) says the ref prints the result and no longer says it writes a report entry; the file table row of `templates/entry.md` (line 34) is removed; the wave 9 row (line 68) names no `superclaude coordinator report-entry` command, its template cell is `none` and its ending check is that one result is printed last (the commands cell must keep at least 4 characters, for example "none: the session prints the result block"); the wave 7 row (line 66) no longer names `superclaude coordinator merge-gate`; the "Stub-first output files" paragraph (line 84) lists two output files (escalation, hand-back). Delete `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`; its only references are the two `SKILL.md` rows above, `refs/return-contract.md` line 7 and `tests/skills/test_coordinator_protocol.py` lines 23 and 465, all updated here. In `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` rewrite lines 3 to 8 so that the purpose is to print one result block last, also after a stop, with `Commands: none` and `Template: none`; keep an owning issue number in the text (issue 784) because `check_refs` requires one; change nothing in the result block, its fields or the "Not in the block yet" section. In `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` change only the `Commands:` line (line 6): it no longer names `superclaude coordinator merge-gate` and says in a few words that the read-only gate command once planned there was dropped with issue 797; the file stays a placeholder with its `Scaffolding` sentence, and its `Purpose:` and `Ends when:` lines are not rewritten (stop-and-ask point A). In `src/superclaude/commands/coordinator.md` line 16 says two stub-first output templates and line 32 lists an escalation and a hand-back only. In `tests/skills/test_coordinator_protocol.py`: remove wave 9 from `WRITING_WAVES`, change the file count in `test_every_listed_file_exists_and_every_file_is_listed` from 14 to 13, point `test_a_template_that_is_not_stub_first_fails` at `templates/escalation.md`, and add a checker with a positive and a negative test that fails when any file of the skill folder or the command file contains `report-entry`, `report entry` or `superclaude coordinator merge-gate`. The other unbuilt `superclaude coordinator` commands in the wave table (`wake-check`, `state`, `wake-ack`, `plan-check`, `merge`, `audit`, `handback`) belong to no dropped item and sit in the placeholder steps of stop-and-ask point A; leave them. Then run `make sync-dev`.

Acceptance criteria:
- A Grep for `report-entry`, `report entry` and `superclaude coordinator merge-gate` over `src/superclaude/skills/sc-coordinator-protocol/` and `src/superclaude/commands/coordinator.md` finds nothing, and the new checker in `tests/skills/test_coordinator_protocol.py` enforces it with a negative test that appends one of the phrases to a copy.
- `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md` does not exist; the file table of `SKILL.md` has 13 rows; the wave table still has ten rows, waves 0 to 9, each with a ref that exists, a template or `none`, and an ending check.
- The result block is unchanged: `tests/skills/test_coordinator_return_contract.py` passes with no edit to that test file or its fixtures.
- `refs/merge-gate.md` still holds `standing order O5` and `typed go` and stays within 25 lines; `check_refs_agree_with_orders` passes.
- The Will and Will Not bullets of `src/superclaude/commands/coordinator.md` still equal the Will Do and Will Not Do bullets of `SKILL.md` (`tests/commands/test_coordinator_command.py::test_boundaries_match_the_skill_will_do_and_will_not_do`), and the command still takes no flags.
- These files pass: `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_coordinator_shadow_step.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/commands/test_coordinator_command.py`; the output is saved as `./artifacts/t4-tests.log`.
- `make verify-sync` passes after `make sync-dev`.
- No body is written for any of the seven placeholder step files, and no dropped command is replaced by a new one.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:68

## Phase 5: Bring the user guide in line

## Task 5: Update the user guide paragraph that describes what the coordinator skill holds

Depends on: Task 4

In `docs/user-guide/commands.md`, the paragraph that starts "**What is built:**" in the `/sc:coordinator` section (line 559 before this plan's changes) says the skill has "three output templates" and describes Wave 0 only. Change it to say two output templates, and add one sentence that a Run rule step follows Wave 0: before any worker start the session finds the project's existing Orca Run and rebinds to it, and never creates a Run on its own judgement. Keep the list of placeholder step files and the closing sentence that `/sc:coordinator` does not start workers by itself yet. Change no other paragraph and no other document; the files under `docs/testing/` and `docs/designs/` that mention the dropped commands are historical records and stay as they are.

Acceptance criteria:
- The paragraph says two output templates, names the Run rule step in one plain sentence and still names the seven placeholder step files plus `watch`.
- The paragraph agrees with `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` as left by Tasks 2 and 4: template count, the step that follows Wave 0, and no mention of a report entry.
- `git diff --stat -- docs/` shows `docs/user-guide/commands.md` as the only changed file under `docs/`, and the changed text holds no em dash and no en dash; the diff is saved as `./artifacts/t5-docs.diff`.
