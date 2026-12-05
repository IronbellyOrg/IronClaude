---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-234545
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue watcher W15: rewrite the owner runbook to the unified design (issue 823)

Source: ./source.md
Goal: `docs/designs/issue-watcher-setup.md` describes the unified design as it runs (automatic path first, real captured live-test results), its section 14 no longer contradicts section 17, every file that cites it stays correct, and the live-test record `docs/designs/issue-watcher-live-test.md` names the pull request that carries the runbook change, so that a person can follow the runbook to switch a repository on and off.

## Constraints

- Gate on the owner decisions. Three decisions of issue 823 are open: decision 1 (which file is "the issue 442 runbook": no such file, or a named one), decision 2 (how the section 14.1 versus 17 contradiction is settled: option (a) keep the 2026-11-18 owner decision that switching on is automatic and the live-test record stays an owner check, or option (b) add a check in `src/superclaude/cli/issue_watch/first_run.py` so the record is read before `enabled` becomes true) and decision 3 (whether the plan keeps the name "PR E"). The owner answers in chat. No task invents an answer: a task that needs an unanswered decision ends blocked and names it.
- Gate on the design amendment. `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md` line 569 says no builder starts "PR E" before the design amendment merges. Task 1 records whether that gate still binds, as the owner answers; it is not assumed either way, and while it is unanswered Task 1 ends blocked (Tasks 2 to 5 do not start).
- Gate on the live test. Steps U5, U9 and U11 are NOT RUN today (they need the Orca restart the owner scheduled for the end of all work). Tasks 6 to 9 start only when `./artifacts/gate.md` (written by Task 6) shows, for each of the three steps, a result line other than NOT RUN copied from the live-test record, or the owner's go, in the owner's own words with its date, to proceed with that step still NOT RUN. A `NOT RUN` line alone never opens the gate. Results are copied from the record as written; a task never invents, rounds up or re-labels a result.
- Gate on issue 774. Issue 774 (open) also touches the section 14.1 versus 17 lines. Only one of the two items edits them: this plan owns them, and Task 1 confirms that before any edit.
- Tasks 3 to 5 may run before the live test. They read no live-test result. If a run ends blocked at Task 6, it reports partial and says Tasks 3 to 5 are an unfinished draft.
- Scope. This plan changes the runbook text, the citations to it in six documents, one line of the live-test record, one pin test and, only under option (b), `src/superclaude/cli/issue_watch/first_run.py` and `tests/issue_watch/test_first_run.py`. It does not run the live test, does not edit any U-step line or permission-mode row of the live-test record, does not change `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, and does not change a design decision in `docs/designs/issue-watcher.md` (only its citations). It never merges, closes or comments on a pull request or an issue; whether the pull request merged is checked by the coordinator at closeout.
- Source facts to keep true. The contradiction sentence is in section 14.2 at line 838 of the runbook (the issue text says line 753; that is stale). Step U2 already has a PASS in Part B of the live-test record (line 132). Line numbers in this plan are as read on 2026-12-03 and are leads: re-read the file before each edit.
- Citations. Other files cite the runbook by section number, and some by line number. A heading that moves or is renumbered, or a line that shifts, is updated in every citation in the same change (Task 7).

## Phase 1: Clear the gates

## Task 1: Record the owner decisions, the issue 774 split and the design-amendment gate

Create `./artifacts/decisions.md` with one entry each for decision 1, decision 2 and decision 3 of issue 823: the owner's own words, the date, and where they were given (chat, dashboard or coordinator relay), or the plain line "not answered". Add one machine line `decision-2-option: a`, `decision-2-option: b` or `decision-2-option: unanswered`. Add an entry for issue 774 from `gh issue view 774 --repo IronbellyOrg/IronClaude` (read only): whether it still claims the section 14.1 and 17 lines of the runbook. Add an entry for the design-amendment gate of SPEC.md line 569: the owner's answer on whether it still binds and whether the amendment merged, or "not answered". Never post a comment on, label or change any issue.

Stop rules: if decision 1 names a file other than `docs/designs/issue-watcher-setup.md`, record it and end blocked, naming the file; if the machine line is `unanswered`, end blocked naming decision 2; if issue 774 still claims the 14.1 or 17 lines, end blocked naming issue 774; if the design-amendment gate entry is "not answered", or the owner answered that the gate binds and the amendment has not merged, end blocked naming the gate (a "not answered" entry is neither a merged amendment nor the owner's waiver, so Tasks 2 to 5 do not start). Only the owner's words that the gate no longer binds, or that the amendment merged, clear it. Decision 3 does not block: it is recorded.

Acceptance criteria:
- `./artifacts/decisions.md` exists with entries for decisions 1 to 3, issue 774 and the design-amendment gate, each with the owner's words and a date or the line "not answered".
- The file holds exactly one `decision-2-option:` line whose value is `a`, `b` or `unanswered`, so Tasks 2, 3 and 5 can read it mechanically; the owner's quote stays in the entry above it.
- Each stop rule above ends the run blocked and names the item; no runbook file is edited by this task.
- No issue, label or Project field was changed.

## Phase 2: Build the option (b) check when it is chosen

## Task 2: Add the live-test-record check to the first-run code, only under option (b)

Depends on: Task 1

Read the `decision-2-option:` line of `./artifacts/decisions.md`. Under option (a) change nothing and write `./artifacts/task2-skipped.md` with the single line "skipped: decision 2 is option (a)". Under option (b) first write `./artifacts/option-b-rule.md`: the owner's words from `decisions.md` and the manual condition of runbook section 14.2 (line 838). If the owner's words do not say which result lines or rows the code must read and where the record file is read from on a host, end blocked and say so. Otherwise change `src/superclaude/cli/issue_watch/first_run.py` so that `first_run` does not call `_enable` (line 157) until that rule is met, and so that a refusal is a `failed` result whose reason is written to `first-run.txt`; keep the `already_enabled` early return (line 196) and the atomic, mode 600 rewrite. Before the change read `src/superclaude/cli/issue_watch/dispatch.py` lines 429 to 443, the only caller of `first_run` (imported at line 47), and note in `./artifacts/option-b-rule.md` how a failed result is retried. Add cases to `tests/issue_watch/test_first_run.py` for the refusal and the pass.

Acceptance criteria:
- Under option (a): no file under `src/` or `tests/` changes and `./artifacts/task2-skipped.md` exists.
- Under option (b): `./artifacts/option-b-rule.md` quotes the owner's words and the section 14.2 condition, and `uv run pytest tests/issue_watch/test_first_run.py tests/issue_watch/test_dispatch.py tests/issue_watch/test_cycle.py tests/issue_watch/test_module_boundaries.py` passes; the new cases fail when the check is removed.
- Under option (b): `dispatch.py` handles the new `failed` reason, and the note in `option-b-rule.md` says whether a refusal makes `run-all` retry the check on every sweep.

## Phase 3: Lead the runbook with the automatic path

## Task 3: Rewrite sections 0, 1.4 and 17 of the runbook so the automatic path comes first

Depends on: Task 1, Task 2

In `docs/designs/issue-watcher-setup.md`, rewrite section 0 ("Purpose and status", line 3 onward) so it describes the watcher as it runs on a Coder-template host: `superclaude issue-watch run-all` creates the config and approvers file, runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to true when every step passes), and the hand steps are the fallback. Rewrite section 1.4 ("The watcher's own check", line 51; line 59 says `--help` lists five commands) so it lists all six commands including `run-all` (`src/superclaude/cli/issue_watch/cli.py` lines 118, 204, 229, 263, 344, 468). Move the content of section 17 (line 912) so the reader meets it before the hand steps of sections 2 to 5, keeping the heading number or leaving a one-line pointer at the old place so existing citations do not break; name the heading that holds the automatic path once. Replace the sentence that says `enabled` stays `false` until the live test has passed with the rule chosen in `./artifacts/decisions.md` for decision 2; under option (b) describe only what `./artifacts/option-b-rule.md` says the code does. Keep the "Amended 2026-12-01 (issue 949)" note of section 17. State how to switch a repository off (the `DISABLED` file of section 9, and `"enabled": false` in the generated config) next to how it is switched on. Qualify `"enabled": false`: `run-all` retries a disabled config that has a failed `first-run.txt` report (`src/superclaude/cli/issue_watch/dispatch.py` lines 430 to 443) and sets `enabled` to true again when the retry passes, so `"enabled": false` stays off only while no failed report exists. Before writing the sentence about `DISABLED`, read how the sweep treats it (`src/superclaude/cli/issue_watch/record.py` lines 497 to 498 and its callers) and state only what that code does.

Acceptance criteria:
- Section 0 and the automatic path appear before section 2, and sections 0, 1.4 and 17 hold no sentence saying `enabled` stays `false` until the live test has passed, unless that is the rule chosen for decision 2.
- Section 1.4 lists six commands including `run-all`, checked against the output of `uv run superclaude issue-watch --help`.
- Every command the rewritten text names (`run-all`, `run-all --dry-run`, `check-config`, `init-state`, `status`) is checked against that output and the behaviour in `first_run.py`; the exit code 75 of a second concurrent sweep is kept as written.
- A reader following only sections 0 and 9 can switch a repository on and off without reading sections 2 to 5.
- Sections 3, 9 and 10 are unchanged by this task.

## Task 4: Rewrite the section 8 lead-in and the section 16 rollout checklist to a run-all-first order

Depends on: Task 3

In `docs/designs/issue-watcher-setup.md`, rewrite the lead-in of section 8 ("Before cron", line 340: "Do not set `enabled` to `true` until every item below is done") and the section 16 checklist (line 896) so the owner's list starts with the automatic path in this order: the live-test record owner check (line 903) first, because the cron line of the handoff runs a real `run-all` every minute and a passing first run enables a new configuration and starts its real child in the same sweep (`src/superclaude/cli/issue_watch/dispatch.py` lines 427 to 474); then `run-all --dry-run`, which writes no configuration and no `first-run.txt`; then keep the kill switch at hand; then install the cron entry for `run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line); then read `first-run.txt` once the first real sweep has written it; and only then the hand-path fallback items (configuration, approvers, labels, `init-state`, shadow run, lock test, restart test, staleness alert). Under option (b) the live-test record item says what `./artifacts/option-b-rule.md` says the code checks. Use plain bullets.

