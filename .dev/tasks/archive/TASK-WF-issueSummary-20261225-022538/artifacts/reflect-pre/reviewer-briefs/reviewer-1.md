## T1 card excerpt


- T1-F1. Task 2 builds a narrower form of item C5 than the spec quotes. Spec line 74 asks to create a Run on first start, store its id and prove it with a kill-and-restart test. Plan line 54 builds one startup step with no stored id, no Run creation and a static order test, and names "the owner ruling of 2026-12-03" held by issue 786 as the reason. The ruling text is not in the package or in `.dev/issues/716/accuracy-check.md` (its row 8, line 32, only says the skill step is missing and issue 786 is open). The narrowing is stated openly, so a reader is not misled, but a reviewer cannot confirm the ruling from disk. [INFERRED: the ruling was read from GitHub while planning.] Suggested grade: Note.
- T1-F2. Spec line 50 says the `--take` option merged in from issue 809 is not built. No task builds it. Plan line 21 holds it as stop-and-ask point B and forbids adding a flag. This follows the coordinator's direction that nothing is built on an unanswered question. Suggested grade: Note.
- T1-F3. Task 3 covers item C12. Spec line 81 lists, as done-when, a playbook file in the skill refs and a test that every worker state has a row and no row approves a permission prompt. Plan line 74 says the worker rules file is the playbook "and that stays so" and adds only the owner's typed-send rule. The plan does not name the existing test that pins the state table, so after Task 3 the status of the older half of C12 rests on Task 1's status record (plan line 37). Suggested grade: Note (wording of evidence, no wrong behaviour).
- No contradiction between tasks was found. Counts in Task 1 (15 done, 2 partly done, 9 dropped, 1 moved; plan line 41) add up to 27 and match the nine dropped items listed at plan line 44.


End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T02:25:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-716 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-716

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:17-29

````markdown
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
````

### .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:46-103

````markdown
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
````

### .dev/issues/716/accuracy-check.md:11-20

