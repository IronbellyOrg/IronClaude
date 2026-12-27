## T1 card excerpt


- T1-F1. A second user guide keeps the statement that Task 6 corrects. `docs/user-guide/orchestrator-mode.md` line 105 says "it is a skeleton: only Wave 0 is built" and "the other nine wave bodies arrive with later items". Plan line 179 says "Change no other paragraph and no other document" and plan line 186 requires `docs/user-guide/commands.md` to be the only changed file under `docs/`. After the plan is built, that guide still says only Wave 0 is built, while the skill then holds Wave 0, the Run rule step, the Decide step and the result block. Spec line 114 (finding M7 of the first review) asked for both guide lines of `commands.md` and the command file line; it did not name this second file, so the plan follows the spec and the gap is in the spec's list. No test pins the sentence (a Grep over `tests/` for "only Wave 0 is built" finds nothing). Suggested grade: Medium (a real wrong statement left in a user document; no task or check rests on it).
- T1-F2. Task 2 gives two rules for the same observable state. Plan line 62 says "first start with a Run bound: reuse that Run"; plan line 63 says after every restart or resume the session rebinds with `run-use` "also when `run-current` shows a Run bound". The step text gives the session no way to tell a first start from a resume other than its own context. The safe reading (always rebind) does no harm, and the acceptance check at plan line 79 pins only the resume sentence, so no check fails on either reading. Suggested grade: Note.
- T1-F3. Task 3's proxy clause (plan line 99) tells the coordinator to read the port from the `ANTHROPIC_BASE_URL` of the worker session's own process and to read "that one value only". It does not say how that value is read (for example from the process environment of the worker session). The clause already forbids printing any other value, which is the safety-relevant part; the missing "how" is left to the reader of the rule. Suggested grade: Note.
- No contradiction between tasks was found. The counts of plan line 44 (15 done, 2 partly done, 9 dropped, 1 moved) add up to 27 and match the nine dropped items of plan line 47.
- The thirteen findings of the first review (spec lines 105 to 123) each have a task that names them: M1 and M7 in Task 6 (plan line 173) and Task 4 (plan line 123), M2, M5, M6, M8, M10, M12 in Task 2 (plan line 57), M3 and M13 in Task 4, M4, M9, M11 in Task 3 (plan line 95).


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T03:27:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-716 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-716

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:17-32

````markdown
## Constraints