Acceptance criteria:
- Section 16 names `run-all`, the first-run check and `<state dir>/first-run.txt`, and its hand-path items still point to the anchors `#1-pre-flight`, `#3-the-approvers-file`, `#4-label-setup`, `#5-create-the-state-and-re-approve-earlier-issues`, `#7-shadow-rollout`, `#82-two-process-lock-test`, `#83-the-state-directory-survives-a-restart` and `#84-the-staleness-alert`, each of which still exists in the file.
- The section 8 lead-in no longer says `enabled` waits for every hand item when the automatic path is used.
- In section 16 the items run in this order: the live-test record item, then the `run-all --dry-run` item, then the cron-install item, then the item that reads `first-run.txt`.
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md` is read for the cron line and not edited by this task.

## Phase 4: Settle the section 14.1 versus 17 contradiction

## Task 5: Rewrite sections 14.1, 14.1.1, 14.2, 8.5 and 8.6 so the manual gate and the automatic path say one thing

Depends on: Task 3, Task 4

In `docs/designs/issue-watcher-setup.md`, rewrite the sentence at line 760 (section 14.1, "No cron entry is enabled and `enabled` stays `false` until one live test ... tracked as item W15 of issue 717"), the sentence at line 797 (section 14.1.1, "`enabled` changes to `true` only in section 8.6"), the last paragraph of section 14.2 (line 838, ending "this runbook neither accepts nor fixes it") and the matching statements of sections 8.5 (line 384) and 8.6 (line 390), so they follow the decision recorded in `./artifacts/decisions.md`. Under option (a): switching on is automatic after the first-run check, the live-test record stays an owner check done once before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107), and the permission-mode condition of section 14.2 is stated as that owner check and not as a gate the code enforces. Under option (b): the text says the first-run check reads the record, as `./artifacts/option-b-rule.md` states. Remove every "tracked as item W15 of issue 717" and "open decision of the owner" note about this contradiction. Keep the owner acceptance of 2026-11-14 and the rows rule of section 14.1.2 as written.

Acceptance criteria:
- The whole runbook has no sentence that says sections 14.1 and 17 disagree, no "tracked as item W15" note, no "neither accepts nor fixes it" text, no "`enabled` changes to `true` only in section 8.6" sentence, and no sentence saying `enabled` stays `false` until the live test has passed unless that is the rule chosen for decision 2.
- Sections 0, 8.5, 8.6, 14.1, 14.1.1, 14.2, 16 and 17 give the same answer to the question "when does `enabled` become true, and who checks the live-test record", and that answer matches `./artifacts/decisions.md`.
- The anchors `#141-the-live-test-follow-up-fu-1` and `#85-the-live-test-record` still exist, because section 16 and other files link to them.

