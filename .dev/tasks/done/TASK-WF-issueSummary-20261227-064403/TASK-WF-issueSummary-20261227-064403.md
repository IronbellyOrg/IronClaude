---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-064403
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Issue 716 leftovers: Run rule step, typed-send rule, dropped-command mentions, placeholder ownership

Source: ./source.md
Goal: The coordinator skill gains the startup step that finds and rebinds the project's Orca Run (item C5, issue 786) and is reached from Wave 0 on every start, restart and resume; the worker rules file gains the owner's added typed-send rule of item C12 with a test that pins each of its two clauses; the skill and command text no longer name the dropped `report-entry` and `merge-gate` commands; the seven placeholder step files name issues 1158 and 1159 as their owners; the user guide says what is built; and every one of the 27 items of issue 716 has a recorded status with evidence.

## Constraints

- Scope is the open leftovers only. The accuracy check of 2026-12-25 (`.dev/issues/716/accuracy-check.md`) found 15 of the 27 items done, 2 partly done, 9 dropped and 1 moved to issue 727. No task rebuilds a done item and no task brings back a dropped one.
- This plan replaces `TASK-WF-issueSummary-20261225-022538`, whose review failed with 5 blocking findings. The section "Regeneration input" at the end of `./source.md` lists those findings (M1 to M13) and the coordinator's answers; each task below says which of them it fixes.
- Placeholder steps (answered by the coordinator's Decide step in message msg_242dfdf8711c, not an owner decision): the seven placeholder step files of the coordinator skill (`refs/wake.md`, `refs/start-worker.md`, `refs/plan-approval.md`, `refs/chain.md`, `refs/pull-request.md`, `refs/merge-gate.md`, `refs/closeout.md`) move out of issue 716. Their first versions belong to issue 1158 and their full designs to issue 1159. No task writes a body for any of these files; Task 5 changes only their ownership line.
- The `--take` option of `/sc:coordinator` is dropped by the Decide decision of 2026-12-27 (D1; `.dev/decide/20261227T062024Z-716-owner-queue/result.json`, question q24, relayed in coordinator message msg_a8cab34d1b23; the owner ordered the open questions decided by the decide command): nothing is built for it, it is recorded as dropped and no follow-up issue is filed. No task adds a flag or an argument to `src/superclaude/commands/coordinator.md`; `tests/commands/test_coordinator_command.py::test_the_command_takes_no_flags` must keep passing unchanged.
- Home of the coordinator spec (decided by the same q24 answer, D2): the worker rules file and the coordinator skill. Task 1 records it; no task moves the spec or changes text for it, and no follow-up issue is filed.
- Out of scope, named so it is not done by accident: the `round` field and a Run id field of the result block (`refs/return-contract.md`, section "Not in the block yet"), the loader time limit (issue 1141), the capped notice of issue 727, any `superclaude coordinator` command, a live restart test, and the creation of a Run.
- Edit only under `src/superclaude/`, `tests/` and `docs/`. The `.claude/` copies are refreshed with `make sync-dev` and are not edited by hand, with one exception that Task 4 names: the generated copy of the deleted template is removed by hand, because `make sync-dev` only copies files and never removes one. `make verify-sync` must pass after each task that changes a skill or command file.
- Task 4 deletes one file of the skill, `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`. The worker rules (`src/superclaude/core/WORKER-CONTRACT.md` line 446) make a coordinator ask the person before it admits a deletion of a skill file that the issue text does not name. The plan approval request for this plan names that deletion, and the builder reports it again in its completion message; the coordinator decides whether the person must be asked.
- Skill and command text never names a `src/superclaude/` path (`tests/skills/test_coordinator_protocol.py::check_text_rules` fails on it); use `~/.claude/WORKER-CONTRACT.md` and the project `.claude/` copy wording that the files already use.
- In the skill folder a lowercase `orca` followed by a space is read as a command and must be a row of the allowed Orca commands table of `SKILL.md`; a verb written alone (for example `task-create`) is not a command. The word "interrupt" may appear in `SKILL.md` only under `## Will Not Do`.
- No em dash and no en dash in any changed text.
- While building, run only the affected test files named in each task with `uv run pytest <file> -q`. Never run `superclaude install` on this machine.
- `.dev/tasks/` is always staged, this package and its `artifacts/` included.

## Phase 1: Record what issue 716 still holds

## Task 1: Write the status record of the 27 items and the three questions

Covers: REQ-716001, REQ-716002, REQ-716003, REQ-716004, REQ-716006, REQ-716007, REQ-716008, REQ-716009, REQ-716010, REQ-716011, REQ-716013, REQ-716015, REQ-716018, REQ-716019, REQ-716020, REQ-716021, REQ-716022, REQ-716023, REQ-716024, REQ-716025, REQ-716026, REQ-716027

Write `./artifacts/t1-item-status.md`: one table row per item C1 to C27 of issue 716 with the columns item, status (done, done in a smaller form, partly done, dropped, moved), evidence (a repo-relative path that exists in this checkout, a pull request number or an issue number) and "handled by" (a task of this plan, another issue, or nothing left). Take the status of each item from `.dev/issues/716/accuracy-check.md` and confirm every cited path exists before writing its row; a path that no longer exists is replaced by the current one or the row says "evidence path not found". The items this task records are: skill layout (C1), named STOP codes table (C2), return contract printed last (C3), loading Orca's orchestration guide (C4), allowed Orca verbs per step (C6), worker start (C7), issue body re-read (C8), handoff prompt template (C9), check-in template and hourly pass (C10, dropped), valid worker_done (C11), decision gates (C13, dropped), plan request handling (C15, dropped), hand-back rounds (C18), settling each worker (C19), limits and escalation rules (C20), text hygiene (C21), per-repo tier defaults (C22, dropped), repo overview file (C23, dropped), home of the coordinator spec (C24, dropped), template tests (C25), build process (C26) and the capped notice (C27, moved to issue 727). The rows for C5, C12, C14, C16 and C17 name Tasks 2, 3 and 4 of this plan; a dropped item (C14, C16, C17) keeps the status dropped, and its row says that Task 4 only removes old mentions of it. Under the table, a section "The three questions" records, with the message ids msg_eac0be50ce58, msg_b824aa72290e, msg_d21de7200b11 and the answer message msg_242dfdf8711c: the placeholder steps move to issues 1158 and 1159 (answered by the coordinator's Decide step, not by the owner; Task 5 changes the ownership line); the `--take` option is dropped by the Decide decision of 2026-12-27 (question q24, message msg_a8cab34d1b23), nothing is built for it and no follow-up issue is filed (D1); the spec stays in the worker rules file and the skill by the same decision, and no follow-up issue is filed (D2). This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t1-item-status.md` exists and its table has exactly 27 rows, C1 to C27, each with a status word from the list above and a non-empty evidence cell.
- The counts in the file add up to the accuracy check: 15 done (in full or in a smaller form), 2 partly done, 9 dropped, 1 moved.
- Every repo-relative path in an evidence cell exists in the checkout (checked with a file listing, the listing saved as `./artifacts/t1-paths.log`).
- The section "The three questions" names the placeholder steps question with its answer (issues 1158 and 1159, answered by Decide, not by the owner), and states that the Decide decision of 2026-12-27 (q24) drops the `--take` option (D1) and keeps the spec in the worker rules file and the skill (D2).
- No dropped item (C10, C13, C14, C15, C16, C17, C22, C23, C24) is marked as work to do.

## Phase 2: Add the Run rule step to the coordinator skill

## Task 2: Add the startup step that finds and rebinds the project's Run, and route Wave 0 to it

Depends on: Task 1

Covers: REQ-716005

Build the shrunk form of item C5 that issue 786 holds: one startup step, no stored Run id, no live restart test, and no creation of a Run. This task fixes findings M2, M5, M6, M8, M10 and M12 of `./source.md`.

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` add a section between the `## Wave 0: Load the orchestration guide` section and the `## Waves` section. Its heading is `## Run rule step`; it must not start with `## Wave` followed by a number, because `tests/skills/test_coordinator_startup_contract.py::check_ordering` allows only the Wave 0 step heading. The step says, in the skill's own plain wording and pointing at the Run rule of `~/.claude/WORKER-CONTRACT.md` for the details without copying its full text:
- when it runs: after Wave 0 succeeded and before any `task-create` or `worker-start`, and it is repeated on every restart or resume of the session, not only after the first Wave 0;
- what it runs, always both: `orca orchestration run-current`, then `orca orchestration run-list`;
- first start with a Run bound: reuse that Run;
- after every restart or resume: rebind with `orca orchestration run-use` on the project's existing Run, also when `run-current` shows a Run bound;
- no Run bound: count only the Runs whose objective starts with `COORD-<RepoName>` and bind the one such Run with `run-use`; with several such Runs or none, stop and report to the person as the Run rule says;
- the session never creates a Run on its own judgement, and this step stores no Run id;
- Waves 1 to 9 start only after this step ended with the project's Run bound.

