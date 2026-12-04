---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-222116
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue watcher W15: rewrite the owner runbook to the unified design (issue 823)

Source: ./source.md
Goal: `docs/designs/issue-watcher-setup.md` describes the unified design as it runs (automatic path first, real captured live-test results), its section 14 no longer contradicts section 17, every file that cites it stays correct, and the live-test record `docs/designs/issue-watcher-live-test.md` names the merged pull request that changed the runbook, so that a person can follow the runbook to switch a repository on and off.

## Constraints

- Gate on the owner decisions. Three decisions of issue 823 are open: decision 1 (which file is "the issue 442 runbook": no such file, or a named one), decision 2 (how the section 14.1 versus 17 contradiction is settled: option (a) keep the 2026-11-18 owner decision that switching on is automatic and the live-test record stays an owner check, or option (b) add a check in `src/superclaude/cli/issue_watch/first_run.py` so the record is read before `enabled` becomes true), and decision 3 (whether the plan keeps the name "PR E"). The owner answers in chat. No task invents an answer: a task that needs an unanswered decision ends blocked and says which one.
- Gate on the live test. Live-test steps U5, U9 and U11 are NOT RUN today (they need the Orca restart that the owner scheduled for the end of all work), and most permission-mode rows are `unobserved`. Tasks 6 to 9 may start only after the live-test record holds a result line for each of U5, U9 and U11, or after the owner says in chat to proceed with those steps still NOT RUN. Results are copied from the record as written; a task never invents, rounds up or re-labels a result.
- Gate on issue 774. Issue 774 (open) also touches the section 14.1 versus 17 lines of the runbook. Only one of the two items edits them: this plan owns them (issue 774 leaves them to issue 823), and Task 1 confirms that before any edit.
- Scope. This plan changes the runbook text, the citations to it, one line of the live-test record and one pin test. It does not run the live test, does not edit any U-step or permission-mode row result in the live-test record, does not open `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, and does not change `docs/designs/issue-watcher.md` design decisions. Anything outside the files named in a task is a follow-up, not part of this plan.
- Source facts to keep true. The contradiction sentence is in section 14.2 at line 838 of the runbook at the time of planning (the issue text says line 753; that is stale). Step U2 already has a PASS in Part B of the live-test record (line 132). Sections 8.5, 14.1, 14.2, 16 and 17 matter most. Line numbers in this plan are as read on 2026-12-03 and are leads: re-read the file before each edit.
- Keep section numbers stable. Other files cite the runbook by section number (see the dependents named in Task 7), so a heading that moves or is renumbered is updated in every citation in the same change.

## Phase 1: Clear the gates

## Task 1: Record the owner decisions and the issue 774 split in the package notes

Create `./artifacts/decisions.md` with three entries: the owner's answer to decision 1, decision 2 and decision 3 of issue 823 (quote the answer, give the date, say where it was given: chat, dashboard or coordinator relay). Read issue 774 read-only (`gh issue view 774 --repo IronbellyOrg/IronClaude`) and add a fourth entry that states whether 774 still leaves the section 14.1 versus 17 lines to this item. Never post a comment on, label or change any issue. If decision 1 names a file other than `docs/designs/issue-watcher-setup.md`, record the file name and stop the run as blocked: the plan then needs a new task for that file.

Acceptance criteria:
- `./artifacts/decisions.md` exists and holds one entry per decision with the owner's own words and a date, or the plain line "not answered" for a decision that is still open.
- When decision 2 or decision 1 is "not answered", the run ends blocked and names that decision; no runbook file is edited.
- The entry for decision 2 says "option (a)" or "option (b)" and nothing else, so Tasks 4 and 5 can read it mechanically.

## Phase 2: Lead the runbook with the automatic path

## Task 2: Rewrite section 0 and section 17 of the runbook so the automatic path comes first

Depends on: Task 1

In `docs/designs/issue-watcher-setup.md`, rewrite section 0 ("Purpose and status", line 3 onward) so it describes the watcher as it runs on a Coder-template host: `superclaude issue-watch run-all` creates the config and approvers file, runs the first-run check (`src/superclaude/cli/issue_watch/first_run.py`, which writes `<state dir>/first-run.txt` and sets `enabled` to true when every step passes), and the hand steps are the fallback. Move the content of section 17 (line 912, "The automatic path") so the reader meets it before the hand steps of sections 2 to 5, keeping the heading number or leaving a one-line pointer at the old place so existing citations do not break. Remove the sentence that says `enabled` stays `false` until the live test has passed, which is the manual gate that section 17 contradicts, and replace it with the rule chosen in `./artifacts/decisions.md` for decision 2. Keep the "Amended 2026-12-01 (issue 949)" note of section 17. State how to switch a repository off (the `DISABLED` file of section 9, and `"enabled": false` in the generated config) next to how it is switched on.

Acceptance criteria:
- Section 0 and the automatic path appear before section 2 in `docs/designs/issue-watcher-setup.md`, and the file has no remaining sentence saying `enabled` stays `false` until the live test has passed, unless that is the rule chosen for decision 2.
- Every command the rewritten text names (`superclaude issue-watch run-all`, `run-all --dry-run`, `check-config`, `init-state`, `status`) is checked against `superclaude issue-watch --help` output and the shipped behavior in `src/superclaude/cli/issue_watch/first_run.py`, and the exit code 75 of a second concurrent sweep is kept as written.
- A reader following only sections 0 and 9 can switch a repository on (run-all and its first-run check) and off (`DISABLED`, or `enabled` false) without reading sections 2 to 5.
- Section 3 (approvers), section 9 (kill switch) and the section 10 reason tables are unchanged by this task.

## Task 3: Rewrite the section 8 lead-in and the section 16 rollout checklist to a run-all-first order

Depends on: Task 2

In `docs/designs/issue-watcher-setup.md`, rewrite the lead-in of section 8 ("Before cron", line 340: "Do not set `enabled` to `true` until every item below is done") and the section 16 checklist (line 896) so the owner's list starts with the automatic path: install the cron entry for `run-all` (see `docs/designs/issue-watcher-zero-setup-coder-handoff.md` for the line), read `first-run.txt`, run `run-all --dry-run`, keep the kill switch at hand, and only then the hand-path fallback items (configuration, approvers, labels, `init-state`, shadow run, lock test, restart test, staleness alert). The checklist must mention `run-all`, the first-run check and `first-run.txt`, which the current list omits. Use plain bullets; no numbered steps.

Acceptance criteria:
- Section 16 names `run-all`, the first-run check and `<state dir>/first-run.txt`, and its hand-path items still point to the anchors `#1-pre-flight`, `#3-the-approvers-file`, `#4-label-setup`, `#5-create-the-state-and-re-approve-earlier-issues`, `#7-shadow-rollout`, `#82-two-process-lock-test`, `#83-the-state-directory-survives-a-restart` and `#84-the-staleness-alert`, each of which still exists in the file.
- The section 8 lead-in no longer says `enabled` waits for every hand item when the automatic path is used.
- `docs/designs/issue-watcher-zero-setup-coder-handoff.md` is read for the cron line but not edited by this task.