## Phase 5: Bring in the live-test results

## Task 6: Check the live-test gate, then update the runbook with the captured results and the permission-mode rows

Depends on: Task 5

Begin by writing `./artifacts/gate.md` with one entry each for U5, U9 and U11: the result line read from `docs/designs/issue-watcher-live-test.md` (near lines 112 to 114) when its result is PASS, FAIL or NOT OBSERVED, or the owner's go to proceed with that step still NOT RUN, in the owner's own words with its date and where it was given in this session. If any of the three has neither, end blocked, say the run is partial and that Tasks 6 to 9 did not start. Then update, in `docs/designs/issue-watcher-setup.md`: the "State of the feature" paragraph of section 11.4 (line 655), row FU-8 of section 15.3 (line 886), row FU-1 of section 15.3, the permission-mode paragraphs of sections 14.1.2 and 14.2 (the claim row, the worker row of 2026-11-17, the coordinator row), and the captured steps of section 14.1.1 that the record confirms. Copy each result as the record states it (PASS, FAIL, NOT OBSERVED or NOT RUN). When a step has both a NOT RUN line and a later result line, copy the later line and say in the task notes that the summary line near line 134 of the record may be stale; never edit the record's lines. A switch-on or switch-off step that the record does not capture is marked "not captured in the live-test record" in the runbook, never invented. Do not change `AUTO_RETRY_ALLOWED` and do not state that the retry gate is open unless `src/superclaude/cli/issue_watch/launch.py` says so (it is `False` at line 107).

