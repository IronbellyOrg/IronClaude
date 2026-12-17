fccbd837b1ffe0ea5b35712e4a129653b0ad3df9
Review one task for spec compliance.

Task brief: ## Task 3: Remove the entry rows, tokens and sentences from refs/settle.md

Depends on: Task 2

Covers: REQ-1088001, REQ-1088002

Edit `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`. Delete the `ENTRY` row of the line-shape table (near line 23). In the closed `how` token set (near line 30) remove the `entry moved, already_closed, issue_open;` part, and in the `why` token set (near line 32) remove `entry surface_absent, entry_command_failed;` and change "for all three `merge_differs` and `not_merged`" to say both items. In the `--match differs` paragraph (near line 36) remove only the entry-specific words: the `--issue-open` mention in "also when ... `--issue-open` is passed", the token `entry_command_failed` in the list of lookup tokens, and the closing sentence "`--issue-open` means the issue item did not end closed; the entry step then prints ...". Leave the "before any other read or write of the step" wording alone. In the escalation table delete the two `entry` rows (`surface_absent`, `entry_command_failed`) and rename the `all three` label of the `merge_differs` row to `both`. In the hand-back section change "it checks the three item lines" to "two item lines". In the UNVERIFIED section delete U1 (the `report-entry` first-word contract) and keep U3. Copy the file to `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`.

Acceptance criteria:
- The table rows whose first cell is `issue`, `task`, `both` or `any` number 16 (the 18 of today minus the two entry rows), and every one still matches the `known` pattern of Task 2.
- A search of the file for `entry`, `ENTRY`, `issue-open`, `report-entry` and `three item` finds nothing, and no em dash or en dash was added.
- `cmp` of the `src` and `plugins` copies prints nothing.

AC ids (source order):
T3.AC1: The table rows whose first cell is `issue`, `task`, `both` or `any` number 16 (the 18 of today minus the two entry rows), and every one still matches the `known` pattern of Task 2.
T3.AC2: A search of the file for `entry`, `ENTRY`, `issue-open`, `report-entry` and `three item` finds nothing, and no em dash or en dash was added.
T3.AC3: `cmp` of the `src` and `plugins` copies prints nothing.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: fccbd837b1ffe0ea5b35712e4a129653b0ad3df9
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md b/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
index e47159914..206249ec0 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -20,21 +20,19 @@ Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=
 | Line | Shape |
 |---|---|
 | `ISSUE` | `ISSUE <status> n=<N> links=<closing, refs or none> how=<token> note=<posted, already_there or none>`; `why=<token>` replaces `how=<token>` when escalated; a `settled` line with `how=left_open` ends with `remaining=<k>`; an `already_final` line may end with `reason=<state reason read as data>` |
-| `ENTRY` | `ENTRY <status> key=<key> how=<token>` or `... why=<token>` |
 | `TASK` | `TASK <status> id=<id> how=<token>` or `... why=<token>`; with `--dispatch` it carries `dispatch=<state read>` |
 | `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>`, `EVIDENCE escalated why=<merge_differs or not_merged>` or `EVIDENCE fail why=gh_failed` |
 | `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |
 
 The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. A lookup stop prints only what is known by then: `n=` is missing for `not_an_issue`, `no_issue_named`, `several_issues`, for `issue_lookup_failed` before the issue is found and for `merge_differs` without `--issue`, and `links=` is missing for `merge_differs` and for `issue_lookup_failed` before the link is read. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The `audit` field of the result block (`closeout.audit`) is `not_run` when the step did not run, else this line in its short form (`refs/result.md`). It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, `not_merged` when the pull request has not merged, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.
 
-Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; entry `moved`, `already_closed`, `issue_open`; task `completed`, `already_completed`, `already_failed`.
+Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; task `completed`, `already_completed`, `already_failed`.
 
-Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; entry `surface_absent`, `entry_command_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for all three `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
+Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for both items `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
 
 The `note=` rule: it describes this run. `posted` means this run posted the note, `already_there` means a note with the marker was already on the issue when this run read it, `none` means no note was written or found. It is on every `ISSUE` line.
 