In the same file: change the exit 0 bullet of Wave 0 (line 48, "keep it in context only and go to Wave 1") so that it sends the session to the Run rule step; leave the sentence "Waves 1 to 9 start only after Wave 0 succeeded." (line 51) word for word, because `check_ordering` pins it. Add three rows to the `## Allowed Orca commands` table (`orca orchestration run-current`, `orca orchestration run-list`, `orca orchestration run-use`; Run by `coordinator`; Where `Run rule step`; a condition for each) and replace the sentence "Run commands that issue 786 adds become rows when they land." with one that says these three rows are the Run commands of issue 786. Add no `run-create` command and no row for it: `tests/skills/test_coordinator_protocol.py::_deny_reason` refuses it without the owner's line. The frontmatter description (line 3) and the sentence that lists what is built (line 15) name the new step; neither may contain the words `worker-start`, `task-create`, `dispatch` or `run-create`, which `check_ordering` refuses before the Wave 0 heading.

In `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md` change the exit 0 row of the table (line 13, "keep it in context; go to Wave 1") so that it sends the session to the Run rule step of `SKILL.md`. Change nothing else in that file.

In `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`, section "Not in the block yet" (line 34), change the Run id half of the first sentence: it says that the Run id field is left out, that the startup step of issue 786 adds no field to the block, and that no Run id field is to be added. Give no other reason. Narrow the next sentence, "Do not add either one before those issues land.", to the `round` field only (M2). Leave the `round` half and the rest of the section as they are.