Acceptance criteria:
- `./artifacts/gate.md` exists with three entries, each a non-NOT-RUN line from the record or the owner's go with words and date.
- Each U-step result named in sections 11.4 and 15.3 of the runbook equals the latest result line of the same step in the record; U2 is described as PASS (normal launch, issue 1098).
- No statement in the runbook claims a step passed that the record marks NOT RUN or NOT OBSERVED, and each step the record does not capture is marked as not captured.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py` passes, which shows `AUTO_RETRY_ALLOWED` and the record agree.

## Phase 6: Keep every citation true and pin the wording

## Task 7: Update the citations of the runbook in six documents and check a seventh

Depends on: Task 6

Re-run `grep -n "issue-watcher-setup" <file>` on each file below and fix every citation of a runbook section number, anchor, line number or quoted sentence that Tasks 3 to 6 made untrue. Edit: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 1077, 1743 and 1991 cite runbook line numbers `:5`, `:202`, `:282` and `:384`; the file is a living document, lines 62 and 88 to 95; re-point them to section numbers, and fix the quoted claim on line 1077 that `enabled` stays false until an owner-run live test); `docs/designs/issue-pipeline-fu1.md` (line 5 cites sections 8.5 and 14.1; line 86 cites section 14.1.2); `docs/designs/issue-watcher-status-pipelines.md` (line 170 cites a runbook section; line 137 is a file list); `docs/designs/issue-watcher.md` (lines 3, 160, 687, 734, 796, 891 and 969); `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (line 62); `docs/designs/issue-watcher-live-test.md` (its text cites runbook sections 8.5, 14.1, 14.2, 14.1.2, 15.1 and 15.3, and line 3 says the gates of sections 8.5 and 14.2 stay closed; change only citations of runbook sections, never a U-step or B-step result line and never a permission-mode table row). Check and leave unchanged `docs/user-guide/cli-groups.md` (line 78 links the file by path only) when the path is still right.