-`--match differs` is checked first in every step, before any read or write: the step prints `escalated why=merge_differs` and writes nothing, also when a `done` verdict is passed and also when `--issue-open` is passed. Right after it, every step reads the pull request once and refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing, before any other read or write of the step. A pull request that cannot be read keeps the step's own lookup token (`issue_lookup_failed`, `gh_failed`, `entry_command_failed` or `task_lookup_failed`) and is never reported as `not_merged`. `--issue-open` means the issue item did not end closed; the entry step then prints `already_final how=issue_open` and does not run the report command.
-
+`--match differs` is checked first in every step, before any read or write: the step prints `escalated why=merge_differs` and writes nothing, also when a `done` verdict is passed. Right after it, every step reads the pull request once and refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing, before any other read or write of the step. A pull request that cannot be read keeps the step's own lookup token (`issue_lookup_failed`, `gh_failed` or `task_lookup_failed`) and is never reported as `not_merged`.
 The task title uses the issue number `<N>` (the title is `<owner>/<repo>#<N>`); the task result text uses the pull request number `<PR>` (`merged <owner>/<repo>#<PR>`).
 
 ## 3. The escalation sentences
@@ -52,13 +50,11 @@ Each `why` token has one fixed sentence, so the same words come out whoever call
 | issue | `reopened` | A person reopened the issue after the closeout's note. Closeout did not close it again. A person decides. |
 | issue | `note_failed` | Posting the closing note failed, so the issue was not closed. Run closeout again. |
 | issue | `close_failed` | The closing note is on the issue but closing the issue failed. Run closeout again (it closes the issue and posts no second note), or close it by hand: `gh issue close <N> --repo <owner>/<repo> --reason completed`. |
-| entry | `surface_absent` | This install has no command that updates a work report entry. Check the entry for `<key>` by hand. |
-| entry | `entry_command_failed` | The report entry command failed. Run it again by hand with `--key <key> --closed`. |
 | task | `no_orca` | Orca is not available here, so the worker's task was not looked at. Settle it from a session that has the Run. |
 | task | `no_orca_run` | No Orca Run is bound to this session, so the worker's task was not looked at. Settle it from the coordinator's session. |
 | task | `task_lookup_failed` | The task could not be looked up. Run `orca orchestration task-list` in the coordinator's session and set it by hand. |
 | task | `write_failed` | Setting the task failed. Set it by hand with `orca orchestration task-update --status completed`. |
-| all three | `merge_differs` | The merge changed different files than the pull request held. Check it, then run closeout again. |
+| both | `merge_differs` | The merge changed different files than the pull request held. Check it, then run closeout again. |
 | any | `not_merged` | The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges. |
 | any | `not_reached` | Closeout did not reach this item. Run closeout again. |
 
@@ -68,7 +64,7 @@ A `not_done` run is not an escalation, so its sentence has no `why` token and is
 
 The issue is not done and stays open with one note of what remains. The orchestrator takes the rest from here; by hand, run `/sc:issue --plan <N>` and start a worker on what remains.
 
-`settle.sh check` does not read this sentence (it checks the three item lines); a test does.
+`settle.sh check` does not read this sentence (it checks the two item lines); a test does.
 
 ### The audit sentence
 
@@ -110,5 +106,4 @@ These state what the scripts do today and change no behaviour.
 
 ## 8. UNVERIFIED items this file relies on
 