Extend `tests/skills/test_coordinator_startup_contract.py` with one check function in the file's existing style (a function of a skill directory that raises AssertionError), call it from `test_real_skill_passes_every_check`, and add the negative tests listed below. In `tests/skills/test_coordinator_decide_step.py` change `len(rows) == 3` (line 111) to `len(rows) == 6`, and keep the phrases that lines 116 and 119 assert: "Waves 0, 5 and 9 are built" in `SKILL.md` and "Decide step of Wave 5" in its frontmatter description (M1). Then run `make sync-dev`.

Acceptance criteria:
- `SKILL.md` has exactly one `## Run rule step` section, after the Wave 0 section and before `## Waves`. It names `run-current`, `run-list` and `run-use` in that order and `~/.claude/WORKER-CONTRACT.md`; it says that both `run-current` and `run-list` are always run, that the step is repeated on every restart or resume, that after a restart or resume `run-use` is run on the project's existing Run also when a Run is shown as bound, that the session never creates a Run on its own judgement, and that the step stores no Run id.
- The exit 0 bullet of Wave 0 in `SKILL.md` and the exit 0 row of `refs/orca-guide.md` both name the Run rule step, and neither file still holds the words "go to Wave 1".
- The new check passes on the real skill and asserts all of the following: the step's position; the three commands in order; the pinned resume sentence; that no `worker-start`, `task-create` or `dispatch` occurs in `SKILL.md` before the `## Run rule step` heading; that the step's own text names `task-create` and `worker-start` (a missing one raises AssertionError, so the order check is never empty); and that both exit 0 texts name the Run rule step (the key words of the item: on restart or resume the coordinator checks `run-current` and rebinds with `run-use` before it starts a worker).
- Seven negative tests each break one thing in a copy of the skill and assert that the new check raises: the step moved after the `## Waves` table; the `run-use` words removed from the step; only the restart-or-resume sentence removed, with the rest of the step intact; the "stores no Run id" rule replaced by a sentence that stores the Run id; the Wave 0 exit 0 bullet of `SKILL.md` put back to "go to Wave 1"; the exit 0 row of `refs/orca-guide.md` put back to "go to Wave 1"; and `task-create` removed from the step's text.
- The allowed Orca commands table has six rows, and `tests/skills/test_coordinator_protocol.py` passes with no change to its deny list; `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` still passes.
- `refs/return-contract.md` no longer says that the Run id field waits for issue 786, gives no reason other than that the field is left out, and `tests/skills/test_coordinator_return_contract.py::test_the_block_has_no_round_and_no_run_id` passes unchanged.
- These files pass: `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_decide_step.py` (M1), `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/commands/test_coordinator_command.py`; the output is saved as `./artifacts/t2-tests.log`.
- `make verify-sync` passes after `make sync-dev`.
- Start state: a person types `/sc:coordinator`, fresh session, no Run bound; id: Run id from `cmd: orca orchestration run-list (src/superclaude/core/WORKER-CONTRACT.md:105)`; lookups: 2; expected: both `run-current` and `run-list` are run, exactly one Run whose objective starts with `COORD-<RepoName>` is bound with `run-use`, and several or none stops and reports to the person with no Run created; evidence: ./artifacts/t2-start-fresh.md
- Start state: the coordinator session resumed after a restart, Run still bound or lost; id: Run id from `cmd: orca orchestration run-current (src/superclaude/core/WORKER-CONTRACT.md:106)`; lookups: 2; expected: `run-current` runs first and `run-use` rebinds the project's existing Run before any worker start, also when a Run is shown as bound; evidence: ./artifacts/t2-start-resumed.md
- Each of the two evidence files states on its first line whether the start state was run live or not run; a builder that is itself a worker cannot open a coordinator session, so "not run" with the line `issue: pending coordinator` and the passing static test output is the expected content.