## Phase 3: Settle the section 14.1 versus 17 contradiction

## Task 4: Add the live-test-record check to the first-run code, only when decision 2 is option (b)

Depends on: Task 1

Read `./artifacts/decisions.md`. When decision 2 is option (a), change nothing and write the single line "skipped: decision 2 is option (a)" to `./artifacts/task4-skipped.md`. When it is option (b), change `src/superclaude/cli/issue_watch/first_run.py` so that `first_run` does not rewrite the config with `enabled: true` (the `_enable` function, line 157) until `docs/designs/issue-watcher-live-test.md` records what the owner decision requires, and so that a refusal is a `failed` result whose reason is written to `first-run.txt`. Add cases to `tests/issue_watch/test_first_run.py` for the refusal and the pass. Keep the `already_enabled` early return (line 196) and the atomic, mode 600 rewrite unchanged.

Acceptance criteria:
- Under option (a): no file under `src/` or `tests/` changes and `./artifacts/task4-skipped.md` exists.
- Under option (b): `uv run pytest tests/issue_watch/test_first_run.py tests/issue_watch/test_dispatch.py tests/issue_watch/test_cycle.py` passes, the new cases fail when the check is removed, and `tests/issue_watch/test_module_boundaries.py` still passes.
- The callers of `first_run` (`dispatch.py` and `cycle.py` as found by the tests above) keep working with the new `failed` reason.