-- U1: the first-word contract of `superclaude orchestrator report-entry --key <key> --closed` (`moved`, `already_closed`, `no_entry`, exit 0) is not written anywhere yet. The command does not exist in this repository, so the entry item is `escalated why=surface_absent` until it does. It is not tested against a real command.
 - U3: the JSON field names of a task's title and status in `orca orchestration task-list --json` are not read from a real Run. A lookup that does not fit is `escalated why=task_lookup_failed`.
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
index e47159914..206249ec0 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/settle.md
@@ -20,21 +20,19 @@ Each script step prints one stdout line: `<ITEM> <status> <key>=<value> ... how=
 | Line | Shape |
 |---|---|
 | `ISSUE` | `ISSUE <status> n=<N> links=<closing, refs or none> how=<token> note=<posted, already_there or none>`; `why=<token>` replaces `how=<token>` when escalated; a `settled` line with `how=left_open` ends with `remaining=<k>`; an `already_final` line may end with `reason=<state reason read as data>` |
-| `ENTRY` | `ENTRY <status> key=<key> how=<token>` or `... why=<token>` |
 | `TASK` | `TASK <status> id=<id> how=<token>` or `... why=<token>`; with `--dispatch` it carries `dispatch=<state read>` |
 | `EVIDENCE` | `EVIDENCE ok prs=<k> comments=<c> events=<e> truncated=<yes or no> dir=<path>`, `EVIDENCE escalated why=<merge_differs or not_merged>` or `EVIDENCE fail why=gh_failed` |
 | `CHECK` | `CHECK ok` or `CHECK_FAIL <item>` |
 
 The audit step (`settle.sh audit`, step (d) of the skill) prints its own line, `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with the status `clear` or `flagged`. A `flagged` line ends with `remaining=<k>`, and `why=<token>` replaces `how=<token>` when it is `escalated`. A lookup stop prints only what is known by then: `n=` is missing for `not_an_issue`, `no_issue_named`, `several_issues`, for `issue_lookup_failed` before the issue is found and for `merge_differs` without `--issue`, and `links=` is missing for `merge_differs` and for `issue_lookup_failed` before the link is read. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The `audit` field of the result block (`closeout.audit`) is `not_run` when the step did not run, else this line in its short form (`refs/result.md`). It is a report only: it writes nothing and never changes the `ISSUE` line or the issue, and the link word still decides no status of the issue item. Its `how` tokens are `not_closing` (the pull request does not name the issue with a closing word, so no verdict is read), `done` (the verdict says every criterion is delivered) and `remaining` (the verdict lists `<k>` criteria that are not delivered, so the closing word named an issue that still has items left). Its `why` tokens are the ones of the issue step: `issue_lookup_failed`, `no_verdict` and `unclear`, `merge_differs` when `--match differs` is passed, `not_merged` when the pull request has not merged, and `no_issue_named`, `several_issues` and `not_an_issue` from the issue lookup; their sentences are in section 3. The state of the issue (open, closed by the merge, or closed by this run) does not change the audit, so a still open or reopened issue is audited like a closed one.
 
-Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; entry `moved`, `already_closed`, `issue_open`; task `completed`, `already_completed`, `already_failed`.
+Closed sets of `how` tokens: issue `closed_now`, `already_closed`, `left_open`; task `completed`, `already_completed`, `already_failed`.
 
-Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; entry `surface_absent`, `entry_command_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for all three `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
+Closed sets of `why` tokens: issue `no_issue_named`, `several_issues`, `not_an_issue`, `issue_lookup_failed`, `no_verdict`, `unclear`, `reopened`, `note_failed`, `close_failed`; task `no_orca`, `no_orca_run`, `task_lookup_failed`, `write_failed`; for both items `merge_differs` and `not_merged`; for any item `not_reached` (the skill sets it when the check fails an item). The evidence step alone also prints `gh_failed`.
 
 The `note=` rule: it describes this run. `posted` means this run posted the note, `already_there` means a note with the marker was already on the issue when this run read it, `none` means no note was written or found. It is on every `ISSUE` line.
 