Acceptance criteria:
- Every `issue-watcher-setup.md` section number or anchor cited in the six edited files exists in the rewritten runbook, and lines 1077, 1743 and 1991 of the architecture reference hold no `issue-watcher-setup.md:<digits>` line citation.
- `git diff` of `docs/designs/issue-watcher-live-test.md` shows no change to any line that starts with a U-step or B-step id (`U1` to `U12`, `B1`, `B3`, `B5`) and no change to a permission-mode table row.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py` passes.

## Task 8: Add a pin test for the settled runbook wording and run the documentation and watcher tests

Depends on: Task 5, Task 6

Create `tests/docs/test_watcher_runbook_unified.py` in the style of `tests/docs/test_watcher_docs_wording.py` (a `_REPO` path, a `_text` helper, plain asserts). It asserts, on `docs/designs/issue-watcher-setup.md`: the strings "tracked as item W15", "neither accepts nor fixes it" and "`enabled` changes to `true` only in section 8.6" are absent; the heading that holds the automatic path appears before the heading `## 2. The configuration file`, and the text between the start of the file and that heading names `run-all` and `first-run.txt`; section 1.4 names `run-all`; and the headings `### 8.5 The live-test record`, `### 14.1 The live test (follow-up FU-1)` and `### 14.2 Permissions of the launched session` still exist, so the anchors cited by other files hold.

Acceptance criteria:
- `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/docs/test_watcher_docs_wording.py` passes, and the first test file fails when the stale "neither accepts nor fixes it" sentence is put back.
- `uv run pytest tests/issue_watch/ tests/docs/` passes with no test that passed before the change failing now.
- `make lint` reports no new finding for the added test file.

## Phase 7: Name the pull request

## Task 9: Add the line to the live-test record that names the pull request carrying the runbook change

Depends on: Task 7, Task 8

This task is re-runnable: run it again after the branch is pushed. List the pull requests of this branch with `gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all --json number,state`. A pull request qualifies when `gh pr diff <number> --repo IronbellyOrg/IronClaude --name-only` lists `docs/designs/issue-watcher-setup.md`; a plan-stage pull request that carries only the plan does not. In `docs/designs/issue-watcher-live-test.md` add one line under Part B (after the "Still NOT RUN" line, near line 134; re-read the file first) in the form "Runbook rewrite for issue 823: pull request <number>", using the name for the item that the owner chose in decision 3 (for example "PR E", or only "issue 823"). Count the open qualifying pull requests. Exactly one: add the line, or correct the existing line that starts "Runbook rewrite for issue 823:" instead of adding a second. Two or more, or only merged ones: end blocked and say so, and add no line. None: write ./artifacts/task9-pending.md saying that no pull request carries the runbook change yet, add no line and end partial. The named follow-up is this same task re-run after the push, checked by the last acceptance bullet. Never merge, close or comment on a pull request.

Acceptance criteria:
- The record holds exactly one line that starts "Runbook rewrite for issue 823:", it names the qualifying pull request, `gh pr diff <number> --repo IronbellyOrg/IronClaude --name-only` lists `docs/designs/issue-watcher-setup.md`, and line 93 (the existing line naming pull request 1027) is unchanged.
- The line does not start with a U-step or B-step id, so `tests/issue_watch/test_auto_retry_gate.py` still reads the same results and passes.
- The task never merges, closes or comments on the pull request; the merge state is left to the coordinator's closeout.
- When no pull request qualifies, ./artifacts/task9-pending.md exists, the record gains no line, and the task ends partial; when two or more open ones qualify, or only merged ones, the task ends blocked and the record gains no line.