## Task 5: Rewrite sections 14.1, 14.2, 8.5 and 8.6 so the manual gate and the automatic path say one thing

Depends on: Task 2, Task 4

In `docs/designs/issue-watcher-setup.md`, rewrite the sentence at line 760 (section 14.1, "No cron entry is enabled and `enabled` stays `false` until one live test ... (Section 17 describes the automatic path ... tracked as item W15 of issue 717.)") and the last paragraph of section 14.2 (line 838, ending "this runbook neither accepts nor fixes it") and the matching statements of sections 8.5 (line 384) and 8.6 (line 390), so they follow the decision recorded in `./artifacts/decisions.md`. Under option (a): switching on is automatic after the first-run check, the live-test record stays an owner check done once before the first real cycle (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` lines 106 and 107), and the permission-mode condition of section 14.2 is stated as that owner check and not as a gate the code enforces. Under option (b): the text says the first-run check reads the record, as built in Task 4. Remove every "tracked as item W15 of issue 717" and "open decision of the owner" note about this contradiction. Keep the owner acceptance of 2026-11-14 and the rows rule of section 14.1.2 as written.

Acceptance criteria:
- `docs/designs/issue-watcher-setup.md` has no sentence that says sections 14.1 and 17 disagree, no "tracked as item W15" note and no "neither accepts nor fixes it" text.
- Sections 0, 8.5, 8.6, 14.1, 14.2, 16 and 17 give the same answer to the question "when does `enabled` become true, and who checks the live-test record", and that answer matches `./artifacts/decisions.md`.
- The anchors `#141-the-live-test-follow-up-fu-1` and `#85-the-live-test-record` still exist, because section 16 and other files link to them.

## Phase 4: Bring the real live-test results into the runbook

## Task 6: Update the runbook with the captured live-test results for U5, U9 and U11 and the permission-mode rows

Depends on: Task 5

Gate: the live-test record has a result line for each of U5, U9 and U11, or the owner said in chat to proceed with them NOT RUN. Read `docs/designs/issue-watcher-live-test.md` (Part A line 101, Part B line 118, the U2 PASS line 132, the "Still NOT RUN" line 134, the permission-mode table of "Permission-mode table") and update, in `docs/designs/issue-watcher-setup.md`: the "State of the feature" paragraph of section 11.4 (line 655), row FU-8 of section 15.3 (line 886: "the live test (steps U1 to U12) is still open"), row FU-1 of section 15.3, the permission-mode paragraphs of sections 14.1.2 and 14.2 (the claim row, the worker row of 2026-11-17, the coordinator row), and the captured steps of section 14.1.1 that the record now confirms. Copy each result as the record states it (PASS, FAIL, NOT OBSERVED or NOT RUN); where the record still says `unobserved` or NOT RUN, the runbook says so too. Do not change `AUTO_RETRY_ALLOWED` and do not state that the retry gate is open unless `src/superclaude/cli/issue_watch/launch.py` says so.

Acceptance criteria:
- Each U-step result named in sections 11.4 and 15.3 of the runbook equals the result line of the same step in `docs/designs/issue-watcher-live-test.md`; U2 is described as PASS (normal launch, issue 1098).
- No statement in the runbook claims a step passed that the record marks NOT RUN or NOT OBSERVED.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py` still passes, which shows `AUTO_RETRY_ALLOWED` and the record agree.
- Every real captured step the owner needs to switch a repository on and off is present once in the runbook, with the command as it ran.

## Phase 5: Keep every citation true and name the pull request

## Task 7: Update the citations of the runbook in the five documents that cite it by section

Depends on: Task 6

Re-run `grep -n "issue-watcher-setup" <file>` on each file below and fix every citation of a runbook section number, anchor or quoted sentence that Tasks 2 to 6 made untrue: `docs/designs/issue-pipeline-fu1.md` (line 5 cites sections 8.5 and 14.1; line 86 cites section 14.1.2), `docs/designs/issue-watcher-status-pipelines.md` (line 170 cites a runbook section; line 137 is a file list), `docs/designs/issue-watcher.md` (lines 3, 160, 687, 734, 796, 891 and 969), `docs/designs/issue-watcher-zero-setup-coder-handoff.md` (line 62) and `docs/designs/issue-watcher-live-test.md` (its text cites runbook sections 8.5, 14.1, 14.2, 14.1.2, 15.1 and 15.3, and line 3 says the gates of sections 8.5 and 14.2 stay closed). Files that name the runbook only by path (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 1077, 1743 and 1991, and `docs/user-guide/cli-groups.md` line 78) are checked and left unchanged when the path is still right. In the live-test record change only citations of runbook sections; never a U-step result line or a permission-mode row.

Acceptance criteria:
- Every `issue-watcher-setup.md` section number or anchor cited in the seven files above exists in the rewritten runbook.
- `git diff` of `docs/designs/issue-watcher-live-test.md` shows no change to any line that starts with a U-step or B-step id (`U1`, `U2`, `U4`, `U5`, `U7`, `U8`, `U9`, `U10`, `U11`, `U12`, `U3`, `U6`, `B1`, `B3`, `B5`) and no change to a permission-mode table row.
- `uv run pytest tests/issue_watch/test_auto_retry_gate.py` still passes.

## Task 8: Add the line to the live-test record that names the pull request

Depends on: Task 7

In `docs/designs/issue-watcher-live-test.md`, add one line under Part B (after the "Still NOT RUN" line, line 134) that names the pull request that changed the runbook, in the form "Runbook rewrite for issue 823: pull request <number>", using the name for the item that the owner chose in decision 3 (for example "PR E", or only "issue 823"). Read the number from the open pull request (`gh pr list --repo IronbellyOrg/IronClaude --head <branch> --state all`), never from memory or a guess. When no pull request exists yet for the branch, end the task blocked and say so; the line is then added in a follow-up commit on the same branch before the merge.

Acceptance criteria:
- The record holds exactly one line naming the pull request, with a number that `gh pr view <number> --repo IronbellyOrg/IronClaude` returns for the branch of this work; this satisfies the "Done when" of W15 that the record names the pull request.
- The line does not start with a U-step or B-step id, so `tests/issue_watch/test_auto_retry_gate.py` still reads the same results.
- The task never merges, closes or comments on the pull request.

## Phase 6: Pin the wording

## Task 9: Add a pin test for the settled runbook wording and run the documentation and watcher tests

Depends on: Task 5, Task 6

Create `tests/docs/test_watcher_runbook_unified.py` in the style of `tests/docs/test_watcher_docs_wording.py` (a `_REPO` path, a `_text` helper, plain asserts). It asserts, on `docs/designs/issue-watcher-setup.md`: the strings "tracked as item W15" and "neither accepts nor fixes it" are absent; the heading that holds the automatic path appears before the heading `## 2. The configuration file`, and the text between the start of the file and that heading names `run-all` and `first-run.txt`; and the headings `### 8.5 The live-test record`, `### 14.1 The live test (follow-up FU-1)` and `### 14.2 Permissions of the launched session` still exist, so the anchors cited by other files hold.

Acceptance criteria:
- `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/docs/test_watcher_docs_wording.py` passes, and the first test file fails when the stale "neither accepts nor fixes it" sentence is put back.
- `uv run pytest tests/issue_watch/ tests/docs/` passes with no test that passed before the change failing now.
- `make lint` reports no new finding for the added test file.