-`--match differs` is checked first in every step, before any read or write: the step prints `escalated why=merge_differs` and writes nothing, also when a `done` verdict is passed and also when `--issue-open` is passed. Right after it, every step reads the pull request once and refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing, before any other read or write of the step. A pull request that cannot be read keeps the step's own lookup token (`issue_lookup_failed`, `gh_failed`, `entry_command_failed` or `task_lookup_failed`) and is never reported as `not_merged`. `--issue-open` means the issue item did not end closed; the entry step then prints `already_final how=issue_open` and does not run the report command.
-
+`--match differs` is checked first in every step, before any read or write: the step prints `escalated why=merge_differs` and writes nothing, also when a `done` verdict is passed. Right after it, every step reads the pull request once and refuses one that has not merged (its `mergedAt` is empty, whatever its state): the step prints `escalated why=not_merged` and writes nothing, before any other read or write of the step. A pull request that cannot be read keeps the step's own lookup token (`issue_lookup_failed`, `gh_failed` or `task_lookup_failed`) and is never reported as `not_merged`.
 The task title uses the issue number `<N>` (the title is `<owner>/<repo>#<N>`); the task result text uses the pull request number `<PR>` (`merged <owner>/<repo>#<PR>`).
 
 ## 3. The escalation sentences
@@ -52,13 +50,11 @@ Each `why` token has one fixed sentence, so the same words come out whoever call
 | issue | `reopened` | A person reopened the issue after the closeout's note. Closeout did not close it again. A person decides. |
 | issue | `note_failed` | Posting the closing note failed, so the issue was not closed. Run closeout again. |
 | issue | `close_failed` | The closing note is on the issue but closing the issue failed. Run closeout again (it closes the issue and posts no second note), or close it by hand: `gh issue close <N> --repo <owner>/<repo> --reason completed`. |
-| entry | `surface_absent` | This install has no command that updates a work report entry. Check the entry for `<key>` by hand. |
-| entry | `entry_command_failed` | The report entry command failed. Run it again by hand with `--key <key> --closed`. |
 | task | `no_orca` | Orca is not available here, so the worker's task was not looked at. Settle it from a session that has the Run. |
 | task | `no_orca_run` | No Orca Run is bound to this session, so the worker's task was not looked at. Settle it from the coordinator's session. |
 | task | `task_lookup_failed` | The task could not be looked up. Run `orca orchestration task-list` in the coordinator's session and set it by hand. |
 | task | `write_failed` | Setting the task failed. Set it by hand with `orca orchestration task-update --status completed`. |
-| all three | `merge_differs` | The merge changed different files than the pull request held. Check it, then run closeout again. |
+| both | `merge_differs` | The merge changed different files than the pull request held. Check it, then run closeout again. |
 | any | `not_merged` | The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges. |
 | any | `not_reached` | Closeout did not reach this item. Run closeout again. |
 
@@ -68,7 +64,7 @@ A `not_done` run is not an escalation, so its sentence has no `why` token and is
 
 The issue is not done and stays open with one note of what remains. The orchestrator takes the rest from here; by hand, run `/sc:issue --plan <N>` and start a worker on what remains.
 
-`settle.sh check` does not read this sentence (it checks the three item lines); a test does.
+`settle.sh check` does not read this sentence (it checks the two item lines); a test does.
 
 ### The audit sentence
 
@@ -110,5 +106,4 @@ These state what the scripts do today and change no behaviour.
 
 ## 8. UNVERIFIED items this file relies on
 
-- U1: the first-word contract of `superclaude orchestrator report-entry --key <key> --closed` (`moved`, `already_closed`, `no_entry`, exit 0) is not written anywhere yet. The command does not exist in this repository, so the entry item is `escalated why=surface_absent` until it does. It is not tested against a real command.
 - U3: the JSON field names of a task's title and status in `orca orchestration task-list --json` are not read from a real Run. A lookup that does not fit is `escalated why=task_lookup_failed`.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