````markdown
- C5 (#786): the coordinator skill has no startup step that finds and rebinds the project's Orca Run (the Orca record that groups the workers).
- C12: the owner's addition of 2026-12-03 is only partly in the rules.
- The `--take` hand-over option of `/sc:coordinator`, merged into this issue from #809, is not built.
- Seven of the coordinator skill's ten steps ("waves") are still eight-line placeholders, and no open sub-issue owns writing them.
- C27 (the capped notice to a person) now lives in #727, which is open.

**Questions only a person can answer**

1. Should #716 stay open until the seven placeholder steps are written, or does that work move to #1152 (the modular skill-building issue, which plans to fill them)?
2. Is the `--take` option still wanted, now that the coordinator picks up claimed issues by its own hand-off rules? Whether those rules fully replace it was not checked.
````

### .dev/issues/716/accuracy-check.md:32-39

````markdown
| 8 | C5 "Orca Run lifecycle: create once, rebind after a restart" | still true: the skill step is missing. The rule itself is now in the worker rules file, and the question-relay command finds the Run by itself | #786 open; `src/superclaude/core/WORKER-CONTRACT.md:105-106`; PR #1274 |
| 9 | C6 "Each step names the Orca verbs it may call, checked against the refusal list" | changed: done, smaller. One table of allowed Orca commands for the whole skill, plus a test; no per-step lists and no refusal function | #787; PR #1187; `SKILL.md:72-80` |
| 10 | C7 "Worker start: Task, worker-start, issue link, Dispatch id, worktree check, unknown-outcome handling" | changed: done, smaller. The existing start path got a lost-reply fault test; the Orca issue link and the other extra checks were dropped | #788; PRs #968, #1179; `tests/issue_pipeline/test_start_fault.py:100` |
| 11 | C8 "Record the issue body hash at handoff and re-read the issue on every status pass" | changed: done, smaller. No stored hash; the coordinator stops sending to a worker whose issue was closed, reassigned or edited after approval | #789; PR #1177; `WORKER-CONTRACT.md:497` |
| 12 | C9 "Handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate" | changed: done | #790; PRs #1017, #1029; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:36-37` |
| 13 | C10 "Worker check-in template and the hourly status pass" | gone: dropped (not planned) | #791 |
| 14 | C11 "Define and validate a valid worker_done message" | changed: done, inside the sweep (the read-only status report) | #792; PR #1135; `src/superclaude/cli/sweep/classify.py:157` |
| 15 | C12 "Playbook for unsticking a worker and answering its questions" | changed: partly done. No separate playbook file; the worker rules file is the playbook. The added rule (read the screen once after every typed send; on a refused connection, check the worker's proxy port) is only partly there: the screen is read after a reply, and no proxy-port check was found | #793 (merged into #782); `WORKER-CONTRACT.md:198`; comment of 2026-12-03 on this issue |
````

### src/superclaude/skills/sc-coordinator-protocol/SKILL.md:38-80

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
````

### src/superclaude/core/WORKER-CONTRACT.md:100-106

````markdown
### Run rule

The owner decided on 2026-12-01 that a project uses one Orca Run. Issue 755 reported that a terminal reads only the inbox of the Run it is bound to, so after a second Run a worker's question in the first Run sat unread for about 10 hours; one Run avoids that case.

- One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task.
- Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound, it counts only the Runs of its own project: `run-list` is host-wide, so the Runs of other projects and legacy rows do not count, and a project Run is one whose objective starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL). If exactly one Run of its project is listed, it binds that Run with `run-use`. If several are, it stops and reports to the person. If none is, it never binds a Run whose objective names another project or lacks the prefix: it names any such Run to the person and stops, and it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes. The objective of a Run made this way starts with `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote URL), so the project lookup in the next bullet can find it; a Run whose objective lacks that prefix is reported to the person, never renamed or replaced.
- After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`. When no Run is bound, it finds that existing Run before `run-use` by reading `run-list` for the one Run whose objective starts with `COORD-<RepoName>`, the same lookup `superclaude asks relay` uses when no Run is bound; it applies the count of the previous bullet: Runs of other projects and legacy rows are not counted, exactly one match is bound with `run-use`, and every other result is handled as that bullet says. The lookup only finds the Run: `run-use` stays the coordinator's duty and the relay never binds.
````

### src/superclaude/core/WORKER-CONTRACT.md:196-202

````markdown

- A1, at 0: record the answer as pending_ack.
- A1b, within 1 minute of every reply, before any ack is seen: the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen). Only when the probe positively shows an idle, empty prompt, it types ONE copy (the L2 nudge) with `orca terminal send --text "<copy>" --enter --wait-submit <s>`. A worker that is working (a spinner or `esc to interrupt`), whose heartbeat shows the ask returned, or that has already sent its ack is left alone. When the read does not positively show an idle prompt, nothing is typed at this step and A2 and A3 still run at 5 minutes. The copy typed here is the one copy allowed for that message ID, so A3 does not type a second one. Except for a reply that carries a relayed Ruling: A1b types nothing for it, see the bullet after Input veto.
- A2, at 5 minutes with no ack and no heartbeat showing the ask returned: L1 probe of `agentWait`, the transcript tail and the screen.
- A3, at 5 minutes, only when the probe positively shows an idle, empty prompt: type ONE copy into the terminal with `orca terminal send --text "<copy>" --enter --wait-submit <s>`, at most one per message ID. Except for a reply that carries a relayed Ruling: A3 types nothing for it, see the bullet after Input veto.
- A4, at 15 minutes: L5 report to the person with the message ID, the answer, the receipt fields and the probe results.
- Input veto: never interrupt; never type into a busy, S11 or S4 session; never answer a person prompt. Without a positive idle identification, skip to A4. A worker with no terminal skips A3.
````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|---|---|---|---|
| REQ-716005 (C5, Run lifecycle) | Task 2 | covered in a narrower form | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:74, .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:54 |
| REQ-716012 (C12, playbook) | Task 3 | covered in part | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:81, .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:74 |
| REQ-716014 (C14, dropped) | Task 4 | covered (mentions removed) | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:83, .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92 |
| REQ-716016 (C16) | Task 4 | covered (mentions removed) | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:85, .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92 |
| REQ-716017 (C17) | Task 4 | covered (mentions removed) | .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/source.md:86, .dev/tasks/to-do/TASK-WF-issueSummary-20261225-022538/TASK-WF-issueSummary-20261225-022538.md:92 |