## Phase 3: Add the owner's typed-send rule to the worker rules

## Task 3: Add the screen read after every typed send and the proxy port check, with a test for each clause

Covers: REQ-716012

Item C12 has no separate playbook file: the coordinator rules of `src/superclaude/core/WORKER-CONTRACT.md` are the playbook (state table, the ladder, "Answers and acks"), and that stays so. The open part is the owner's addition of 2026-12-03, quoted from the comment on issue 716: "after every orca terminal send the coordinator reads the screen once to confirm a turn started, because --enter is often swallowed (seen many times on 2026-12-03); on ECONNREFUSED it probes the worker's proxy port. One contract line plus a test; no new code path." Today the rules read the screen only before the typed copy of a reply (bullet A1b, line 198) and name no proxy port check. This task fixes findings M4, M9 and M11 of `./source.md`.

Add one bullet to the "Answers and acks" list of `src/superclaude/core/WORKER-CONTRACT.md`, directly after the bullet that starts "A reply that carries a relayed Ruling is never copied into a terminal" (line 203) and before the bullet that starts "A duplicate ack is a no-op" (line 204). Do not put it directly after `Input veto` (line 202): bullets A1b (line 198) and A3 (line 200) point at "the bullet after Input veto" and mean the relayed-Ruling bullet. The new bullet has two clauses and covers every typed send whichever step typed it (the A1b and A3 copies, the L2 nudge, the L3 ask, the API-error continuation and the continuation bullets of the Issue pipeline duties):
- Screen read clause: after each `orca terminal send` the coordinator reads the worker's screen once to confirm that a turn started, because the Enter key is often swallowed; a send whose turn did not start is reported with its receipt and adds no typing allowance beyond the existing caps.
- Proxy clause: when the screen shows a refused connection (ECONNREFUSED), the coordinator probes the worker's own proxy port, read-only, before anything more is typed. The port is the one in the `ANTHROPIC_BASE_URL` of the worker session's own process (a session started through ccsession points that address at its local proxy on 127.0.0.1); the coordinator reads that one value only and prints no other value of that process, because the same place can hold credentials. A proxy that does not answer is reported to the person (L5). A worker with no local proxy (the address is not on 127.0.0.1) or whose port cannot be read gets no probe, and the refused connection is reported to the person (L5).

The bullet adds no new Orca verb, approves no permission prompt and never interrupts a worker. Do not edit the installed copy under the home folder.