- Scope is the open leftovers only. The accuracy check of 2026-12-25 (`.dev/issues/716/accuracy-check.md`) found 15 of the 27 items done, 2 partly done, 9 dropped and 1 moved to issue 727. No task rebuilds a done item and no task brings back a dropped one.
- This plan replaces `TASK-WF-issueSummary-20261225-022538`, whose review failed with 5 blocking findings. The section "Regeneration input" at the end of `./source.md` lists those findings (M1 to M13) and the coordinator's answers; each task below says which of them it fixes.
- Placeholder steps (answered by the coordinator's Decide step in message msg_242dfdf8711c, not an owner decision): the seven placeholder step files of the coordinator skill (`refs/wake.md`, `refs/start-worker.md`, `refs/plan-approval.md`, `refs/chain.md`, `refs/pull-request.md`, `refs/merge-gate.md`, `refs/closeout.md`) move out of issue 716. Their first versions belong to issue 1158 and their full designs to issue 1159. No task writes a body for any of these files; Task 5 changes only their ownership line.
- The `--take` option of `/sc:coordinator` (no owner answer yet): nothing is built for it and it is not recorded as dropped. No task adds a flag or an argument to `src/superclaude/commands/coordinator.md`; `tests/commands/test_coordinator_command.py::test_the_command_takes_no_flags` must keep passing unchanged.
- Home of the coordinator spec (no owner answer yet): no task writes a sentence that names a home for the coordinator spec.
- A later owner answer on the `--take` option or on the spec home that asks for work starts a separate plan; it never widens a task of this plan.
- Out of scope, named so it is not done by accident: the `round` field and a Run id field of the result block (`refs/return-contract.md`, section "Not in the block yet"), the loader time limit (issue 1141), the capped notice of issue 727, any `superclaude coordinator` command, a live restart test, and the creation of a Run.
- Edit only under `src/superclaude/`, `tests/` and `docs/`. The `.claude/` copies are refreshed with `make sync-dev` and are not edited by hand, with one exception that Task 4 names: the generated copy of the deleted template is removed by hand, because `make sync-dev` only copies files and never removes one. `make verify-sync` must pass after each task that changes a skill or command file.
- Task 4 deletes one file of the skill, `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md`. The worker rules (`src/superclaude/core/WORKER-CONTRACT.md` line 446) make a coordinator ask the person before it admits a deletion of a skill file that the issue text does not name. The plan approval request for this plan names that deletion, and the builder reports it again in its completion message; the coordinator decides whether the person must be asked.
- Skill and command text never names a `src/superclaude/` path (`tests/skills/test_coordinator_protocol.py::check_text_rules` fails on it); use `~/.claude/WORKER-CONTRACT.md` and the project `.claude/` copy wording that the files already use.
- In the skill folder a lowercase `orca` followed by a space is read as a command and must be a row of the allowed Orca commands table of `SKILL.md`; a verb written alone (for example `task-create`) is not a command. The word "interrupt" may appear in `SKILL.md` only under `## Will Not Do`.
- No em dash and no en dash in any changed text.
- While building, run only the affected test files named in each task with `uv run pytest <file> -q`. Never run `superclaude install` on this machine.
- `.dev/tasks/` is always staged, this package and its `artifacts/` included.
````

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:49-165

````markdown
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

In `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md`, section "Not in the block yet" (line 34), change only the Run id half of the first sentence: it says that the Run id field is left out, that the startup step of issue 786 adds no field to the block, and that no Run id field is to be added. Give no other reason. Leave the `round` half and the rest of the section as they are.

Extend `tests/skills/test_coordinator_startup_contract.py` with one check function in the file's existing style (a function of a skill directory that raises AssertionError), call it from `test_real_skill_passes_every_check`, and add the negative tests listed below. Then run `make sync-dev`.

Acceptance criteria:
- `SKILL.md` has exactly one `## Run rule step` section, after the Wave 0 section and before `## Waves`. It names `run-current`, `run-list` and `run-use` in that order and `~/.claude/WORKER-CONTRACT.md`; it says that both `run-current` and `run-list` are always run, that the step is repeated on every restart or resume, that after a restart or resume `run-use` is run on the project's existing Run also when a Run is shown as bound, that the session never creates a Run on its own judgement, and that the step stores no Run id.
- The exit 0 bullet of Wave 0 in `SKILL.md` and the exit 0 row of `refs/orca-guide.md` both name the Run rule step, and neither file still holds the words "go to Wave 1".
- The new check passes on the real skill and asserts all of the following: the step's position; the three commands in order; the pinned resume sentence; that no `worker-start`, `task-create` or `dispatch` occurs in `SKILL.md` before the `## Run rule step` heading; that the step's own text names `task-create` and `worker-start` (a missing one raises AssertionError, so the order check is never empty); and that both exit 0 texts name the Run rule step (the key words of the item: on restart or resume the coordinator checks `run-current` and rebinds with `run-use` before it starts a worker).
- Seven negative tests each break one thing in a copy of the skill and assert that the new check raises: the step moved after the `## Waves` table; the `run-use` words removed from the step; only the restart-or-resume sentence removed, with the rest of the step intact; the "stores no Run id" rule replaced by a sentence that stores the Run id; the Wave 0 exit 0 bullet of `SKILL.md` put back to "go to Wave 1"; the exit 0 row of `refs/orca-guide.md` put back to "go to Wave 1"; and `task-create` removed from the step's text.
- The allowed Orca commands table has six rows, and `tests/skills/test_coordinator_protocol.py` passes with no change to its deny list; `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` still passes.
- `refs/return-contract.md` no longer says that the Run id field waits for issue 786, gives no reason other than that the field is left out, and `tests/skills/test_coordinator_return_contract.py::test_the_block_has_no_round_and_no_run_id` passes unchanged.
- These files pass: `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_primitive_dual_surface_lookup.py`, `tests/commands/test_coordinator_command.py`; the output is saved as `./artifacts/t2-tests.log`.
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
````

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:99-129

````markdown
## Regeneration input (added on 2026-12-25 for the second plan; not part of the issue text)

The first plan made from this summary (`TASK-WF-issueSummary-20261225-022538`) failed its review: 13 findings, 5 of them blocking. The review report is `artifacts/reflect-pre/REPORT.md` inside that package (the package is archived when this plan replaces it). The new plan keeps the scope of the first one (only the open leftovers of issue 716) and must fix what follows.

### Blocking findings the new plan must fix

- M1. The user guide task required the guide to keep listing `watch` as a placeholder step. That step is built (`src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 15 says waves 0, 5 and 9 are built). The guide text must name only the seven placeholder files and say which steps are built.
- M2. The Run step task accepted plain reuse of a bound Run after a restart. The worker rules (`src/superclaude/core/WORKER-CONTRACT.md` line 106) require, after every restart or resume, `run-current` first and then a rebind with `run-use` on the project's existing Run. The step must say so, also for the case where `run-current` still shows a Run bound, and a check with a negative test must fail when only that resume rule is removed. No live restart test is needed.
- M3. The task that deletes `src/superclaude/skills/sc-coordinator-protocol/templates/entry.md` left its generated copy `.claude/skills/sc-coordinator-protocol/templates/entry.md` in place. `make sync-dev` only copies files (`Makefile` lines 128 to 141) and `make verify-sync` compares the folders with `diff -rq` (`Makefile` lines 196 to 207), so the required check could not pass. The task must remove that one generated copy and name it as the one exception to the rule that the `.claude/` copies are not edited by hand.
- M4. The typed-send task accepted a test that pins only the opening words of the new rule, so the screen read or the proxy check could be deleted and the test would still pass. The test must pin both clauses with phrases that occur only in the new bullet, and show that removing either clause alone fails. `tests/skills/test_worker_contract.py` lines 1865 to 1894 hold a clause-by-clause negative test that can serve as the pattern; the test at lines 1914 to 1921 blanks all phrases of a rule at once and proves nothing about one clause.
- M5. The Run step was placed after Wave 0, but Wave 0 tells the session to go straight to Wave 1 in two places: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 48 and `src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md` line 13. Both sentences must send the session to the Run rule step first, with a check and a negative test that fail when either sentence skips the step.

### Findings graded Medium that the new plan must not repeat

- M6. The new step was tied to the end of Wave 0, which runs once, and the skill had no instruction for a resumed session. The step must say that it is repeated on every restart or resume.
- M7. `docs/user-guide/commands.md` lines 48 and 555 say that only Wave 0 is built, and line 555 quotes `src/superclaude/commands/coordinator.md` line 16. The plan forbade changing any other paragraph, so the guide would have contradicted itself. Both guide lines and the command file line must be corrected in the same plan.

### Notes from the same review (recorded; fixing them is cheap and the new plan should)

- M8. Do not give "the Run id is read from Orca" as the reason the result block prints no Run id field. Say only that the field is left out by this plan.
- M9. The proxy port check must name where the port comes from: a worker started through ccsession has its local proxy address in the `ANTHROPIC_BASE_URL` of its own process (`src/superclaude/skills/ccsession-tag/ccsession` lines 1391 to 1395). Say what happens when a worker has no local proxy.
- M10. The worker rules say to run both `run-current` and `run-list` before any worker start (`src/superclaude/core/WORKER-CONTRACT.md` line 105). The step must run both, always.
- M11. Two bullets of the worker rules (lines 198 and 200) point at "the bullet after Input veto" and mean the relayed-Ruling bullet (line 203). A new bullet must go after line 203, not directly after `Input veto`.
- M12. The order check must say what it does when a verb does not occur in `SKILL.md`: a missing `worker-start` or `task-create` raises an AssertionError.
- M13. `src/superclaude/core/WORKER-CONTRACT.md` line 446 makes a coordinator ask the person before it admits a change that deletes a skill file the issue text does not name. The template deletion must be named in the plan approval request.

### Coordinator answers to the three open questions (message msg_242dfdf8711c, 2026-12-25, quoted in full)

"Q1 (the seven placeholder steps): Decide's answer (not an owner decision, high confidence): Move them. First versions belong to issue 1158 (the open phase two of issue 1152, which already carries the owner's text to complete each step as a one-line first version) and the full designs to issue 1159 (phase three). Do not write the steps. Change the line in each placeholder that says a later child of issue 716 owns it, and keep the word 'Scaffolding', which a test checks. Issue 716 stays open until its other leftovers are settled. Q2 (the --take option): Decide recommends dropping it, but the owner moved this option into issue 716 himself, so do not record it as dropped until he says so. Build nothing for it and carry on with the rest. Q3 (home of the coordinator spec): Decide recommends the worker rules file and the skill, but this needs the owner's own word (the closing comment on issue 805 says so). Write nothing until he answers. The sentence must then name ~/.claude/WORKER-CONTRACT.md, not the src/superclaude/ path, which project rules forbid in installed skills. I send you his answers word for word when they arrive."

What this means for the new plan: the ownership line of the seven placeholder files is changed (Q1), no step body is written, nothing is built or recorded as dropped for the `--take` option (Q2), and no sentence names a home for the coordinator spec (Q3).
````

### src/superclaude/skills/sc-coordinator-protocol/SKILL.md:38-84

````markdown
## Wave 0: Load the orchestration guide

Run the loader once, first, before any other step of this skill:

```bash
bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh
```

Run only this installed copy. A checkout's own copy of the loader is never run, because a repository contributor controls it. Read `refs/orca-guide.md` now for the exit codes, the refusal and the precedence rule.

- Exit 0: the guide text is on standard output; keep it in context only and go to Wave 1.
- Exit 3 or 4: stop here. Do not start any worker. Report `E-COORD-NO-GUIDE` and its reason to the person, then read `refs/return-contract.md` (the one ref read outside its own wave) and print its result block last with `outcome: stopped` and `stop: E-COORD-NO-GUIDE`.

Waves 1 to 9 start only after Wave 0 succeeded. Where the loaded guide allows more than `~/.claude/WORKER-CONTRACT.md` or the approved plan allows, the contract and the plan win.

## Waves

Run the waves in order. Each ref is read only when the session reaches that wave; no wave body lives in this file. The commands named in a wave row are the planned ones; a verb marked "not built" in its ref does not exist yet.

| Wave | Name | Ref | Commands | Template | Ends when |
|---|---|---|---|---|---|
| 0 | Load the orchestration guide | `refs/orca-guide.md` | `bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh` | none | the loader exited 0 and the guide text is in context, or startup stopped on exit 3 or 4 |
| 1 | Wake and adopt | `refs/wake.md` | `superclaude coordinator wake-check`, `state`, `wake-ack` | none | the issue state is saved and the ack is written after it |
| 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
| 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), a failed review runs the automatic fix cycle first, and the person's own answer is recorded only after a missing review or an escalation |
| 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
| 5 | Watch the worker | `refs/watch.md` | `superclaude asks decide build`, `route`, `reply-text`, `delivered`, `sent`, `shadow-status`, `shadow-pair`, `shadow-map`, `shadow-record`, `orca orchestration reply` | `templates/escalation.md` | every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation |
| 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in the worker's session or by the coordinator when the launch guard blocks it (O2, O3), `superclaude coordinator state` | none | the pull request is open and watched |
| 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded |
| 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close (or, on the owner's own pull requests, standing order O5) and every not-done issue is handed back for re-approval |
| 9 | Return contract | `refs/return-contract.md` | `superclaude coordinator report-entry` | `templates/entry.md` | the entry is complete and one result is printed last |

The wave names are labels taken from the plan flow; a later item may rename a wave as long as its row still names an existing ref, a template or `none`, and an ending check.

## Allowed Orca commands

Every Orca command named anywhere in this skill folder (this file, `refs/`, `templates/` and `scripts/`) must be a row of this table, and a test checks it. A command found in text matches a row when it starts with the row's words. `orca` and `orca-ide` count as the same command. A command in text is a lowercase `orca` followed by a space, so prose says "Orca". The short deny list is kept in the test, not written out here. Run commands that issue 786 adds become rows when they land.

| Command | Run by | Where | Condition |
|---|---|---|---|
| `orca skills get orchestration` | coordinator | Wave 0 and `scripts/load-guide.sh` | none |
| `orca orchestration worker-start` | coordinator | Wave 2 and `refs/start-worker.md` | only after Wave 0 succeeded |
| `orca orchestration reply` | coordinator | Wave 5 and `refs/watch.md` | only after `asks decide route --live` printed `answer`, or for a fact or owner reply built by `asks decide reply-text` |

## Stub-first output files

Every output file (entry, escalation, hand-back) is written as a copy of its template first, with the first line `Status: incomplete` and every section header in place. The session fills the sections one by one and changes the first line to `Status: complete` last. A kill leaves a readable partial file whose first line says it is incomplete; a re-run finishes that file in place and never starts a second one.
````

### src/superclaude/skills/sc-coordinator-protocol/refs/orca-guide.md:9-15

````markdown
`scripts/load-guide.sh` runs the Orca command that prints the orchestration guide of the installed Orca, under `timeout` (60 seconds, or `LOAD_GUIDE_TIMEOUT`). The guide goes to standard output only. The loader writes it to no file.

| Exit | Meaning | What the coordinator does |
|---|---|---|
| 0 | the guide text was printed | keep it in context; go to Wave 1 |
| 3 | the command is missing, failed or timed out | startup stops |
| 4 | the command returned empty or whitespace-only text | startup stops |
````

### src/superclaude/core/WORKER-CONTRACT.md:100-106

````markdown
### Run rule

The owner decided on 2026-12-01 that a project uses one Orca Run. Issue 755 reported that a terminal reads only the inbox of the Run it is bound to, so after a second Run a worker's question in the first Run sat unread for about 10 hours; one Run avoids that case.

- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.
- Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound, it counts only the Runs of its own project: `run-list` is host-wide, so the Runs of other projects and legacy rows do not count, and a project Run is one whose objective starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL). If exactly one Run of its project is listed, it binds that Run with `run-use`. If several are, it stops and reports to the person. If none is, it never binds a Run whose objective names another project or lacks the prefix: it names any such Run to the person and stops, and it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes. The objective of a Run made this way starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL), so the project lookup in the next bullet can find it; a Run whose objective lacks that prefix is reported to the person, never renamed or replaced.
- After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`. When no Run is bound, it finds that existing Run before `run-use` by reading `run-list` for the one Run whose objective starts with `COORD-<RepoName>`, the same lookup `superclaude asks relay` uses when no Run is bound; it applies the count of the previous bullet: Runs of other projects and legacy rows are not counted, exactly one match is bound with `run-use`, and every other result is handled as that bullet says. The lookup only finds the Run: `run-use` stays the coordinator's duty and the relay never binds.
````

### src/superclaude/core/WORKER-CONTRACT.md:196-204

````markdown

- A1, at 0: record the answer as pending_ack.
- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen). Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. A worker that is working (a spinner or `esc to interrupt`), whose heartbeat shows the ask returned, or that has already sent its ack is left alone. When the read does not positively show an idle prompt, nothing is typed at this step and A2 and A3 still run at 5 minutes. The copy typed here is the one copy allowed for that message ID, so A3 does not type a second one. Except for a reply that carries a relayed Ruling: A1b types nothing for it, see the bullet after Input veto.
- A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
- A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto.
- A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3.
- A reply that carries a relayed Ruling is never copied into a terminal: A1b and A3 type nothing for it, while A2 (the read-only probe) and A4 (the report to the person at 15 minutes) still run.
- A duplicate ack is a no-op. An ack does not prove the answer was right: the outcome is still read from the contract after `worker_done`. At settlement, a pending ack closes as `unacked-at-settlement`.
````

### src/superclaude/core/WORKER-CONTRACT.md:446-446

````markdown
1. A coordinator MUST escalate to the person before it admits a worker's change that deletes a skill file or an agent file that the issue text does not name. It MUST hold that change out of the merge and out of the next step until the person answers. A deletion that the issue text names is not escalated by this clause.
````

### tests/skills/test_coordinator_protocol.py:289-308

````python
def _deny_reason(
    words: tuple[str, ...], row: dict[str, str] | None, before: str
) -> str | None:
    """Why a command with these words is denied, or None. `row` is its table row."""
    if "worker-stop" in words:
        return "stops a worker"
    if words[:2] == ("terminal", "send"):
        return "types into a terminal"
    if "run-create" in words and not (
        row is not None
        and row["run_by"] == "coordinator"
        and OWNER_LINE in row["condition"]
    ):
        return "creates a Run without the owner's line"
    if {"task-create", "worker-start"} & set(words):
        if WORKER_ACTOR_RE.search(before):
            return "is run by a worker"
        if row is not None and row["run_by"] != "coordinator":
            return "has a table row that is not run by the coordinator"
    return None
````

### docs/user-guide/orchestrator-mode.md:103-105

````markdown
## `/sc:coordinator`: opening the coordinator session

`/sc:coordinator` is the command that opens a project's coordinator session. It is operator only: a person types it, or a script starts the session on the person's recorded authorization; it is never a worker. In 6.4.0 it is a skeleton: only Wave 0 is built (it reads the orchestration guide of the Orca version that is running and stops without starting any worker if it cannot read it), and the other nine wave bodies arrive with later items. It takes no flags. The command's own entry is in the [commands reference](commands.md).
````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-716005 | Task 2 | covered, source parsed, exact | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:55 |
| REQ-716012 | Task 3 | covered, source parsed, exact | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:93 |
| REQ-716014 | Task 4 | covered, source parsed, exact | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:121 |
| REQ-716016 | Task 4 | covered, source parsed, exact | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:121 |
| REQ-716017 | Task 4 | covered, source parsed, exact | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/TASK-WF-issueSummary-20261225-032837.md:121 |
| INF-005 | Task 2 | covered, source inferred, containment 0.862 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:106 |
| INF-006 | Task 2 | covered, source inferred, containment 0.75 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:106 |
| INF-007 | Task 4 | covered, source inferred, containment 0.909 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:107 |
| INF-008 | Task 3 | covered, source inferred, containment 0.667 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:108 |
| INF-009 | Task 2 | covered, source inferred, containment 0.643 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:109 |
| INF-010 | Task 2 | covered, source inferred, containment 0.75 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:113 |
| INF-012 | Task 2 | covered, source inferred, containment 0.615 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:118 |
| INF-013 | Task 3 | covered, source inferred, containment 0.778 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:119 |
| INF-014 | Task 3 | covered, source inferred, containment 1.0 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:119 |
| INF-016 | Task 3 | covered, source inferred, containment 0.889 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:121 |
| INF-017 | Task 2 | covered, source inferred, containment 0.7 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:122 |
| INF-018 | Task 4 | covered, source inferred, containment 0.833 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:123 |
| INF-019 | Task 5 | covered, source inferred, containment 1.0 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:127 |
| INF-020 | Task 5 | covered, source inferred, containment 1.0 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:127 |
| INF-021 | Task 5 | covered, source inferred, containment 1.0 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:127 |
| INF-022 | Task 3 | covered, source inferred, containment 0.625 | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-032837/source.md:127 |