Add the test to `tests/skills/test_worker_contract.py`: a small check function that finds the one line of the contract that is the new bullet (by its opening words) and asserts that this line holds one pinned phrase of the screen read clause and one pinned phrase of the proxy clause; a positive test on the real file; and a parametrized negative test, one case per phrase, built like `test_api_error_check_fails_when_individual_clause_removed` (lines 1865 to 1894 of that file): it removes one phrase from the bullet, appends the same phrase at the end of the file so that a copy elsewhere cannot hide the gap, writes the text with `_patched_copy` and asserts that the check raises. Each pinned phrase must occur exactly once in the real contract (the test asserts the count). Do not rely on `test_rule_check_fails_when_rule_removed`, which blanks all phrases of a rule at once.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` holds exactly one new bullet, placed after the relayed-Ruling bullet, so that the bullet after `Input veto` is still the relayed-Ruling bullet.
- The bullet says that a screen read follows every typed send to confirm a turn started, that a refused connection leads to a read-only probe of the worker's proxy port, where that port is read from, that only that one value is read and no other value is printed, and what happens when the worker has no local proxy.
- The bullet keeps the stuck-worker rules intact: it names no permission-prompt approval, no interrupt, and no extra typed copy beyond the caps of the ladder (L2: 1 per incident, 2 per lineage).
- The new check passes on the real file, and the negative test has two cases that both fail the check: the screen read phrase removed alone, and the proxy phrase removed alone, each with the removed phrase appended elsewhere in the file.
- Each pinned phrase occurs exactly once in `src/superclaude/core/WORKER-CONTRACT.md`.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py -q` passes, including `test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt`; the output is saved as `./artifacts/t3-tests.log`.
- No file other than `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` changes in this task (the owner's words: one contract line plus a test, no new code path).
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:203

## Phase 4: Remove the mentions of dropped commands

## Task 4: Remove the report entry and the merge-gate command from the skill and command text

Depends on: Task 2

Covers: REQ-716014, REQ-716016, REQ-716017

Item C14 (the work report entry and its `report-entry` command) was dropped on 2026-12-02 (issue 795), and items C16 and C17 (the `merge-gate` command and its merge-safety file list) were dropped (issues 797 and 798). The skill still tells a session to use both. Remove those mentions, correct the command file's sentence on what is built, and change nothing else. This task fixes findings M3 and M13 of `./source.md` and the command file half of M7.

In `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: the frontmatter description and any sentence that says "three" output templates say two; the file table row of `refs/return-contract.md` (line 33 before this plan) says the ref prints the result and no longer says it writes a report entry; the file table row of `templates/entry.md` (line 34) is removed; the wave 9 row (line 68) names no `superclaude coordinator report-entry` command, its template cell is `none` and its ending check is that one result is printed last (the commands cell must keep at least 4 characters, for example "none: the session prints the result block"); the wave 7 row (line 66) no longer names `superclaude coordinator merge-gate`; the "Stub-first output files" paragraph (line 84) lists two output files (escalation, hand-back).

Delete `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`; its only references are the two `SKILL.md` rows above, `refs/return-contract.md` line 7 and `tests/skills/test_coordinator_protocol.py` lines 23 and 465, all updated here. Then run `make sync-dev` and remove the generated copy `.claude/skills/sc-coordinator-protocol/templates/entry.md` by hand: `make sync-dev` only copies files, so the copy would stay and `make verify-sync` would report a difference. This is the one hand edit under `.claude/` that this plan allows; the file is gitignored and is never staged. This deletion of a skill file is the one named in the Constraints for the plan approval request; name it again in the completion message.

In `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` rewrite lines 3 to 8 so that the purpose is to print one result block last, also after a stop, with `Commands: none` and `Template: none`; keep an owning issue number in the text (issue 784) because `check_refs` requires one; change nothing in the result block, its fields or the "Not in the block yet" section.

In `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` change only the `Commands:` line (line 6): it no longer names `superclaude coordinator merge-gate` and says in a few words that the read-only gate command once planned there was dropped with issue 797; the file stays a placeholder, and its `Scaffolding`, `Purpose:` and `Ends when:` lines are not rewritten here (Task 5 changes the ownership line).

In `src/superclaude/commands/coordinator.md`: line 16 says two stub-first output templates and says what is built in agreement with line 15 of `SKILL.md` as Task 2 left it (Wave 0, the Run rule step, the Decide step of Wave 5 and the result block of Wave 9), while keeping, word for word, the two sentences "Wave 0 is built" and "The other wave bodies arrive with later items.", which `docs/user-guide/commands.md` quotes; the frontmatter description (line 4) is brought in line the same way; line 32 lists an escalation and a hand-back only. The Will and Will Not bullets and the Usage block are not touched.

In `tests/skills/test_coordinator_protocol.py`: remove wave 9 from `WRITING_WAVES`, change the file count in `test_every_listed_file_exists_and_every_file_is_listed` from 14 to 13, point `test_a_template_that_is_not_stub_first_fails` at `templates/escalation.md`, and add a checker with a positive and a negative test that fails when any file of the skill folder or the command file contains `report-entry`, `report entry` or `superclaude coordinator merge-gate`. The other unbuilt `superclaude coordinator` commands in the wave table (`wake-check`, `state`, `wake-ack`, `plan-check`, `merge`, `audit`, `handback`) belong to no dropped item and sit in the placeholder steps; leave them.

Acceptance criteria:
- A Grep for `report-entry`, `report entry` and `superclaude coordinator merge-gate` over `src/superclaude/skills/sc-coordinator-protocol/` and `src/superclaude/commands/coordinator.md` finds nothing, and the new checker in `tests/skills/test_coordinator_protocol.py` enforces it with a negative test that appends one of the phrases to a copy.
- `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md` does not exist, and neither does `.claude/skills/sc-coordinator-protocol/templates/entry.md`; the file table of `SKILL.md` has 13 rows; the wave table still has ten rows, waves 0 to 9, each with a ref that exists, a template or `none`, and an ending check.
- `make verify-sync` passes after `make sync-dev` and the removal of the one generated copy; no other file under `.claude/` was edited by hand.
- The result block is unchanged: `tests/skills/test_coordinator_return_contract.py` passes with no edit to that test file or its fixtures.
- `refs/merge-gate.md` still holds `Scaffolding`, `standing order O5` and `typed go` and stays within 25 lines; `check_refs_agree_with_orders` passes.
- Line 16 of `src/superclaude/commands/coordinator.md` no longer implies that only Wave 0 is built, still holds the two quoted sentences word for word, and agrees with line 15 of `SKILL.md`.
- The Will and Will Not bullets of `src/superclaude/commands/coordinator.md` still equal the Will Do and Will Not Do bullets of `SKILL.md` (`tests/commands/test_coordinator_command.py::test_boundaries_match_the_skill_will_do_and_will_not_do`), and the command still takes no flags.
- These files pass: `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_coordinator_shadow_step.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/commands/test_coordinator_command.py`; the output is saved as `./artifacts/t4-tests.log`.
- No body is written for any of the seven placeholder step files, and no dropped command is replaced by a new one.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:68

## Phase 5: Name the new owners of the placeholder steps

## Task 5: Change the ownership line of the seven placeholder step files

Depends on: Task 4

The coordinator's answer of 2026-12-25 (message msg_242dfdf8711c, quoted in full at the end of `./source.md`) moves the seven placeholder steps out of issue 716: "First versions belong to issue 1158 (the open phase two of issue 1152, which already carries the owner's text to complete each step as a one-line first version) and the full designs to issue 1159 (phase three). Do not write the steps. Change the line in each placeholder that says a later child of issue 716 owns it, and keep the word 'Scaffolding', which a test checks." Both issues are open on GitHub (checked on 2026-12-25).

In each of these seven files under `src/superclaude/skills/sc-coordinator-protocol/refs/`, change only line 3, which today reads "Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.": `wake.md`, `start-worker.md`, `plan-approval.md`, `chain.md`, `pull-request.md`, `merge-gate.md`, `closeout.md`. The new line keeps the opening "Scaffolding: this file is a placeholder." and then says that the wave body was moved out of issue 716, that its first version is owned by issue 1158 and its full design by issue 1159. The words "issue 716" must stay on the line: `tests/skills/test_coordinator_protocol.py::check_refs` requires an issue number of exactly three digits in every ref (its pattern does not match a four-digit number), and in `merge-gate.md` line 3 holds the only one. Write no step body, and do not change `refs/watch.md` (Wave 5, built) or any other line of the seven files. In `tests/skills/test_coordinator_protocol.py` add a checker, with a positive test and a negative test, that every ref of a wave outside `BUILT_WAVES` names `issue 1158` and `issue 1159` and that no file of the skill folder holds the words "later child of issue 716". Then run `make sync-dev`.

Acceptance criteria:
- Line 3 of each of the seven files starts with "Scaffolding: this file is a placeholder." and names issue 716 (as the issue the body was moved out of), issue 1158 (first version) and issue 1159 (full design); a Grep for "later child of issue 716" over `src/superclaude/skills/sc-coordinator-protocol/` finds nothing.
- `git diff --stat` for the seven files shows one changed line in each of `wake.md`, `start-worker.md`, `plan-approval.md`, `chain.md`, `pull-request.md` and `closeout.md`, and two in `merge-gate.md` (this line and the `Commands:` line of Task 4); `refs/watch.md` is unchanged. The diff is saved as `./artifacts/t5-refs.diff`.
- The new checker passes on the real skill, and its negative test puts the old sentence back into one placeholder in a copy and asserts that the checker raises.
- `check_refs` still passes for all ten refs (the `Scaffolding` word, the three-digit issue number, the 25-line cap).
- These files pass: `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_guide_load.py`; the output is saved as `./artifacts/t5-tests.log`. `make verify-sync` passes after `make sync-dev`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-coordinator-protocol/refs/wake.md:3

## Phase 6: Bring the user guide in line

## Task 6: Correct what the user guide says is built in the coordinator skill

Depends on: Task 5

In `docs/user-guide/commands.md` three places describe what `/sc:coordinator` holds, and all three are corrected so that the guide agrees with itself and with `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` as Tasks 2, 4 and 5 left it. This task fixes findings M1 and M7 of `./source.md`.

- The command table row (line 48 before this plan) says "A skeleton: only Wave 0 is built" and "Wave 0 writes nothing; the later waves are not built yet". It says instead that the command is still a skeleton and names what is built: Wave 0 (the guide loader), the Run rule step, the Decide step of Wave 5 and the result block of Wave 9; the other steps are placeholders.
- The **Status:** paragraph of the `/sc:coordinator` section (line 555) says "Only Wave 0 is built." and quotes the command file. Replace "Only Wave 0 is built." with the same list of what is built, and keep the quote only if it is still word for word in `src/superclaude/commands/coordinator.md` after Task 4 (Task 4 keeps both quoted sentences); otherwise quote the sentence that is there.
- The paragraph that starts "**What is built:**" (line 559) says "three output templates", describes Wave 0 only, and lists `watch` among the placeholder files. Change it to say two output templates; add one sentence that a Run rule step follows Wave 0 (before any worker start the session finds the project's existing Orca Run and rebinds to it, on every start, restart and resume, and never creates a Run on its own judgement); say that the Decide step of Wave 5 (`watch`) and the result block of Wave 9 are built; list exactly the seven placeholder files (`wake`, `start-worker`, `plan-approval`, `chain`, `pull-request`, `merge-gate`, `closeout`) without `watch`, and say that their first versions belong to issue 1158 and their full designs to issue 1159. Keep the closing sentence that `/sc:coordinator` does not start workers by itself yet. Do not claim that the coordinator is complete.

Two more guide sentences still say only Wave 0 is built; correct both to name the same built parts (M3): in `docs/user-guide/flags.md` (line 323) the words from "only Wave 0" to "is built", and in `docs/user-guide/orchestrator-mode.md` (line 105) the sentence from "In 6.4.0 it is a skeleton" to "arrive with later items.", where the new sentence names no version and says the other steps are placeholders.

Leave the section heading and its anchor (`sccoordinator---project-coordinator-session-skeleton`) unchanged, because other paragraphs link to it. Change nothing else (M3); the files under `docs/testing/` and `docs/designs/` that mention the dropped commands are historical records and stay as they are.

Acceptance criteria:
- The words "only Wave 0 is built" and "Only Wave 0 is built" no longer occur in `docs/user-guide/commands.md` or `docs/user-guide/orchestrator-mode.md`, "only Wave 0" no longer occurs in `docs/user-guide/flags.md`, and the three corrected places of `commands.md` and those two sentences (M3) name the same built parts: Wave 0, the Run rule step, the Decide step of Wave 5 and the result block of Wave 9.
- The "What is built" paragraph says two output templates, names the Run rule step in one plain sentence, lists the seven placeholder files and does not list `watch` as a placeholder.
- Every sentence the guide puts in quotation marks as taken from the command file occurs word for word in `src/superclaude/commands/coordinator.md`.
- The three places agree with `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (template count, what is built, the step that follows Wave 0, no mention of a report entry) and with line 3 of the placeholder files (issues 1158 and 1159).
- `git diff --stat -- docs/` shows `docs/user-guide/commands.md`, `docs/user-guide/flags.md` and `docs/user-guide/orchestrator-mode.md` (M3) as the only changed files under `docs/`, the section anchor is unchanged, and the changed text holds no em dash and no en dash; the diff is saved as `./artifacts/t6-docs.diff`.
